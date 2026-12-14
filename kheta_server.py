#!/usr/bin/env python3
# Kheta Server - monitoring agent, API and terminal view for servers (Debian, Arch, Windows 11 / Server).
# One file: this machine's load, memory, disks, network, temperatures, services, Docker, pending updates and an
# internet speed test; an API (with API keys) other machines use; a terminal dashboard (`kheta-server watch`) and a
# small web page that show this machine and every machine you linked in one place.
# Developer: Khetaforlife (MIT licence). Needs Python 3.8+ and psutil.
import glob
import json
import os
import platform
import re
import signal
import socket
import ssl
import subprocess
import sys
import time


# ==============================================================================
# shared basics (copied from Kheta Tool): platform helpers
# ==============================================================================
# plat.py
# ==============================================================================
# Platform helpers: one place that knows whether we run on Windows or Linux, and where files live.
import os
import shutil
import subprocess
import sys
from pathlib import Path

IS_WIN = sys.platform == "win32"
IS_LINUX = sys.platform.startswith("linux")
APP_DIR_NAME = "Kheta Tool" if IS_WIN else "kheta-tool"


def config_dir():
    """Settings: %APPDATA%\\Kheta Tool on Windows, $XDG_CONFIG_HOME/kheta-tool (~/.config/kheta-tool) on Linux."""
    if IS_WIN:
        return Path(os.environ.get("APPDATA", Path.home())) / APP_DIR_NAME
    return Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / APP_DIR_NAME


def data_dir():
    """Downloaded add-ons: %LOCALAPPDATA%\\Kheta Tool on Windows, $XDG_DATA_HOME/kheta-tool on Linux."""
    if IS_WIN:
        return Path(os.environ.get("LOCALAPPDATA", Path.home())) / APP_DIR_NAME
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / APP_DIR_NAME


def which(name):
    return shutil.which(name)


def plat_run(args, timeout=10, **kw):
    """Runs a command without a console window, never raises. Returns (returncode, stdout) - (-1, "") when it
    cannot be started or times out."""
    flags = {"creationflags": 0x08000000} if IS_WIN else {}
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout, errors="replace", **flags, **kw)
        return p.returncode, p.stdout
    except (OSError, subprocess.SubprocessError):
        return -1, ""


def session_type():
    """'x11', 'wayland' or '' (Windows / unknown)."""
    if not IS_LINUX:
        return ""
    t = (os.environ.get("XDG_SESSION_TYPE") or "").lower()
    if t in ("x11", "wayland"):
        return t
    return "wayland" if os.environ.get("WAYLAND_DISPLAY") else ("x11" if os.environ.get("DISPLAY") else "")


def desktop():
    """Lower-case desktop environment name(s), e.g. 'gnome', 'kde', 'x-cinnamon', 'xfce'."""
    return (os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("DESKTOP_SESSION") or "").lower()


def distro():
    """(id, pretty name) from /etc/os-release, e.g. ('arch', 'Arch Linux')."""
    info = {}
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8", errors="replace").splitlines():
            k, _, v = line.partition("=")
            info[k] = v.strip().strip('"')
    except OSError:
        pass
    return info.get("ID", ""), info.get("PRETTY_NAME", "Linux")


def distro_family():
    """'arch', 'debian' or '' - by ID / ID_LIKE."""
    info = {}
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8", errors="replace").splitlines():
            k, _, v = line.partition("=")
            info[k] = v.strip().strip('"')
    except OSError:
        return ""
    ids = [info.get("ID", "")] + info.get("ID_LIKE", "").split()
    for i in ids:
        if i in ("arch", "manjaro", "endeavouros", "cachyos"):
            return "arch"
        if i in ("debian", "ubuntu", "linuxmint", "pop"):
            return "debian"
    return ""


# Interface font: Segoe UI on Windows; on Linux the first of these that is installed (Qt falls back by itself too)
UI_FONT = "Segoe UI" if IS_WIN else "Noto Sans"
UI_FONT_STACK = "'Segoe UI'" if IS_WIN else "'Noto Sans', 'Cantarell', 'DejaVu Sans', 'Ubuntu', sans-serif"

OS_NAME = "Windows" if IS_WIN else "Linux"


# --------------------------------------------------------------------------- Linux: start at login (XDG autostart)
def _autostart_file():
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(base, "autostart", "kheta-tool.desktop")


def autostart_enabled():
    return os.path.exists(_autostart_file())


def set_autostart(on):
    """Linux: ~/.config/autostart/kheta-tool.desktop (every desktop environment reads it)."""
    path = _autostart_file()
    if not on:
        try:
            os.remove(path)
        except OSError:
            pass
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("[Desktop Entry]\nType=Application\nName=Kheta Tool\nComment=Peripheral controller\n"
                "Exec=kheta-tool --minimized\nIcon=kheta-tool\nTerminal=false\nX-GNOME-Autostart-enabled=true\n")


def trim_memory():
    """Gives free memory back to the OS (the working set shrinks to what is actually in use). Cheap, safe to call
    often; Windows: SetProcessWorkingSetSize(-1, -1), Linux: malloc_trim."""
    try:
        if IS_WIN:
            import ctypes
            k = ctypes.windll.kernel32
            k.GetCurrentProcess.restype = ctypes.c_void_p
            k.SetProcessWorkingSetSize(ctypes.c_void_p(k.GetCurrentProcess()), ctypes.c_size_t(-1), ctypes.c_size_t(-1))
        else:
            import ctypes
            ctypes.CDLL("libc.so.6").malloc_trim(0)
    except Exception:  # noqa: BLE001 - an optimisation only
        pass


# ==============================================================================


# ==============================================================================
# shared basics (copied from Kheta Tool): HTTPS helpers
# ==============================================================================
# netutil.py
# ==============================================================================
# Small HTTPS helpers (download with SHA-256 check) shared by the updater and the add-on installers.
import hashlib
import json
import os
import urllib.request

UA = {"User-Agent": "Kheta-Tool"}


class DownloadError(RuntimeError):
    pass


