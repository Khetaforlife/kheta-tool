"""PC information on Linux: hardware facts, GPU load, and every sensor the kernel exposes (hwmon, RAPL).

No extra program is needed (Windows needs LibreHardwareMonitor for the same): temperatures, fans, voltages and power
come straight from /sys/class/hwmon, /sys/class/powercap and /sys/class/drm. Everything here works without root,
except what the kernel itself restricts (CPU energy counters are readable by root only - see rapl_enable()).
The functions replace the Windows ones of the same name in sysinfo.py and return the same structures.
"""
import glob
import json
import os
import platform
import re
import socket
import time

from .. import plat

SYS = "/sys"


def _read(path, default=""):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read().strip()
    except OSError:
        return default


def _num(path):
    v = _read(path)
    try:
        return float(v)
    except ValueError:
        return None


# --------------------------------------------------------------------------- static information
_CPU = []


def _cpu_model():
    if not _CPU:
        _CPU.append(_cpus()[0]["name"])
    return _CPU[0]


def _cpus():
    model = ""
    for line in _read("/proc/cpuinfo").splitlines():
        if line.startswith("model name") and not model:
            model = line.split(":", 1)[1].strip()
    if not model:  # ARM boards: lscpu knows the name
        rc, out = plat.run(["lscpu"], timeout=4)
        m = re.search(r"Model name:\s*(.+)", out or "")
        model = m.group(1).strip() if m else platform.processor() or "CPU"
    import psutil
    cores = psutil.cpu_count(logical=False) or psutil.cpu_count() or 1
    base = _num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/base_frequency") or _num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq")
    caches = {}
    for d in glob.glob(f"{SYS}/devices/system/cpu/cpu0/cache/index*"):
        lvl, typ = _read(d + "/level"), _read(d + "/type")
        size = _read(d + "/size")
        m = re.match(r"(\d+)([KM])", size)
        if m and typ in ("Unified", "Data"):
            kb = int(m.group(1)) * (1024 if m.group(2) == "M" else 1)
            caches[lvl] = kb
    maker = "GenuineIntel" if "Intel" in model else "AuthenticAMD" if "AMD" in model else ""
    return [{"name": model, "maker": maker, "cores": cores, "threads": psutil.cpu_count() or cores,
             "base": (base / 1000) if base else None, "socket": "", "l2": (caches.get("2", 0) * cores) or None,
             "l3": caches.get("3")}]


def _dmi(name):
    return _read(f"{SYS}/class/dmi/id/{name}")


def _board():
    date = _dmi("bios_date")
    m = re.match(r"(\d\d)/(\d\d)/(\d{4})", date)
    if m:
        date = f"{m.group(3)}-{m.group(1)}-{m.group(2)}"
    return {"maker": _dmi("board_vendor"), "model": _dmi("board_name"), "version": _dmi("board_version"),
            "bios": _dmi("bios_version"), "bios_maker": _dmi("bios_vendor"), "bios_date": date,
            "pc_maker": _dmi("sys_vendor"), "pc_model": _dmi("product_name")}


def _ram():
    """Memory modules: only `dmidecode` knows them, and it needs root - without it the list stays empty and the page
    shows the total from the live data."""
    rc, out = plat.run(["dmidecode", "-t", "memory"], timeout=6)
    if rc != 0:
        return [], None
    mods, cur, slots = [], None, 0
    for line in out.splitlines():
        s = line.strip()
        if s.startswith("Number Of Devices:"):
            try:
                slots += int(s.split(":")[1])
            except ValueError:
                pass
        if s == "Memory Device":
            cur = {}
            mods.append(cur)
        elif cur is not None and ":" in s:
            k, v = [x.strip() for x in s.split(":", 1)]
            cur[k] = v
    res = []
    for m in mods:
        size = m.get("Size", "")
        mm = re.match(r"(\d+)\s*(MB|GB)", size)
        if not mm:
            continue
        cap = int(mm.group(1)) * (1024 ** 3 if mm.group(2) == "GB" else 1024 ** 2)
        sp = re.match(r"(\d+)", m.get("Configured Memory Speed", "") or m.get("Speed", ""))
        res.append({"slot": m.get("Locator", ""), "size": cap, "speed": int(sp.group(1)) if sp else None,
                    "max_speed": None, "maker": m.get("Manufacturer", ""), "part": m.get("Part Number", ""),
                    "type": m.get("Type", "")})
    return res, slots or None


