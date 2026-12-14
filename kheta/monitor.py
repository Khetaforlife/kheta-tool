"""Added in 2.4: power meter (per part and in total) and the on-screen display (overlay) shown above games.

Power: what a sensor measures is used as it is (CPU package via LibreHardwareMonitor, video card via nvidia-smi or
LibreHardwareMonitor); parts without a sensor (memory, drives, fans, motherboard) get a typical value and are marked
"becsült". The wall reading divides the total by the power supply's efficiency (set by the user, 87 % default).
"""
import ctypes
import time

from PySide6.QtCore import QObject, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetricsF, QGuiApplication, QPainter
from PySide6.QtWidgets import QWidget

from . import plat

# ------------------------------------------------------------------ power model
RAM_W = {"DDR5": 4.0, "DDR4": 3.0, "DDR3": 3.5}  # typical per module under normal use
FAN_W, PUMP_W = 1.5, 3.5
BOARD_W_DESKTOP, BOARD_W_LAPTOP = 20.0, 6.0  # chipset, VRM losses, USB, onboard audio / network


def _disk_w(d):
    media, bus = (d.get("media") or "").upper(), (d.get("bus") or "").upper()
    if "HDD" in media:
        return 5.0
    if "NVME" in bus:
        return 3.0
    if "SSD" in media:
        return 2.0
    return 3.0


def power_parts(x, sens, static):
    """[{id, name, watts or None, measured, detail}] - every part of the PC that uses power."""
    sens = sens or []
    parts = []

    def lhm(kind, *words):
        for w in words:
            v = next((s["value"] for s in sens if s["kind"] == kind and s["type"].lower().startswith("power")
                      and w in s["name"].lower() and s["value"] is not None), None)
            if v is not None:
                return v
        return None

    cpu = lhm("cpu", "package", "cpu ppt", "total")
    parts.append({"id": "pw_cpu", "name": "Processzor", "watts": cpu, "measured": cpu is not None,
                  "detail": "szenzor (CPU Package)" if cpu is not None else "a részletes szenzorok kellenek hozzá"})
    gpus = (x or {}).get("gpus") or []
    if gpus:
        for i, g in enumerate(gpus):
            parts.append({"id": "pw_gpu" if i == 0 else f"pw_gpu{i}", "name": "Videókártya" + (f" {i + 1}" if i else ""),
                          "watts": g.get("power"), "measured": g.get("power") is not None,
                          "detail": f"szenzor ({g['name']})"})
    else:
        gp = lhm("gpu", "package", "total", "board", "power")
        real = ((static or {}).get("gpu_real") or [{}])
        parts.append({"id": "pw_gpu", "name": "Videókártya", "watts": gp, "measured": gp is not None,
                      "detail": f"szenzor ({real[0].get('name', '')})".replace(" ()", "") if gp is not None
                      else "a részletes szenzorok kellenek hozzá"})
    ram = (static or {}).get("ram") or []
    if ram:
        w = sum(RAM_W.get((m.get("type") or "").upper(), 3.0) for m in ram)
        parts.append({"id": "pw_ram", "name": "Memória", "watts": w, "measured": False,
                      "detail": f"becsült · {len(ram)} modul"})
    disks = (static or {}).get("disks") or []
    if disks:
        parts.append({"id": "pw_disk", "name": "Tárolók", "watts": sum(_disk_w(d) for d in disks), "measured": False,
                      "detail": "becsült · " + ", ".join(f"{d.get('media') or 'lemez'}" for d in disks)})
    fans = [s for s in sens if s["type"].lower().startswith("fan") and s["kind"] != "gpu" and (s["value"] or 0) > 0]
    if sens:
        w = sum(PUMP_W if "pump" in s["name"].lower() else FAN_W for s in fans)
        parts.append({"id": "pw_fan", "name": "Ventilátorok, szivattyú", "watts": w, "measured": False,
                      "detail": f"becsült · {len(fans)} forog"})
    laptop = bool((x or {}).get("battery"))
    parts.append({"id": "pw_board", "name": "Alaplap, chipset, USB", "watts": BOARD_W_LAPTOP if laptop else BOARD_W_DESKTOP,
                  "measured": False, "detail": "becsült"})
    return parts


def power_total(parts, eff=87):
    """(dc watts, wall watts, complete) - complete is False when the CPU or the video card has no reading."""
    dc = sum(p["watts"] for p in parts if p["watts"] is not None)
    complete = all(p["watts"] is not None for p in parts)
    return dc, dc / max(0.5, min(1.0, (eff or 87) / 100)), complete