def get_json(url, timeout=15):
    req = urllib.request.Request(url, headers={**UA, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch(url, dest, sha256=None, progress=None, timeout=30):
    """Downloads url to dest. With sha256 the file is checked and deleted if it does not match."""
    req = urllib.request.Request(url, headers=UA)
    h = hashlib.sha256()
    part = dest + ".part"
    with urllib.request.urlopen(req, timeout=timeout) as r, open(part, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0); done = 0
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            f.write(chunk); h.update(chunk); done += len(chunk)
            if progress and total:
                progress(done / total)
    if sha256 and h.hexdigest().lower() != sha256.lower():
        os.remove(part)
        raise DownloadError("A letöltött fájl ellenőrzőkódja nem egyezik, ezért töröltem.")
    os.replace(part, dest)
    return dest


# ==============================================================================


# ==============================================================================
# shared basics (copied from Kheta Tool): internet speed test
# ==============================================================================
# devices/nettest.py
# ==============================================================================
# Internet speed test and network facts (same code on Windows and Linux, standard library + psutil only).
#
# Measures against Cloudflare's public speed-test servers (speed.cloudflare.com): ping / jitter / packet loss, download,
# upload and the ping while the line is loaded ("bufferbloat"). Only what the test itself needs is sent: random bytes
# for the upload, nothing about the user. Also collects the local network picture (adapter, Wi-Fi, gateway, DNS, public
# address, provider) from the operating system.
import http.client
import json
import os
import re
import socket
import ssl
import statistics
import subprocess
import threading
import time

import psutil

nettest_HOST = "speed.cloudflare.com"
_CTX = ssl.create_default_context()
_nettest_NOWIN = 0x08000000 if os.name == "nt" else 0


class Cancelled(Exception):
    pass


def _conn(timeout=8):
    return http.client.HTTPSConnection(nettest_HOST, timeout=timeout, context=_CTX)


# --------------------------------------------------------------------------- latency
def _rtt(conn):
    t = time.perf_counter()
    conn.request("GET", "/__down?bytes=0", headers={"Connection": "keep-alive"})
    conn.getresponse().read()
    return (time.perf_counter() - t) * 1000


def nettest_ping(count=20, stop=lambda: False, progress=None):
    """-> dict(min, avg, jitter, loss) in ms / percent. Uses one kept-alive connection (no TLS cost in the numbers)."""
    c, samples, lost = None, [], 0
    count = min(count, 6)                 # gentle on the router: never more than 6 pings
    for i in range(count):
        if stop():
            raise Cancelled()
        try:
            if c is None:
                c = _conn(4)
                _rtt(c)               # the first request carries the TCP + TLS set-up: not counted
            samples.append(_rtt(c))
        except (OSError, http.client.HTTPException):
            lost += 1; c = None
        if progress:
            progress(i + 1, count)
        time.sleep(0.5)
    if not samples:
        raise OSError("Nincs internetkapcsolat (a mérőszerver nem érhető el).")
    jit = statistics.mean(abs(a - b) for a, b in zip(samples, samples[1:])) if len(samples) > 1 else 0.0
    return {"min": min(samples), "avg": statistics.mean(samples), "jitter": jit, "loss": 100.0 * lost / count}


class _Meter:
    """Counts bytes from several threads; speed() looks at the steady part of the test (the ramp-up is ignored)."""

    def __init__(self):
        self.lock, self.total, self.t0, self.points = threading.Lock(), 0, time.perf_counter(), []
        self.refused = 0                  # answers other than 200 (e.g. 429 = the test server is rate-limiting us)

    def add(self, n):
        with self.lock:
            self.total += n

    def sample(self):
        t = time.perf_counter() - self.t0
        with self.lock:
            self.points.append((t, self.total))
        return t

    def mbit(self, window=1.0):
        """Mbit/s over the last `window` seconds."""
        if len(self.points) < 2:
            return 0.0
        t1, b1 = self.points[-1]
        for t0, b0 in reversed(self.points):
            if t1 - t0 >= window:
                break
        return (b1 - b0) * 8 / 1e6 / max(1e-6, t1 - t0)

    def final(self):
        """Mbit/s of the steady state: everything after the first 25 % of the time (min. 1 s)."""
        if len(self.points) < 3 or self.points[-1][0] < 1.5:      # very short run (data cap reached fast): plain average
            t, n = self.points[-1] if self.points else (0, 0)
            return n * 8 / 1e6 / max(0.05, t)
        t_end = self.points[-1][0]
        cut = max(1.0, t_end * 0.25)
        pts = [p for p in self.points if p[0] >= cut] or self.points
        (t0, b0), (t1, b1) = pts[0], pts[-1]
        return (b1 - b0) * 8 / 1e6 / max(1e-6, t1 - t0)


def _run(workers, seconds, stop, on_sample, meter, loaded_ping=None, max_bytes=None):
    deadline = time.perf_counter() + seconds
    done = threading.Event()
    threads = [threading.Thread(target=w, args=(done, meter), daemon=True) for w in workers]
    for t in threads:
        t.start()
    loaded = []
    lp = None
    if loaded_ping:
        def pinger():
            c = None
            while not done.is_set():
                try:
                    c = c or _conn(4)
                    loaded.append(_rtt(c))
                except (OSError, http.client.HTTPException):
                    c = None
                time.sleep(1.5)
        lp = threading.Thread(target=pinger, daemon=True); lp.start()
    try:
        while time.perf_counter() < deadline:
            if stop():
                raise Cancelled()
            time.sleep(0.2)
            t = meter.sample()
            if on_sample:
                on_sample(t, meter.mbit(1.0))
            if meter.refused >= 2 and meter.total == 0:
                raise OSError("A mérőszerver most túl sok kérést kapott tőled (429) – próbáld újra pár perc múlva.")
            if max_bytes and meter.total >= max_bytes:
                break                     # enough data moved: stop early (saves the user's data and the router)
    finally:
        done.set()
    return loaded


MAX_DOWN_BYTES = 30_000_000              # a download test never moves more than this
MAX_UP_BYTES = 10_000_000                # ... and an upload test never more than this


def nettest_download(seconds=10, streams=1, stop=lambda: False, on_sample=None, loaded_ping=True):
    """-> (Mbit/s, bytes, loaded-ping samples)."""
    meter = _Meter()

    def worker(done, m):
        while not done.is_set():
            try:
                c = _conn(10)
                c.request("GET", "/__down?bytes=30000000")
                r = c.getresponse()
                if r.status != 200:
                    r.read(); c.close(); m.refused += 1
                    done.wait(3.0)        # never hammer a server that says "too many requests"
                    continue
                while not done.is_set():
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    m.add(len(chunk))
                c.close()
            except (OSError, http.client.HTTPException):
                time.sleep(2.0)           # no reconnect storm when the line or router struggles
    loaded = _run([worker] * 1, min(seconds, 6), stop, on_sample, meter, loaded_ping, MAX_DOWN_BYTES)
    return meter.final(), meter.total, loaded


def upload(seconds=8, streams=1, stop=lambda: False, on_sample=None, loaded_ping=True):
    """-> (Mbit/s, bytes, loaded-ping samples)."""
    meter = _Meter()
    block = os.urandom(65536)

    def worker(done, m):
        while not done.is_set():
            try:
                c = _conn(10)
                size = 10_000_000
                c.putrequest("POST", "/__up"); c.putheader("Content-Length", str(size))
                c.putheader("Content-Type", "application/octet-stream"); c.endheaders()
                sent = 0
                while sent < size and not done.is_set():
                    c.send(block); sent += len(block); m.add(len(block))
                if sent >= size:
                    c.getresponse().read()
                c.close()
            except (OSError, http.client.HTTPException):
                time.sleep(2.0)
    loaded = _run([worker] * 1, min(seconds, 5), stop, on_sample, meter, loaded_ping, MAX_UP_BYTES)
    return meter.final(), meter.total, loaded


def bufferbloat(idle_ms, loaded):
    """Grade A-F from how much the ping grows while the line is busy (None when there was no sample)."""
    if not loaded:
        return None, 0.0
    extra = max(0.0, statistics.median(loaded) - idle_ms)
    for grade, limit in (("A", 15), ("B", 40), ("C", 90), ("D", 200)):
        if extra < limit:
            return grade, extra
    return "F", extra


# --------------------------------------------------------------------------- who / where
def _get_json(path, timeout=6):
    c = _conn(timeout)
    try:   # the same headers Cloudflare's own speed-test page sends (without them /meta answers with nothing)
        c.request("GET", path, headers={"Referer": "https://speed.cloudflare.com/", "Origin": "https://speed.cloudflare.com"})
        return json.loads(c.getresponse().read().decode("utf-8", "replace"))
    finally:
        c.close()


def internet_info():
    """Public address, provider and test server as seen by Cloudflare. {} when offline."""
    try:
        m = _get_json("/meta")
    except (OSError, ValueError, http.client.HTTPException):
        return {}
    return {"ip": m.get("clientIp", ""), "provider": m.get("asOrganization", ""), "asn": m.get("asn", ""),
            "city": m.get("city", ""), "region": m.get("region", ""), "country": m.get("country", ""),
            "server": f"{m.get('colo', {}).get('city', '')} ({m.get('colo', {}).get('iata', '')})"
                      if isinstance(m.get("colo"), dict) else str(m.get("colo", ""))}


def ipv6_available():
    try:
        s = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
        s.settimeout(2)
        s.connect(("2606:4700:4700::1111", 53))
        ok = not s.getsockname()[0].startswith("fe80")
        s.close()
        return ok
    except OSError:
        return False


def dns_time(names=("www.google.com", "www.cloudflare.com", "www.wikipedia.org")):
    """Average time of a DNS lookup in ms (cached answers are possible, so it is an estimate)."""
    out = []
    for n in names:
        t = time.perf_counter()
        try:
            socket.getaddrinfo(n, 443)
            out.append((time.perf_counter() - t) * 1000)
        except OSError:
            pass
    return statistics.mean(out) if out else None


# --------------------------------------------------------------------------- local network (Windows + Linux)
def _nettest_out(cmd, timeout=6):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, creationflags=_nettest_NOWIN,
                              errors="replace").stdout or ""
    except (OSError, subprocess.SubprocessError):
        return ""


def _default_route():
    """-> (interface name or '', gateway ip or '')."""
    if os.name == "nt":
        out = _nettest_out(["route", "print", "-4", "0.0.0.0"])
        best = None
        for m in re.finditer(r"^\s*0\.0\.0\.0\s+0\.0\.0\.0\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+)", out, re.M):
            gw, local, metric = m.group(1), m.group(2), int(m.group(3))
            if best is None or metric < best[2]:
                best = (gw, local, metric)
        if best:
            for name, addrs in psutil.net_if_addrs().items():
                if any(a.family == socket.AF_INET and a.address == best[1] for a in addrs):
                    return name, best[0]
            return "", best[0]
        return "", ""
    out = _nettest_out(["ip", "route", "show", "default"])
    m = re.search(r"default via (\S+) dev (\S+)", out)
    return (m.group(2), m.group(1)) if m else ("", "")


def _wifi(iface):
    """Wi-Fi details of the active connection, {} when it is not Wi-Fi."""
    info = {}
    if os.name == "nt":
        out = _nettest_out(["netsh", "wlan", "show", "interfaces"])
        def f(*keys):
            for k in keys:
                m = re.search(rf"^\s*{k}\s*:\s*(.+)$", out, re.M | re.I)
                if m:
                    return m.group(1).strip()
            return ""
        if f("State", "Állapot").lower() in ("connected", "csatlakoztatva", "csatlakozva"):
            info = {"ssid": f("SSID"), "signal": f("Signal", "Jel"), "band": f("Band", "Sáv"),
                    "standard": f("Radio type", "Rádió típusa", "Rádiótípus"), "channel": f("Channel", "Csatorna"),
                    "rx": f("Receive rate \\(Mbps\\)", "Fogadási sebesség \\(Mbit/s\\)"),
                    "tx": f("Transmit rate \\(Mbps\\)", "Átviteli sebesség \\(Mbit/s\\)")}
    else:
        out = _nettest_out(["nmcli", "-t", "-f", "ACTIVE,SSID,SIGNAL,RATE,CHAN,FREQ", "dev", "wifi"])
        for line in out.splitlines():
            p = line.replace("\\:", "\0").split(":")
            if p and p[0] == "yes" and len(p) >= 4:
                info = {"ssid": p[1].replace("\0", ":"), "signal": p[2] + "%", "rx": p[3], "channel": p[4] if len(p) > 4 else "",
                        "band": p[5] if len(p) > 5 else ""}
                break
    return {k: v for k, v in info.items() if v}


def _dns_servers():
    if os.name == "nt":
        out = _nettest_out(["powershell", "-NoProfile", "-Command",
                    "(Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object {$_.ServerAddresses} | "
                    "Select-Object -ExpandProperty ServerAddresses) -join ','"], 10)
        return [s for s in dict.fromkeys(out.strip().split(",")) if s]
    try:
        return [l.split()[1] for l in open("/etc/resolv.conf", encoding="utf-8", errors="replace")
                if l.startswith("nameserver") and len(l.split()) > 1]
    except OSError:
        return []


def local_info():
    """The local picture: adapter, connection type, link speed, addresses, gateway, DNS, Wi-Fi."""
    iface, gw = _default_route()
    d = {"adapter": iface, "gateway": gw, "kind": "", "speed": 0, "ip": "", "mac": "", "wifi": {}, "dns": []}
    stats, addrs = psutil.net_if_stats(), psutil.net_if_addrs()
    if iface in stats:
        d["speed"] = stats[iface].speed
    for a in addrs.get(iface, []):
        if a.family == socket.AF_INET:
            d["ip"] = a.address
        elif a.family == psutil.AF_LINK:
            d["mac"] = a.address.replace("-", ":").upper()
    d["wifi"] = _wifi(iface)
    low = iface.lower()
    d["kind"] = ("Wi-Fi" if d["wifi"] or any(k in low for k in ("wi-fi", "wifi", "wlan", "wireless", "wlp")) else
                 "Mobil / VPN" if any(k in low for k in ("ppp", "wwan", "tun", "tap", "vpn", "wg")) else
                 "Vezetékes (Ethernet)" if iface else "Ismeretlen")
    d["dns"] = _dns_servers()
    return d


def gateway_ping(gw, count=5):
    """Average ping of the router in ms (TCP connect to port 80/443/53, no admin rights or ping command needed);
    None if it does not answer on any of them."""
    if not gw:
        return None
    for port in (80, 443, 53, 8080):
        res = []
        for _ in range(count):
            t = time.perf_counter()
            try:
                socket.create_connection((gw, port), timeout=1.0).close()
            except ConnectionRefusedError:
                pass                      # a refusal also shows how fast the router answers
            except OSError:
                break
            res.append((time.perf_counter() - t) * 1000)
        if len(res) == count:
            return statistics.mean(res)
    return None


def traffic_now():
    c = psutil.net_io_counters()
    return c.bytes_recv, c.bytes_sent


# ==============================================================================


# ==============================================================================
# shared basics (copied from Kheta Tool): Linux sensors
# ==============================================================================
# devices/sysinfo_linux.py
# ==============================================================================
# PC information on Linux: hardware facts, GPU load, and every sensor the kernel exposes (hwmon, RAPL).
#
# No extra program is needed (Windows needs LibreHardwareMonitor for the same): temperatures, fans, voltages and power
# come straight from /sys/class/hwmon, /sys/class/powercap and /sys/class/drm. Everything here works without root,
# except what the kernel itself restricts (CPU energy counters are readable by root only - see rapl_enable()).
# The functions replace the Windows ones of the same name in sysinfo.py and return the same structures.
import glob
import json
import os
import platform
import re
import socket
import time


SYS = "/sys"


def _sysinfo_linux_read(path, default=""):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read().strip()
    except OSError:
        return default


def _sysinfo_linux_num(path):
    v = _sysinfo_linux_read(path)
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
    for line in _sysinfo_linux_read("/proc/cpuinfo").splitlines():
        if line.startswith("model name") and not model:
            model = line.split(":", 1)[1].strip()
    if not model:  # ARM boards: lscpu knows the name
        rc, out = plat_run(["lscpu"], timeout=4)
        m = re.search(r"Model name:\s*(.+)", out or "")
        model = m.group(1).strip() if m else platform.processor() or "CPU"
    import psutil
    cores = psutil.cpu_count(logical=False) or psutil.cpu_count() or 1
    base = _sysinfo_linux_num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/base_frequency") or _sysinfo_linux_num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq")
    caches = {}
    for d in glob.glob(f"{SYS}/devices/system/cpu/cpu0/cache/index*"):
        lvl, typ = _sysinfo_linux_read(d + "/level"), _sysinfo_linux_read(d + "/type")
        size = _sysinfo_linux_read(d + "/size")
        m = re.match(r"(\d+)([KM])", size)
        if m and typ in ("Unified", "Data"):
            kb = int(m.group(1)) * (1024 if m.group(2) == "M" else 1)
            caches[lvl] = kb
    maker = "GenuineIntel" if "Intel" in model else "AuthenticAMD" if "AMD" in model else ""
    return [{"name": model, "maker": maker, "cores": cores, "threads": psutil.cpu_count() or cores,
             "base": (base / 1000) if base else None, "socket": "", "l2": (caches.get("2", 0) * cores) or None,
             "l3": caches.get("3")}]


