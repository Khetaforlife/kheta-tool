"""Everything about this PC: hardware, live load, temperatures.

Sources (no admin rights needed unless noted):
  static   one PowerShell/CIM query (CPU, board, BIOS, RAM modules, GPUs, disks, displays, OS)
  live     psutil (CPU per core, clocks, RAM, disks, network), nvidia-smi (NVIDIA GPU temperature, load, fan, power)
  sensors  LibreHardwareMonitor (MPL-2.0, optional, downloaded on request, runs as administrator with the PawnIO
           driver): CPU / motherboard / RAM / disk temperatures, fan speeds, voltages. Its built-in web server is
           bound to 127.0.0.1 and read as data.json.
"""
import json
import os
import re
import shutil
import subprocess
import time
import urllib.request
import zipfile

import psutil

from .. import plat

psutil.cpu_percent(percpu=True)  # baseline: the first real reading is then already meaningful

NO_WINDOW = 0x08000000 if plat.IS_WIN else 0  # subprocess creationflags (Windows only)

# --------------------------------------------------------------------------- static information
_PS = r"""
$ErrorActionPreference = 'SilentlyContinue'
function Get-C($c, $ns = 'root/cimv2') { @(Get-CimInstance -Namespace $ns -ClassName $c) }
$o = [ordered]@{}
$o.cpu = Get-C Win32_Processor | ForEach-Object { [ordered]@{ name = $_.Name.Trim(); maker = $_.Manufacturer;
  cores = $_.NumberOfCores; threads = $_.NumberOfLogicalProcessors; base = $_.MaxClockSpeed; socket = $_.SocketDesignation;
  l2 = $_.L2CacheSize; l3 = $_.L3CacheSize } }
$b = (Get-C Win32_BaseBoard)[0]; $bi = (Get-C Win32_BIOS)[0]; $cs = (Get-C Win32_ComputerSystem)[0]
$o.board = [ordered]@{ maker = $b.Manufacturer; model = $b.Product; version = $b.Version;
  bios = $bi.SMBIOSBIOSVersion; bios_maker = $bi.Manufacturer;
  bios_date = $(if ($bi.ReleaseDate) { $bi.ReleaseDate.ToString('yyyy-MM-dd') } else { '' });
  pc_maker = $cs.Manufacturer; pc_model = $cs.Model }
$o.ram = Get-C Win32_PhysicalMemory | ForEach-Object { [ordered]@{ slot = $_.DeviceLocator; size = [int64]$_.Capacity;
  speed = $_.ConfiguredClockSpeed; max_speed = $_.Speed; maker = $_.Manufacturer; part = ($_.PartNumber -as [string]).Trim();
  type = $_.SMBIOSMemoryType } }
$o.ram_slots = ((Get-C Win32_PhysicalMemoryArray) | Measure-Object -Property MemoryDevices -Sum).Sum
$o.gpu = Get-C Win32_VideoController | ForEach-Object { [ordered]@{ name = $_.Name; driver = $_.DriverVersion;
  driver_date = $(if ($_.DriverDate) { $_.DriverDate.ToString('yyyy-MM-dd') } else { '' });
  w = $_.CurrentHorizontalResolution; h = $_.CurrentVerticalResolution; hz = $_.CurrentRefreshRate } }
$o.disks = Get-C MSFT_PhysicalDisk 'root/Microsoft/Windows/Storage' | ForEach-Object { [ordered]@{ id = $_.DeviceId;
  name = $_.FriendlyName; media = $_.MediaType; bus = $_.BusType; size = [int64]$_.Size; health = $_.HealthStatus;
  fw = $_.FirmwareVersion } }
$o.monitors = Get-C WmiMonitorID 'root/wmi' | ForEach-Object { [ordered]@{
  name = (($_.UserFriendlyName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ }) -join '');
  maker = (($_.ManufacturerName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ }) -join '') } }
$os = (Get-C Win32_OperatingSystem)[0]
$o.os = [ordered]@{ name = $os.Caption; version = $os.Version; build = $os.BuildNumber; arch = $os.OSArchitecture;
  installed = $(if ($os.InstallDate) { $os.InstallDate.ToString('yyyy-MM-dd') } else { '' }); computer = $os.CSName }
$o | ConvertTo-Json -Depth 4 -Compress
"""