def _lspci():
    """[(slot, class, name)] of display controllers."""
    rc, out = plat.run(["lspci", "-mm"], timeout=6)
    res = []
    for line in out.splitlines() if rc == 0 else []:
        parts = re.findall(r'"([^"]*)"', line)
        if len(parts) >= 3 and re.search(r"VGA|3D|Display", parts[0]):
            res.append((line.split()[0], parts[0], f"{parts[1]} {parts[2]}".replace("Corporation ", "").replace("Advanced Micro Devices, Inc. ", "AMD ")))
    return res


def _cards():
    """[{card, path, vendor, device_dir}] of DRM render cards (cardN, not connectors)."""
    out = []
    for p in sorted(glob.glob(f"{SYS}/class/drm/card[0-9]*")):
        if "-" in os.path.basename(p):
            continue
        dev = os.path.realpath(p + "/device")
        out.append({"card": os.path.basename(p), "path": p, "dev": dev, "vendor": _read(dev + "/vendor"),
                    "slot": os.path.basename(dev)})
    return out


def _gpus():
    pci = {s.split(":", 1)[-1] if s.count(":") > 1 else s: n for s, _c, n in _lspci()}
    res = []
    cards = _cards()
    for c in cards:
        slot = c["slot"].split(":", 1)[-1]
        name = pci.get(slot) or pci.get(c["slot"]) or ""
        if not name:
            continue
        drv = os.path.basename(os.path.realpath(c["dev"] + "/driver")) if os.path.exists(c["dev"] + "/driver") else ""
        g = {"name": name, "driver": drv, "driver_date": "", "w": None, "h": None, "hz": None, "card": c["card"]}
        # the display modes of the connectors that belong to this card
        for con in sorted(glob.glob(f"{SYS}/class/drm/{c['card']}-*")):
            if _read(con + "/status") == "connected":
                mode = (_read(con + "/modes").splitlines() or [""])[0]
                m = re.match(r"(\d+)x(\d+)", mode)
                if m:
                    g["w"], g["h"] = int(m.group(1)), int(m.group(2))
                    break
        res.append(g)
    if not res:  # no DRM info (container, WSL): lspci only
        res = [{"name": n, "driver": "", "driver_date": "", "w": None, "h": None, "hz": None} for _s, _c, n in _lspci()]
    return res


def _edid_name(raw):
    if len(raw) < 128:
        return ""
    for off in (54, 72, 90, 108):
        blk = raw[off:off + 18]
        if blk[:3] == b"\x00\x00\x00" and blk[3] == 0xFC:
            return blk[5:18].split(b"\n")[0].decode("ascii", "replace").strip()
    return ""


def _monitors():
    res = []
    for con in sorted(glob.glob(f"{SYS}/class/drm/card*-*")):
        if _read(con + "/status") != "connected":
            continue
        try:
            with open(con + "/edid", "rb") as f:
                raw = f.read()
        except OSError:
            raw = b""
        name = _edid_name(raw)
        res.append({"name": name or os.path.basename(con).split("-", 1)[1], "maker": ""})
    return res


def _disks():
    rc, out = plat.run(["lsblk", "-J", "-d", "-b", "-o", "NAME,MODEL,SIZE,ROTA,TRAN,TYPE"], timeout=6)
    res = []
    if rc != 0:
        return res
    try:
        devs = json.loads(out).get("blockdevices", [])
    except ValueError:
        return res
    for d in devs:
        if d.get("type") != "disk" or str(d.get("name", "")).startswith(("loop", "ram", "zram", "sr")):
            continue
        tran = (d.get("tran") or "").lower()
        bus = {"nvme": "NVMe", "sata": "SATA", "usb": "USB", "sas": "SAS", "ata": "ATA"}.get(tran, tran.upper())
        if not bus and str(d.get("name", "")).startswith("nvme"):
            bus = "NVMe"
        rota = str(d.get("rota")).lower() in ("1", "true")
        res.append({"id": d.get("name"), "name": (d.get("model") or d.get("name") or "").strip(), "media": "HDD" if rota else "SSD",
                    "bus": bus, "size": int(d.get("size") or 0), "health": "", "fw": ""})
    return res


def _os():
    pretty = plat.distro()[1]
    ver = ""
    for line in _read("/etc/os-release").splitlines():
        if line.startswith("VERSION_ID="):
            ver = line.split("=", 1)[1].strip('"')
    inst = ""
    rc, out = plat.run(["stat", "-c", "%W", "/"], timeout=3)
    if rc == 0 and out.strip().isdigit() and int(out.strip()) > 0:
        inst = time.strftime("%Y-%m-%d", time.localtime(int(out.strip())))
    return {"name": pretty, "version": platform.release(), "build": ver, "arch": platform.machine(), "installed": inst,
            "computer": socket.gethostname(), "kernel": platform.release()}