def _dmi(name):
    return _sysinfo_linux_read(f"{SYS}/class/dmi/id/{name}")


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
    rc, out = plat_run(["dmidecode", "-t", "memory"], timeout=6)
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
    rc, out = plat_run(["lspci", "-mm"], timeout=6)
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
        out.append({"card": os.path.basename(p), "path": p, "dev": dev, "vendor": _sysinfo_linux_read(dev + "/vendor"),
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
            if _sysinfo_linux_read(con + "/status") == "connected":
                mode = (_sysinfo_linux_read(con + "/modes").splitlines() or [""])[0]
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
        if _sysinfo_linux_read(con + "/status") != "connected":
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
    rc, out = plat_run(["lsblk", "-J", "-d", "-b", "-o", "NAME,MODEL,SIZE,ROTA,TRAN,TYPE"], timeout=6)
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
    pretty = distro()[1]
    ver = ""
    for line in _sysinfo_linux_read("/etc/os-release").splitlines():
        if line.startswith("VERSION_ID="):
            ver = line.split("=", 1)[1].strip('"')
    inst = ""
    rc, out = plat_run(["stat", "-c", "%W", "/"], timeout=3)
    if rc == 0 and out.strip().isdigit() and int(out.strip()) > 0:
        inst = time.strftime("%Y-%m-%d", time.localtime(int(out.strip())))
    return {"name": pretty, "version": platform.release(), "build": ver, "arch": platform.machine(), "installed": inst,
            "computer": socket.gethostname(), "kernel": platform.release()}


def sysinfo_linux_static_info():
    """Hardware facts that do not change while running (call on a worker thread)."""
    import psutil
    ram, slots = _ram()
    d = {"cpu": _cpus(), "board": _board(), "ram": ram, "ram_slots": slots, "gpu": _gpus(), "disks": _disks(),
         "monitors": _monitors(), "os": _os()}
    vram = sysinfo_linux_gpu_vram()
    for g in d["gpu"]:
        g["vram"] = vram.get(g.get("name"))
    d["gpu_real"] = list(d["gpu"])
    d["boot"] = psutil.boot_time()
    return d


# --------------------------------------------------------------------------- GPU (sysfs: amdgpu, i915/xe)
def sysinfo_linux_gpu_vram():
    """{adapter name: dedicated video memory in bytes} - amdgpu exposes it; NVIDIA comes from nvidia-smi."""
    pci = {s: n for s, _c, n in _lspci()}
    res = {}
    for c in _cards():
        total = _sysinfo_linux_num(c["dev"] + "/mem_info_vram_total")
        slot = c["slot"].split(":", 1)[-1]
        name = next((n for s, n in pci.items() if s.endswith(slot) or slot.endswith(s)), None)
        if total and name:
            res[name] = int(total)
    return res


def sysinfo_linux_gpu_counters():
    """Load % and video memory per GPU that exposes it through sysfs (amdgpu). Same shape as the Windows counters."""
    out = []
    for c in _cards():
        busy = _sysinfo_linux_num(c["dev"] + "/gpu_busy_percent")
        used = _sysinfo_linux_num(c["dev"] + "/mem_info_vram_used")
        if busy is None and used is None:
            continue
        out.append({"luid": c["card"], "load": busy or 0.0, "mem_used": used or 0.0})
    return sorted(out, key=lambda g: -g["mem_used"])


def sysinfo_linux_cpu_clock(_base_mhz):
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
            m = _sysinfo_linux_read(dev + "/model")
            if m:
                return m
        for b in glob.glob(dev + "/nvme/nvme*") + glob.glob(dev + "/block/*"):
            m = _sysinfo_linux_read(b + "/model") or _sysinfo_linux_read(b + "/device/model")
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
        if _sysinfo_linux_read(d + "/name").startswith("package"):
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
    rc, _ = plat_run(["pkexec", "sh", "-c", script], timeout=120)
    if rc != 0:
        raise RuntimeError("A jogosultság megadása nem sikerült (megszakítottad, vagy hiányzik a pkexec / setfacl).")
    return rapl_available()[1]


def sysinfo_linux_sensors():
    """[{hw, kind, type, name, value, min, max, unit, text}] - same as the LibreHardwareMonitor reader on Windows."""
    out = []
    cpu_model = _cpu_model()
    for hw in sorted(glob.glob(f"{SYS}/class/hwmon/hwmon*")):
        chip = _sysinfo_linux_read(hw + "/name")
        if not chip or chip in ("acpi_fan", "ucsi_source_psy_USBC000:001"):
            continue
        kind = _chip_kind(chip)
        label = _hw_name(chip, kind, hw, cpu_model)
        base = os.path.basename(hw)
        for f in sorted(glob.glob(hw + "/temp*_input")):
            n = re.search(r"temp(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None or v <= 0 or v > 250000:
                continue
            v /= 1000.0
            nm = _sysinfo_linux_read(f"{hw}/temp{n}_label") or ("Temperature" if n == "1" else f"Temperature #{n}")
            out.append(_sensor(label, kind, "Temperature", nm, v, "°C", f"{v:.1f} °C", f"{base}/t{n}"))
        for f in sorted(glob.glob(hw + "/fan*_input")):
            n = re.search(r"fan(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None:
                continue
            nm = _sysinfo_linux_read(f"{hw}/fan{n}_label") or f"Fan #{n}"
            out.append(_sensor(label, "board" if kind != "gpu" else "gpu", "Fan", nm, v, "RPM", f"{v:.0f} RPM", f"{base}/f{n}"))
        for f in sorted(glob.glob(hw + "/in*_input")):
            n = re.search(r"in(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None or kind == "disk":
                continue
            v /= 1000.0
            nm = _sysinfo_linux_read(f"{hw}/in{n}_label") or f"Voltage #{n}"
            out.append(_sensor(label, kind, "Voltage", nm, v, "V", f"{v:.3f} V", f"{base}/v{n}"))
        for pat in ("power*_average", "power*_input"):
            done = set()
            for f in sorted(glob.glob(f"{hw}/{pat}")):
                n = re.search(r"power(\d+)_", f).group(1)
                v = _sysinfo_linux_num(f)
                if v is None or n in done:
                    continue
                done.add(n)
                v /= 1e6
                nm = _sysinfo_linux_read(f"{hw}/power{n}_label") or ("GPU Package" if kind == "gpu" else f"Power #{n}")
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


# ==============================================================================


# ==============================================================================
# Kheta Server: configuration, API keys
# ==============================================================================
import argparse
import base64
import hashlib
import hmac
import secrets
import threading
import urllib.error
import urllib.request
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import psutil

__version__ = "1.3.0"
PRODUCT = "Kheta Server"
API = "/api/v1"
DEFAULT_PORT = 8765

DEFAULT_CONFIG = {
    "name": "",                         # shown in the fleet view; empty = the computer's host name
    "host": "127.0.0.1",                # where the API listens: "127.0.0.1" = this machine only (nothing exposed),
                                        # "tailscale" = only on the Tailscale address, "0.0.0.0" = every network (not advised)
    "port": DEFAULT_PORT,
    "keys": [],                         # [{"name": ..., "key": ..., "created": ...}]  (API keys other machines use here)
    "peers": [],                        # [{"name": ..., "url": "http://host:port", "key": ...}]  (machines this one watches)
    "tls": {"cert": "", "key": ""},     # optional: PEM files -> https
    "services": [],                     # service names to watch (systemd units / Windows services)
    "docker": True,                     # report containers when Docker is installed
    "updates": True,                    # report pending package updates (apt / pacman)
    "log_dir": "",                      # where server.log and the CSV data log go; empty = a "logs" folder beside this file
    "update_check": True,               # look at GitHub every few hours for a newer version and offer it
    "speedtest_every_hours": 0,         # 0 = only on request
    "alerts": {
        "enabled": True,
        "cpu": 90, "ram": 90, "swap": 80, "disk": 90, "temp": 85, "load_per_core": 2.0,
        "for_seconds": 120,             # a value must stay over its limit this long before it raises an alert
        "webhook": "",                  # URL that receives a JSON POST ({"text", "content", "machine", "alert", ...})
    },
    "datalog": {"enabled": False, "every_seconds": 60, "keep_days": 30},
}


def _writable(path):
    d = path if os.path.isdir(path) else os.path.dirname(path)
    try:
        os.makedirs(d, exist_ok=True)
        return os.access(d, os.W_OK)
    except OSError:
        return False


def config_path(override=None):
    """--config / KHETA_SERVER_CONFIG, else the system-wide file when this account may write it, else the user's own."""
    p = override or os.environ.get("KHETA_SERVER_CONFIG")
    if p:
        return os.path.abspath(p)
    if IS_WIN:
        system = os.path.join(os.environ.get("ProgramData", r"C:\ProgramData"), "Kheta Server", "config.json")
        user = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "Kheta Server", "config.json")
    else:
        system, user = "/etc/kheta-server/config.json", os.path.join(
            os.environ.get("XDG_CONFIG_HOME", os.path.expanduser("~/.config")), "kheta-server", "config.json")
    def there(path):
        try:
            os.stat(path)
            return True
        except PermissionError:
            return True                                # the folder is closed to this account, but the file is there
        except OSError:
            return False
    for c in (system, user):
        if there(c):
            if not os.access(c, os.R_OK):
                raise PermissionError(c)          # exists but this account may not read it: never fall back silently
            return c
    return system if _writable(system) else user


def _merge(default, stored):
    out = {}
    for k, v in default.items():
        s = stored.get(k, v) if isinstance(stored, dict) else v
        out[k] = _merge(v, s) if isinstance(v, dict) and isinstance(s, dict) else (s if s is not None else v)
    for k, v in (stored or {}).items():
        out.setdefault(k, v)
    return out


class Config:
    def __init__(self, path):
        self.path = path
        self.lock = threading.RLock()
        self.data = self._load()
        self.mtime = self._mtime()

    def _mtime(self):
        try:
            return os.path.getmtime(self.path)
        except OSError:
            return 0

    def fresh(self):
        """Picks up changes made with the commands (new key, new peer ...) while the server keeps running."""
        m = self._mtime()
        if m != self.mtime:
            with self.lock:
                self.mtime = m
                self.data = self._load()

    def _load(self):
        try:
            with open(self.path, encoding="utf-8") as f:
                return _merge(DEFAULT_CONFIG, json.load(f))
        except (OSError, ValueError):
            return _merge(DEFAULT_CONFIG, {})

    def reload(self):
        with self.lock:
            self.data = self._load()

    def save(self):
        with self.lock:
            os.makedirs(os.path.dirname(self.path), exist_ok=True)
            tmp = self.path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            if not IS_WIN:
                os.chmod(tmp, 0o640)          # the keys are in here: not world-readable
                try:                          # keep the owner of the file (or of its folder): the service account must still read it
                    st = os.stat(self.path if os.path.exists(self.path) else os.path.dirname(self.path))
                    os.chown(tmp, st.st_uid, st.st_gid)
                except OSError:
                    pass
            os.replace(tmp, self.path)
            self.mtime = self._mtime()

    def __getitem__(self, k):
        return self.data[k]

    def machine_name(self):
        return self.data["name"] or socket.gethostname()


def tailscale_ip():
    """This machine's Tailscale address (100.64.0.0/10) or None - found from the network interfaces, no tailscale command needed."""
    import ipaddress
    net = ipaddress.ip_network("100.64.0.0/10")
    for addrs in psutil.net_if_addrs().values():
        for a in addrs:
            if a.family == socket.AF_INET:
                try:
                    if ipaddress.ip_address(a.address) in net:
                        return a.address
                except ValueError:
                    continue
    return None


def listen_address(cfg):
    """The real address to bind: 'tailscale' -> the Tailscale IP (None while Tailscale is not up yet)."""
    h = cfg["host"]
    return tailscale_ip() if h == "tailscale" else h


def logs_dir(cfg):
    d = cfg["log_dir"] or os.path.join(os.path.dirname(cfg.path), "logs")
    os.makedirs(d, exist_ok=True)
    return d


def new_key():
    return "ks_" + secrets.token_urlsafe(32)


def add_key(cfg, name):
    with cfg.lock:
        if any(k["name"] == name for k in cfg.data["keys"]):
            raise ValueError(f"Már van '{name}' nevű kulcs.")
        k = {"name": name, "key": new_key(), "created": int(time.time())}
        cfg.data["keys"].append(k)
        cfg.save()
    return k


def check_key(cfg, given):
    """Name of the key that matches `given` (constant-time comparison), else None."""
    if not given:
        return None
    found = None
    for k in cfg.data["keys"]:
        if hmac.compare_digest(k["key"].encode(), given.encode()):
            found = k["name"]
    return found


class Throttle:
    """Locks an address out for a while after too many wrong keys."""

    def __init__(self, limit=8, window=300, lock=300):
        self.limit, self.window, self.lock_s = limit, window, lock
        self.fails, self.until = {}, {}
        self.mx = threading.Lock()

    def blocked(self, ip):
        if ip in ("127.0.0.1", "::1"):
            return False                      # the machine's own administrator is never locked out
        with self.mx:
            return self.until.get(ip, 0) > time.time()

    def failed(self, ip):
        now = time.time()
        with self.mx:
            q = [t for t in self.fails.get(ip, []) if now - t < self.window] + [now]
            self.fails[ip] = q
            if len(q) >= self.limit:
                self.until[ip] = now + self.lock_s; self.fails[ip] = []

    def ok(self, ip):
        with self.mx:
            self.fails.pop(ip, None)


# ==============================================================================
# Kheta Server: measuring
# ==============================================================================
def _cmd(args, timeout=6):
    """stdout of a command or '' (missing program, timeout, error)."""
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=timeout, errors="replace",
                           creationflags=NO_WINDOW if IS_WIN else 0)
        return r.stdout if r.returncode in (0, 1) else ""
    except (OSError, subprocess.SubprocessError):
        return ""


NO_WINDOW = 0x08000000


class Sampler(threading.Thread):
    """Reads the machine every few seconds, keeps the latest snapshot and an hour of history."""

    def __init__(self, cfg, every=3.0):
        super().__init__(daemon=True, name="sampler")
        self.cfg, self.every = cfg, every
        self.snap = {}
        self.history = deque(maxlen=1200)           # one hour at 3 s
        self.stop_ev = threading.Event()
        self.mx = threading.Lock()
        self.slow = {}                              # name -> (time, value) for the expensive probes
        self.prev_net = self.prev_disk = None
        self.speed = {"state": "idle", "last": None, "started": 0}
        self.alerts = AlertEngine(cfg, self)
        psutil.cpu_percent(None, percpu=True)

    # ---- expensive probes, cached
    def cached(self, key, ttl, fn):
        now = time.time()
        t, v = self.slow.get(key, (0, None))
        if now - t >= ttl:
            try:
                v = fn()
            except Exception:  # noqa: BLE001 - a probe must never stop the sampler
                v = None
            self.slow[key] = (now, v)
        return v

    def run(self):
        while not self.stop_ev.is_set():
            t0 = time.time()
            try:
                snap = self.collect()
                with self.mx:
                    self.snap = snap
                    self.history.append({"t": int(snap["time"]), "cpu": snap["cpu"]["percent"], "ram": snap["memory"]["percent"],
                                         "rx": snap["network"]["rx_rate"], "tx": snap["network"]["tx_rate"]})
                self.alerts.evaluate(snap)
            except Exception as e:  # noqa: BLE001
                with self.mx:
                    self.snap = dict(self.snap, error=str(e))
            self.stop_ev.wait(max(0.5, self.every - (time.time() - t0)))

    def stop(self):
        self.stop_ev.set()

    def get(self):
        with self.mx:
            snap = dict(self.snap)
        snap["alerts"] = self.alerts.active_list()
        snap["speedtest"] = dict(self.speed)
        return snap

    # ---- the snapshot
    def collect(self):
        now = time.time()
        vm, sw = psutil.virtual_memory(), psutil.swap_memory()
        cores = psutil.cpu_count() or 1
        try:
            load = list(os.getloadavg())
        except (AttributeError, OSError):
            load = None
        freq = None
        try:
            f = psutil.cpu_freq()
            freq = f.current if f else None
        except Exception:  # noqa: BLE001
            pass
        per = psutil.cpu_percent(None, percpu=True)
        cpu = {"percent": round(sum(per) / len(per), 1) if per else 0.0, "per_core": [round(x, 1) for x in per],
               "cores": cores, "threads": cores, "physical": psutil.cpu_count(logical=False), "load": load, "freq": freq,
               "model": self.cached("cpu_model", 3600, _cpu_model_any)}
        memory = {"total": vm.total, "used": vm.total - vm.available, "available": vm.available, "percent": round(vm.percent, 1),
                  "swap_total": sw.total, "swap_used": sw.used, "swap_percent": round(sw.percent, 1)}
        return {
            "machine": {"name": self.cfg.machine_name(), "version": __version__, "product": PRODUCT, "os": self.cached("os", 3600, _os_text),
                        "kernel": platform.release(), "arch": platform.machine(), "boot": psutil.boot_time(),
                        "uptime": now - psutil.boot_time(), "users": self.cached("users", 20, _users)},
            "time": now, "cpu": cpu, "memory": memory,
            "disks": self.cached("disks", 15, _disks_now) or [],
            "disk_io": self.disk_io(now),
            "network": self.network(now),
            "sensors": self.cached("sensors", 10, _sensors_now) or {"temps": [], "fans": []},
            "gpus": self.cached("gpus", 5, _nvidia_gpus) or [],
            "processes": self.cached("procs", 5, lambda: _top_processes(8)) or {"cpu": [], "mem": [], "count": 0},
            "ports": self.cached("ports", 30, _listening) or [],
            "services": self.cached("services", 10, lambda: _services(self.cfg["services"])) or [],
            "failed_units": self.cached("failed", 30, _failed_units),
            "docker": self.cached("docker", 20, _docker) if self.cfg["docker"] else None,
            "updates": self.cached("updates", 3600, _pending_updates) if self.cfg["updates"] else None,
        }

    def disk_io(self, now):
        try:
            io = psutil.disk_io_counters()
        except Exception:  # noqa: BLE001
            io = None
        if io is None:
            return {"read_rate": 0, "write_rate": 0}
        cur = (now, io.read_bytes, io.write_bytes)
        prev, self.prev_disk = self.prev_disk, cur
        if not prev or cur[0] <= prev[0]:
            return {"read_rate": 0, "write_rate": 0}
        dt = cur[0] - prev[0]
        return {"read_rate": max(0, (cur[1] - prev[1]) / dt), "write_rate": max(0, (cur[2] - prev[2]) / dt)}

    def network(self, now):
        io = psutil.net_io_counters()
        cur = (now, io.bytes_recv, io.bytes_sent)
        prev, self.prev_net = self.prev_net, cur
        rx = tx = 0.0
        if prev and cur[0] > prev[0]:
            dt = cur[0] - prev[0]
            rx, tx = max(0, (cur[1] - prev[1]) / dt), max(0, (cur[2] - prev[2]) / dt)
        return {"rx_rate": rx, "tx_rate": tx, "rx_total": io.bytes_recv, "tx_total": io.bytes_sent,
                "errors": io.errin + io.errout, "drops": io.dropin + io.dropout,
                "addresses": self.cached("addrs", 60, _addresses) or [],
                "connections": self.cached("conns", 15, _connection_count)}

    # ---- speed test (runs in its own thread, one at a time)
    def start_speedtest(self):
        with self.mx:
            if self.speed["state"] == "running":
                return False
            last = (self.speed.get("last") or {}).get("time", 0)
            if time.time() - last < 60:
                return False              # at most one test a minute: protects the line, the router and the test server
            self.speed = {"state": "running", "last": self.speed.get("last"), "started": time.time(), "step": "ping"}
        threading.Thread(target=self._speedtest, daemon=True, name="speedtest").start()
        return True

    def _speedtest(self):
        res = {"time": time.time()}
        try:
            self.speed["step"] = "ping"
            p = nettest_ping(6)
            res.update(ping=p["avg"], jitter=p["jitter"], loss=p["loss"])
            self.speed["step"] = "download"
            down, _b, loaded = nettest_download(6, 1)
            res["download"] = down
            self.speed["step"] = "upload"
            up, _b2, loaded2 = upload(5, 1)
            res["upload"] = up
            res["bloat_grade"], res["bloat_ms"] = bufferbloat(p["avg"], (loaded or []) + (loaded2 or []))
            res["internet"] = internet_info()
            res["state"] = "ok"
        except Exception as e:  # noqa: BLE001
            res.update(state="error", error=str(e))
        with self.mx:
            self.speed = {"state": "idle", "last": res, "started": 0}


def _cpu_model_any():
    if IS_WIN:
        return platform.processor()
    try:
        for ln in open("/proc/cpuinfo", encoding="utf-8", errors="replace"):
            if ln.lower().startswith("model name"):
                return ln.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor()


def _os_text():
    if IS_WIN:
        try:
            build = int(platform.version().split(".")[2])
        except (IndexError, ValueError):
            build = 0
        rel = platform.release()
        return f"Windows {'11' if build >= 22000 and rel == '10' else rel} (build {build or platform.version()})"
    try:
        d = {}
        for ln in open("/etc/os-release", encoding="utf-8"):
            if "=" in ln:
                k, v = ln.rstrip().split("=", 1); d[k] = v.strip('"')
        return d.get("PRETTY_NAME") or d.get("NAME") or platform.system()
    except OSError:
        return platform.system()


def _users():
    try:
        return [{"name": u.name, "terminal": u.terminal or "", "host": u.host or "", "since": u.started}
                for u in psutil.users()]
    except Exception:  # noqa: BLE001
        return []


_SKIP_FS = ("squashfs", "overlay", "tmpfs", "devtmpfs", "fuse.portal", "iso9660", "proc", "sysfs", "cgroup", "autofs", "ramfs",
            "fuse.lxcfs", "nsfs", "tracefs", "securityfs", "devpts", "mqueue", "hugetlbfs", "bpf", "debugfs", "configfs")


def _disks_now():
    out, seen = [], set()
    for p in psutil.disk_partitions(all=False):
        if p.fstype.lower() in _SKIP_FS or (IS_WIN and ("cdrom" in p.opts or not p.fstype)):
            continue
        if not IS_WIN and "ro" in p.opts.split(","):
            continue                      # read-only mounts (images, WSL system disks) are always "full" and not the admin's concern
        if p.device in seen:
            continue
        seen.add(p.device)
        try:
            u = psutil.disk_usage(p.mountpoint)
        except OSError:
            continue
        item = {"mount": p.mountpoint, "device": p.device, "fs": p.fstype, "total": u.total, "used": u.used, "percent": round(u.percent, 1)}
        if not IS_WIN:
            try:
                st = os.statvfs(p.mountpoint)
                if st.f_files:
                    item["inodes_percent"] = round(100.0 * (st.f_files - st.f_ffree) / st.f_files, 1)
            except OSError:
                pass
        out.append(item)
    return out


def _sensors_now():
    temps, fans = [], []
    if not IS_WIN:
        try:
            for s in sysinfo_linux_sensors():
                if s["type"] == "Temperature":
                    temps.append({"name": f'{s["hw"]} {s["name"]}'.strip(), "value": round(s["value"], 1)})
                elif s["type"] == "Fan":
                    fans.append({"name": f'{s["hw"]} {s["name"]}'.strip(), "rpm": int(s["value"])})
        except Exception:  # noqa: BLE001
            pass
    else:
        try:
            for name, arr in (psutil.sensors_temperatures() if hasattr(psutil, "sensors_temperatures") else {}).items():
                for e in arr:
                    temps.append({"name": f"{name} {e.label}".strip(), "value": round(e.current, 1)})
        except Exception:  # noqa: BLE001
            pass
    return {"temps": temps, "fans": fans}


def _nvidia_gpus():
    exe = which("nvidia-smi")
    if not exe:
        return []
    out = _cmd([exe, "--query-gpu=name,utilization.gpu,memory.used,memory.total,temperature.gpu,power.draw,fan.speed",
                "--format=csv,noheader,nounits"], 6)
    gpus = []
    for ln in out.splitlines():
        p = [x.strip() for x in ln.split(",")]
        if len(p) < 7:
            continue

        def num(x):
            try:
                return float(x)
            except ValueError:
                return None
        gpus.append({"name": p[0], "load": num(p[1]), "mem_used": (num(p[2]) or 0) * 1048576, "mem_total": (num(p[3]) or 0) * 1048576,
                     "temp": num(p[4]), "power": num(p[5]), "fan": num(p[6])})
    return gpus


def _top_processes(n):
    rows = []
    for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_info", "username"]):
        try:
            i = p.info
            if i["pid"] == 0:
                continue                      # Windows "System Idle Process" is not a program
            rows.append({"pid": i["pid"], "name": i["name"] or "?", "cpu": (i["cpu_percent"] or 0.0) / (psutil.cpu_count() or 1),
                         "rss": i["memory_info"].rss if i["memory_info"] else 0, "user": i["username"] or ""})
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return {"cpu": sorted(rows, key=lambda r: -r["cpu"])[:n], "mem": sorted(rows, key=lambda r: -r["rss"])[:n], "count": len(rows)}


def _listening():
    seen, out = set(), []
    try:
        conns = psutil.net_connections(kind="inet")
    except (psutil.AccessDenied, OSError):
        return []
    for c in conns:
        if c.status != psutil.CONN_LISTEN or not c.laddr:
            continue
        key = c.laddr.port
        if key in seen:
            continue
        seen.add(key)
        name = ""
        if c.pid:
            try:
                name = psutil.Process(c.pid).name()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        out.append({"port": c.laddr.port, "address": c.laddr.ip, "process": name})
    return sorted(out, key=lambda x: x["port"])[:60]


def _connection_count():
    try:
        return sum(1 for c in psutil.net_connections(kind="inet") if c.status == psutil.CONN_ESTABLISHED)
    except (psutil.AccessDenied, OSError):
        return None


def _addresses():
    out = []
    for name, addrs in psutil.net_if_addrs().items():
        for a in addrs:
            if a.family == socket.AF_INET and not a.address.startswith("127."):
                out.append({"iface": name, "address": a.address})
    return out


def _services(names):
    out = []
    for n in names:
        if IS_WIN:
            txt = _cmd(["sc", "query", n], 5)
            m = re.search(r"STATE\s*:\s*\d+\s+(\w+)", txt)
            state = (m.group(1).lower() if m else "missing")
            out.append({"name": n, "state": "active" if state == "running" else state, "ok": state == "running"})
        else:
            txt = _cmd(["systemctl", "is-active", n], 5).strip() or "unknown"
            out.append({"name": n, "state": txt, "ok": txt == "active"})
    return out


def _failed_units():
    if IS_WIN or not which("systemctl"):
        return None
    txt = _cmd(["systemctl", "--failed", "--no-legend", "--plain"], 6)
    return [ln.split()[0] for ln in txt.splitlines() if ln.strip()]


def _docker():
    exe = which("docker")
    if not exe:
        return None
    txt = _cmd([exe, "ps", "-a", "--format", "{{.Names}}|{{.State}}|{{.Status}}"], 6)
    if not txt and not _cmd([exe, "version", "--format", "{{.Server.Version}}"], 4).strip():
        return None
    items = []
    for ln in txt.splitlines():
        p = ln.split("|", 2)
        if len(p) == 3:
            items.append({"name": p[0], "state": p[1], "status": p[2]})
    return {"running": sum(1 for i in items if i["state"] == "running"), "total": len(items),
            "unhealthy": [i["name"] for i in items if "unhealthy" in i["status"] or i["state"] in ("exited", "dead", "restarting")][:12]}


def _pending_updates():
    if IS_WIN:
        return None
    if which("apt-get"):
        txt = _cmd(["apt-get", "-s", "upgrade"], 30)
        n = sum(1 for ln in txt.splitlines() if ln.startswith("Inst "))
        sec = sum(1 for ln in txt.splitlines() if ln.startswith("Inst ") and "security" in ln.lower())
        return {"manager": "apt", "count": n, "security": sec}
    if which("checkupdates"):
        return {"manager": "pacman", "count": len(_cmd(["checkupdates"], 40).splitlines()), "security": 0}
    if which("pacman"):
        return {"manager": "pacman", "count": len(_cmd(["pacman", "-Qu"], 20).splitlines()), "security": 0}
    return None


# ==============================================================================
# Kheta Server: alerts
# ==============================================================================
class AlertEngine:
    """A value over its limit for `for_seconds` raises an alert; falling back under clears it. New alerts and clears
    go to the log and, when set, to the webhook."""

    def __init__(self, cfg, sampler):
        self.cfg, self.sampler = cfg, sampler
        self.since, self.active, self.events = {}, {}, deque(maxlen=100)
        self.mx = threading.Lock()

    def checks(self, s):
        a = self.cfg["alerts"]
        yield "cpu", "Processzor terhelés", s["cpu"]["percent"], a["cpu"], "%"
        yield "ram", "Memória", s["memory"]["percent"], a["ram"], "%"
        if s["memory"]["swap_total"]:
            yield "swap", "Swap", s["memory"]["swap_percent"], a["swap"], "%"
        if s["cpu"]["load"]:
            yield "load", "Terhelés (load) magonként", s["cpu"]["load"][0] / max(1, s["cpu"]["cores"]), a["load_per_core"], ""
        for d in s["disks"]:
            yield f"disk:{d['mount']}", f"Lemez {d['mount']}", d["percent"], a["disk"], "%"
        for t in s["sensors"]["temps"]:
            yield f"temp:{t['name']}", f"Hőmérséklet {t['name']}", t["value"], a["temp"], "°C"
        for g in s["gpus"]:
            if g.get("temp") is not None:
                yield f"gputemp:{g['name']}", f"Videókártya hőmérséklet {g['name']}", g["temp"], a["temp"], "°C"
        for sv in s["services"]:
            yield f"svc:{sv['name']}", f"Szolgáltatás {sv['name']} ({sv['state']})", 0 if sv["ok"] else 1, 0.5, ""
        if s.get("failed_units"):
            yield "failed", f"Hibás systemd egységek: {', '.join(s['failed_units'][:5])}", len(s["failed_units"]), 0.5, ""
        dk = s.get("docker")
        if dk and dk.get("unhealthy"):
            yield "docker", f"Docker: gond a(z) {', '.join(dk['unhealthy'][:4])} konténerrel", len(dk["unhealthy"]), 0.5, ""

    def evaluate(self, s):
        a = self.cfg["alerts"]
        if not a["enabled"]:
            return
        now, present = time.time(), set()
        for key, label, value, limit, unit in self.checks(s):
            present.add(key)
            if value >= limit:
                t0 = self.since.setdefault(key, now)
                instant = key.startswith(("svc:", "failed", "docker"))
                if (instant or now - t0 >= a["for_seconds"]) and key not in self.active:
                    self._raise(key, label, value, limit, unit, now)
                elif key in self.active:
                    self.active[key]["value"] = value
            else:
                self.since.pop(key, None)
                if key in self.active:
                    self._clear(key, now)
        for key in list(self.active):
            if key not in present:
                self._clear(key, now)

    def _raise(self, key, label, value, limit, unit, now):
        msg = f"{label}: {value:.1f}{unit} (határ: {limit}{unit})" if unit else label
        with self.mx:
            self.active[key] = {"key": key, "label": label, "message": msg, "value": value, "since": now}
            self.events.append({"time": now, "type": "raised", "message": msg})
        self._notify("raised", msg)

    def _clear(self, key, now):
        with self.mx:
            old = self.active.pop(key, None)
            if old:
                self.events.append({"time": now, "type": "cleared", "message": old["label"]})
        if old:
            self._notify("cleared", old["label"])

    def _notify(self, kind, msg):
        name = self.cfg.machine_name()
        text = f"[{name}] {'⚠ ' if kind == 'raised' else '✔ rendben: '}{msg}"
        log(text)
        url = self.cfg["alerts"]["webhook"]
        if url:
            body = json.dumps({"text": text, "content": text, "machine": name, "alert": kind, "message": msg}).encode()
            threading.Thread(target=_post, args=(url, body), daemon=True).start()

    def active_list(self):
        with self.mx:
            return [dict(v) for v in self.active.values()]

    def recent(self):
        with self.mx:
            return list(self.events)[-30:]


def _post(url, body):
    try:
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": f"kheta-server/{__version__}"})
        urllib.request.urlopen(req, timeout=8).read()
    except Exception as e:  # noqa: BLE001
        log(f"webhook hiba: {e}")


_LOG_FILE = None


def log(msg):
    line = time.strftime("%Y-%m-%d %H:%M:%S ") + msg
    try:
        print(line, flush=True)
    except (OSError, ValueError):
        pass
    if _LOG_FILE:
        try:
            with open(_LOG_FILE, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except OSError:
            pass


# ==============================================================================
# Kheta Server: talking to other machines (peers) and the HTTP API
# ==============================================================================
def peer_request(peer, path, method="GET", timeout=6):
    """JSON from another Kheta Server. Raises on any failure (message is meant for people)."""
    url = peer["url"].rstrip("/") + path
    req = urllib.request.Request(url, method=method, data=b"" if method == "POST" else None,
                                 headers={"Authorization": "Bearer " + peer["key"], "User-Agent": f"kheta-server/{__version__}"})
    ctx = None
    if url.startswith("https"):
        ctx = ssl.create_default_context()
        if peer.get("insecure"):                      # self-signed certificate on a private network
            ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError({401: "rossz API-kulcs", 429: "túl sok hibás kulcs, az címed ideiglenesen tiltva"}.get(e.code, f"HTTP {e.code}"))
    except (urllib.error.URLError, OSError, ValueError) as e:
        raise RuntimeError(f"nem érhető el ({getattr(e, 'reason', e)})")


class Fleet:
    """The machines this one watches: fetched in parallel, cached for a few seconds."""

    def __init__(self, cfg, sampler):
        self.cfg, self.sampler = cfg, sampler
        self.cache, self.mx = {}, threading.Lock()

    def one(self, peer):
        try:
            st = peer_request(peer, API + "/status", timeout=5)
            return {"name": peer["name"], "url": peer["url"], "ok": True, "status": st}
        except RuntimeError as e:
            return {"name": peer["name"], "url": peer["url"], "ok": False, "error": str(e)}

    def all(self, max_age=3.0):
        self.cfg.fresh()
        now = time.time()
        with self.mx:
            hit = self.cache.get("fleet")
            if hit and now - hit[0] < max_age:
                return hit[1]
        peers = list(self.cfg["peers"])
        res = [None] * len(peers)

        def job(i, p):
            res[i] = self.one(p)
        ths = [threading.Thread(target=job, args=(i, p), daemon=True) for i, p in enumerate(peers)]
        for t in ths:
            t.start()
        for t in ths:
            t.join(8)
        local = {"name": self.cfg.machine_name(), "url": "local", "ok": True, "status": self.sampler.get(), "local": True}
        out = [local] + [r or {"name": p["name"], "url": p["url"], "ok": False, "error": "időtúllépés"} for r, p in zip(res, peers)]
        with self.mx:
            self.cache["fleet"] = (now, out)
        return out


class Handler(BaseHTTPRequestHandler):
    server_version = f"KhetaServer/{__version__}"
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):           # the request log would only hold noise
        pass

    # -- helpers
    def _send(self, code, obj, ctype="application/json"):
        body = obj if isinstance(obj, bytes) else json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype + ("; charset=utf-8" if ctype.startswith("text") or "json" in ctype else ""))
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _auth(self):
        ip = self.client_address[0]
        S = self.server.app
        S.cfg.fresh()
        if S.throttle.blocked(ip):
            self._send(429, {"error": "too many wrong keys"}); return None
        h = self.headers.get("Authorization", "")
        given = h[7:].strip() if h.lower().startswith("bearer ") else self.headers.get("X-API-Key", "").strip()
        who = check_key(S.cfg, given)
        if who is None:
            S.throttle.failed(ip)
            self._send(401, {"error": "missing or wrong API key"}); return None
        S.throttle.ok(ip)
        return who

    # -- routes
    def do_GET(self):
        S = self.server.app
        path, _, query = self.path.partition("?")
        if path in ("/", "/index.html"):
            self._send(200, DASHBOARD_HTML.encode("utf-8"), "text/html"); return
        if path == "/healthz":                  # for load balancers / uptime checks: no data, no key
            self._send(200, {"ok": True}); return
        who = self._auth()
        if who is None:
            return
        if path == API + "/hello":
            self._send(200, {"product": PRODUCT, "version": __version__, "name": S.cfg.machine_name(), "key": who})
        elif path == API + "/status":
            self._send(200, S.sampler.get())
        elif path == API + "/fleet":
            self._send(200, S.fleet.all())
        elif path == API + "/history":
            with S.sampler.mx:
                h = list(S.sampler.history)
            q = dict(p.split("=", 1) for p in query.split("&") if "=" in p)
            try:
                minutes = max(1, min(60, int(q.get("minutes", "10"))))
            except ValueError:
                minutes = 10
            cut = time.time() - minutes * 60
            self._send(200, [x for x in h if x["t"] >= cut])
        elif path == API + "/alerts":
            self._send(200, {"active": S.sampler.alerts.active_list(), "recent": S.sampler.alerts.recent()})
        elif path == API + "/speedtest":
            self._send(200, S.sampler.speed)
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        S = self.server.app
        path = self.path.partition("?")[0]
        who = self._auth()
        if who is None:
            return
        n = int(self.headers.get("Content-Length") or 0)
        if n:
            self.rfile.read(min(n, 65536))
        if path == API + "/speedtest":
            started = S.sampler.start_speedtest()
            self._send(202 if started else 409, {"started": started, "state": S.sampler.speed["state"]})
        else:
            self._send(404, {"error": "not found"})


class App:
    def __init__(self, cfg):
        self.cfg = cfg
        self.sampler = Sampler(cfg)
        self.fleet = Fleet(cfg, self.sampler)
        self.throttle = Throttle()
        self.httpd = None

    def serve(self):
        c = self.cfg
        while True:                              # at boot Tailscale may come up after this service: wait for it, never fall back to 0.0.0.0
            addr = listen_address(c)
            if addr:
                break
            log("Várom a Tailscale-hálózatot (még nincs Tailscale-cím)…")
            if self.sampler.stop_ev.wait(5):
                return
        self.addr = addr
        self.httpd = ThreadingHTTPServer((addr, int(c["port"])), Handler)
        self.httpd.app = self
        self.httpd.daemon_threads = True
        t = c["tls"]
        if t.get("cert") and t.get("key"):
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            ctx.load_cert_chain(t["cert"], t["key"])
            self.httpd.socket = ctx.wrap_socket(self.httpd.socket, server_side=True)
        self.sampler.start()
        threading.Thread(target=self.background, daemon=True, name="background").start()
        self.httpd.serve_forever(poll_interval=0.5)

    def background(self):
        """Scheduled speed test and the optional CSV data log."""
        last_speed = last_log = time.time()
        last_upd, self.notified = 0.0, None
        while not self.sampler.stop_ev.wait(5):
            h = float(self.cfg["speedtest_every_hours"] or 0)
            if h > 0 and time.time() - last_speed >= h * 3600:
                last_speed = time.time(); self.sampler.start_speedtest()
            if time.time() - last_upd >= 3 * 3600:
                last_upd = time.time()
                info = update_check(self.cfg)
                if info and info["version"] != self.notified:
                    self.notified = info["version"]
                    log(f"Új verzió érhető el: {info['version']} (most: {__version__}) – {info['page']}  (frissítés: kheta-server update)")
            d = self.cfg["datalog"]
            if d["enabled"] and time.time() - last_log >= max(5, int(d["every_seconds"])):
                last_log = time.time(); self.write_datalog()

    def write_datalog(self):
        s = self.sampler.get()
        if not s.get("cpu"):
            return
        folder = logs_dir(self.cfg)
        day = time.strftime("%Y-%m-%d")
        path = os.path.join(folder, f"metrics-{day}.csv")
        new = not os.path.exists(path)
        disks = ";".join(f"{d['mount']}={d['percent']}" for d in s["disks"])
        temps = [t["value"] for t in s["sensors"]["temps"]]
        with open(path, "a", encoding="utf-8") as f:
            if new:
                f.write("time,cpu_percent,ram_percent,swap_percent,load1,rx_bytes_s,tx_bytes_s,max_temp_c,disks_percent,alerts\n")
            ld = s["cpu"]["load"][0] if s["cpu"]["load"] else ""
            f.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")},{s["cpu"]["percent"]},{s["memory"]["percent"]},{s["memory"]["swap_percent"]},'
                    f'{ld},{s["network"]["rx_rate"]:.0f},{s["network"]["tx_rate"]:.0f},{max(temps) if temps else ""},"{disks}",{len(s["alerts"])}\n')
        keep = int(self.cfg["datalog"]["keep_days"])
        for fn in os.listdir(folder):
            fp = os.path.join(folder, fn)
            if fn.startswith("metrics-") and time.time() - os.path.getmtime(fp) > keep * 86400:
                try:
                    os.remove(fp)
                except OSError:
                    pass

    def shutdown(self):
        self.sampler.stop()
        if self.httpd:
            threading.Thread(target=self.httpd.shutdown, daemon=True).start()


# A single page that shows every machine of the fleet in a browser (phone included). The key is typed once and kept
# only in this browser tab (sessionStorage); the page itself contains no data.
DASHBOARD_HTML = """<!doctype html><html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kheta Server</title><style>
:root{color-scheme:dark}body{margin:0;font:14px/1.4 system-ui,Segoe UI,sans-serif;background:#0e0d14;color:#e8e6f2}
header{display:flex;gap:12px;align-items:center;padding:12px 18px;background:#15141d;border-bottom:1px solid #2a2739}
h1{font-size:17px;margin:0;flex:1}h1 b{color:#8b5cff}input,button{font:inherit;padding:6px 10px;border-radius:8px;border:1px solid #2a2739;background:#1d1b2a;color:inherit}
button{cursor:pointer;background:#8b5cff;border:0}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:14px;padding:16px}
.card{background:#15141d;border:1px solid #2a2739;border-radius:14px;padding:14px}.card h2{margin:0 0 2px;font-size:16px}
.sub{color:#8e8aa6;font-size:12px;margin-bottom:10px}.row{display:flex;align-items:center;gap:8px;margin:5px 0}.row span:first-child{width:74px;color:#a9a5c0}
.bar{flex:1;height:8px;border-radius:5px;background:#252336;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,#8b5cff,#00d4ff)}
.bar i.w{background:#ffd166}.bar i.b{background:#ff5c7a}.val{width:64px;text-align:right}.bad{color:#ff5c7a}.ok{color:#5cf0a0}
.alert{background:#2a1520;border:1px solid #5a2236;border-radius:8px;padding:5px 8px;margin:4px 0;font-size:12px}small{color:#8e8aa6}
</style></head><body><header><h1><b>Kheta</b> Server</h1><input id="k" type="password" placeholder="API-kulcs" size="30"><button onclick="go()">Mutasd</button></header>
<main id="m"></main><script>
const $=s=>document.querySelector(s);let key=sessionStorage.getItem('k')||'';$('#k').value=key;
function go(){key=$('#k').value.trim();sessionStorage.setItem('k',key);load()}
const hb=n=>{n=+n||0;const u=['B','KB','MB','GB','TB'];let i=0;while(n>=1024&&i<4){n/=1024;i++}return n.toFixed(i?1:0)+' '+u[i]};
const cls=v=>v>=90?'b':v>=75?'w':'';const bar=(l,v,t)=>`<div class="row"><span>${l}</span><div class="bar"><i class="${cls(v)}" style="width:${Math.min(100,v)}%"></i></div><span class="val">${t||v.toFixed(0)+'%'}</span></div>`;
const up=s=>{s=Math.floor(s);const d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);return (d?d+' nap ':'')+h+' ó '+m+' p'};
function card(f){if(!f.ok)return `<div class="card"><h2>${f.name}</h2><div class="sub bad">${f.error}</div></div>`;const s=f.status,c=s.cpu,m=s.memory;
let h=`<div class="card"><h2>${s.machine.name}</h2><div class="sub">${s.machine.os} · üzemidő ${up(s.machine.uptime)}</div>`;
for(const a of s.alerts)h+=`<div class="alert">⚠ ${a.message}</div>`;
h+=bar('CPU',c.percent)+bar('Memória',m.percent,hb(m.used)+'/'+hb(m.total));
for(const d of s.disks.slice(0,4))h+=bar(d.mount.length>9?'…'+d.mount.slice(-8):d.mount,d.percent);
h+=`<div class="row"><span>Hálózat</span><span>↓ ${hb(s.network.rx_rate)}/s &nbsp; ↑ ${hb(s.network.tx_rate)}/s</span></div>`;
if(c.load)h+=`<div class="row"><span>Load</span><span>${c.load.map(x=>x.toFixed(2)).join(' · ')}</span></div>`;
const t=s.sensors.temps.map(x=>x.value);if(t.length)h+=`<div class="row"><span>Hőm.</span><span>${Math.max(...t).toFixed(0)} °C</span></div>`;
for(const v of s.services)h+=`<div class="row"><span>${v.name}</span><span class="${v.ok?'ok':'bad'}">${v.state}</span></div>`;
if(s.updates)h+=`<div class="row"><span>Frissítés</span><span>${s.updates.count} várakozik</span></div>`;
const sp=s.speedtest.last;if(sp&&sp.state=='ok')h+=`<div class="row"><span>Speedtest</span><span>↓ ${sp.download.toFixed(0)} ↑ ${sp.upload.toFixed(0)} Mbit/s · ${sp.ping.toFixed(0)} ms</span></div>`;
return h+`<small>${s.machine.product} ${s.machine.version}</small></div>`}
async function load(){if(!key)return;try{const r=await fetch('/api/v1/fleet',{headers:{Authorization:'Bearer '+key}});
if(r.status==401){$('#m').innerHTML='<div class="card bad">Rossz API-kulcs.</div>';return}
const j=await r.json();$('#m').innerHTML=j.map(card).join('')}catch(e){$('#m').innerHTML='<div class="card bad">Nem érem el a szervert.</div>'}}
load();setInterval(load,4000);</script></body></html>
"""


# ==============================================================================
# Kheta Server: terminal view
# ==============================================================================
import shutil

RESET, BOLD, DIM = "\x1b[0m", "\x1b[1m", "\x1b[2m"
RED, GREEN, YELLOW, BLUE, MAGENTA, CYAN, GREY = ("\x1b[38;5;%dm" % n for n in (203, 84, 221, 75, 141, 51, 245))
USE_COLOR = True


def paint(text, *codes):
    return ("".join(codes) + str(text) + RESET) if USE_COLOR and codes else str(text)


def enable_vt():
    """ANSI colours / cursor control on the Windows console; plain output when it is not available."""
    global USE_COLOR
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, OSError, ValueError):
        pass
    if not sys.stdout.isatty() or os.environ.get("NO_COLOR"):
        USE_COLOR = False
        return False
    if IS_WIN:
        try:
            import ctypes
            k = ctypes.windll.kernel32
            h = k.GetStdHandle(-11)
            mode = ctypes.c_ulong()
            if not k.GetConsoleMode(h, ctypes.byref(mode)) or not k.SetConsoleMode(h, mode.value | 0x0004):
                USE_COLOR = False
                return False
        except Exception:  # noqa: BLE001
            USE_COLOR = False
            return False
    return True


