"""Macros and button remapping on Linux (any keyboard and mouse, any desktop - X11 and Wayland alike).

Works below the desktop, on the kernel input layer (evdev), so it does not care which display server runs:
  * input is read from every keyboard / mouse node under /dev/input;
  * while a macro that blocks its key is enabled (or a key is being captured), the devices are grabbed and every
    event that is not a macro trigger is passed on through a virtual copy (uinput) - so typing keeps working and the
    trigger key never reaches the focused program;
  * macro output is sent through one virtual keyboard (uinput). Events Kheta Tool injects itself are never read
    back (the virtual devices are skipped), so macros never trigger each other.
Needs read access to /dev/input/event* and write access to /dev/uinput: the Kheta Tool package installs a udev rule
that gives both to the logged-in user (uaccess), and the user may also be put in the `input` group.

Macro format (same as on Windows, only `code` is a Linux key code / button name instead of a Windows VK):
  {"name", "enabled", "trigger": {"dev": "key"|"mouse", "code": KEY_* code | "middle"|"x1"|"x2", "mods": [...]},
   "action": {"type": "keys"|"text"|"sequence"|"run"|"media"|"disable", "value": ...}, "block": True}
"""
import os
import select
import shutil
import subprocess
import threading
import time

from . import plat

try:
    import evdev
    from evdev import ecodes as ec
except ImportError:  # python-evdev not installed: macros are reported as unavailable, the rest of the app works
    evdev = ec = None

MOD_CODES = {}
NAMED = {}
MEDIA = {}
if ec:
    MOD_CODES = {ec.KEY_LEFTCTRL: "ctrl", ec.KEY_RIGHTCTRL: "ctrl", ec.KEY_LEFTSHIFT: "shift", ec.KEY_RIGHTSHIFT: "shift",
                 ec.KEY_LEFTALT: "alt", ec.KEY_RIGHTALT: "alt", ec.KEY_LEFTMETA: "win", ec.KEY_RIGHTMETA: "win"}
    NAMED = {
        "ctrl": ec.KEY_LEFTCTRL, "shift": ec.KEY_LEFTSHIFT, "alt": ec.KEY_LEFTALT, "win": ec.KEY_LEFTMETA,
        "super": ec.KEY_LEFTMETA, "enter": ec.KEY_ENTER, "esc": ec.KEY_ESC, "tab": ec.KEY_TAB, "space": ec.KEY_SPACE,
        "backspace": ec.KEY_BACKSPACE, "delete": ec.KEY_DELETE, "insert": ec.KEY_INSERT, "home": ec.KEY_HOME,
        "end": ec.KEY_END, "pageup": ec.KEY_PAGEUP, "pagedown": ec.KEY_PAGEDOWN, "up": ec.KEY_UP, "down": ec.KEY_DOWN,
        "left": ec.KEY_LEFT, "right": ec.KEY_RIGHT, "printscreen": ec.KEY_SYSRQ, "capslock": ec.KEY_CAPSLOCK,
        **{f"f{i}": getattr(ec, f"KEY_F{i}") for i in range(1, 25) if hasattr(ec, f"KEY_F{i}")},
    }
    MEDIA = {"playpause": ec.KEY_PLAYPAUSE, "next": ec.KEY_NEXTSONG, "prev": ec.KEY_PREVIOUSSONG, "stop": ec.KEY_STOPCD,
             "volup": ec.KEY_VOLUMEUP, "voldown": ec.KEY_VOLUMEDOWN, "mute": ec.KEY_MUTE}
MEDIA_HU = {"playpause": "Lejátszás / szünet", "next": "Következő szám", "prev": "Előző szám", "stop": "Leállítás",
            "volup": "Hangerő fel", "voldown": "Hangerő le", "mute": "Némítás"}
MOUSE_HU = {"middle": "Középső egérgomb", "x1": "Egér oldalgomb (hátra)", "x2": "Egér oldalgomb (előre)"}
MOUSE_CODES = {}  # evdev button -> our name
if ec:
    MOUSE_CODES = {ec.BTN_MIDDLE: "middle", ec.BTN_SIDE: "x1", ec.BTN_EXTRA: "x2"}