# ------------------------------------------------------------------ overlay
OVERLAY_DEFAULTS = {"enabled": False, "items": ["cpu", "cpu_temp", "gpu", "gpu_temp", "ram", "pw_wall"],
                    "corner": "tr", "screen": 0, "size": 1, "opacity": 60, "labels": True, "colors": True,
                    "row": False, "interval": 2, "hotkey": "Ctrl+Shift+O", "margin": 12}
CORNERS = {"tr": "Jobb felül", "tl": "Bal felül", "br": "Jobb alul", "bl": "Bal alul"}
SIZES = {0: ("Kicsi", 8.5), 1: ("Közepes", 10.5), 2: ("Nagy", 13.0), 3: ("Nagyon nagy", 16.0)}
INTERVALS = {1: "1 mp", 2: "2 mp", 5: "5 mp"}

MOD_ALT, MOD_CONTROL, MOD_SHIFT, MOD_NOREPEAT = 0x1, 0x2, 0x4, 0x4000
HOTKEYS = {"Ctrl+Shift+O": (MOD_CONTROL | MOD_SHIFT, ord("O")), "Ctrl+Alt+O": (MOD_CONTROL | MOD_ALT, ord("O")),
           "Ctrl+Shift+F10": (MOD_CONTROL | MOD_SHIFT, 0x79), "Alt+F12": (MOD_ALT, 0x7B),
           "Ctrl+Shift+H": (MOD_CONTROL | MOD_SHIFT, ord("H")), "Nincs": None}
HOTKEY_ID = 0xB0A1


def ocfg(cfg):
    o = dict(OVERLAY_DEFAULTS); o.update(cfg.get("overlay") or {})
    return o


class _Bridge(QObject):
    fired = Signal()  # emitted from the input thread, delivered in the Qt thread


_bridge = None
hotkey_error = None  # Linux: why the global key cannot work (Hungarian text), else None


def hotkey_signal():
    """Linux: Qt signal fired when the global on/off key is pressed (on Windows the key arrives as WM_HOTKEY)."""
    global _bridge
    if _bridge is None:
        _bridge = _Bridge()
    return _bridge.fired


def _linux_hotkey(name):
    """'Ctrl+Shift+O' -> ({'ctrl','shift'}, evdev code); None for 'Nincs'."""
    from evdev import ecodes as ec
    if not HOTKEYS.get(name):
        return None
    *mods, key = name.split("+")
    key = key.strip()
    code = getattr(ec, f"KEY_{key.upper()}")
    return {m.strip().lower() for m in mods}, code


def register_hotkey(hwnd, name):
    """Registers the overlay on/off key for our window (WM_HOTKEY arrives in MainWindow.nativeEvent; on Linux the
    evdev input engine reads it, which works on X11 and Wayland alike). Returns False when it cannot work."""
    global hotkey_error
    if plat.IS_LINUX:
        from . import macros
        hotkey_error = None
        try:
            hk = _linux_hotkey(name)
        except (ImportError, AttributeError):
            hk = None
        eng = macros.engine
        if hk is None:
            eng.set_hotkey(None)
            return True
        why = macros.unavailable_reason()
        if why:
            hotkey_error = why
            return False
        sig = hotkey_signal()
        eng.set_hotkey((hk[0], hk[1], sig.emit))
        return True
    u = ctypes.windll.user32
    u.UnregisterHotKey(ctypes.c_void_p(hwnd), HOTKEY_ID)
    hk = HOTKEYS.get(name)
    if not hk:
        return True
    return bool(u.RegisterHotKey(ctypes.c_void_p(hwnd), HOTKEY_ID, hk[0] | MOD_NOREPEAT, hk[1]))