def hb(n, digits=1):
    n = float(n or 0)
    for u in ("B", "KB", "MB", "GB", "TB", "PB"):
        if n < 1024 or u == "PB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.{digits}f} {u}"
        n /= 1024


def hrate(n):
    return hb(n) + "/s"


def hup(sec):
    sec = int(sec)
    d, h, m = sec // 86400, sec % 86400 // 3600, sec % 3600 // 60
    return (f"{d} nap " if d else "") + f"{h} ó {m} p"


def level(p, warn=75, bad=90):
    return RED if p >= bad else YELLOW if p >= warn else GREEN


def bar(p, width=20, warn=75, bad=90):
    p = max(0.0, min(100.0, float(p)))
    full = int(round(p / 100 * width))
    return paint("█" * full, level(p, warn, bad)) + paint("░" * (width - full), GREY)


def spark(values, width):
    blocks = " ▁▂▃▄▅▆▇█"
    vals = list(values)[-width:]
    return "".join(blocks[min(8, int(max(0.0, min(100.0, v)) / 100 * 8 + 0.5))] for v in vals)


def vlen(s):
    return len(re.sub(r"\x1b\[[0-9;]*m", "", s))


def pad(s, w):
    return s + " " * max(0, w - vlen(s))


def clip(s, w):
    """Cut a coloured line to w visible characters."""
    out, vis, i = [], 0, 0
    while i < len(s) and vis < w:
        m = re.match(r"\x1b\[[0-9;]*m", s[i:])
        if m:
            out.append(m.group(0)); i += len(m.group(0)); continue
        out.append(s[i]); vis += 1; i += 1
    return "".join(out) + (RESET if USE_COLOR else "")