MEDIA = {3: "HDD", 4: "SSD", 5: "SCM", "HDD": "HDD", "SSD": "SSD"}
BUS = {17: "NVMe", 11: "SATA", 7: "USB", 8: "RAID", 10: "SAS", 3: "ATA", 15: "File", "NVMe": "NVMe", "SATA": "SATA", "USB": "USB"}
HEALTH = {0: "Egészséges", 1: "Figyelmeztetés", 2: "Hibás", 5: "Ismeretlen", "Healthy": "Egészséges",
          "Warning": "Figyelmeztetés", "Unhealthy": "Hibás"}
RAM_TYPE = {20: "DDR", 21: "DDR2", 24: "DDR3", 26: "DDR4", 34: "DDR5", 35: "LPDDR5"}


def _list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def static_info():
    """Hardware facts that do not change while running (takes ~1-3 s: call on a worker thread)."""
    try:
        out = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", _PS], capture_output=True,
                             timeout=40, creationflags=NO_WINDOW).stdout
        d = json.loads(out.decode("utf-8", errors="replace") or "{}")
    except (OSError, subprocess.SubprocessError, ValueError):
        d = {}
    for k in ("cpu", "ram", "gpu", "disks", "monitors"):
        d[k] = _list(d.get(k))
    for disk in d["disks"]:
        disk["media"] = MEDIA.get(disk.get("media"), "")
        disk["bus"] = BUS.get(disk.get("bus"), str(disk.get("bus") or ""))
        disk["health"] = HEALTH.get(disk.get("health"), str(disk.get("health") or ""))
    for m in d["ram"]:
        m["type"] = RAM_TYPE.get(m.get("type"), "")
    d.setdefault("board", {}); d.setdefault("os", {})
    vram = gpu_vram()
    for g in d["gpu"]:
        g["vram"] = vram.get(g.get("name"))
    # display adapters that are not real GPUs (remote desktop, virtual displays) are left out of the gauges
    d["gpu_real"] = [g for g in d["gpu"] if not re.search(r"basic display|remote|virtual|parsec|meta|spacedesk|indirect",
                                                          g.get("name", ""), re.I)]
    d["boot"] = psutil.boot_time()
    return d


# --------------------------------------------------------------------------- live values
_last_io = {}


def _rate(key, value):
    now = time.time()
    prev = _last_io.get(key)
    _last_io[key] = (now, value)
    if not prev or now <= prev[0]:
        return 0.0
    return max(0.0, (value - prev[1]) / (now - prev[0]))


NVSMI_FIELDS = ("name", "temperature.gpu", "utilization.gpu", "utilization.memory", "memory.used", "memory.total",
                "fan.speed", "power.draw", "power.limit", "clocks.gr", "clocks.mem", "driver_version", "pstate")


def _nvsmi_path():
    p = shutil.which("nvidia-smi")
    if p:
        return p
    p = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "nvidia-smi.exe")
    return p if os.path.exists(p) else None