def static_info():
    """Hardware facts that do not change while running (call on a worker thread)."""
    import psutil
    ram, slots = _ram()
    d = {"cpu": _cpus(), "board": _board(), "ram": ram, "ram_slots": slots, "gpu": _gpus(), "disks": _disks(),
         "monitors": _monitors(), "os": _os()}
    vram = gpu_vram()
    for g in d["gpu"]:
        g["vram"] = vram.get(g.get("name"))
    d["gpu_real"] = list(d["gpu"])
    d["boot"] = psutil.boot_time()
    return d


# --------------------------------------------------------------------------- GPU (sysfs: amdgpu, i915/xe)
def gpu_vram():
    """{adapter name: dedicated video memory in bytes} - amdgpu exposes it; NVIDIA comes from nvidia-smi."""
    pci = {s: n for s, _c, n in _lspci()}
    res = {}
    for c in _cards():
        total = _num(c["dev"] + "/mem_info_vram_total")
        slot = c["slot"].split(":", 1)[-1]
        name = next((n for s, n in pci.items() if s.endswith(slot) or slot.endswith(s)), None)
        if total and name:
            res[name] = int(total)
    return res


def gpu_counters():
    """Load % and video memory per GPU that exposes it through sysfs (amdgpu). Same shape as the Windows counters."""
    out = []
    for c in _cards():
        busy = _num(c["dev"] + "/gpu_busy_percent")
        used = _num(c["dev"] + "/mem_info_vram_used")
        if busy is None and used is None:
            continue
        out.append({"luid": c["card"], "load": busy or 0.0, "mem_used": used or 0.0})
    return sorted(out, key=lambda g: -g["mem_used"])


def cpu_clock(_base_mhz):
    """Real current clock: the kernel already reports it (no performance counters needed)."""
    import psutil
    f = psutil.cpu_freq()
    return f.current if f else None


# --------------------------------------------------------------------------- sensors (hwmon + RAPL)
_seen = {}  # sensor id -> [min, max] observed while running (hwmon has no min/max history)


def _chip_kind(chip):
    c = chip.lower()
    if c in ("coretemp", "k10temp", "zenpower", "cpu_thermal", "k8temp", "intel_rapl") or c.startswith("cpu"):
        return "cpu"
    if c in ("amdgpu", "radeon", "nouveau", "i915", "xe"):
        return "gpu"
    if c in ("nvme", "drivetemp"):
        return "disk"
    if c.startswith(("spd", "jc42", "ee1004")):
        return "ram"
    return "board"


def _hw_name(chip, kind, hwdir, cpu_model):
    if kind == "cpu":
        return cpu_model
    dev = os.path.realpath(hwdir + "/device")
    if kind == "disk":
        if chip == "nvme":
            m = _read(dev + "/model")
            if m:
                return m
        for b in glob.glob(dev + "/nvme/nvme*") + glob.glob(dev + "/block/*"):
            m = _read(b + "/model") or _read(b + "/device/model")
            if m:
                return m
        return chip
    if kind == "gpu":
        slot = os.path.basename(dev).split(":", 1)[-1]
        for s, _c, n in _lspci():
            if s.endswith(slot):
                return n
    return {"acpitz": "ACPI", "amdgpu": "AMD GPU"}.get(chip, chip)


def _sensor(hw, kind, typ, name, value, unit, text, key, lo=None, hi=None):
    mm = _seen.setdefault(key, [value, value])
    mm[0], mm[1] = min(mm[0], value), max(mm[1], value)
    return {"hw": hw, "kind": kind, "type": typ, "name": name, "value": value, "min": lo if lo is not None else mm[0],
            "max": hi if hi is not None else mm[1], "unit": unit, "text": text}


_RAPL_LAST = {}


def _rapl_power():
    """CPU package power (W) from the Intel / AMD RAPL energy counter; None when unreadable (root only)."""
    for d in sorted(glob.glob(f"{SYS}/class/powercap/*-rapl:[0-9]")):
        if _read(d + "/name").startswith("package"):
            try:
                with open(d + "/energy_uj", "r") as f:
                    e = int(f.read())
            except (OSError, ValueError):
                return None
            now = time.monotonic()
            prev = _RAPL_LAST.get(d)
            _RAPL_LAST[d] = (now, e)
            if prev and now > prev[0] and e >= prev[1]:
                return (e - prev[1]) / 1e6 / (now - prev[0])
            return None
    return None