def render_machine(s, width=100, selected_name=None):
    """Lines describing one machine snapshot."""
    L = []
    m, c, mem = s["machine"], s["cpu"], s["memory"]
    L.append(paint(m["name"], BOLD, MAGENTA) + paint(f"   {m['os']} · {m['kernel']} · {m['arch']}", GREY))
    ips = ", ".join(a["address"] for a in s["network"].get("addresses", [])[:3])
    L.append(paint(f"üzemidő {hup(m['uptime'])} · {c['cores']} szál · {c['model'] or ''}" + (f" · {ips}" if ips else ""), GREY))
    bw = max(10, min(40, width - 46))
    L.append(f"{'Processzor':<13}{bar(c['percent'], bw)} {c['percent']:5.1f}%" + (f"   {c['freq'] / 1000:.2f} GHz" if c.get("freq") else ""))
    L.append(f"{'Memória':<13}{bar(mem['percent'], bw)} {mem['percent']:5.1f}%   {hb(mem['used'])} / {hb(mem['total'])}")
    if mem["swap_total"]:
        L.append(f"{'Swap':<13}{bar(mem['swap_percent'], bw, 50, 80)} {mem['swap_percent']:5.1f}%   {hb(mem['swap_used'])} / {hb(mem['swap_total'])}")
    if c.get("load"):
        L.append(f"{'Load':<13}{c['load'][0]:.2f}  {c['load'][1]:.2f}  {c['load'][2]:.2f}" + paint("   (1 / 5 / 15 perc)", GREY))
    for d in s["disks"][:6]:
        extra = f"   inode {d['inodes_percent']:.0f}%" if d.get("inodes_percent", 0) >= 70 else ""
        L.append(f"{(d['mount'] if len(d['mount']) < 11 else '…' + d['mount'][-9:]):<13}{bar(d['percent'], bw)} {d['percent']:5.1f}%   "
                 f"{hb(d['used'])} / {hb(d['total'])}{extra}")
    n, io = s["network"], s["disk_io"]
    L.append(f"{'Hálózat':<13}↓ {hrate(n['rx_rate']):<12} ↑ {hrate(n['tx_rate']):<12}" +
             paint(f"  kapcsolat: {n['connections'] if n['connections'] is not None else '?'}  hiba: {n['errors']}", GREY))
    L.append(f"{'Lemez I/O':<13}olvasás {hrate(io['read_rate']):<12} írás {hrate(io['write_rate'])}")
    temps = s["sensors"]["temps"]
    if temps:
        hot = sorted(temps, key=lambda x: -x["value"])[:4]
        L.append(f"{'Hőmérs.':<13}" + "   ".join(paint(f"{t['value']:.0f}°C", level(t["value"], 70, 85)) + paint(f" {t['name'][:22]}", GREY) for t in hot))
    if s["sensors"]["fans"]:
        L.append(f"{'Ventilátor':<13}" + "   ".join(f"{f['rpm']} RPM" for f in s["sensors"]["fans"][:5]))
    for g in s["gpus"]:
        L.append(f"{'Videókártya':<13}{g['name']}  {g['load'] if g['load'] is not None else '?'}%  "
                 f"{hb(g['mem_used'])}/{hb(g['mem_total'])}  {g['temp'] if g['temp'] is not None else '?'}°C")
    if s["services"]:
        L.append(f"{'Szolgáltatás':<13}" + "   ".join(paint("● ", GREEN if v["ok"] else RED) + v["name"] + ("" if v["ok"] else paint(f" ({v['state']})", RED))
                                                   for v in s["services"]))
    if s.get("failed_units"):
        L.append(f"{'Hibás egység':<13}" + paint(", ".join(s["failed_units"][:6]), RED))
    dk = s.get("docker")
    if dk:
        L.append(f"{'Docker':<13}{dk['running']} fut / {dk['total']} összesen" + (paint("   gond: " + ", ".join(dk["unhealthy"][:4]), RED) if dk["unhealthy"] else ""))
    up = s.get("updates")
    if up:
        L.append(f"{'Frissítés':<13}" + (paint(f"{up['count']} csomag vár", YELLOW if up["count"] else GREEN) + (paint(f" ({up['security']} biztonsági)", RED) if up["security"] else "")))
    if m.get("users"):
        L.append(f"{'Belépve':<13}" + ", ".join(f"{u['name']}@{u['terminal'] or '-'}" + (f" ({u['host']})" if u["host"] else "") for u in m["users"][:5]))
    ports = s.get("ports") or []
    if ports:
        L.append(f"{'Nyitott port':<13}" + "  ".join(f"{p['port']}" + (paint(f"/{p['process']}", GREY) if p["process"] else "") for p in ports[:14]))
    sp = s.get("speedtest") or {}
    if sp.get("state") == "running":
        L.append(f"{'Speedtest':<13}" + paint(f"fut… ({sp.get('step', '')})", YELLOW))
    elif sp.get("last"):
        r = sp["last"]
        if r.get("state") == "ok":
            ago = hup(time.time() - r["time"]) if r.get("time") else ""
            L.append(f"{'Speedtest':<13}↓ {r['download']:.0f}  ↑ {r['upload']:.0f} Mbit/s   ping {r['ping']:.0f} ms   jitter {r['jitter']:.1f}   "
                     f"veszteség {r['loss']:.0f}%" + paint(f"   ({ago} ezelőtt)", GREY))
        else:
            L.append(f"{'Speedtest':<13}" + paint("hiba: " + str(r.get("error")), RED))
    pr = s.get("processes") or {}
    if pr.get("cpu"):
        L.append("")
        half = max(30, (width - 4) // 2)
        left = [paint("Legtöbb CPU", BOLD)] + [f"{p['name'][:18]:<18} {p['cpu']:5.1f}%  pid {p['pid']}" for p in pr["cpu"][:5]]
        right = [paint("Legtöbb memória", BOLD)] + [f"{p['name'][:18]:<18} {hb(p['rss']):>9}  pid {p['pid']}" for p in pr["mem"][:5]]
        for a, b in zip(left, right):
            L.append(pad(a, half) + b)
        L.append(paint(f"{pr['count']} folyamat", GREY))
    if s.get("alerts"):
        L.append("")
        for a in s["alerts"]:
            L.append(paint("⚠ " + a["message"], RED, BOLD))
    return L


def render_summary(rows, sel, width):
    """One line per machine."""
    head = f"{'':2}{'Gép':<20}{'CPU':>6}{'RAM':>7}{'Lemez':>7}{'↓/↑':>24}  {'Load':>6}{'Hőm.':>6}  Riasztás"
    L = [paint(head, BOLD, GREY)]
    for i, r in enumerate(rows):
        mark = paint("▶ ", MAGENTA, BOLD) if i == sel else "  "
        if not r["ok"]:
            L.append(mark + paint(f"{r['name'][:19]:<20}", RED) + paint("nem elérhető: " + r.get("error", ""), RED)); continue
        s = r["status"]
        if not s.get("cpu"):
            L.append(mark + f"{r['name'][:19]:<20}" + paint("mérés indul…", GREY)); continue
        disk = max([d["percent"] for d in s["disks"]] or [0])
        temps = [t["value"] for t in s["sensors"]["temps"]]
        ld = s["cpu"]["load"][0] if s["cpu"].get("load") else None
        nrate = f"{hrate(s['network']['rx_rate'])} / {hrate(s['network']['tx_rate'])}"
        na = len(s["alerts"])
        L.append(mark + paint(f"{r['name'][:19]:<20}", BOLD) + paint(f"{s['cpu']['percent']:5.0f}%", level(s["cpu"]["percent"])) +
                 paint(f"{s['memory']['percent']:6.0f}%", level(s["memory"]["percent"])) + paint(f"{disk:6.0f}%", level(disk)) +
                 f"{nrate:>24}  " + (f"{ld:6.2f}" if ld is not None else f"{'-':>6}") +
                 (paint(f"{max(temps):5.0f}°", level(max(temps), 70, 85)) if temps else f"{'-':>6}") + "  " +
                 (paint(f"⚠ {na}", RED, BOLD) if na else paint("rendben", GREEN)))
    return L


def read_key(timeout):
    """Next key press (str) or None after `timeout` seconds. Arrow keys come back as 'left' / 'right' / 'up' / 'down'."""
    if IS_WIN:
        import msvcrt
        end = time.time() + timeout
        while time.time() < end:
            if msvcrt.kbhit():
                ch = msvcrt.getwch()
                if ch in ("\x00", "\xe0"):
                    return {"K": "left", "M": "right", "H": "up", "P": "down"}.get(msvcrt.getwch())
                return {"\t": "tab", "\x03": "q"}.get(ch, ch)
            time.sleep(0.03)
        return None
    import select
    r, _, _ = select.select([sys.stdin], [], [], timeout)
    if not r:
        return None
    ch = os.read(sys.stdin.fileno(), 8).decode("utf-8", "ignore")
    if ch.startswith("\x1b["):
        return {"D": "left", "C": "right", "A": "up", "B": "down"}.get(ch[2:3])
    return {"\t": "tab", "\x03": "q"}.get(ch[:1], ch[:1])


def cmd_watch(cfg, args):
    enable_vt()
    app = App(cfg)
    app.sampler.every = 2.0
    app.sampler.start()
    state = {"rows": [], "stop": False}

    def poll():
        while not state["stop"]:
            try:
                state["rows"] = app.fleet.all(max_age=0)
            except Exception:  # noqa: BLE001
                pass
            time.sleep(1.5)
    threading.Thread(target=poll, daemon=True).start()
    if not sys.stdout.isatty():
        time.sleep(2.5)
        for r in app.fleet.all(0):
            print("\n".join(render_machine(r["status"], 100)) if r["ok"] else f"{r['name']}: {r['error']}"); print()
        app.sampler.stop(); return 0
    sel, note, note_until = 0, "", 0
    old = None
    if not IS_WIN:
        import termios
        import tty
        old = termios.tcgetattr(sys.stdin.fileno()); tty.setcbreak(sys.stdin.fileno())
    sys.stdout.write("\x1b[?1049h\x1b[?25l"); sys.stdout.flush()
    try:
        while True:
            rows = state["rows"] or [{"name": cfg.machine_name(), "ok": True, "status": app.sampler.get()}]
            sel = max(0, min(sel, len(rows) - 1))
            w, h = shutil.get_terminal_size((100, 30))
            lines = [paint(f" Kheta Server {__version__}", BOLD, MAGENTA) + paint("   ←/→ gép · s speedtest a kijelölt gépen · r frissít · q kilép", GREY), ""]
            lines += render_summary(rows, sel, w)
            lines.append("")
            r = rows[sel]
            if r["ok"] and r["status"].get("cpu"):
                lines += render_machine(r["status"], w)
            if note and time.time() < note_until:
                lines += ["", paint(note, YELLOW)]
            out = "\x1b[H" + "\n".join(pad(clip(ln, w - 1), w - 1) for ln in lines[:h - 1]) + "\x1b[J"
            sys.stdout.write(out); sys.stdout.flush()
            k = read_key(1.0)
            if k in ("q", "Q"):
                break
            if k in ("right", "tab", "d"):
                sel = (sel + 1) % len(rows)
            elif k in ("left", "a"):
                sel = (sel - 1) % len(rows)
            elif k and k.isdigit() and 1 <= int(k) <= len(rows):
                sel = int(k) - 1
            elif k in ("s", "S"):
                try:
                    if r.get("local"):
                        note = "Speedtest indul ezen a gépen." if app.sampler.start_speedtest() else "Már fut egy mérés."
                    else:
                        peer = next(p for p in cfg["peers"] if p["name"] == r["name"])
                        peer_request(peer, API + "/speedtest", "POST"); note = f"Speedtest kérve: {r['name']}"
                except (RuntimeError, StopIteration) as e:
                    note = f"Nem sikerült: {e}"
                note_until = time.time() + 4
            elif k in ("r", "R"):
                app.fleet.cache.clear()
    finally:
        state["stop"] = True
        sys.stdout.write("\x1b[?25h\x1b[?1049l"); sys.stdout.flush()
        if old is not None:
            import termios
            termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old)
        app.sampler.stop()
    return 0