class Overlay(QWidget):
    """Small always-on-top, click-through window in a corner of the screen."""

    def __init__(self):
        super().__init__(None, Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool | Qt.WindowTransparentForInput
                         | Qt.NoDropShadowWindowHint | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_TranslucentBackground); self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setWindowTitle("Kheta Tool – képernyő-kijelző")
        self.o = dict(OVERLAY_DEFAULTS)
        self.rows = []  # [(label, value, colour)]
        self._last_top = 0.0

    def configure(self, o):
        self.o = dict(o); self._relayout()

    def set_rows(self, rows):
        self.rows = rows; self._relayout(); self.update()
        if time.time() - self._last_top > 3:  # games that grab "topmost" themselves: take it back now and then
            self._last_top = time.time(); self._topmost()

    def _font(self, bold=False):
        f = QFont(plat.UI_FONT); f.setPointSizeF(SIZES.get(self.o.get("size", 1), SIZES[1])[1]); f.setBold(bold)
        return f

    def _cells(self):
        lab = self.o.get("labels", True)
        return [((label + "  ") if lab else "", value, color) for label, value, color in self.rows] or [("", "—", "#ffffff")]

    def _relayout(self):
        fl, fv = QFontMetricsF(self._font()), QFontMetricsF(self._font(True))
        pad, gap = fv.height() * 0.55, fv.height() * 0.9
        cells = self._cells()
        if self.o.get("row"):
            w = sum(fl.horizontalAdvance(a) + fv.horizontalAdvance(b) for a, b, _c in cells) + gap * (len(cells) - 1)
            h = fv.height()
        else:
            lw = max(fl.horizontalAdvance(a) for a, _b, _c in cells)
            vw = max(fv.horizontalAdvance(b) for _a, b, _c in cells)
            w, h = lw + vw, fv.height() * len(cells)
        self._label_w = 0 if self.o.get("row") else max(fl.horizontalAdvance(a) for a, _b, _c in cells)
        W, H = int(w + pad * 2 + 1), int(h + pad * 1.4 + 1)
        screens = QGuiApplication.screens()
        scr = screens[self.o.get("screen", 0)] if 0 <= self.o.get("screen", 0) < len(screens) else QGuiApplication.primaryScreen()
        g, m, c = scr.geometry(), int(self.o.get("margin", 12)), self.o.get("corner", "tr")
        x = g.x() + m if c in ("tl", "bl") else g.x() + g.width() - W - m
        y = g.y() + m if c in ("tl", "tr") else g.y() + g.height() - H - m
        self.setGeometry(x, y, W, H)

    def _topmost(self):
        if not plat.IS_WIN:  # X11: WindowStaysOnTopHint is honoured by the window manager; Wayland: compositor decides
            return
        try:
            ctypes.windll.user32.SetWindowPos(ctypes.c_void_p(int(self.winId())), ctypes.c_void_p(-1), 0, 0, 0, 0,
                                              0x0001 | 0x0002 | 0x0010)  # HWND_TOPMOST, NOSIZE|NOMOVE|NOACTIVATE
        except (OSError, AttributeError):
            pass

    def showEvent(self, e):
        super().showEvent(e); QTimer.singleShot(0, self._topmost)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing); p.setRenderHint(QPainter.TextAntialiasing)
        a = int(255 * max(0, min(100, self.o.get("opacity", 60))) / 100)
        if a:
            p.setPen(Qt.NoPen); p.setBrush(QColor(12, 10, 20, a))
            p.drawRoundedRect(QRectF(0, 0, self.width(), self.height()), 8, 8)
        fl, fv = self._font(), self._font(True)
        mv = QFontMetricsF(fv); fm = QFontMetricsF(fl)
        pad, gap, lh = mv.height() * 0.55, mv.height() * 0.9, mv.height()
        colors = self.o.get("colors", True)
        x, y = pad, pad * 0.7
        for label, value, color in self._cells():
            if self.o.get("row"):
                p.setFont(fl); p.setPen(QColor(0, 0, 0, 170)); p.drawText(QRectF(x + 1, y + 1, 2000, lh), Qt.AlignVCenter, label)
                p.setPen(QColor("#b9b5d0")); p.drawText(QRectF(x, y, 2000, lh), Qt.AlignVCenter, label)
                x += fm.horizontalAdvance(label)
                p.setFont(fv); p.setPen(QColor(0, 0, 0, 170)); p.drawText(QRectF(x + 1, y + 1, 2000, lh), Qt.AlignVCenter, value)
                p.setPen(QColor(color if colors else "#ffffff")); p.drawText(QRectF(x, y, 2000, lh), Qt.AlignVCenter, value)
                x += mv.horizontalAdvance(value) + gap
            else:
                p.setFont(fl); p.setPen(QColor(0, 0, 0, 170)); p.drawText(QRectF(pad + 1, y + 1, 2000, lh), Qt.AlignVCenter, label)
                p.setPen(QColor("#b9b5d0")); p.drawText(QRectF(pad, y, 2000, lh), Qt.AlignVCenter, label)
                p.setFont(fv); vx = pad + self._label_w
                p.setPen(QColor(0, 0, 0, 170)); p.drawText(QRectF(vx + 1, y + 1, 2000, lh), Qt.AlignVCenter, value)
                p.setPen(QColor(color if colors else "#ffffff")); p.drawText(QRectF(vx, y, 2000, lh), Qt.AlignVCenter, value)
                y += lh
        p.end()