def rapl_available():
    """(exists, readable) - the counter exists on most Intel and recent AMD CPUs, but only root may read it."""
    files = glob.glob(f"{SYS}/class/powercap/*-rapl:[0-9]/energy_uj")
    return bool(files), bool(files) and all(os.access(f, os.R_OK) for f in files)


def rapl_enable():
    """Lets the current user read the CPU energy counters (asks for the password through polkit; lasts until the next
    restart). The kernel restricts them to root because they can leak side-channel information, so this is opt-in."""
    files = glob.glob(f"{SYS}/class/powercap/*-rapl:*/energy_uj")
    if not files:
        raise RuntimeError("Ez a processzor nem ad energiaszámlálót (RAPL).")
    user = os.environ.get("USER") or os.environ.get("LOGNAME") or str(os.getuid())
    script = "setfacl -m u:{0}:r {1}".format(user, " ".join(f"'{f}'" for f in files))
    rc, _ = plat.run(["pkexec", "sh", "-c", script], timeout=120)
    if rc != 0:
        raise RuntimeError("A jogosultság megadása nem sikerült (megszakítottad, vagy hiányzik a pkexec / setfacl).")
    return rapl_available()[1]


def sensors():
    """[{hw, kind, type, name, value, min, max, unit, text}] - same as the LibreHardwareMonitor reader on Windows."""
    out = []
    cpu_model = _cpu_model()
    for hw in sorted(glob.glob(f"{SYS}/class/hwmon/hwmon*")):
        chip = _read(hw + "/name")
        if not chip or chip in ("acpi_fan", "ucsi_source_psy_USBC000:001"):
            continue
        kind = _chip_kind(chip)
        label = _hw_name(chip, kind, hw, cpu_model)
        base = os.path.basename(hw)
        for f in sorted(glob.glob(hw + "/temp*_input")):
            n = re.search(r"temp(\d+)_input", f).group(1)
            v = _num(f)
            if v is None or v <= 0 or v > 250000:
                continue
            v /= 1000.0
            nm = _read(f"{hw}/temp{n}_label") or ("Temperature" if n == "1" else f"Temperature #{n}")
            out.append(_sensor(label, kind, "Temperature", nm, v, "°C", f"{v:.1f} °C", f"{base}/t{n}"))
        for f in sorted(glob.glob(hw + "/fan*_input")):
            n = re.search(r"fan(\d+)_input", f).group(1)
            v = _num(f)
            if v is None:
                continue
            nm = _read(f"{hw}/fan{n}_label") or f"Fan #{n}"
            out.append(_sensor(label, "board" if kind != "gpu" else "gpu", "Fan", nm, v, "RPM", f"{v:.0f} RPM", f"{base}/f{n}"))
        for f in sorted(glob.glob(hw + "/in*_input")):
            n = re.search(r"in(\d+)_input", f).group(1)
            v = _num(f)
            if v is None or kind == "disk":
                continue
            v /= 1000.0
            nm = _read(f"{hw}/in{n}_label") or f"Voltage #{n}"
            out.append(_sensor(label, kind, "Voltage", nm, v, "V", f"{v:.3f} V", f"{base}/v{n}"))
        for pat in ("power*_average", "power*_input"):
            done = set()
            for f in sorted(glob.glob(f"{hw}/{pat}")):
                n = re.search(r"power(\d+)_", f).group(1)
                v = _num(f)
                if v is None or n in done:
                    continue
                done.add(n)
                v /= 1e6
                nm = _read(f"{hw}/power{n}_label") or ("GPU Package" if kind == "gpu" else f"Power #{n}")
                out.append(_sensor(label, kind, "Power", nm, v, "W", f"{v:.1f} W", f"{base}/p{n}"))
    cp = _rapl_power()
    if cp is not None:
        out.append(_sensor(cpu_model, "cpu", "Power", "CPU Package", cp, "W", f"{cp:.1f} W", "rapl"))
    return out


def sensor_sources():
    """Hungarian one-paragraph explanation of what the sensors come from and what is missing (for the page)."""
    exists, readable = rapl_available()
    txt = ("A hőmérsékleteket, ventilátorokat, feszültségeket és a teljesítményt közvetlenül a Linux kernel (hwmon) adja – "
           "nincs szükség külön programra. Ha egy érték hiányzik, a kernelmodulja nincs betöltve (pl. az alaplap "
           "chipjéhez: sudo sensors-detect, lm-sensors csomag).")
    if exists and not readable:
        txt += (" A processzor fogyasztását a kernel csak rendszergazdának engedi olvasni; az alábbi gombbal "
                "megadhatod a jogot magadnak (újraindításig érvényes).")
    return txt, exists and not readable