# ==============================================================================
# Kheta Server: commands
# ==============================================================================
def die(msg, code=1):
    print(paint(msg, RED), file=sys.stderr)
    return code


def ensure_key(cfg):
    if not cfg["keys"]:
        return add_key(cfg, "main")
    return None


def cmd_init(cfg, a):
    changed = False
    if a.name is not None:
        cfg.data["name"] = a.name; changed = True
    if a.port:
        cfg.data["port"] = a.port; changed = True
    if a.host:
        cfg.data["host"] = a.host; changed = True
    elif not os.path.exists(cfg.path):
        # first set-up: expose nothing, unless Tailscale is here - then listen on it only (the safest way to reach other machines)
        cfg.data["host"] = "tailscale" if tailscale_ip() else "127.0.0.1"; changed = True
    k = ensure_key(cfg)
    if k or changed or not os.path.exists(cfg.path):
        cfg.save()
    print(f"Beállításfájl: {cfg.path}")
    print(f"Gép neve: {cfg.machine_name()} · figyel: {describe_listen(cfg)}")
    if cfg["host"] == "127.0.0.1":
        print("Jelenleg semmi nem érhető el kívülről. Más gépek általi eléréshez: kheta-server expose tailscale")
    if k:
        print("\nÚj API-kulcs (ezzel kapcsolhatod ide a többi gépet; most látod egyben, de később is megkapod: kheta-server key show):")
        print("  " + paint(k["key"], BOLD, GREEN))
    return 0