# US-layout fallback for typing text without xdotool / wtype: char -> (key code name, needs shift)
_US = {}
if ec:
    for _c in "abcdefghijklmnopqrstuvwxyz":
        _US[_c] = (getattr(ec, f"KEY_{_c.upper()}"), False); _US[_c.upper()] = (getattr(ec, f"KEY_{_c.upper()}"), True)
    for _i, _c in enumerate("1234567890"):
        _US[_c] = (getattr(ec, f"KEY_{_c}"), False)
    for _c, _k in zip("!@#$%^&*()", "1234567890"):
        _US[_c] = (getattr(ec, f"KEY_{_k}"), True)
    for _c, (_k, _s) in {" ": ("SPACE", False), "\t": ("TAB", False), "-": ("MINUS", False), "_": ("MINUS", True),
                         "=": ("EQUAL", False), "+": ("EQUAL", True), "[": ("LEFTBRACE", False), "{": ("LEFTBRACE", True),
                         "]": ("RIGHTBRACE", False), "}": ("RIGHTBRACE", True), ";": ("SEMICOLON", False),
                         ":": ("SEMICOLON", True), "'": ("APOSTROPHE", False), '"': ("APOSTROPHE", True),
                         ",": ("COMMA", False), "<": ("COMMA", True), ".": ("DOT", False), ">": ("DOT", True),
                         "/": ("SLASH", False), "?": ("SLASH", True), "\\": ("BACKSLASH", False),
                         "|": ("BACKSLASH", True), "`": ("GRAVE", False), "~": ("GRAVE", True)}.items():
        _US[_c] = (getattr(ec, f"KEY_{_k}"), _s)


def unavailable_reason():
    """None when macros can work, otherwise a Hungarian explanation of what is missing."""
    if evdev is None:
        return "A makrókhoz a python-evdev csomag kell (Debian: python3-evdev, Arch: python-evdev)."
    if not os.path.exists("/dev/uinput"):
        return "A /dev/uinput nem létezik: töltsd be az uinput modult (sudo modprobe uinput)."
    if not os.access("/dev/uinput", os.W_OK):
        return ("Nincs jogod a /dev/uinput használatához. A Kheta Tool csomag udev-szabályt telepít hozzá: jelentkezz "
                "ki és be újra, vagy add magad az input csoporthoz (sudo usermod -aG input $USER).")
    try:
        if not any(os.access(os.path.join("/dev/input", n), os.R_OK) for n in os.listdir("/dev/input")
                   if n.startswith("event")):
            return ("Nincs jogod a /dev/input/event* olvasásához: jelentkezz ki és be újra, vagy add magad az input "
                    "csoporthoz (sudo usermod -aG input $USER).")
    except OSError:
        return "A /dev/input nem olvasható."
    return None


# --------------------------------------------------------------------------- key names
def vk_name(code):
    if not ec:
        return str(code)
    for n, v in NAMED.items():
        if v == code and n not in ("ctrl", "shift", "alt", "win", "super"):
            return n.upper() if len(n) <= 3 else n.capitalize()
    n = ec.KEY.get(code) or ec.BTN.get(code)
    if isinstance(n, (list, tuple)):
        n = n[0]
    if not n:
        return f"Key {code}"
    n = n.replace("KEY_", "").replace("BTN_", "")
    return n if len(n) <= 1 else n.capitalize()


def trigger_text(t):
    if not t:
        return "—"
    mods = "+".join(m.capitalize() for m in t.get("mods", []))
    base = MOUSE_HU.get(t["code"]) if t["dev"] == "mouse" else vk_name(t["code"])
    return f"{mods}+{base}" if mods else base


def parse_combo(text):
    """'ctrl+shift+s' -> [KEY_LEFTCTRL, KEY_LEFTSHIFT, KEY_S]; raises ValueError."""
    out = []
    for part in [p.strip().lower() for p in text.split("+") if p.strip()]:
        if part in NAMED:
            out.append(NAMED[part])
        elif len(part) == 1 and part in _US and not _US[part][1]:
            out.append(_US[part][0])
        else:
            raise ValueError(part)
    if not out:
        raise ValueError(text)
    return out


# --------------------------------------------------------------------------- output (uinput)
_out = None
_out_lock = threading.Lock()


def _output():
    global _out
    with _out_lock:
        if _out is None:
            caps = {ec.EV_KEY: sorted(set(range(1, 249)) | set(MEDIA.values()))}
            _out = evdev.UInput(caps, name="Kheta Tool virtual keyboard")
        return _out


