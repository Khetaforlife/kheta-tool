"""OpenRGB bridge: lighting for every brand OpenRGB knows (500+ devices), incl. per-key colours.

Kheta Tool talks to OpenRGB's SDK server (TCP, localhost:6742) with its own small client (protocol v3, the
documented binary "ORGB" protocol), so no OpenRGB code is bundled. OpenRGB itself (GPL-2.0, https://openrgb.org)
is downloaded on request into %LOCALAPPDATA%\\Kheta Tool\\OpenRGB and started hidden as a server.
"""
import os
import socket
import struct
import subprocess
import threading
import time
import zipfile
from dataclasses import dataclass, field

from .. import plat

HOST, PORT = "127.0.0.1", 6742
PROTOCOL = 3
DOWNLOAD_URL = "https://codeberg.org/OpenRGB/OpenRGB/releases/download/release_1.1/OpenRGB_1.1_Windows_64_8e16de2.zip"
DOWNLOAD_SHA256 = "63291726c6fc84eb479ef2ee752e97e1187f6ce9c49fd27eee40ded588a8172a"
HOME = os.path.join(plat.data_dir(), "OpenRGB")

# packet ids
COUNT, DATA, PROTO, NAME, UPDATE_LEDS, UPDATE_ZONE, CUSTOM, UPDATE_MODE = 0, 1, 40, 50, 1050, 1051, 1100, 1101
TYPES = {0: "motherboard", 1: "dram", 2: "gpu", 3: "cooler", 4: "ledstrip", 5: "keyboard", 6: "mouse", 7: "mousemat",
         8: "headset", 9: "headset_stand", 10: "gamepad", 11: "light", 12: "speaker", 13: "virtual", 14: "storage",
         15: "case", 16: "microphone", 17: "accessory", 18: "keypad"}


@dataclass
class Mode:
    name: str
    value: int
    flags: int
    raw: tuple  # remaining fields, re-sent unchanged by set_mode


@dataclass
class Zone:
    name: str
    type: int
    count: int
    matrix: list = None  # rows of LED indexes (0xFFFFFFFF = empty)


@dataclass
class Controller:
    index: int
    type: str
    name: str
    vendor: str
    description: str
    serial: str
    location: str
    modes: list
    active_mode: int
    zones: list
    leds: list  # LED names
    colors: list = field(default_factory=list)

    @property
    def vidpid(self):
        """(vid, pid) from a HID location like 'HID: \\\\?\\hid#vid_145f&pid_030b...', else None."""
        loc = self.location.lower()
        try:
            v = loc.index("vid_"); p = loc.index("pid_")
            return int(loc[v + 4:v + 8], 16), int(loc[p + 4:p + 8], 16)
        except ValueError:
            return None

    @property
    def per_led(self):
        return len(self.leds) > 1

    @property
    def keymap(self):
        """Matrix zone (rows of LED indexes) if the device has one – keyboards with per-key lighting."""
        for z in self.zones:
            if z.matrix:
                return z
        return None


class _Reader:
    def __init__(self, b):
        self.b, self.i = b, 0

    def u(self, fmt):
        v = struct.unpack_from("<" + fmt, self.b, self.i); self.i += struct.calcsize(fmt)
        return v if len(v) > 1 else v[0]

    def s(self):
        n = self.u("H"); v = self.b[self.i:self.i + n]; self.i += n
        return v.rstrip(b"\0").decode("utf-8", "replace")


def _string(s):
    b = s.encode() + b"\0"
    return struct.pack("<H", len(b)) + b


def _colors(cols):
    return struct.pack("<H", len(cols)) + b"".join(struct.pack("<BBBx", *c) for c in cols)