def describe_listen(cfg):
    h = cfg["host"]
    if h == "tailscale":
        ip = tailscale_ip()
        return f"csak a Tailscale-hálózaton ({ip or 'a Tailscale még nem fut'}):{cfg['port']}"
    if h in ("127.0.0.1", "localhost", "::1"):
        return f"csak ezen a gépen ({h}:{cfg['port']}) – kívülről nem érhető el"
    return f"{h}:{cfg['port']} (minden hálózaton – nem ajánlott)"


def cmd_expose(cfg, a):
    enable_vt()
    if a.mode:
        if a.mode == "tailscale":
            if not tailscale_ip():
                print(paint("Figyelem: ezen a gépen most nem találok Tailscale-címet; a szerver addig vár, amíg a Tailscale elindul.", YELLOW))
            cfg.data["host"] = "tailscale"
        elif a.mode == "local":
            cfg.data["host"] = "127.0.0.1"
        else:
            cfg.data["host"] = "0.0.0.0"
            print(paint("Figyelem: így a port minden hálózaton nyitva van, az adatok titkosítatlanul (http) utaznak. Csak zárt hálózaton használd.", YELLOW))
        cfg.save()
        print("Mentve. A futó szerver újraindítása kell, hogy életbe lépjen (Linux: sudo systemctl restart kheta-server).")
    print("Most: " + describe_listen(cfg))
    return 0


def snapshot_once(cfg):
    s = Sampler(cfg)
    s.collect(); time.sleep(1.2)
    s.slow.pop("procs", None)
    snap = s.collect()
    snap["alerts"], snap["speedtest"] = [], {"state": "idle", "last": None}
    return snap


def cmd_status(cfg, a):
    enable_vt()
    snap = snapshot_once(cfg)
    if a.json:
        print(json.dumps(snap, indent=2, ensure_ascii=False)); return 0
    print("\n".join(render_machine(snap, shutil.get_terminal_size((100, 30)).columns)))
    info = update_check(cfg)
    if info:
        print(update_line(info))
    return 0


def cmd_run(cfg, a):
    global _LOG_FILE
    enable_vt()
    k = ensure_key(cfg)
    if k:
        cfg.save()
        log(f"Első indítás: létrehoztam a(z) 'main' API-kulcsot: {k['key']}")
    try:
        _LOG_FILE = os.path.join(logs_dir(cfg), "server.log")
        open(_LOG_FILE, "a").close()
    except OSError:
        _LOG_FILE = None
    app = App(cfg)

    def stop(*_):
        log("Leállítás…")
        app.shutdown()
    signal.signal(signal.SIGINT, stop)
    try:
        signal.signal(signal.SIGTERM, stop)
    except (ValueError, OSError, AttributeError):
        pass
    scheme = "https" if cfg["tls"].get("cert") else "http"
    log(f"{PRODUCT} {__version__} indul ({scheme}): {describe_listen(cfg)}  gép: {cfg.machine_name()}  config: {cfg.path}")
    if cfg["host"] not in ("127.0.0.1", "localhost", "::1", "tailscale") and scheme == "http":
        log("Figyelem: a port minden hálózaton nyitva van és titkosítatlan (http). Biztonságosabb: kheta-server expose tailscale")
    try:
        app.serve()
    except OSError as e:
        return die(f"Nem indul a szerver: {e}")
    return 0


def cmd_speedtest(cfg, a):
    enable_vt()
    if a.peer:
        peer = next((p for p in cfg["peers"] if p["name"] == a.peer), None)
        if not peer:
            return die(f"Nincs ilyen gép: {a.peer}")
        try:
            r = peer_request(peer, API + "/speedtest", "POST")
            print(f"{a.peer}: " + ("mérés elindítva" if r.get("started") else "már fut egy mérés"))
            end = time.time() + 120
            while time.time() < end:
                time.sleep(3)
                st = peer_request(peer, API + "/speedtest")
                if st["state"] != "running":
                    return print_speed(st.get("last"))
        except RuntimeError as e:
            return die(str(e))
        return die("A mérés nem fejeződött be időben.")
    print("Mérés ezen a gépen (kb. 30 másodperc)…")
    s = Sampler(cfg)
    s.start_speedtest()
    while s.speed["state"] == "running":
        time.sleep(0.5)
    return print_speed(s.speed.get("last"))


def print_speed(r):
    if not r or r.get("state") != "ok":
        return die("Hiba: " + str((r or {}).get("error", "nincs eredmény")))
    print(f"Letöltés  {r['download']:.1f} Mbit/s\nFeltöltés {r['upload']:.1f} Mbit/s\nPing      {r['ping']:.1f} ms · jitter {r['jitter']:.1f} ms · veszteség {r['loss']:.0f}%")
    if r.get("bloat_ms") is not None:
        print(f"Terhelés alatti késleltetés-növekedés: {r['bloat_ms']:.0f} ms (bufferbloat osztály: {r.get('bloat_grade', '?')})")
    return 0


def norm_url(u):
    u = u.strip().rstrip("/")
    if "://" not in u:
        u = "http://" + u
    host = u.split("://", 1)[1]
    if ":" not in host.split("/")[0].replace("[", "").replace("]", "").rsplit("@", 1)[-1] or host.endswith("]"):
        u += f":{DEFAULT_PORT}"
    return u


def cmd_peers(cfg, a):
    enable_vt()
    if a.action == "add":
        if not (a.name and a.url and a.key):
            return die("Használat: kheta-server peers add <név> <cím> <api-kulcs>")
        if any(p["name"] == a.name for p in cfg["peers"]):
            return die(f"Már van '{a.name}' nevű gép.")
        peer = {"name": a.name, "url": norm_url(a.url), "key": a.key}
        if a.insecure:
            peer["insecure"] = True
        if not a.no_check:
            try:
                h = peer_request(peer, API + "/hello", timeout=6)
                print(f"Kapcsolódva: {h['name']} ({h['product']} {h['version']}) a(z) '{h['key']}' kulccsal.")
            except RuntimeError as e:
                return die(f"Nem sikerült kapcsolódni: {e}  (ha mégis hozzá akarod adni: --no-check)")
        cfg.data["peers"].append(peer); cfg.save()
        print(f"Hozzáadva: {a.name} → {peer['url']}")
    elif a.action == "remove":
        n = len(cfg["peers"])
        cfg.data["peers"] = [p for p in cfg["peers"] if p["name"] != a.name]
        if len(cfg["peers"]) == n:
            return die(f"Nincs ilyen gép: {a.name}")
        cfg.save(); print("Törölve.")
    else:
        if not cfg["peers"]:
            print("Nincs hozzáadott gép. Hozzáadás: kheta-server peers add <név> <cím> <api-kulcs>"); return 0
        for p in cfg["peers"]:
            try:
                h = peer_request(p, API + "/hello", timeout=5)
                print(f"{paint('●', GREEN)} {p['name']:<20} {p['url']:<32} {h['name']} · {h['product']} {h['version']}")
            except RuntimeError as e:
                print(f"{paint('●', RED)} {p['name']:<20} {p['url']:<32} {paint(str(e), RED)}")
    return 0


def cmd_key(cfg, a):
    enable_vt()
    if a.action == "add":
        if not a.name:
            return die("Használat: kheta-server key add <név>")
        try:
            k = add_key(cfg, a.name)
        except ValueError as e:
            return die(str(e))
        print(f"Új kulcs '{k['name']}':\n  " + paint(k["key"], BOLD, GREEN))
    elif a.action == "remove":
        if len(cfg["keys"]) <= 1:
            return die("Az utolsó kulcsot nem lehet törölni (különben nem érné el senki).")
        n = len(cfg["keys"])
        cfg.data["keys"] = [k for k in cfg["keys"] if k["name"] != a.name]
        if len(cfg["keys"]) == n:
            return die(f"Nincs ilyen kulcs: {a.name}")
        cfg.save(); print("Törölve – ezzel a kulccsal már nem lehet belépni.")
    elif a.action == "new":                       # replace a key (same name, new value)
        name = a.name or "main"
        for k in cfg["keys"]:
            if k["name"] == name:
                k["key"] = new_key(); k["created"] = int(time.time()); cfg.save()
                print(f"A(z) '{name}' kulcs cseréje megtörtént (a régi már nem érvényes):\n  " + paint(k["key"], BOLD, GREEN)); return 0
        return die(f"Nincs ilyen kulcs: {name}")
    elif a.action == "show":
        for k in cfg["keys"]:
            if not a.name or k["name"] == a.name:
                print(f"{k['name']}: {paint(k['key'], BOLD, GREEN)}")
    else:
        for k in cfg["keys"]:
            print(f"{k['name']:<16} {k['key'][:8]}…  létrehozva: {time.strftime('%Y-%m-%d', time.localtime(k['created']))}")
        if not cfg["keys"]:
            print("Nincs kulcs. Létrehozás: kheta-server init")
    return 0


def _coerce(old, text):
    if isinstance(old, bool):
        return text.lower() in ("1", "true", "yes", "igen", "on")
    if isinstance(old, int):
        return int(text)
    if isinstance(old, float):
        return float(text)
    if isinstance(old, list):
        return [x.strip() for x in text.split(",") if x.strip()]
    return text


def cmd_config(cfg, a):
    if a.action == "set":
        if not a.name or a.value is None:
            return die("Használat: kheta-server config set <kulcs> <érték>   (pl. port 9000, alerts.cpu 95, services nginx,sshd)")
        d, parts = cfg.data, a.name.split(".")
        for p in parts[:-1]:
            if not isinstance(d.get(p), dict):
                return die(f"Ismeretlen beállítás: {a.name}")
            d = d[p]
        if parts[-1] not in d or parts[-1] in ("keys", "peers"):
            return die(f"Ismeretlen vagy külön paranccsal kezelt beállítás: {a.name}")
        try:
            d[parts[-1]] = _coerce(d[parts[-1]], a.value)
        except ValueError:
            return die("Érvénytelen érték.")
        cfg.save(); print("Mentve. Ha fut a szerver, indítsd újra, hogy életbe lépjen.")
    else:
        shown = json.loads(json.dumps(cfg.data))
        for k in shown["keys"]:
            k["key"] = k["key"][:8] + "…"
        for p in shown["peers"]:
            p["key"] = p["key"][:8] + "…"
        print(f"# {cfg.path}\n" + json.dumps(shown, indent=2, ensure_ascii=False))
    return 0


def _self_command():
    """How to start this program again (the installed exe, or python + this script)."""
    if getattr(sys, "frozen", False):
        return [sys.executable]
    return [sys.executable, os.path.abspath(__file__)]


def cmd_service(cfg, a):
    cmd = _self_command() + ["run", "--config", cfg.path]
    if IS_WIN:
        tn = "Kheta Server"
        if a.action == "install":
            cl = subprocess.list2cmdline(cmd)
            r = subprocess.run(["schtasks", "/Create", "/TN", tn, "/SC", "ONSTART", "/RU", "SYSTEM", "/RL", "HIGHEST", "/F", "/TR", cl],
                               capture_output=True, text=True, errors="replace")
            if r.returncode:
                return die("A feladat létrehozásához rendszergazdai (Futtatás rendszergazdaként) terminál kell.\n" + r.stderr.strip())
            subprocess.run(["netsh", "advfirewall", "firewall", "delete", "rule", f"name={tn}"], capture_output=True)
            if a.firewall:
                rule = ["netsh", "advfirewall", "firewall", "add", "rule", f"name={tn}", "dir=in", "action=allow", "protocol=TCP",
                        f"localport={cfg['port']}"]
                if cfg["host"] == "tailscale":
                    rule.append("remoteip=100.64.0.0/10")      # only machines of the Tailscale network may even try
                subprocess.run(rule, capture_output=True)
            subprocess.run(["schtasks", "/Run", "/TN", tn], capture_output=True)
            print(f"Telepítve: a(z) '{tn}' feladat indításkor és most elindult" + (f"; a(z) {cfg['port']} TCP-port engedélyezve a tűzfalon" + (" (csak Tailscale-címekről)." if cfg["host"] == "tailscale" else ".") if a.firewall else "."))
        elif a.action == "uninstall":
            subprocess.run(["schtasks", "/End", "/TN", tn], capture_output=True)
            subprocess.run(["schtasks", "/Delete", "/TN", tn, "/F"], capture_output=True)
            subprocess.run(["netsh", "advfirewall", "firewall", "delete", "rule", f"name={tn}"], capture_output=True)
            print("Eltávolítva.")
        else:
            r = subprocess.run(["schtasks", "/Query", "/TN", tn], capture_output=True, text=True, errors="replace")
            print("Telepítve." if r.returncode == 0 else "Nincs telepítve.")
        return 0
    unit = "/etc/systemd/system/kheta-server.service"
    if a.action == "install":
        if os.geteuid() != 0:
            return die("A szolgáltatás telepítéséhez root kell (sudo kheta-server service install).")
        with open(unit, "w", encoding="utf-8") as f:
            f.write("[Unit]\nDescription=Kheta Server (monitoring API)\nAfter=network-online.target\nWants=network-online.target\n\n"
                    f"[Service]\nExecStart={' '.join(cmd)}\nRestart=on-failure\nRestartSec=5\n\n[Install]\nWantedBy=multi-user.target\n")
        _cmd(["systemctl", "daemon-reload"], 20)
        r = subprocess.run(["systemctl", "enable", "--now", "kheta-server"], capture_output=True, text=True)
        print("Telepítve és elindítva." if r.returncode == 0 else "Telepítve, de nem indult el: " + r.stderr.strip())
    elif a.action == "uninstall":
        subprocess.run(["systemctl", "disable", "--now", "kheta-server"], capture_output=True)
        try:
            os.remove(unit)
        except OSError:
            pass
        _cmd(["systemctl", "daemon-reload"], 20); print("Eltávolítva.")
    else:
        print(_cmd(["systemctl", "is-active", "kheta-server"], 5).strip() or "ismeretlen")
    return 0


