"""Macros and button remapping for any keyboard and mouse (works with every brand, in software).

A background thread installs Windows low-level keyboard/mouse hooks (WH_KEYBOARD_LL / WH_MOUSE_LL) while at
least one macro is enabled. When a trigger key/button is pressed, its action runs on a worker thread through
SendInput. Events that Kheta Tool injects itself are ignored, so macros never trigger each other.

Macro (dict, stored in settings):
  {"name", "enabled", "trigger": {"dev": "key"|"mouse", "code": vk | "middle"|"x1"|"x2", "mods": ["ctrl",...]},
   "action": {"type": "keys"|"text"|"sequence"|"run"|"media"|"disable", "value": ...}, "block": True}
  keys:     "ctrl+shift+esc"       text: "gg wp"        run: path or URL       media: "playpause"/"next"/...
  sequence: [[vk, "down"|"up", delay_ms], ...]  (recorded)     disable: swallow the key/button
"""
import ctypes
import ctypes.wintypes as wt
import os
import threading
import time

user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

WH_KEYBOARD_LL, WH_MOUSE_LL = 13, 14
WM_KEYDOWN, WM_KEYUP, WM_SYSKEYDOWN, WM_SYSKEYUP = 0x100, 0x101, 0x104, 0x105
WM_MBUTTONDOWN, WM_MBUTTONUP, WM_XBUTTONDOWN, WM_XBUTTONUP = 0x207, 0x208, 0x20B, 0x20C
WM_QUIT = 0x12
LLKHF_INJECTED, LLMHF_INJECTED = 0x10, 0x01
KEYEVENTF_KEYUP, KEYEVENTF_UNICODE, KEYEVENTF_EXTENDEDKEY = 0x2, 0x4, 0x1
VK_CTRL, VK_SHIFT, VK_ALT, VK_WIN = 0x11, 0x10, 0x12, 0x5B

ULONG_PTR = ctypes.c_size_t
LRESULT = ctypes.c_ssize_t


class KBDLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("vkCode", wt.DWORD), ("scanCode", wt.DWORD), ("flags", wt.DWORD), ("time", wt.DWORD),
                ("dwExtraInfo", ULONG_PTR)]


class MSLLHOOKSTRUCT(ctypes.Structure):
    _fields_ = [("pt", wt.POINT), ("mouseData", wt.DWORD), ("flags", wt.DWORD), ("time", wt.DWORD),
                ("dwExtraInfo", ULONG_PTR)]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD), ("time", wt.DWORD),
                ("dwExtraInfo", ULONG_PTR)]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class _INPUTUNION(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("u", _INPUTUNION)]


HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wt.WPARAM, wt.LPARAM)
user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wt.HINSTANCE, wt.DWORD]
user32.SetWindowsHookExW.restype = wt.HHOOK
user32.CallNextHookEx.argtypes = [wt.HHOOK, ctypes.c_int, wt.WPARAM, wt.LPARAM]
user32.CallNextHookEx.restype = LRESULT
user32.UnhookWindowsHookEx.argtypes = [wt.HHOOK]
user32.GetMessageW.argtypes = [ctypes.POINTER(wt.MSG), wt.HWND, wt.UINT, wt.UINT]
user32.PostThreadMessageW.argtypes = [wt.DWORD, wt.UINT, wt.WPARAM, wt.LPARAM]
user32.SendInput.argtypes = [wt.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
user32.GetAsyncKeyState.restype = ctypes.c_short
user32.GetKeyNameTextW.argtypes = [wt.LONG, wt.LPWSTR, ctypes.c_int]
user32.MapVirtualKeyW.argtypes = [wt.UINT, wt.UINT]

# --------------------------------------------------------------------------- key names
NAMED = {
    "ctrl": 0x11, "shift": 0x10, "alt": 0x12, "win": 0x5B, "enter": 0x0D, "esc": 0x1B, "tab": 0x09, "space": 0x20,
    "backspace": 0x08, "delete": 0x2E, "insert": 0x2D, "home": 0x24, "end": 0x23, "pageup": 0x21, "pagedown": 0x22,
    "up": 0x26, "down": 0x28, "left": 0x25, "right": 0x27, "printscreen": 0x2C, "capslock": 0x14,
    **{f"f{i}": 0x6F + i for i in range(1, 25)},
}
MEDIA = {"playpause": 0xB3, "next": 0xB0, "prev": 0xB1, "stop": 0xB2, "volup": 0xAF, "voldown": 0xAE,
         "mute": 0xAD}
MEDIA_HU = {"playpause": "Lejátszás / szünet", "next": "Következő szám", "prev": "Előző szám", "stop": "Leállítás",
            "volup": "Hangerő fel", "voldown": "Hangerő le", "mute": "Némítás"}
MOUSE_HU = {"middle": "Középső egérgomb", "x1": "Egér oldalgomb (hátra)", "x2": "Egér oldalgomb (előre)"}
EXTENDED = {0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x2D, 0x2E, 0x5B, 0x5C, 0x6F, 0x90, 0xA3, 0xA5}
MOD_VKS = {0x10: "shift", 0xA0: "shift", 0xA1: "shift", 0x11: "ctrl", 0xA2: "ctrl", 0xA3: "ctrl",
           0x12: "alt", 0xA4: "alt", 0xA5: "alt", 0x5B: "win", 0x5C: "win"}


def vk_name(vk):
    for n, v in NAMED.items():
        if v == vk and n not in ("ctrl", "shift", "alt", "win"):
            return n.upper() if len(n) <= 3 else n.capitalize()
    sc = user32.MapVirtualKeyW(vk, 0)
    buf = ctypes.create_unicode_buffer(32)
    if sc and user32.GetKeyNameTextW((sc << 16) | ((1 << 24) if vk in EXTENDED else 0), buf, 32):
        return buf.value
    return f"VK {vk}"


def trigger_text(t):
    if not t:
        return "—"
    mods = "+".join(m.capitalize() for m in t.get("mods", []))
    base = MOUSE_HU.get(t["code"]) if t["dev"] == "mouse" else vk_name(t["code"])
    return f"{mods}+{base}" if mods else base


def parse_combo(text):
    """'ctrl+shift+s' -> [0x11, 0x10, 0x53]; raises ValueError."""
    out = []
    for part in [p.strip().lower() for p in text.split("+") if p.strip()]:
        if part in NAMED:
            out.append(NAMED[part])
        elif len(part) == 1:
            vk = user32.VkKeyScanW(ord(part)) & 0xFF
            if vk == 0xFF:
                raise ValueError(part)
            out.append(vk)
        else:
            raise ValueError(part)
    if not out:
        raise ValueError(text)
    return out


# --------------------------------------------------------------------------- output (SendInput)
def _key_input(vk=0, up=False, unicode_char=None):
    i = INPUT(type=1)
    if unicode_char is not None:
        i.u.ki = KEYBDINPUT(0, ord(unicode_char), KEYEVENTF_UNICODE | (KEYEVENTF_KEYUP if up else 0), 0, 0)
    else:
        flags = (KEYEVENTF_KEYUP if up else 0) | (KEYEVENTF_EXTENDEDKEY if vk in EXTENDED else 0)
        i.u.ki = KEYBDINPUT(vk, user32.MapVirtualKeyW(vk, 0), flags, 0, 0)
    return i


def send(inputs):
    arr = (INPUT * len(inputs))(*inputs)
    user32.SendInput(len(inputs), arr, ctypes.sizeof(INPUT))


def press_combo(vks):
    send([_key_input(v) for v in vks] + [_key_input(v, up=True) for v in reversed(vks)])


def type_text(text):
    for ch in text:
        if ch == "\n":
            press_combo([0x0D])
        else:
            send([_key_input(unicode_char=ch), _key_input(unicode_char=ch, up=True)])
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
        os.startfile(v)  # program, file or URL
    elif t == "sequence":
        for vk, kind, delay in v or []:
            time.sleep(max(0, min(delay, 5000)) / 1000)
            send([_key_input(vk, up=(kind == "up"))])


# --------------------------------------------------------------------------- hook engine
def _mods_down():
    return {m for vk, m in ((VK_CTRL, "ctrl"), (VK_SHIFT, "shift"), (VK_ALT, "alt"), (VK_WIN, "win"))
            if user32.GetAsyncKeyState(vk) & 0x8000}


class Engine:
    """Owns the hook thread. Callbacks may be called from that thread: keep them short."""

    def __init__(self):
        self.macros = []
        self.thread = None
        self.tid = 0
        self.capture = None    # fn(trigger) - next key/button is captured instead of triggering
        self.recorder = None   # list of [vk, kind, t] while recording
        self.on_fire = None    # fn(macro) for the UI status line
        self._held = set()
        self.lock = threading.Lock()

    # -- lifecycle
    def set_macros(self, macros):
        with self.lock:
            self.macros = [m for m in macros if m.get("enabled") and m.get("trigger") and m.get("action")]
        self._update()

    def _needed(self):
        return bool(self.macros or self.capture or self.recorder is not None)

    def _update(self):
        if self._needed() and not self.thread:
            self.thread = threading.Thread(target=self._loop, name="kheta-macros", daemon=True); self.thread.start()
        elif not self._needed() and self.thread:
            self.stop()

    def stop(self):
        if self.thread and self.tid:
            user32.PostThreadMessageW(self.tid, WM_QUIT, 0, 0)
            self.thread.join(1.0)
        self.thread, self.tid = None, 0

    def start_capture(self, fn):
        self.capture = fn; self._update()

    def start_recording(self):
        self.recorder = []; self._t0 = time.perf_counter(); self._update()

    def stop_recording(self):
        rec, self.recorder = self.recorder or [], None
        seq, last = [], None
        for vk, kind, t in rec:
            seq.append([vk, kind, 0 if last is None else int((t - last) * 1000)]); last = t
        self._update()
        return seq

    # -- hook thread
    def _loop(self):
        self.tid = kernel32.GetCurrentThreadId()
        self._kp, self._mp = HOOKPROC(self._kb), HOOKPROC(self._ms)
        hk = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self._kp, None, 0)
        hm = user32.SetWindowsHookExW(WH_MOUSE_LL, self._mp, None, 0)
        msg = wt.MSG()
        while user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            pass
        user32.UnhookWindowsHookEx(hk); user32.UnhookWindowsHookEx(hm)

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

    def _kb(self, n, wparam, lparam):
        if n == 0:
            k = KBDLLHOOKSTRUCT.from_address(lparam)
            if not k.flags & LLKHF_INJECTED:
                down = wparam in (WM_KEYDOWN, WM_SYSKEYDOWN)
                vk = k.vkCode
                if self.recorder is not None:
                    self.recorder.append([vk, "down" if down else "up", time.perf_counter()])
                elif self.capture and down and vk not in MOD_VKS:
                    fn, self.capture = self.capture, None
                    fn({"dev": "key", "code": vk, "mods": sorted(_mods_down())})
                    return 1
                elif vk not in MOD_VKS:
                    m = self._match("key", vk, _mods_down())
                    if m:
                        if down and vk not in self._held:
                            self._held.add(vk); self._fire(m)
                        elif not down:
                            self._held.discard(vk)
                        if m.get("block", True):
                            return 1
        return user32.CallNextHookEx(None, n, wparam, lparam)

    def _ms(self, n, wparam, lparam):
        if n == 0 and wparam in (WM_MBUTTONDOWN, WM_MBUTTONUP, WM_XBUTTONDOWN, WM_XBUTTONUP):
            s = MSLLHOOKSTRUCT.from_address(lparam)
            if not s.flags & LLMHF_INJECTED:
                down = wparam in (WM_MBUTTONDOWN, WM_XBUTTONDOWN)
                code = "middle" if wparam in (WM_MBUTTONDOWN, WM_MBUTTONUP) else \
                    ("x1" if (s.mouseData >> 16) == 1 else "x2")
                if self.capture and down:
                    fn, self.capture = self.capture, None
                    fn({"dev": "mouse", "code": code, "mods": sorted(_mods_down())})
                    return 1
                m = self._match("mouse", code, _mods_down())
                if m:
                    if down:
                        self._fire(m)
                    if m.get("block", True):
                        return 1
        return user32.CallNextHookEx(None, n, wparam, lparam)


engine = Engine()