class Client:
    def __init__(self, timeout=2.0):
        self.lock = threading.Lock()
        self.sock = socket.create_connection((HOST, PORT), timeout=timeout)
        self.sock.settimeout(5)
        self._send(PROTO, 0, struct.pack("<I", PROTOCOL))
        self.version = min(PROTOCOL, struct.unpack("<I", self._recv(PROTO))[0])
        self._send(NAME, 0, b"Kheta Tool\0")

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass

    def _send(self, pid, dev, data=b""):
        self.sock.sendall(b"ORGB" + struct.pack("<III", dev, pid, len(data)) + data)

    def _exact(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("OpenRGB closed the connection")
            buf += chunk
        return buf

    def _recv(self, want):
        while True:
            head = self._exact(16)
            _, pid, size = struct.unpack("<III", head[4:])
            body = self._exact(size)
            if pid == want:
                return body  # other packets (e.g. device list updated) are skipped

    def controllers(self):
        with self.lock:
            self._send(COUNT, 0)
            n = struct.unpack("<I", self._recv(COUNT))[0]
            out = []
            for i in range(n):
                self._send(DATA, i, struct.pack("<I", self.version))
                out.append(self._parse(i, self._recv(DATA)))
            return out

    def _parse(self, idx, b):
        r = _Reader(b); r.u("I")
        typ = r.u("i"); name = r.s(); vendor = r.s() if self.version >= 1 else ""
        desc, _ver, serial, loc = r.s(), r.s(), r.s(), r.s()
        nmodes = r.u("H"); active = r.u("i"); modes = []
        for _ in range(nmodes):
            mname = r.s(); value, flags = r.u("iI")
            # v3: speed_min/max, brightness_min/max, colors_min/max, speed, brightness, direction, color_mode
            nums = r.u("I" * 10 if self.version >= 3 else "I" * 7)
            ncol = r.u("H"); cols = [r.u("BBBx") for _ in range(ncol)]
            modes.append(Mode(mname, value, flags, (nums, cols)))
        zones = []
        for _ in range(r.u("H")):
            zname = r.s(); ztype = r.u("i"); _mn, _mx, count = r.u("III"); mlen = r.u("H"); matrix = None
            if mlen:
                h, w = r.u("II"); flat = [r.u("I") for _ in range(h * w)]
                matrix = [flat[y * w:(y + 1) * w] for y in range(h)]
            zones.append(Zone(zname, ztype, count, matrix))
        leds = []
        for _ in range(r.u("H")):
            leds.append(r.s()); r.u("I")
        colors = [r.u("BBBx") for _ in range(r.u("H"))]
        return Controller(idx, TYPES.get(typ, "other"), name, vendor, desc, serial, loc, modes, active, zones, leds,
                          colors)

    def direct(self, idx):
        """Switch to the per-LED ('Direct'/'Custom') mode."""
        with self.lock:
            self._send(CUSTOM, idx)

    def set_mode(self, ctrl, mode_index, color=None, speed=None, brightness=None):
        m = ctrl.modes[mode_index]
        nums, cols = list(m.raw[0]), list(m.raw[1])
        v3 = self.version >= 3
        if speed is not None:
            nums[6 if v3 else 4] = speed
        if brightness is not None and v3:
            nums[7] = brightness
        if color is not None and cols:
            cols = [tuple(color)] * len(cols)
        body = struct.pack("<i", mode_index) + _string(m.name) + struct.pack("<iI", m.value, m.flags)
        body += struct.pack("<" + "I" * len(nums), *nums) + _colors(cols)
        with self.lock:
            self._send(UPDATE_MODE, ctrl.index, struct.pack("<I", len(body) + 4) + body)

    def set_leds(self, idx, colors):
        body = _colors(colors)
        with self.lock:
            self._send(UPDATE_LEDS, idx, struct.pack("<I", len(body) + 4) + body)


# ---------------------------------------------------------------- server management
def exe_path():
    if plat.IS_LINUX:  # the distribution's own package (Arch: openrgb; Debian: the official .deb from openrgb.org)
        return plat.which("openrgb")
    from . import tasks
    for root, _dirs, files in list(os.walk(tasks.addon_path("OpenRGB"))) + list(os.walk(HOME)):
        if "OpenRGB.exe" in files:
            return os.path.join(root, "OpenRGB.exe")
    for p in (os.path.join(os.environ.get("ProgramFiles", ""), "OpenRGB", "OpenRGB.exe"),):
        if os.path.exists(p):
            return p
    return None


def installed():
    return exe_path() is not None


last_running = False  # cached result for the UI thread (a refused localhost connect can take ~2 s on Windows)


def running():
    """Network check - call it on a worker thread only."""
    global last_running
    try:
        socket.create_connection((HOST, PORT), timeout=0.3).close()
        last_running = True
    except OSError:
        last_running = False
    return last_running


_proc = None


def start(wait=20.0):
    """Starts OpenRGB as a hidden SDK server (if not already serving). Returns True when it answers."""
    global _proc
    if running():
        return True
    exe = exe_path()
    if not exe:
        return False
    if plat.IS_LINUX:
        _proc = subprocess.Popen([exe, "--server", "--server-port", str(PORT), "--noautoconnect"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    else:
        si = subprocess.STARTUPINFO(); si.dwFlags |= subprocess.STARTF_USESHOWWINDOW; si.wShowWindow = 0
        _proc = subprocess.Popen([exe, "--server", "--server-port", str(PORT), "--noautoconnect"],
                                 cwd=os.path.dirname(exe), startupinfo=si, creationflags=0x08000000)
    end = time.time() + wait
    while time.time() < end:
        if running():
            return True
        time.sleep(0.3)
    return False


admin = False  # True after start_admin(): that elevated OpenRGB cannot be stopped from here


def start_admin(wait=25.0):
    """Starts OpenRGB as administrator (one UAC prompt): needed for motherboard and RAM lighting (SMBus).
    Kheta Tool's own normal OpenRGB is stopped first. Returns True when it answers."""
    global admin
    if plat.IS_LINUX:  # no administrator mode: udev rules give the user access to the lights (SMBus: i2c-dev + group)
        return start(wait)
    from .eq import _runas
    exe = exe_path()
    if not exe:
        return False
    stop()
    time.sleep(0.8)
    if running():
        return True  # someone else's OpenRGB is serving: leave it
    from . import tasks
    if not tasks.run(tasks.OPENRGB):  # the setup's task starts it as admin without a prompt
        if _runas(exe, f'--server --server-port {PORT} --noautoconnect --startminimized', wait=False) is None:
            return False
    admin = True
    end = time.time() + wait
    while time.time() < end:
        if running():
            return True
        time.sleep(0.4)
    return False


def stop():
    """Stops the server only if Kheta Tool started it."""
    if _proc and _proc.poll() is None:
        _proc.terminate()


def download(progress=None):
    """Downloads the official OpenRGB portable build from openrgb.org's release mirror (codeberg)."""
    if plat.IS_LINUX:
        raise RuntimeError("Linuxon az OpenRGB-t a csomagkezelő telepíti: Arch: sudo pacman -S openrgb; Debian/Ubuntu: "
                           "a https://openrgb.org oldalon található .deb csomag.")
    from ..netutil import fetch
    os.makedirs(HOME, exist_ok=True)
    tmp = os.path.join(HOME, "openrgb.zip")
    fetch(DOWNLOAD_URL, tmp, DOWNLOAD_SHA256, progress)
    with zipfile.ZipFile(tmp) as z:
        z.extractall(HOME)
    os.remove(tmp)
    return exe_path()


_client = None


def client():
    """Shared connection (reconnects when needed); None if OpenRGB is not serving."""
    global _client
    if _client is None:
        try:
            _client = Client()
        except OSError:
            return None
    return _client


def reset():
    global _client
    if _client:
        _client.close()
    _client = None


def controllers():
    c = client()
    if not c:
        return []
    try:
        return c.controllers()
    except (OSError, ConnectionError, struct.error):
        reset()
        return []