def cmd_fleet(cfg, a):
    enable_vt()
    snap = snapshot_once(cfg)

    class _Local:
        def get(self):
            return snap
    rows = Fleet(cfg, _Local()).all(0)
    print("\n".join(render_summary(rows, -1, shutil.get_terminal_size((100, 30)).columns)))
    return 0


def server_running(cfg):
    """True when something answers /healthz on the configured address (the background service or a foreground 'run')."""
    addr = listen_address(cfg)
    if not addr:
        return False
    try:
        c = (http.client.HTTPSConnection if cfg["tls"].get("cert") else http.client.HTTPConnection)(
            "127.0.0.1" if addr in ("0.0.0.0", "::") else addr, int(cfg["port"]), timeout=1.5, **({"context": ssl._create_unverified_context()} if cfg["tls"].get("cert") else {}))
        c.request("GET", "/healthz"); ok = c.getresponse().status == 200; c.close()
        return ok
    except Exception:
        return False


SHELL_HELP = """Parancsok (a kheta-server után írt szavak ugyanazok, itt csak a szó kell):
  status            ez a gép: grafikonok és adatok újra       (rövid: g, graf)
  fleet             az összes hozzáadott gép egy táblázatban
  watch             élő nézet (q = vissza ide)
  speedtest [--peer gép]    sebességmérés itt vagy másik gépen
  peers [add|remove ...]    gépek hozzáadása / listája
  key [list|add|new|remove|show]   API-kulcsok
  config [show|set kulcs érték]    beállítások
  update            új verzió keresése és telepítése (a program magától is jelzi)
  expose [tailscale|local|lan]     hol érhető el az API
  service [install|uninstall|status]   háttérszolgáltatás
  run               a szerver futtatása ebben az ablakban (Ctrl+C = vissza)
  help | exit"""


REPO = "Khetaforlife/kheta-tool"
_UPD = {"at": 0.0, "info": None}


def _vtuple(text):
    try:
        return tuple(int(x) for x in text.split("-")[0].split("."))
    except ValueError:
        return (0,)


def update_check(cfg, force=False, timeout=6):
    """Newest Kheta Server release on GitHub when it is newer than this one: {'version','page','assets','notes'}, else None.
    The answer is kept for 3 hours; offline or rate-limited = None (it is tried again later)."""
    if not cfg["update_check"] and not force:
        return None
    if not force and time.time() - _UPD["at"] < 3 * 3600:
        return _UPD["info"]
    import urllib.request
    info = None
    try:
        req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/releases?per_page=30",
                                     headers={"User-Agent": f"{PRODUCT}/{__version__}", "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            rels = json.loads(r.read().decode("utf-8"))
        best = None
        for rel in rels:
            tag = rel.get("tag_name", "")
            if rel.get("draft") or rel.get("prerelease") or not tag.startswith("server-v"):
                continue
            if best is None or _vtuple(tag[8:]) > _vtuple(best["tag_name"][8:]):
                best = rel
        if best and _vtuple(best["tag_name"][8:]) > _vtuple(__version__):
            info = {"version": best["tag_name"][8:], "page": best["html_url"], "notes": best.get("body") or "",
                    "assets": [{"name": a["name"], "url": a["browser_download_url"], "sha256": (a.get("digest") or "").split(":", 1)[-1]
                                if (a.get("digest") or "").startswith("sha256:") else None} for a in best.get("assets", [])]}
        _UPD["at"], _UPD["info"] = time.time(), info
    except Exception:  # noqa: BLE001 - offline / rate limit: silently try again later
        _UPD["at"] = time.time() - 3 * 3600 + 600           # retry in 10 minutes
    return info


def update_line(info):
    return paint(f"Új verzió érhető el: {info['version']} (most: {__version__}) – frissítés: kheta-server update", YELLOW, BOLD)


def cmd_update(cfg, a):
    enable_vt()
    info = update_check(cfg, force=True, timeout=10)
    if not info:
        print(f"Naprakész vagy ({__version__}), vagy most nem érem el a GitHubot.")
        return 0
    print(update_line(info))
    print(info["page"])
    pat = "setup" if IS_WIN else (".pkg.tar.zst" if shutil.which("pacman") else ".deb")
    asset = next((x for x in info["assets"] if pat in x["name"].lower()), None)
    if not asset:
        print("Ehhez a rendszerhez nem találtam csomagot a kiadáson; töltsd le a fenti oldalról.")
        return 1
    if not a.yes:
        try:
            if input(f"Letöltöm és telepítem ({asset['name']})? [i/N] ").strip().lower() not in ("i", "igen", "y", "yes"):
                return 0
        except EOFError:
            return 0
    import hashlib
    import tempfile
    import urllib.request
    dest = os.path.join(tempfile.mkdtemp(prefix="kheta-server-update-"), asset["name"])
    req = urllib.request.Request(asset["url"], headers={"User-Agent": f"{PRODUCT}/{__version__}"})
    h = hashlib.sha256()
    with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
        while True:
            chunk = r.read(1 << 16)
            if not chunk:
                break
            h.update(chunk); f.write(chunk)
    if asset["sha256"] and h.hexdigest().lower() != asset["sha256"].lower():
        print(paint("Az ellenőrző összeg nem egyezik, a letöltést eldobtam.", RED)); os.remove(dest); return 1
    print(f"Letöltve: {dest}")
    if IS_WIN:
        print("A telepítő elindul (rendszergazdai jóváhagyás kellhet); a szolgáltatást magától újraindítja.")
        subprocess.Popen([dest, "/VERYSILENT", "/NORESTART", "/SUPPRESSMSGBOXES"])
        return 0
    cmd = ["pacman", "-U", "--noconfirm", dest] if dest.endswith(".zst") else ["apt-get", "install", "-y", dest]
    if hasattr(os, "geteuid") and os.geteuid() != 0:
        print("Telepítés (rendszergazdaként):  sudo " + " ".join(cmd)); return 0
    return subprocess.call(cmd)


def shell_banner(cfg):
    enable_vt()
    snap = snapshot_once(cfg)
    w = shutil.get_terminal_size((100, 30)).columns
    print("\n".join(render_machine(snap, w)))
    up = server_running(cfg)
    print()
    print(f"Szerver: {paint('fut', GREEN) if up else paint('nem fut', YELLOW)} · elérhetőség: {describe_listen(cfg)} · figyelt gépek: {len(cfg['peers'])}")
    info = update_check(cfg)
    if info:
        print(update_line(info))


def cmd_shell(cfg, a=None):
    import shlex
    try:
        import readline  # noqa: F401  (line editing + history where available)
    except ImportError:
        pass
    parser = build_parser()
    shell_banner(cfg)
    print(f"\n{PRODUCT} {__version__} – írd: help (parancsok), status (grafikonok újra), exit")
    while True:
        try:
            line = input(paint("kheta> ", BOLD, GREEN)).strip()
        except (EOFError, KeyboardInterrupt):
            print(); return 0
        if not line:
            continue
        try:
            words = shlex.split(line)
        except ValueError as e:
            print(f"Hibás sor: {e}"); continue
        cmd = words[0].lower()
        if cmd in ("exit", "quit", "q", "kilep", "kilép"):
            return 0
        if cmd in ("help", "?", "sugo", "súgó", "h"):
            print(SHELL_HELP); continue
        if cmd in ("g", "graf", "grafikon", "overview", "attekintes", "áttekintés", "clear", "cls") or (cmd == "status" and len(words) == 1):
            if cmd in ("clear", "cls"):
                sys.stdout.write("\033[2J\033[H")
            shell_banner(cfg); continue
        if cmd in ("fleet", "gepek", "gépek"):
            words = ["fleet"]
        try:
            ns = parser.parse_args(words)
        except SystemExit:
            continue                              # argparse already printed the usage / help
        if ns.cmd == "shell":
            continue
        try:
            fn = COMMANDS[ns.cmd]
            if not hasattr(ns, "json"):
                ns.json = False
            fn(cfg, ns)
        except KeyboardInterrupt:
            print()
        except SystemExit:
            pass
        except PermissionError as e:
            print(f"Nincs jogosultság: {e}")
        except Exception as e:
            print(f"Hiba: {e}")


def build_parser():
    p = argparse.ArgumentParser(prog="kheta-server", description=f"{PRODUCT} {__version__}: szerver-figyelő és API, több gép egy nézetben.")
    p.add_argument("--config", help="beállításfájl útvonala")
    p.add_argument("--version", action="version", version=f"{PRODUCT} {__version__}")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--config", default=argparse.SUPPRESS, help="beállításfájl útvonala")   # also after the command
    sub = p.add_subparsers(dest="cmd")
    sp = sub.add_parser("init", parents=[common], help="beállításfájl és API-kulcs létrehozása")
    sp.add_argument("--name"); sp.add_argument("--port", type=int); sp.add_argument("--host")
    sub.add_parser("run", parents=[common], help="szerver indítása (előtérben)")
    sp = sub.add_parser("update", parents=[common], help="új verzió keresése és telepítése")
    sp.add_argument("-y", "--yes", action="store_true", help="rákérdezés nélkül telepít")
    sub.add_parser("fleet", parents=[common], help="az összes hozzáadott gép egy táblázatban")
    sub.add_parser("shell", parents=[common], help="interaktív parancssor (alapértelmezett, ha csak a kheta-server-t írod)")
    sp = sub.add_parser("expose", parents=[common], help="hol érhető el az API: tailscale (ajánlott) / local / lan")
    sp.add_argument("mode", nargs="?", choices=["tailscale", "local", "lan"])
    sp = sub.add_parser("status", parents=[common], help="ennek a gépnek az állapota egyszer"); sp.add_argument("--json", action="store_true")
    sub.add_parser("watch", parents=[common], help="élő nézet: ez a gép és az összes hozzáadott gép")
    sp = sub.add_parser("speedtest", parents=[common], help="internetsebesség-mérés (ezen vagy másik gépen)"); sp.add_argument("--peer")
    sp = sub.add_parser("peers", parents=[common], help="figyelt gépek"); sp.add_argument("action", nargs="?", default="list", choices=["list", "add", "remove"])
    sp.add_argument("name", nargs="?"); sp.add_argument("url", nargs="?"); sp.add_argument("key", nargs="?")
    sp.add_argument("--no-check", action="store_true"); sp.add_argument("--insecure", action="store_true", help="önaláírt https tanúsítvány elfogadása")
    sp = sub.add_parser("key", parents=[common], help="API-kulcsok"); sp.add_argument("action", nargs="?", default="list", choices=["list", "show", "add", "new", "remove"])
    sp.add_argument("name", nargs="?")
    sp = sub.add_parser("config", parents=[common], help="beállítások"); sp.add_argument("action", nargs="?", default="show", choices=["show", "set"])
    sp.add_argument("name", nargs="?"); sp.add_argument("value", nargs="?")
    sp = sub.add_parser("service", parents=[common], help="automatikus indítás (systemd / Windows feladatütemező)")
    sp.add_argument("action", nargs="?", default="status", choices=["install", "uninstall", "status"])
    sp.add_argument("--firewall", action="store_true", help="Windows: a port engedélyezése a tűzfalon")
    return p


COMMANDS = {"init": cmd_init, "run": cmd_run, "status": cmd_status, "watch": cmd_watch, "speedtest": cmd_speedtest, "peers": cmd_peers,
            "key": cmd_key, "config": cmd_config, "service": cmd_service, "expose": cmd_expose, "shell": cmd_shell, "fleet": cmd_fleet, "update": cmd_update}


def main(argv=None):
    a = build_parser().parse_args(argv)
    enable_vt()                                        # colours only on a real terminal (never into pipes / logs)
    if not a.cmd:
        a.cmd = "shell" if sys.stdout.isatty() and sys.stdin.isatty() else "status"
        a.json = False
    try:
        cfg = Config(config_path(a.config))
    except PermissionError as e:
        return die(f"Nincs jogosultság a beállításfájlhoz ({e}). " + ("Nyiss rendszergazdai terminált (jobb klikk a Start gombon → Terminál (rendszergazda))."
                                                              if IS_WIN else "Futtasd sudo-val (vagy add a felhasználót a kheta-server csoporthoz)."))
    fn = COMMANDS[a.cmd]
    try:
        return fn(cfg, a) or 0
    except KeyboardInterrupt:
        return 130
    except PermissionError as e:
        return die(f"Nincs jogosultság: {e}. Futtasd rendszergazdaként / sudo-val, vagy adj meg saját --config fájlt.")


if __name__ == "__main__":
    sys.exit(main())