def _num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def nvidia():
    """[{...}] one entry per NVIDIA GPU (empty without an NVIDIA driver)."""
    exe = _nvsmi_path()
    if not exe:
        return []
    try:
        out = subprocess.run([exe, "--query-gpu=" + ",".join(NVSMI_FIELDS), "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=5, creationflags=NO_WINDOW).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    gpus = []
    for line in out.strip().splitlines():
        v = [x.strip() for x in line.split(",")]
        if len(v) != len(NVSMI_FIELDS):
            continue
        g = dict(zip(("name", "temp", "load", "mem_load", "mem_used", "mem_total", "fan", "power", "power_limit",
                      "clock", "mem_clock", "driver", "pstate"), v))
        for k in ("temp", "load", "mem_load", "mem_used", "mem_total", "fan", "power", "power_limit", "clock", "mem_clock"):
            g[k] = _num(g[k])  # "[N/A]" -> None
        gpus.append(g)
    return gpus


class _CpuPerf:
    """Real current CPU clock: base clock x '% Processor Performance' (Windows performance counter, no admin)."""

    def __init__(self):
        import ctypes
        self.ct = ctypes
        self.pdh = ctypes.WinDLL("pdh")
        self.q, self.c = ctypes.c_void_p(), ctypes.c_void_p()
        if self.pdh.PdhOpenQueryW(None, None, ctypes.byref(self.q)) != 0:
            raise OSError("pdh")
        if self.pdh.PdhAddEnglishCounterW(self.q, "\\Processor Information(_Total)\\% Processor Performance", None,
                                          ctypes.byref(self.c)) != 0:
            raise OSError("pdh counter")
        self.pdh.PdhCollectQueryData(self.q)

    def percent(self):
        ct = self.ct

        class V(ct.Structure):
            _fields_ = [("status", ct.c_ulong), ("pad", ct.c_ulong), ("value", ct.c_double)]
        self.pdh.PdhCollectQueryData(self.q)
        v = V()
        if self.pdh.PdhGetFormattedCounterValue(self.c, 0x00000200, None, ct.byref(v)) != 0:  # PDH_FMT_DOUBLE
            return None
        return v.value


class _PdhArray:
    """Wildcard performance counter (e.g. every GPU engine) -> {instance: value}. No admin rights needed."""

    def __init__(self, path):
        import ctypes
        self.ct, self.pdh = ctypes, ctypes.WinDLL("pdh")
        self.q, self.c = ctypes.c_void_p(), ctypes.c_void_p()
        if self.pdh.PdhOpenQueryW(None, None, ctypes.byref(self.q)) != 0 or \
                self.pdh.PdhAddEnglishCounterW(self.q, path, None, ctypes.byref(self.c)) != 0:
            raise OSError("pdh " + path)
        self.pdh.PdhCollectQueryData(self.q)

    def read(self):
        ct = self.ct

        class Item(ct.Structure):
            _fields_ = [("name", ct.c_wchar_p), ("status", ct.c_ulong), ("pad", ct.c_ulong), ("value", ct.c_double)]
        self.pdh.PdhCollectQueryData(self.q)
        size, count = ct.c_ulong(0), ct.c_ulong(0)
        self.pdh.PdhGetFormattedCounterArrayW(self.c, 0x200, ct.byref(size), ct.byref(count), None)
        if not size.value:
            return {}
        buf = (ct.c_byte * size.value)()
        if self.pdh.PdhGetFormattedCounterArrayW(self.c, 0x200, ct.byref(size), ct.byref(count), buf) != 0:
            return {}
        items = ct.cast(buf, ct.POINTER(Item))
        return {items[i].name: items[i].value for i in range(count.value)}


_gpu_pdh = {}


def gpu_counters():
    """Load % and dedicated memory per GPU adapter (LUID) from Windows' own counters - every vendor (NVIDIA, AMD,
    Intel), like the Task Manager: load = busiest engine type, summed over processes."""
    try:
        if not _gpu_pdh:
            _gpu_pdh["eng"] = _PdhArray("\\GPU Engine(*)\\Utilization Percentage")
            _gpu_pdh["mem"] = _PdhArray("\\GPU Adapter Memory(*)\\Dedicated Usage")
        eng, mem = _gpu_pdh["eng"].read(), _gpu_pdh["mem"].read()
    except OSError:
        return []
    per = {}
    for name, v in eng.items():
        m = re.search(r"luid_(0x[0-9a-fA-F]+_0x[0-9a-fA-F]+)_phys_\d+_eng_(\d+)_engtype_(.*)$", name)
        if m:
            d = per.setdefault(m.group(1), {})
            d[m.group(2)] = d.get(m.group(2), 0.0) + v
    out = []
    for name, v in mem.items():
        m = re.search(r"luid_(0x[0-9a-fA-F]+_0x[0-9a-fA-F]+)", name)
        if m:
            luid = m.group(1)
            out.append({"luid": luid, "load": min(100.0, max(per.get(luid, {"0": 0.0}).values())), "mem_used": v})
    return sorted(out, key=lambda g: -g["mem_used"])


def gpu_vram():
    """{adapter name: dedicated memory in bytes} from the display driver's registry entry (the CIM value stops
    at 4 GB)."""
    import winreg
    res = {}
    base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(winreg.QueryInfoKey(k)[0]):
                sub = winreg.EnumKey(k, i)
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(k, sub) as a:
                        name = winreg.QueryValueEx(a, "DriverDesc")[0]
                        try:
                            size = winreg.QueryValueEx(a, "HardwareInformation.qwMemorySize")[0]
                        except OSError:
                            size = winreg.QueryValueEx(a, "HardwareInformation.MemorySize")[0]
                        if isinstance(size, bytes):
                            size = int.from_bytes(size, "little")
                        res[name] = int(size)
                except OSError:
                    pass
    except OSError:
        pass
    return res


_perf = None


def cpu_clock(base_mhz):
    global _perf
    try:
        if _perf is None:
            _perf = _CpuPerf()
        pct = _perf.percent()
    except OSError:
        return None
    return base_mhz * pct / 100 if pct else None


def live():
    """Current load, clocks, memory, storage and network (fast: call every 1-2 s on a worker thread)."""
    cores = psutil.cpu_percent(percpu=True)
    freq = psutil.cpu_freq()
    vm, sw = psutil.virtual_memory(), psutil.swap_memory()
    vols = []
    for p in psutil.disk_partitions(all=False):
        if "cdrom" in p.opts or not p.fstype:
            continue
        if plat.IS_LINUX and (p.fstype in ("squashfs", "overlay", "tmpfs", "devtmpfs", "fuse.portal", "iso9660")
                              or p.device.startswith("/dev/loop") or p.mountpoint.startswith(("/snap", "/var/lib/docker",
                                                                                              "/run", "/boot/efi"))):
            continue  # snap / loop images and pseudo file systems are not "drives" for the user
        try:
            u = psutil.disk_usage(p.mountpoint)
        except OSError:
            continue
        vols.append({"mount": p.mountpoint, "fs": p.fstype, "total": u.total, "used": u.used, "free": u.free,
                     "percent": u.percent})
    dio = psutil.disk_io_counters()
    nio = psutil.net_io_counters()
    nets = []
    stats = psutil.net_if_stats()
    for name, addrs in psutil.net_if_addrs().items():
        st = stats.get(name)
        if not st or not st.isup or name.lower().startswith(("loopback", "vethernet", "lo", "docker", "veth", "br-",
                                                             "virbr", "tun", "tap")):
            continue
        ip4 = next((a.address for a in addrs if a.family == 2 and not a.address.startswith("169.254")), None)
        if ip4:
            nets.append({"name": name, "ip": ip4, "speed": st.speed if st.speed in (10, 100, 1000, 2500, 5000, 10000, 25000, 40000) else None})
    bat = psutil.sensors_battery() if hasattr(psutil, "sensors_battery") else None
    return {
        "cpu": sum(cores) / len(cores) if cores else 0.0, "cores": cores,
        "freq": (cpu_clock(freq.max) if freq else None) or (freq.current if freq else None),
        "freq_base": freq.max if freq else None,
        "ram_used": vm.total - vm.available, "ram_total": vm.total, "ram_percent": vm.percent,
        "swap_used": sw.used, "swap_total": sw.total,
        "vols": vols,
        "disk_read": _rate("dr", dio.read_bytes) if dio else 0, "disk_write": _rate("dw", dio.write_bytes) if dio else 0,
        "net_down": _rate("nr", nio.bytes_recv), "net_up": _rate("ns", nio.bytes_sent), "nets": nets,
        "procs": len(psutil.pids()), "uptime": time.time() - psutil.boot_time(),
        "battery": {"percent": bat.percent, "plugged": bat.power_plugged} if bat else None,
        "gpus": nvidia(),
        "gpu_win": gpu_counters(),
    }


# --------------------------------------------------------------------------- LibreHardwareMonitor (sensors)
LHM_URL = "https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases/download/v0.9.6/LibreHardwareMonitor.zip"
LHM_SHA256 = "086d9f1b5a99e643edc2cfaaac16051685b551e4c5ac0b32a57c58c0e529c001"
LHM_HOME = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Kheta Tool", "LibreHardwareMonitor")
LHM_PORT = 8086  # not the default 8085, so a separately used LibreHardwareMonitor is not disturbed
LHM_CONFIG = """<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <appSettings>
    <add key="runWebServerMenuItem" value="true" />
    <add key="listenerIp" value="127.0.0.1" />
    <add key="listenerPort" value="{port}" />
    <add key="authWebServerMenuItem" value="false" />
    <add key="startMinMenuItem" value="true" />
    <add key="minTrayMenuItem" value="true" />
    <add key="minCloseMenuItem" value="true" />
    <add key="celsiusMenuItem" value="true" />
    <add key="cpuMenuItem" value="true" />
    <add key="gpuMenuItem" value="true" />
    <add key="mainboardMenuItem" value="true" />
    <add key="ramMenuItem" value="true" />
    <add key="hddMenuItem" value="true" />
    <add key="fanControllerMenuItem" value="true" />
    <add key="nicMenuItem" value="false" />
    <add key="psuMenuItem" value="true" />
    <add key="batteryMenuItem" value="true" />
    <add key="powerMonitorMenuItem" value="true" />
  </appSettings>
</configuration>
"""


def lhm_exe():
    from . import tasks
    for p in (tasks.addon_path("LibreHardwareMonitor", "LibreHardwareMonitor.exe"),
              os.path.join(LHM_HOME, "LibreHardwareMonitor.exe")):
        if os.path.exists(p):
            return p
    return None


def lhm_no_prompt():
    """True when the setup registered the task that starts LibreHardwareMonitor without a Windows prompt."""
    from . import tasks
    return tasks.exists(tasks.SENSORS)


def lhm_write_config():
    """Our settings: web server on 127.0.0.1 only, start minimised to the tray (written before every start)."""
    path = os.path.join(LHM_HOME, "LibreHardwareMonitor.config")
    os.makedirs(LHM_HOME, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LHM_CONFIG.format(port=LHM_PORT))


def lhm_download(progress=None):
    from ..netutil import fetch
    os.makedirs(LHM_HOME, exist_ok=True)
    tmp = os.path.join(LHM_HOME, "lhm.zip")
    fetch(LHM_URL, tmp, LHM_SHA256, progress)
    with zipfile.ZipFile(tmp) as z:
        for m in z.namelist():  # zip-slip guard
            if os.path.isabs(m) or ".." in m.replace("\\", "/").split("/"):
                raise RuntimeError("Hibás fájl a letöltött csomagban.")
        z.extractall(LHM_HOME)
    os.remove(tmp)
    lhm_write_config()
    return lhm_exe()


def lhm_running():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{LHM_PORT}/data.json", timeout=1.5) as r:
            r.read(16)
        return True
    except OSError:
        return False


def lhm_start(wait=40.0):
    """Starts LibreHardwareMonitor as administrator (UAC prompt; on first start it offers to install PawnIO)."""
    if lhm_running():
        return True
    from . import tasks
    if not tasks.run(tasks.SENSORS):  # no task (setup without admin step): the normal Windows prompt
        exe = os.path.join(LHM_HOME, "LibreHardwareMonitor.exe")
        if os.path.exists(exe):
            lhm_write_config()
        else:
            exe = lhm_exe()  # the setup's copy: its config was written by the setup
        if not exe:
            return False
        from .eq import _runas
        if _runas(exe, "", wait=False) is None:
            return False
    end = time.time() + wait
    while time.time() < end:
        if lhm_running():
            return True
        time.sleep(0.7)
    return False


_NUM = re.compile(r"-?\d+(?:[.,]\d+)?")

# LibreHardwareMonitor hardware icon -> our group
HW_KIND = {"cpu": "cpu", "mainboard": "board", "chip": "board", "ram": "ram", "hdd": "disk", "nvidia": "gpu",
           "ati": "gpu", "amd": "gpu", "intel": "gpu", "nic": "net", "battery": "battery", "bigng": "board", "psu": "board"}
# LibreHardwareMonitor sensor-group icons (a group of sensors inside a hardware node, never hardware itself)
_GROUP_ICONS = ("temperature", "fan", "load", "clock", "voltage", "power", "control", "level", "factor", "data",
                "throughput", "energy", "current", "frequency", "noise", "humidity", "timing")


def _value(s):
    m = _NUM.search(s or "")
    return float(m.group(0).replace(",", ".")) if m else None


# not readings: "Distance to TjMax" is the headroom before throttling, Warning/Critical are the drive's fixed limits
_NOT_READING = re.compile(r"distance to tjmax|warning temperature|critical temperature|tjmax|thermal limit", re.I)


def _real_reading(name, typ, unit, value):
    if _NOT_READING.search(name or ""):
        return False
    if "°C" in (unit or "") or (typ or "").lower().startswith("temp"):
        return value is not None and value > 0  # 0 °C = the sensor has no reading yet
    return True


def sensors():
    """[{hw, kind, type, name, value, min, max, unit}] from LibreHardwareMonitor, or None if it is not running."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{LHM_PORT}/data.json", timeout=2) as r:
            root = json.loads(r.read().decode("utf-8", errors="replace"))
    except (OSError, ValueError):
        return None
    out = []

    def walk(node, hw=None, kind=None, typ=None):
        img = (node.get("ImageURL") or "").lower()
        base = os.path.splitext(os.path.basename(img))[0]
        children = node.get("Children") or []
        if node.get("SensorId") or (node.get("Type") and not children and node.get("Value") not in (None, "")):
            val = node.get("Value") or ""
            unit = re.sub(r"^[-\d.,\s]+", "", val).strip()
            if not _real_reading(node.get("Text", ""), node.get("Type") or typ or "", unit, _value(val)):
                return
            out.append({"hw": hw or "", "kind": kind or "other", "type": node.get("Type") or typ or "",
                        "name": node.get("Text", ""), "value": _value(val), "min": _value(node.get("Min")),
                        "max": _value(node.get("Max")), "unit": unit, "text": val})
            return
        if base in _GROUP_ICONS and hw is not None:
            typ = node.get("Text")
        elif base in HW_KIND:
            hw, kind = node.get("Text", hw), HW_KIND[base]
        for ch in children:
            walk(ch, hw, kind, typ)
    walk(root)
    return out


# --------------------------------------------------------------------------- formatting helpers
def human_bytes(n, digits=1):
    if n is None:
        return "—"
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unit == "TB":
            return f"{n:.{digits if unit not in ('B', 'KB') else 0}f} {unit}".replace(".", ",")
        n /= 1024


def human_rate(n):
    return human_bytes(n) + "/s"


def human_uptime(sec):
    sec = int(sec)
    d, h, m = sec // 86400, sec % 86400 // 3600, sec % 3600 // 60
    return (f"{d} nap " if d else "") + f"{h} óra {m} perc"


# --------------------------------------------------------------------------- Linux: the kernel provides it all
if not plat.IS_WIN:
    # hardware facts from /sys, /proc and lsblk; sensors straight from hwmon / RAPL (no LibreHardwareMonitor needed)
    from .sysinfo_linux import (cpu_clock, gpu_counters, gpu_vram, rapl_available, rapl_enable,  # noqa: F401,E402
                                sensor_sources, sensors, static_info)

    def lhm_exe():
        return None

    def lhm_running():
        return False

    def lhm_start(wait=0):
        return False

    def lhm_no_prompt():
        return False