def close_output():
    global _out
    with _out_lock:
        if _out is not None:
            try:
                _out.close()
            except OSError:
                pass
            _out = None


def send(events):
    """events: [(code, 1|0)] written in order, each followed by a sync."""
    ui = _output()
    for code, val in events:
        ui.write(ec.EV_KEY, code, val); ui.syn()


def press_combo(codes):
    send([(c, 1) for c in codes] + [(c, 0) for c in reversed(codes)])


def type_text(text):
    if plat.session_type() == "wayland" and shutil.which("wtype"):
        subprocess.run(["wtype", "--", text], timeout=30, check=False)
        return
    if shutil.which("xdotool") and (plat.session_type() == "x11" or os.environ.get("DISPLAY")):
        subprocess.run(["xdotool", "type", "--clearmodifiers", "--", text], timeout=30, check=False)
        return
    for ch in text:  # no helper installed: US keyboard layout, ASCII only
        if ch == "\n":
            press_combo([ec.KEY_ENTER])
        elif ch in _US:
            code, shift = _US[ch]
            press_combo(([ec.KEY_LEFTSHIFT] if shift else []) + [code])
        time.sleep(0.004)


def run_action(action):
    t, v = action.get("type"), action.get("value")
    if t == "keys":
        press_combo(parse_combo(v))
    elif t == "text":
        type_text(v or "")
    elif t == "media":
        press_combo([MEDIA[v]])
    elif t == "run":
        target = os.path.expanduser(v or "")
        if os.path.isfile(target) and os.access(target, os.X_OK):
            subprocess.Popen([target], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            subprocess.Popen(["xdg-open", target], start_new_session=True, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
    elif t == "sequence":
        for code, kind, delay in v or []:
            time.sleep(max(0, min(delay, 5000)) / 1000)
            send([(code, 0 if kind == "up" else 1)])


# --------------------------------------------------------------------------- input engine
def _wanted(dev):
    """Keyboards and mice (also those with several nodes), never our own virtual devices."""
    if dev.name.startswith("Kheta Tool"):
        return False
    keys = set(dev.capabilities().get(ec.EV_KEY, []))
    return ec.KEY_A in keys or ec.BTN_MIDDLE in keys or ec.BTN_SIDE in keys


class Engine:
    """Owns the input thread. Callbacks may be called from that thread: keep them short."""

    def __init__(self):
        self.macros = []
        self.thread = None
        self.capture = None    # fn(trigger) - next key/button is captured instead of triggering
        self.recorder = None   # list of [code, kind, t] while recording
        self.on_fire = None    # fn(macro) for the UI status line
        self.hotkey = None     # (mods set, evdev code, fn) - global key for the on-screen display, never grabbed
        self.last_error = None
        self._held, self._mods = set(), set()
        self._stop = threading.Event()
        self.lock = threading.Lock()

    # -- lifecycle
    def set_macros(self, macros):
        with self.lock:
            self.macros = [m for m in macros if m.get("enabled") and m.get("trigger") and m.get("action")]
        self._update()

    def set_hotkey(self, hk):
        self.hotkey = hk; self._update()

    def _needed(self):
        return bool(self.macros or self.capture or self.recorder is not None or self.hotkey)

    def _want_grab(self):
        return bool(self.capture) or any(m.get("block", True) or m["action"].get("type") == "disable"
                                         for m in self.macros)

    def _update(self):
        if self._needed() and not (self.thread and self.thread.is_alive()):
            why = unavailable_reason()
            self.last_error = why
            if why:
                return
            self._stop.clear()
            self.thread = threading.Thread(target=self._loop, name="kheta-macros", daemon=True); self.thread.start()
        elif not self._needed() and self.thread:
            self.stop()

    def stop(self):
        self._stop.set()
        if self.thread:
            self.thread.join(2.0)
        self.thread = None
        close_output()

    def start_capture(self, fn):
        self.capture = fn; self._update()

    def start_recording(self):
        self.recorder = []; self._update()

    def stop_recording(self):
        rec, self.recorder = self.recorder or [], None
        seq, last = [], None
        for code, kind, t in rec:
            seq.append([code, kind, 0 if last is None else int((t - last) * 1000)]); last = t
        self._update()
        return seq

    # -- input thread
    def _loop(self):
        devs = {}      # fd -> [InputDevice, UInput passthrough or None, grabbed]
        last_scan = 0.0
        try:
            while not self._stop.is_set():
                now = time.monotonic()
                if now - last_scan > 3.0:
                    self._scan(devs); last_scan = now
                self._regrab(devs)
                if not devs:
                    self._stop.wait(0.5); continue
                try:
                    ready, _, _ = select.select(list(devs), [], [], 0.4)
                except (OSError, ValueError):
                    self._scan(devs); continue
                for fd in ready:
                    d = devs.get(fd)
                    if d is None:
                        continue
                    try:
                        for ev in d[0].read():
                            self._event(d, ev)
                    except OSError:  # unplugged
                        self._drop(devs, fd)
        finally:
            for fd in list(devs):
                self._drop(devs, fd)

    def _scan(self, devs):
        known = {d[0].path for d in devs.values()}
        try:
            paths = evdev.list_devices()
        except OSError:
            return
        for p in paths:
            if p in known:
                continue
            try:
                dev = evdev.InputDevice(p)
                if _wanted(dev):
                    devs[dev.fd] = [dev, None, False]
                else:
                    dev.close()
            except OSError:
                pass
        for fd in [f for f, d in devs.items() if not os.path.exists(d[0].path)]:
            self._drop(devs, fd)

    def _drop(self, devs, fd):
        d = devs.pop(fd, None)
        if not d:
            return
        for obj in (d[1], d[0]):
            try:
                if obj is d[0] and d[2]:
                    obj.ungrab()
                obj.close()
            except OSError:
                pass

    def _regrab(self, devs):
        want = self._want_grab()
        for d in devs.values():
            if want and not d[2]:
                try:
                    d[1] = d[1] or evdev.UInput.from_device(d[0], name=f"Kheta Tool passthrough {d[0].name}"[:80])
                    d[0].grab(); d[2] = True
                except OSError:
                    d[2] = False
            elif not want and d[2]:
                try:
                    d[0].ungrab()
                except OSError:
                    pass
                d[2] = False

    def _pass(self, d, ev):
        if d[2] and d[1] is not None:
            try:
                d[1].write_event(ev)
            except OSError:
                pass

    def _match(self, dev, code, mods):
        with self.lock:
            for m in self.macros:
                t = m["trigger"]
                if t["dev"] == dev and t["code"] == code and set(t.get("mods", [])) == mods:
                    return m
        return None

    def _fire(self, m):
        threading.Thread(target=self._safe_run, args=(m,), daemon=True).start()

    def _safe_run(self, m):
        try:
            if m["action"]["type"] != "disable":
                run_action(m["action"])
            if self.on_fire:
                self.on_fire(m)
        except Exception:  # noqa: BLE001 - a broken macro must never break input
            pass

    def _event(self, d, ev):
        if ev.type != ec.EV_KEY:
            self._pass(d, ev); return
        code, val = ev.code, ev.value          # val: 1 down, 0 up, 2 auto-repeat
        if code in MOD_CODES:
            (self._mods.add if val else self._mods.discard)(code)
            self._pass(d, ev); return
        mods = {MOD_CODES[c] for c in self._mods}
        hk = self.hotkey
        if hk and val == 1 and code == hk[1] and mods == hk[0]:
            try:
                hk[2]()
            except Exception:  # noqa: BLE001
                pass
        mouse = code in MOUSE_CODES
        if not mouse and code >= ec.BTN_MISC:  # left/right button, touch, ... : never ours
            self._pass(d, ev); return
        down = val != 0
        if self.recorder is not None and not mouse:
            if val != 2:
                self.recorder.append([code, "down" if val else "up", time.perf_counter()])
            self._pass(d, ev); return
        if self.capture and val == 1:
            fn, self.capture = self.capture, None
            fn({"dev": "mouse", "code": MOUSE_CODES[code], "mods": sorted(mods)} if mouse
               else {"dev": "key", "code": code, "mods": sorted(mods)})
            return                                    # swallowed (the device is grabbed while capturing)
        m = self._match("mouse" if mouse else "key", MOUSE_CODES[code] if mouse else code, mods)
        if m:
            if val == 1 and code not in self._held:
                self._held.add(code); self._fire(m)
            elif val == 0:
                self._held.discard(code)
            if m.get("block", True) and d[2]:
                return
        self._pass(d, ev)


engine = Engine()
