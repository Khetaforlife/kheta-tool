import copy
import json
import sys
import traceback

from PySide6.QtCore import QObject, QPointF, QRectF, QRunnable, QSize, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QConicalGradient, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QColorDialog, QComboBox, QFrame, QGridLayout,
                               QDialog, QHBoxLayout, QInputDialog, QLabel, QLineEdit, QMainWindow, QMenu, QPushButton,
                               QScrollArea, QSlider, QStackedWidget, QVBoxLayout, QWidget, QMessageBox)

from . import __version__, combos, icons, plat, preview, responsive, settings
from .devices import keyboard, mouse

ACCENT = "#8b5cff"
ACCENT2 = "#00d4ff"
PRESET_COLORS = ["#ff0000", "#ff7a00", "#ffd400", "#00ff66", "#00e5ff", "#0050ff", "#8b5cff", "#ff00cc", "#ffffff"]


def headset_mod():
    """pycaw/comtypes are imported lazily: they are the slowest imports and only needed for audio."""
    from .devices import headset
    return headset


FONT = plat.UI_FONT_STACK
STYLE = f"""
* {{ font-family: {FONT}; color: #e6e6f0; }}
QMainWindow, #root {{ background: #0d0d12; }}
#sidebar {{ background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #14121f, stop:1 #0f0f16);
    border-right: 1px solid #1f1d2b; }}
#brand {{ font-size: 19px; font-weight: 700; letter-spacing: 0.3px; }}
#brandSub {{ color: #6f6c86; font-size: 11px; }}
QPushButton#nav {{ text-align: left; padding: 11px 14px; border: none; border-radius: 11px;
    background: transparent; font-size: 14px; color: #9d9ab4; }}
QPushButton#nav:hover {{ background: #1a1826; color: #ffffff; }}
QPushButton#nav:checked {{ color: #ffffff; border-left: 3px solid {ACCENT};
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #2a2148, stop:1 #16141f); }}
#pageTitle {{ font-size: 26px; font-weight: 700; }}
#pageSub {{ color: #77748e; font-size: 12px; }}
#pill {{ border-radius: 10px; padding: 4px 12px; font-size: 11px; font-weight: 600; }}
#card {{ background: #15141d; border: 1px solid #22202f; border-radius: 16px; }}
#cardTitle {{ font-size: 12px; font-weight: 700; color: #a7a3c2; letter-spacing: 1.2px; }}
#hint {{ color: #75728c; font-size: 11px; }}
QPushButton#chip {{ background: #1c1a27; border: 1px solid #2a2739; border-radius: 10px; padding: 8px 10px;
    min-height: 18px; font-size: 12px; color: #c6c3da; }}
QPushButton#chip:hover {{ border-color: #4b4668; color: #ffffff; }}
QPushButton#chip:checked {{ background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 {ACCENT}, stop:1 #6a4cf0);
    border-color: {ACCENT}; color: white; font-weight: 600; }}
QPushButton#primary {{ background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {ACCENT}, stop:1 {ACCENT2});
    border: none; border-radius: 12px; padding: 11px 24px; font-size: 13px; font-weight: 700; color: white; }}
QPushButton#primary:hover {{ background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #9d74ff, stop:1 #39e0ff); }}
QPushButton#primary:pressed {{ padding-top: 12px; padding-bottom: 10px; }}
QPushButton#ghost {{ background: transparent; border: 1px solid #312e44; border-radius: 12px; padding: 10px 18px;
    font-size: 13px; color: #c6c3da; }}
QPushButton#ghost:hover {{ border-color: {ACCENT}; color: white; background: #1a1826; }}
QSlider::groove:horizontal {{ height: 6px; background: #24222f; border-radius: 3px; }}
QSlider::sub-page:horizontal {{ background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 {ACCENT}, stop:1 {ACCENT2});
    border-radius: 3px; }}
QSlider::handle:horizontal {{ width: 16px; height: 16px; margin: -6px 0; border-radius: 8px; background: white;
    border: 2px solid {ACCENT}; }}
QSlider::groove:vertical {{ width: 6px; background: #24222f; border-radius: 3px; }}
QSlider::add-page:vertical {{ background: qlineargradient(x1:0, y1:1, x2:0, y2:0, stop:0 {ACCENT}, stop:1 {ACCENT2});
    border-radius: 3px; }}
QSlider::sub-page:vertical {{ background: #24222f; border-radius: 3px; }}
QSlider::handle:vertical {{ width: 16px; height: 16px; margin: 0 -6px; border-radius: 8px; background: white;
    border: 2px solid {ACCENT}; }}
QComboBox {{ background: #1c1a27; border: 1px solid #2a2739; border-radius: 8px; padding: 6px 10px; }}
QComboBox:hover {{ border-color: #4b4668; }}
QComboBox QAbstractItemView {{ background: #1c1a27; selection-background-color: {ACCENT}; border: 1px solid #2a2739; }}
QCheckBox::indicator {{ width: 18px; height: 18px; border-radius: 6px; border: 1px solid #3a3650; background: #1c1a27; }}
QCheckBox::indicator:checked {{ background: {ACCENT}; border-color: {ACCENT}; }}
QMenu {{ background: #1c1a27; border: 1px solid #2a2739; padding: 4px; }}
QMenu::item {{ padding: 6px 18px; border-radius: 6px; }}
QMenu::item:selected {{ background: {ACCENT}; }}
QToolTip {{ background: #1c1a27; color: #e6e6f0; border: 1px solid #2a2739; }}
#statusBar {{ background: #111018; border-top: 1px solid #1f1d2b; }}
QDialog {{ background: #15141d; }}
QLineEdit {{ background: #1c1a27; border: 1px solid #2a2739; border-radius: 8px; padding: 6px 10px; }}
QLineEdit:disabled {{ color: #55526a; }}
QLineEdit:focus {{ border-color: {ACCENT}; }}
#row {{ background: #1a1824; border: 1px solid #24222f; border-radius: 12px; }}
QScrollArea, QScrollArea > QWidget > QWidget {{ background: #0d0d12; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 4px 2px; }}
QScrollBar::handle:vertical {{ background: #2c2a3c; border-radius: 3px; min-height: 40px; }}
QScrollBar::handle:vertical:hover {{ background: #4b4668; }}
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {{ height: 0; background: none; }}
"""


# --------------------------------------------------------------------------- helpers
class _Signals(QObject):
    done = Signal(object)
    failed = Signal(str)


class Job(QRunnable):
    def __init__(self, fn, *args, **kw):
        super().__init__()
        self.fn, self.args, self.kw = fn, args, kw
        self.signals = _Signals()

    def run(self):
        try:
            res = self.fn(*self.args, **self.kw)
        except Exception as e:  # noqa: BLE001 - surface every device error in the UI
            traceback.print_exc()
            try:
                self.signals.failed.emit(str(e))
            except RuntimeError:  # window already closed
                pass
            return
        try:
            self.signals.done.emit(res)
        except RuntimeError:  # window already closed while the job was running
            pass


def card(title=None):
    f = QFrame(); f.setObjectName("card")
    lay = QVBoxLayout(f); lay.setContentsMargins(20, 16, 20, 18); lay.setSpacing(12)
    if title:
        t = QLabel(title.upper()); t.setObjectName("cardTitle"); lay.addWidget(t)
    return f, lay


def labeled_slider(text, lo, hi, value, suffix=""):
    row = QHBoxLayout()
    lab = QLabel(text); lab.setFixedWidth(96)
    s = QSlider(Qt.Horizontal); s.setRange(lo, hi); s.setValue(value)
    val = QLabel(f"{value}{suffix}"); val.setFixedWidth(44); val.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
    s.valueChanged.connect(lambda v: val.setText(f"{v}{suffix}"))
    row.addWidget(lab); row.addWidget(s, 1); row.addWidget(val)
    return row, s


def chip_grid(names, columns, checked):
    grid = QGridLayout(); grid.setSpacing(8)
    group = QButtonGroup(); group.setExclusive(True)
    for i, name in enumerate(names):
        b = QPushButton(name); b.setObjectName("chip"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
        group.addButton(b, i); grid.addWidget(b, i // columns, i % columns)
    group.button(checked).setChecked(True)
    return grid, group


def paint_color(p, rect, color):
    if color == "multi":
        g = QConicalGradient(rect.center(), 0)
        for i, c in enumerate(["#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff", "#ff0000"]):
            g.setColorAt(i / 6, QColor(c))
        p.setBrush(g)
    else:
        p.setBrush(QColor(color))
    p.drawEllipse(rect)


class Swatch(QPushButton):
    """Round colour button; click opens a colour picker unless fixed."""
    changed = Signal(str)

    def __init__(self, color, size=30, pickable=True, checkable=False):
        super().__init__()
        self.color = color
        self.setFixedSize(size, size)
        self.setCheckable(checkable)
        self.setCursor(Qt.PointingHandCursor)
        if pickable:
            self.clicked.connect(self._pick)
            self.setToolTip("Egyéni szín választása")

    def _pick(self):
        c = QColorDialog.getColor(QColor(self.color), self, "Szín kiválasztása")
        if c.isValid():
            self.set_color(c.name())
            self.changed.emit(self.color)

    def set_color(self, color):
        self.color = color
        self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(3, 3, -3, -3)
        p.setPen(QPen(QColor("#2f2c42"), 1))
        paint_color(p, r, self.color)
        if self.isChecked() or self.underMouse():
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(QColor("white") if self.isChecked() else QColor("#6a6585"), 2))
            p.drawEllipse(QRectF(self.rect()).adjusted(1, 1, -1, -1))


class LevelMeter(QWidget):
    """Horizontal microphone level bar with a short peak-decay."""

    def __init__(self):
        super().__init__()
        self.level = 0.0
        self.setFixedHeight(12)
        self.setAttribute(Qt.WA_OpaquePaintEvent)  # paints its card background itself: no repaint of the page beneath

    def set_level(self, v):
        v = max(0.0, min(1.0, v ** 0.5))  # perceptual scale
        new = v if v > self.level else self.level * 0.85
        if abs(new - self.level) > 0.004 or (new <= 0.01 < self.level):
            self.level = new; self.update()
        else:
            self.level = new

    def paintEvent(self, _):
        from PySide6.QtGui import QLinearGradient
        p = QPainter(self); p.fillRect(self.rect(), QColor("#15141d")); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(0, 2, 0, -2)
        p.setPen(Qt.NoPen); p.setBrush(QColor("#24222f")); p.drawRoundedRect(r, 4, 4)
        if self.level > 0.01:
            g = QLinearGradient(r.topLeft(), r.topRight())
            g.setColorAt(0, QColor("#3ddc84")); g.setColorAt(0.7, QColor("#ffd400")); g.setColorAt(1, QColor("#ff4d6d"))
            p.setBrush(g); p.drawRoundedRect(QRectF(r.left(), r.top(), r.width() * self.level, r.height()), 4, 4)


class ComboCard(QPushButton):
    """Clickable combo tile with a small animated desk (keyboard, mouse, headset) in the combo's lighting."""
    hovered = Signal(object)

    def __init__(self, combo, light_fn, custom=False):
        super().__init__()
        self.combo, self.custom, self.light_fn = combo, custom, light_fn
        self.t = 0.0; self._on = False
        self.setFixedHeight(128); self.setMinimumWidth(170)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("Kattints az alkalmazáshoz" + (" · jobb klikk: törlés" if custom else ""))

    def showEvent(self, e):
        super().showEvent(e)
        if not self._on:
            self._on = True; preview.clock().add(); preview.clock().tick.connect(self._tick)

    def hideEvent(self, e):
        super().hideEvent(e)
        if self._on:
            self._on = False; preview.clock().tick.disconnect(self._tick); preview.clock().remove()

    def _tick(self, t):
        self._n = getattr(self, "_n", 0) + 1
        win = self.window()
        # thumbnails animate at 10 fps, and at about 2 fps while another program (a game) is in front
        if self._n % (3 if win.isActiveWindow() else 15) == 0 and not win.isMinimized():
            self.t = t; self.update()

    def enterEvent(self, e):
        super().enterEvent(e); self.hovered.emit(self.combo)

    def leaveEvent(self, e):
        super().leaveEvent(e); self.hovered.emit(None)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        hover = self.underMouse()
        p.setPen(QPen(QColor(ACCENT if hover else "#2a2739"), 1.5 if hover else 1))
        p.setBrush(QColor("#1d1b2a" if hover else "#17151f"))
        p.drawRoundedRect(r, 12, 12)
        p.save()
        clip = QPainterPath(); clip.addRoundedRect(r.adjusted(1, 1, -1, -1), 11, 11); p.setClipPath(clip)
        preview.paint_desk(p, QRectF(r.left() + 8, r.top() + 6, r.width() - 16, r.height() - 38),
                           self.combo["keyboard"], self.combo["mouse"], self.t, self.light_fn(), detail=False)
        p.restore()
        p.setPen(QColor("white")); f = QFont(plat.UI_FONT, 10); f.setBold(True); p.setFont(f)
        p.drawText(QRectF(r.left() + 12, r.bottom() - 30, r.width() - 20, 24), Qt.AlignLeft | Qt.AlignVCenter,
                   self.combo["name"])
        if self.custom:
            p.setPen(QColor("#8a86a0")); f.setBold(False); f.setPointSize(8); p.setFont(f)
            p.drawText(QRectF(r.right() - 60, r.bottom() - 30, 50, 24), Qt.AlignRight | Qt.AlignVCenter, "saját")


def preview_card(widget, title="Élő előnézet"):
    c, l = card(title)
    l.addWidget(widget, 1)
    return c


def set_card_title(c, text):
    t = c.findChild(QLabel, "cardTitle")
    if t:
        t.setText(text.upper())


def audio_short(name):
    """'Hangszórók (Trust GXT Headset)' -> 'Trust GXT Headset' (the device name Windows scanned)."""
    if name and name.endswith(")") and "(" in name:
        return name[name.rfind("(") + 1:-1]
    return name


class Page(QWidget):
    def __init__(self, win, icon, title, sub):
        super().__init__()
        self.win = win
        self.outer = QVBoxLayout(self); self.outer.setContentsMargins(34, 26, 34, 20); self.outer.setSpacing(16)
        head = QHBoxLayout(); head.setSpacing(14)
        ic = QLabel(); ic.setPixmap(icons.nav_icon(icon, "#ffffff", 44).pixmap(44, 44)); head.addWidget(ic)
        tbox = QVBoxLayout(); tbox.setSpacing(0)
        t = QLabel(title); t.setObjectName("pageTitle")
        self.sub = QLabel(sub); self.sub.setObjectName("pageSub")
        tbox.addWidget(t); tbox.addWidget(self.sub); head.addLayout(tbox); head.addStretch(1)
        self.pill = QLabel("…"); self.pill.setObjectName("pill"); head.addWidget(self.pill, 0, Qt.AlignVCenter)
        self.head, self.page_title, self.reset_btn = head, title, None
        self.outer.addLayout(head)

    def enable_reset(self, keys, note, custom=None):
        """Add the 'Alaphelyzet' button: restores this page's settings (config keys `keys`, reset to the program's
        defaults; or `custom()` when the page restores something else, e.g. the monitor's original values)."""
        b = QPushButton("↺  Alaphelyzet"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
        b.setToolTip("Visszaállítja az oldal beállításait az eredetire")
        b.setMinimumWidth(b.fontMetrics().horizontalAdvance(b.text()) + 44)
        b.clicked.connect(lambda: self._ask_reset(keys, note, custom))
        self.head.addWidget(b, 0, Qt.AlignVCenter); self.reset_btn = b

    def _ask_reset(self, keys, note, custom):
        tail = ""
        r = QMessageBox.question(self, "Alaphelyzet", f"Visszaállítod a(z) „{self.page_title}” oldal beállításait az eredetire?\n\n{note}{tail}",
                                 QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if r != QMessageBox.Yes:
            return
        if custom:
            custom(); return
        for k in keys:
            if k in settings.DEFAULTS:
                self.win.cfg[k] = json.loads(json.dumps(settings.DEFAULTS[k]))
            else:
                self.win.cfg.pop(k, None)
        settings.save(self.win.cfg)
        self.win.reload_ui()

    PILLS = {"full": ("● Teljes támogatás", "background:#123326; color:#5ff0a8;"),
             "openrgb": ("● Teljes támogatás (OpenRGB)", "background:#123326; color:#5ff0a8;"),
             "basic": ("● Alap támogatás", "background:#2b2614; color:#ffd36b;"),
             None: ("○ Nincs csatlakoztatva", "background:#2a1820; color:#ff7b93;")}

    def set_present(self, state):
        if state is True:
            state = "full"
        text, style = self.PILLS[state or None]
        self.pill.setText(text); self.pill.setStyleSheet(style)

    def run(self, fn, *a, **kw):
        self.win.run(fn, *a, **kw)


def box(*widgets):
    """Plain container stacking widgets/layouts vertically (used to show/hide a group of cards)."""
    w = QWidget(); lay = QVBoxLayout(w); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(16)
    for x in widgets:
        (lay.addLayout if isinstance(x, QHBoxLayout) else lay.addWidget)(x)
    return w, lay


def unsupported_card(win, what):
    c, l = card("Világítás")
    lab = QLabel(); lab.setObjectName("hint"); lab.setWordWrap(True); l.addWidget(lab)
    b = QPushButton("Eszköz hozzáadása kézzel"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
    b.clicked.connect(lambda: win.go_devices())
    r = QHBoxLayout(); r.addWidget(b); r.addStretch(1); l.addLayout(r)
    c.label = lab
    c.what = what
    return c


def openrgb_running():
    from .devices import openrgb
    return openrgb.last_running


def set_unsupported_text(c, dev, rgb=False):
    if dev is None:
        c.label.setText(f"Nem találtam {c.what}. Csatlakoztasd, és a Kheta Tool automatikusan felismeri.")
    elif rgb:
        c.label.setText(f"A(z) „{dev.title}” világítását az OpenRGB vezérli: lent állíthatod (effektek, színek és ha az "
                        "eszköz tudja, billentyűnkénti / LED-enkénti színezés), alatta a rendszer beállításai.")
    else:
        c.label.setText(f"A(z) „{dev.title}” ({dev.key}) világítását a Kheta Tool nem ismeri, ezért ehhez csak a "
                        "a rendszer beállításai érhetők el (lent). Ha az eszközöd egy támogatott típus átnevezett "
                        "változata, az Eszközök oldalon kézzel hozzárendelheted.")


class WinCard(QFrame):
    """Card with Windows input settings (work with every keyboard/mouse). Values are re-read when shown and
    written (debounced) when changed, so they always match what Windows uses."""
    TITLE = ""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setObjectName("card")
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(20, 16, 20, 18); self.lay.setSpacing(12)
        t = QLabel(self.TITLE.upper()); t.setObjectName("cardTitle"); self.lay.addWidget(t)
        self._loading = False
        self._pending = {}
        self.note = QLabel(""); self.note.setObjectName("hint"); self.note.setWordWrap(True); self.note.hide()
        self.lay.addWidget(self.note)  # why a setting is unavailable (Linux desktops differ)
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(250)
        self._timer.timeout.connect(self._flush)

    def _later(self, fn, value):
        if not self._loading:
            self._pending[fn] = value; self._timer.start()

    def _flush(self):
        from .devices import winsys
        items, self._pending = self._pending, {}
        try:
            for fn, value in items.items():
                getattr(winsys, fn)(value)
            self.win.status(f"{plat.OS_NAME}-beállítás mentve.")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)

    def showEvent(self, e):
        super().showEvent(e)
        self._loading = True
        try:
            self.load()
            self.note.hide()
        except Exception as e:  # noqa: BLE001
            if type(e).__name__ == "WinSysError":
                self.note.setText(str(e)); self.note.show()
            else:
                traceback.print_exc()
        finally:
            self._loading = False


class TypingCard(WinCard):
    TITLE = f"Gépelés ({plat.OS_NAME})"
    DELAYS = ["250 ms", "500 ms", "750 ms", "1 s"]

    def __init__(self, win):
        super().__init__(win)
        r, self.delay = labeled_slider("Ismétlés késl.", 0, 3, 1); self.lay.addLayout(r)
        r, self.rate = labeled_slider("Ismétlés sebes.", 0, 31, 31); self.lay.addLayout(r)
        h = QLabel("Mennyi idő után és milyen gyorsan ismétlődik egy lenyomva tartott billentyű. "
                   "Minden billentyűzetre érvényes."); h.setObjectName("hint"); h.setWordWrap(True); self.lay.addWidget(h)
        self.delay.valueChanged.connect(lambda v: self._later("set_keyboard_delay", v))
        self.rate.valueChanged.connect(lambda v: self._later("set_keyboard_rate", v))

    def load(self):
        from .devices import winsys
        s = winsys.keyboard_settings()
        self.delay.setValue(s["delay"]); self.rate.setValue(s["rate"])


class PointerCard(WinCard):
    TITLE = f"Érzékenység ({plat.OS_NAME})"

    def __init__(self, win):
        super().__init__(win)
        r, self.speed = labeled_slider("Mutató sebesség", 1, 20, 10); self.lay.addLayout(r)
        r, self.wheel = labeled_slider("Görgetés (sor)", 1, 20, 3)
        if plat.IS_WIN:  # no such desktop setting on Linux
            self.lay.addLayout(r)
        else:
            self.wheel.hide()
        r, self.dbl = labeled_slider("Dupla katt. idő", 200, 900, 500, " ms"); self.lay.addLayout(r)
        row = QHBoxLayout()
        self.precision = QCheckBox("Mutató pontosítása (gyorsítás)"); row.addWidget(self.precision)
        self.swap = QCheckBox("Bal és jobb gomb csere"); row.addWidget(self.swap); row.addStretch(1)
        self.lay.addLayout(row)
        h = QLabel(f"A DPI-től függetlenül, minden egérre érvényes {plat.OS_NAME}-beállítások."); h.setObjectName("hint")
        self.lay.addWidget(h)
        self.speed.valueChanged.connect(lambda v: self._later("set_mouse_speed", v))
        self.wheel.valueChanged.connect(lambda v: self._later("set_wheel_lines", v))
        self.dbl.valueChanged.connect(lambda v: self._later("set_double_click", v))
        self.precision.toggled.connect(lambda v: self._later("set_precision", v))
        self.swap.toggled.connect(lambda v: self._later("set_swap_buttons", v))

    def load(self):
        from .devices import winsys
        s = winsys.mouse_settings()
        self.speed.setValue(s["speed"]); self.dbl.setValue(s["double_click"])
        if s["wheel"] is not None:
            self.wheel.setValue(min(20, s["wheel"]))
        self.precision.setChecked(s["precision"]); self.swap.setChecked(s["swap"])


# --------------------------------------------------------------------------- keyboard
class KeyboardPage(Page):
    def __init__(self, win):
        super().__init__(win, "keyboard", "Billentyűzet", "Keresés…")
        c1, l1 = card("Effekt")
        grid, self.effects = chip_grid(keyboard.EFFECTS, 4, 0)
        self.effects.setParent(self)
        self.effects.idToggled.connect(lambda *_: self._sync())
        l1.addLayout(grid)

        c2, l2 = card("Beállítások")
        r, self.brightness = labeled_slider("Fényerő", 0, keyboard.LEVEL_MAX, 4); l2.addLayout(r)
        r, self.speed = labeled_slider("Sebesség", 0, keyboard.LEVEL_MAX, 2); l2.addLayout(r)

        c3, l3 = card("Szín")
        pal = QHBoxLayout(); pal.setSpacing(10)
        self.palette = QButtonGroup(self)
        for i, col in enumerate(keyboard.PALETTE + ["multi"]):
            s = Swatch(col, 34, pickable=False, checkable=True)
            s.setToolTip("Többszínű" if col == "multi" else col)
            self.palette.addButton(s, i); pal.addWidget(s)
        pal.addStretch(1)
        self.pal_box = QWidget(); self.pal_box.setLayout(pal)
        self.custom_row = QWidget(); cr = QHBoxLayout(self.custom_row); cr.setContentsMargins(0, 0, 0, 0)
        cr.addWidget(QLabel("Egyéni szín")); self.rgb = Swatch("#8b5cff", 38); cr.addWidget(self.rgb); cr.addStretch(1)
        self.color_hint = QLabel(); self.color_hint.setObjectName("hint")
        l3.addWidget(self.pal_box); l3.addWidget(self.custom_row); l3.addWidget(self.color_hint)

        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(c2, 1); row.addWidget(c3, 1)
        self.view = preview.KeyboardView(self.config); self.view.setMinimumHeight(200)
        btns = QHBoxLayout(); btns.addStretch(1)
        b = QPushButton("Alkalmazás"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply); btns.addWidget(b)
        self.pcard = preview_card(self.view, "Élő előnézet")
        self.light_box, _ = box(self.pcard, c1, row, btns)
        self.unsupported = unsupported_card(win, "billentyűzetet")
        self.typing = TypingCard(win)
        self.outer.addWidget(self.light_box); self.outer.addWidget(self.unsupported); self.outer.addWidget(self.typing)
        self.outer.addStretch(1)
        self.load(win.cfg["keyboard"])
        self.set_device(None, searching=True)

    def set_device(self, dev, searching=False):
        """Show full lighting control for a supported keyboard, otherwise only the Windows settings."""
        ok = bool(dev and dev.driver)
        self.light_box.setVisible(ok)
        self.unsupported.setVisible(not ok and not searching)
        set_unsupported_text(self.unsupported, dev, self.win.has_rgb(dev))
        self.sub.setText("Keresés…" if searching else
                         f"{dev.title}{' · ' + dev.maker if dev.maker else ''} · {dev.key}" if dev else "Nincs csatlakoztatva")
        ctrl = None if ok else self.win.rgb_ctrl_for(dev)
        if getattr(self, "orgb", None):
            self.orgb.set_controller(ctrl)
        self.set_present(None if not dev else "full" if ok else "openrgb" if ctrl else "basic")
        if dev:
            set_card_title(self.pcard, f"Élő előnézet · így világít: {dev.title}")

    def load(self, c):
        self.effects.button(c["effect"]).setChecked(True)
        self.brightness.setValue(c["brightness"]); self.speed.setValue(c["speed"])
        self.palette.button(c["color_index"]).setChecked(True)
        self.rgb.set_color(c["rgb"])
        self._sync()

    def _sync(self):
        e = self.effects.checkedId()
        steady = e == keyboard.STEADY
        self.custom_row.setVisible(steady)
        self.pal_box.setVisible(not steady and e in keyboard.PALETTE_EFFECTS)
        self.color_hint.setText("" if steady or e in keyboard.PALETTE_EFFECTS else "Ez az effekt saját színeket használ.")

    def config(self):
        return {"effect": self.effects.checkedId(), "brightness": self.brightness.value(), "speed": self.speed.value(),
                "color_index": self.palette.checkedId(), "rgb": self.rgb.color}

    def apply(self):
        c = self.config()
        self.win.cfg["keyboard"] = c; settings.save(self.win.cfg)
        self.run(apply_keyboard, c, ok="Billentyűzet beállítva.", coalesce="kb")


def apply_keyboard(c):
    rgb = QColor(c["rgb"])
    keyboard.apply_effect(c["effect"], c["brightness"], c["speed"], c["color_index"], (rgb.red(), rgb.green(), rgb.blue()))


def apply_mouse(c):
    mouse.apply_lighting(c["mode"], c["speed"], c["brightness"], c["direction"], c["color"])


# --------------------------------------------------------------------------- mouse
class MousePage(Page):
    def __init__(self, win):
        super().__init__(win, "mouse", "Egér", "Keresés…")
        self._loading = False
        c1, l1 = card("Világítási mód")
        grid, self.modes = chip_grid([m[1] for m in mouse.MODES], 4, 0)
        self.modes.setParent(self)
        self.modes.idToggled.connect(lambda *_: self._sync())
        l1.addLayout(grid)
        r, self.speed = labeled_slider("Sebesség", 0, mouse.SPEED_MAX, 2); self.speed_w = QWidget(); self.speed_w.setLayout(r)
        r, self.bri = labeled_slider("Fényerő", 0, mouse.BRIGHTNESS_MAX, 7); self.bri_w = QWidget(); self.bri_w.setLayout(r)
        self.dir = QCheckBox("Fordított irány")
        for w in (self.speed_w, self.bri_w, self.dir):
            l1.addWidget(w)

        cc, lc = card("Szín")
        crow = QHBoxLayout(); crow.setSpacing(10)
        self.color = Swatch("#8b5cff", 46)
        crow.addWidget(self.color)
        sep = QFrame(); sep.setFixedWidth(1); sep.setStyleSheet("background:#2a2739;"); crow.addWidget(sep)
        for col in PRESET_COLORS:
            s = Swatch(col, 30, pickable=False)
            s.clicked.connect(lambda _=False, c=col: self._set_color(c))
            crow.addWidget(s)
        crow.addStretch(1)
        lc.addLayout(crow)
        self.color_hint = QLabel(); self.color_hint.setObjectName("hint"); lc.addWidget(self.color_hint)
        self.color.changed.connect(lambda _: self._preview())

        c2, l2 = card("DPI szintek")
        hint = QLabel("A kijelölt szint az aktív. A DPI gombbal az egéren ezek között lépkedsz.")
        hint.setObjectName("hint"); l2.addWidget(hint)
        g = QGridLayout(); g.setHorizontalSpacing(14); g.setVerticalSpacing(6)
        self.level_dpi = []
        self.active = QButtonGroup(self)
        for i in range(mouse.LEVELS):
            col = QVBoxLayout(); col.setAlignment(Qt.AlignHCenter)
            lab = QLabel(f"{i + 1}. szint"); lab.setAlignment(Qt.AlignCenter); lab.setObjectName("hint")
            cb = QComboBox(); cb.addItems([str(v) for v in mouse.DPI_VALUES]); cb.setCurrentText("1600")
            rb = QCheckBox("aktív"); rb.setObjectName("hint")
            self.active.addButton(rb, i)
            for w in (lab, cb, rb):
                col.addWidget(w, 0, Qt.AlignHCenter)
            self.level_dpi.append(cb)
            g.addLayout(col, 0, i)
        self.active.button(0).setChecked(True)
        l2.addLayout(g)

        # live preview: lighting changes are sent automatically (debounced); they live in the mouse's RAM
        self._debounce = QTimer(self); self._debounce.setSingleShot(True); self._debounce.setInterval(150)
        self._debounce.timeout.connect(self.apply)
        self.modes.idToggled.connect(lambda _i, on: on and self._preview())
        for s in (self.speed, self.bri):
            s.valueChanged.connect(lambda *_: self._preview())
        self.dir.toggled.connect(lambda *_: self._preview())

        self.view = preview.MouseView(self.config); self.view.setFixedWidth(190)
        top = QHBoxLayout(); top.setSpacing(16)
        self.pcard = preview_card(self.view, "Élő előnézet")
        top.addWidget(self.pcard); top.addWidget(c1, 1)
        btns = QHBoxLayout()
        for text, fn in (("DPI beolvasása", self.read), ("DPI mentése az egérbe", self.save_dpi)):
            b = QPushButton(text); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor); b.clicked.connect(fn)
            btns.addWidget(b)
        btns.addStretch(1)
        b = QPushButton("Világítás alkalmazása"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply); btns.addWidget(b)
        self.light_box, _ = box(top, cc, c2, btns)
        self.unsupported = unsupported_card(win, "egeret")
        self.pointer = PointerCard(win)
        self.outer.addWidget(self.light_box); self.outer.addWidget(self.unsupported); self.outer.addWidget(self.pointer)
        self.outer.addStretch(1)
        self.load(win.cfg["mouse"])
        self.dev = None
        self.set_device(None, searching=True)

    def set_device(self, dev, searching=False):
        ok = bool(dev and dev.driver)
        self.dev = dev
        self.light_box.setVisible(ok)
        self.unsupported.setVisible(not ok and not searching)
        set_unsupported_text(self.unsupported, dev, self.win.has_rgb(dev))
        self.sub.setText("Keresés…" if searching else
                         f"{dev.title}{' · ' + dev.maker if dev.maker else ''} · {dev.key}" if dev else "Nincs csatlakoztatva")
        ctrl = None if ok else self.win.rgb_ctrl_for(dev)
        if getattr(self, "orgb", None):
            self.orgb.set_controller(ctrl)
        self.set_present(None if not dev else "full" if ok else "openrgb" if ctrl else "basic")
        if dev:
            set_card_title(self.pcard, f"Élő előnézet · {dev.title}")
            self._sync()

    def load(self, c):
        self._loading = True
        try:
            self.modes.button(mouse.MODE_IDS.index(c["mode"])).setChecked(True)
            self.speed.setValue(c["speed"]); self.bri.setValue(c["brightness"])
            self.dir.setChecked(bool(c["direction"])); self.color.set_color(c["color"])
            self._sync()
        finally:
            self._loading = False

    def _sync(self):
        m = mouse.MODES[self.modes.checkedId()]
        self.speed_w.setVisible(m[4]); self.bri_w.setVisible(m[5]); self.dir.setVisible(m[6])
        self.color.setEnabled(m[3])
        who = f"A(z) {self.dev.title}" if getattr(self, "dev", None) else "Az egér"
        self.color_hint.setText(f"{who} minden fényzónája (alsó csík, görgő, logó) egyszerre kapja meg a színt." if m[3]
                                else "Ez a mód saját színeket használ, a választott szín nem hat rá.")

    def _set_color(self, c):
        self.color.set_color(c)
        self._preview()

    def _preview(self):
        if not self._loading:
            self._debounce.start()

    def config(self):
        return {"mode": mouse.MODE_IDS[self.modes.checkedId()], "speed": self.speed.value(), "brightness": self.bri.value(),
                "direction": int(self.dir.isChecked()), "color": self.color.color}

    def apply(self):
        c = self.config(); self.win.cfg["mouse"] = c; settings.save(self.win.cfg)
        self.run(apply_mouse, c, ok="Egér világítás beállítva.", coalesce="mouse")

    def read(self):
        def show(res):
            values, active, _mask = res
            for cb, v in zip(self.level_dpi, values):
                cb.setCurrentText(str(v))
            self.active.button(active).setChecked(True)
        self.run(mouse.read_dpi, ok="DPI beolvasva az egérből.", done=show)

    def save_dpi(self):
        values = [int(cb.currentText()) for cb in self.level_dpi]
        c = self.config()

        def job():
            saved = mouse.write_dpi(values, self.active.checkedId())
            apply_mouse(c)  # reload clears RAM lighting -> send it again
            return saved
        self.run(job, ok="DPI elmentve az egérbe.")


# --------------------------------------------------------------------------- headset
class HeadsetPage(Page):
    def __init__(self, win):
        super().__init__(win, "headset", "Fejhallgató", "Keresés…")
        self._loading = False
        c1, l1 = card("Hang")
        r, self.spk = labeled_slider("Hangerő", 0, 100, 50, "%"); l1.addLayout(r)
        self.spk_mute = QCheckBox("Némítás"); l1.addWidget(self.spk_mute)
        c2, l2 = card("Mikrofon")
        mr = QHBoxLayout(); ml = QLabel("Jelszint"); ml.setFixedWidth(96); mr.addWidget(ml)
        self.meter = LevelMeter(); mr.addWidget(self.meter, 1); l2.addLayout(mr)
        r, self.mic_vol = labeled_slider("Érzékenység", 0, 100, 100, "%"); l2.addLayout(r)
        mm = QHBoxLayout()
        self.mic_mute = QCheckBox("Mikrofon némítása"); mm.addWidget(self.mic_mute)
        self.hard = QCheckBox("Erős némítás"); mm.addWidget(self.hard); mm.addStretch(1)
        self.hard.setToolTip(f"Némításkor letiltja a mikrofont a(z) {plat.OS_NAME} rendszerben. Olyan fejhallgatókhoz kell, "
                             f"amelyek figyelmen kívül hagyják a rendszer némítását. Az ismert ilyen típusoknál magától "
                             f"bekapcsol.")
        l2.addLayout(mm)
        mh = QLabel("Az erős némítás kikapcsolja a mikrofont a rendszerben, így a Discord és a játékok biztosan nem "
                    "hallanak. A jelszint méréséhez az oldal megnyitja a mikrofont (nem rögzít semmit), ezért közben a "
                    "rendszer használatban lévőnek jelzi.")
        mh.setObjectName("hint"); mh.setWordWrap(True); l2.addWidget(mh)

        # live picture of the headset: light colour, sound waves from the ear cups and the microphone
        self._mic_lvl = self._spk_lvl = 0.0
        self.view = preview.HeadsetView(self._view_state)
        pc, pl = card("Élő előnézet")
        self.pcard = pc
        pl.addWidget(self.view, 1)
        lr = QHBoxLayout(); ll = QLabel("Fény színe a képen"); ll.setObjectName("hint"); lr.addWidget(ll); lr.addStretch(1)
        self.light = Swatch(win.cfg["headset"]["light"], 26)
        self.light.setToolTip("Állítsd arra a színre, amilyennel a fejhallgatód világít (csak a képhez)")
        self.light.changed.connect(self._light_changed); lr.addWidget(self.light)
        multi = Swatch("multi", 26, pickable=False); multi.setToolTip("Színváltó")
        multi.clicked.connect(lambda: (self.light.set_color("multi"), self._light_changed("multi"))); lr.addWidget(multi)
        pl.addLayout(lr); pc.setMaximumWidth(300); pc.setMinimumWidth(1)
        right = QVBoxLayout(); right.setSpacing(16); right.addWidget(c1); right.addWidget(c2)
        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(pc); row.addLayout(right, 1)
        self.outer.addLayout(row)

        c3, l3 = card("Hangeszközök")
        g = QGridLayout(); g.setHorizontalSpacing(14); g.setVerticalSpacing(10)
        self.out_sel, self.in_sel = QComboBox(), QComboBox()
        for i, (label, cb, kind) in enumerate((("Kimenet", self.out_sel, "out"), ("Bemenet", self.in_sel, "in"))):
            lab = QLabel(label); lab.setFixedWidth(96); g.addWidget(lab, i, 0); g.addWidget(cb, i, 1)
            cb.activated.connect(lambda _i, cb=cb, kind=kind: self._pick_device(cb, kind))
        g.setColumnStretch(1, 1); l3.addLayout(g)
        h = QLabel(f"A kiválasztott eszköz lesz a(z) {plat.OS_NAME} alapértelmezett hangeszköze."); h.setObjectName("hint")
        l3.addWidget(h)
        self.light_slot = QVBoxLayout(); self.outer.addLayout(self.light_slot)  # filled once the RGB page exists
        self.outer.addWidget(c3)
        from .pages2 import EqCard
        self.eq = EqCard(win); self.outer.addWidget(self.eq); self.outer.addStretch(1)
        self.spk.valueChanged.connect(lambda v: self._set("set_volume", "speaker", v))
        self.mic_vol.valueChanged.connect(lambda v: self._set("set_volume", "mic", v))
        self.spk_mute.toggled.connect(lambda v: self._mute("speaker", v))
        self.mic_mute.toggled.connect(lambda v: self._mute("mic", v))
        self.hard.toggled.connect(self._hard_changed)
        # keep the page in sync with changes made elsewhere (Windows mixer, headset buttons)
        self.sync = QTimer(self); self.sync.setInterval(1500); self.sync.timeout.connect(lambda: self.refresh(quiet=True))
        self.meter_timer = QTimer(self); self.meter_timer.setInterval(50); self.meter_timer.timeout.connect(self._meter)
        self.monitor = None

    def show_light(self, color):
        """Real headset light changed: show the same colour on the picture."""
        if color:
            self.light.set_color(color); self._light_changed(color)

    def _view_state(self):
        return {"light": self.light.color, "mic": self._mic_lvl, "spk": self._spk_lvl,
                "mic_muted": self.mic_mute.isChecked()}

    def _light_changed(self, c):
        self.win.cfg["headset"]["light"] = c; settings.save(self.win.cfg)

    def _meter(self):
        """The page keeps the microphone open itself, so the level shows even when no program uses it."""
        if not self.window().isActiveWindow():  # another program in front: 5 updates a second are enough
            self._meter_skip = (getattr(self, "_meter_skip", 0) + 1) % 4
            if self._meter_skip:
                return
        hs = headset_mod()
        try:
            if self.mic_mute.isChecked():
                if self.monitor:
                    self.monitor.stop()
                mic = 0.0
            else:
                if self.monitor is None:
                    self.monitor = hs.MicMonitor()
                if self.monitor.capture is None and not self.monitor.start():
                    mic = 0.0
                else:
                    mic = self.monitor.level()
            spk = hs.speaker_peak()
        except Exception:  # noqa: BLE001 - device unplugged etc.
            mic = spk = 0.0
            if self.monitor:
                self.monitor.stop()
        self.meter.set_level(mic)
        self._mic_lvl = max(mic, self._mic_lvl * 0.8)
        self._spk_lvl = max(spk, self._spk_lvl * 0.85)

    def _fill_devices(self):
        hs = headset_mod()
        for cb, kind in ((self.out_sel, "out"), (self.in_sel, "in")):
            if cb.view().isVisible():
                continue
            try:
                items, default = hs.list_devices(kind)
            except Exception:  # noqa: BLE001
                continue
            if [cb.itemData(i) for i in range(cb.count())] == [i for i, _ in items] and cb.currentData() == default:
                continue
            cb.blockSignals(True); cb.clear()
            for dev_id, name in items:
                cb.addItem(name, dev_id)
            if not items:
                cb.addItem("Nincs elérhető eszköz", None)
            idx = cb.findData(default)
            cb.setCurrentIndex(max(0, idx)); cb.blockSignals(False)

    def _save_audio(self):
        ids = headset_mod().current_ids()
        a = self.win.cfg["audio"]
        a["out"], a["in"] = ids["out"], ids["in"]
        settings.save(self.win.cfg)

    def _hard_changed(self, on):
        if self._loading:
            return
        self.win.cfg["audio"]["hard_mute"] = on
        hs = headset_mod(); ids = hs.current_ids()
        hs.configure(ids["out"], ids["in"], on); self._save_audio()

    def _pick_device(self, cb, kind):
        dev = cb.currentData()
        if not dev:
            return
        if kind == "in" and self.monitor:
            self.monitor.stop()
        try:
            headset_mod().set_default(kind, dev)
            self._save_audio()
            self.win.status(f"{'Kimenet' if kind == 'out' else 'Bemenet'}: {cb.currentText()}")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)
        self.refresh(quiet=True)

    def _set(self, fn, kind, value):
        if self._loading:
            return
        try:
            getattr(headset_mod(), fn)(kind, value)
        except Exception as e:  # noqa: BLE001
            self.win.status(str(e), error=True)

    def _mute(self, kind, on):
        if self._loading:
            return
        what = "Fejhallgató" if kind == "speaker" else "Mikrofon"
        if kind == "mic" and self.monitor:
            self.monitor.stop()
        try:
            headset_mod().set_mute(kind, on)
            if kind == "mic":
                self._save_audio()  # a hard-muted microphone must be found again after a restart
            self.win.status(f"{what} {'némítva' if on else 'bekapcsolva'}.")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)
            self.refresh(quiet=True)

    def refresh(self, quiet=False):
        """quiet = the 1.5 s background sync: volume and mute every time; the device lists and names (slow: every
        Windows audio device is read) only every 8th time - plugging something in triggers a full scan anyway."""
        self._ticks = getattr(self, "_ticks", 0) + 1
        if quiet and not self.window().isActiveWindow() and self._ticks % 4:
            return  # another program (a game) is in front: every 6 s is enough
        heavy = not quiet or self._ticks % 8 == 1
        if heavy:
            self._fill_devices()
        try:
            st = headset_mod().get_state()
        except Exception as e:  # noqa: BLE001
            if not quiet:
                self.win.status(str(e), error=True)
            return
        if heavy:
            self.set_names()
        if self.spk.isSliderDown() or self.mic_vol.isSliderDown():
            return
        self._loading = True
        try:
            if "speaker" in st:
                self.spk.setValue(st["speaker"]["volume"]); self.spk_mute.setChecked(st["speaker"]["mute"])
            if "mic" in st:
                m = st["mic"]
                self.mic_mute.setChecked(m["mute"]); self.hard.setChecked(m["hard"])
                self.mic_vol.setEnabled(m["volume"] is not None)
                if m["volume"] is not None:
                    self.mic_vol.setValue(m["volume"])
        finally:
            self._loading = False

    def set_names(self):
        try:
            n = headset_mod().names()
        except Exception:  # noqa: BLE001
            n = {"out": None, "in": None}
        parts = [x for x in (n["out"], n["in"]) if x]
        self.sub.setText(" · ".join(parts) if parts else "Nincs hangeszköz")
        self.set_present("full" if parts else None)
        short = audio_short(n["out"] or n["in"])
        set_card_title(self.pcard, f"Élő előnézet · {short}" if short else "Élő előnézet")

    def showEvent(self, e):
        super().showEvent(e)
        self.refresh(); self.sync.start(); self.meter_timer.start()

    def hideEvent(self, e):
        super().hideEvent(e)
        self.sync.stop(); self.meter_timer.stop()
        if self.monitor:
            self.monitor.stop()  # release the microphone as soon as the page is not visible


# --------------------------------------------------------------------------- sync / combos
class SyncPage(Page):
    def __init__(self, win):
        super().__init__(win, "sync", "Szinkron", "Egy szín vagy kombó minden eszközre egyszerre")
        self.pill.hide()
        u = win.cfg["unified"]
        keys = list(combos.UNIFIED)

        c1, l1 = card("Egységes szín")
        top = QHBoxLayout(); top.setSpacing(10)
        self.color = Swatch(u["color"], 52); top.addWidget(self.color)
        sep = QFrame(); sep.setFixedWidth(1); sep.setStyleSheet("background:#2a2739;"); top.addWidget(sep)
        for col in PRESET_COLORS:
            s = Swatch(col, 30, pickable=False)
            s.clicked.connect(lambda _=False, c=col: self.color.set_color(c))
            top.addWidget(s)
        top.addStretch(1)
        l1.addLayout(top)
        grid, self.effect = chip_grid([combos.UNIFIED[k][0] for k in keys], 4, keys.index(u["effect"]))
        self.effect.setParent(self)
        self._keys = keys
        l1.addLayout(grid)
        r, self.bri = labeled_slider("Fényerő", 0, 100, u["brightness"], "%"); l1.addLayout(r)
        r, self.speed = labeled_slider("Sebesség", 0, 100, u["speed"], "%"); l1.addLayout(r)
        note = QLabel("A szín minden támogatott világítású eszközre kerül (billentyűzet, egér). A billentyűzet a "
                      "Lélegzés effektnél a hozzá legközelebbi beépített színt használja.")
        note.setObjectName("hint"); note.setWordWrap(True); l1.addWidget(note)
        b = QPushButton("Alkalmazás mindenre"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply_unified)
        br = QHBoxLayout(); br.addStretch(1); br.addWidget(b); l1.addLayout(br)

        c2, self.l2 = card("Kombók")
        h = QLabel("Kész színösszeállítások: kattintásra a billentyűzet, az egér, a fejhallgató, a gépház és a "
                   "LED-szalagok is átváltanak (amelyiknél be van jelölve: „A kombók és a Szinkron is állítsák”). "
                   "A jelenlegi beállítást elmentheted saját kombóként.")
        h.setObjectName("hint"); h.setWordWrap(True); self.l2.addWidget(h)
        self.grid = QGridLayout(); self.grid.setSpacing(10); self.l2.addLayout(self.grid)
        sb = QPushButton("＋  Jelenlegi mentése kombóként"); sb.setObjectName("ghost"); sb.setCursor(Qt.PointingHandCursor)
        sb.clicked.connect(self.save_combo)
        sr = QHBoxLayout(); sr.addWidget(sb); sr.addStretch(1); self.l2.addLayout(sr)

        self._hover = None
        self.desk = preview.DeskView(self._desk_cfg); self.desk.setMinimumHeight(230)
        self.desk_card = preview_card(self.desk, "Élő előnézet · az asztalod")
        self.outer.addWidget(self.desk_card); self.outer.addWidget(c1); self.outer.addWidget(c2); self.outer.addStretch(1)
        self.build_combos()

    def _light(self):
        return self.win.cfg["headset"]["light"]

    def _desk_cfg(self):
        c = self._hover or self.win.cfg
        return c["keyboard"], c["mouse"], self._light()

    def _hovered(self, combo):
        self._hover = combo
        t = self.desk_card.findChild(QLabel)
        if t:
            t.setText(f"ÉLŐ ELŐNÉZET · {combo['name'].upper()}" if combo else "ÉLŐ ELŐNÉZET · AZ ASZTALOD")

    def build_combos(self):
        while self.grid.count():
            w = self.grid.takeAt(0).widget()
            if w:
                w.deleteLater()
        items = [(c, False) for c in combos.PRESETS] + [(c, True) for c in self.win.cfg.get("combos", [])]
        for i, (c, custom) in enumerate(items):
            t = ComboCard(c, self._light, custom)
            t.hovered.connect(self._hovered)
            t.clicked.connect(lambda _=False, c=c: self.win.apply_combo(c))
            if custom:
                t.setContextMenuPolicy(Qt.CustomContextMenu)
                t.customContextMenuRequested.connect(lambda pos, c=c, t=t: self._combo_menu(c, t, pos))
            self.grid.addWidget(t, i // 4, i % 4)

    def _combo_menu(self, combo, tile, pos):
        m = QMenu(self)
        act = m.addAction("Kombó törlése")
        if m.exec(tile.mapToGlobal(pos)) == act:
            self.win.cfg["combos"].remove(combo); settings.save(self.win.cfg); self.build_combos()

    def save_combo(self):
        name, ok = QInputDialog.getText(self, "Saját kombó", "A kombó neve:",
                                        text=f"Saját {len(self.win.cfg.get('combos', [])) + 1}")
        if ok and name.strip():
            self.win.cfg.setdefault("combos", []).append({"name": name.strip()[:24],
                                                           "keyboard": copy.deepcopy(self.win.cfg["keyboard"]),
                                                           "mouse": copy.deepcopy(self.win.cfg["mouse"])})
            settings.save(self.win.cfg); self.build_combos()
            self.win.status(f"„{name.strip()}” kombó elmentve.")

    def apply_unified(self):
        u = {"effect": self._keys[self.effect.checkedId()], "color": self.color.color,
             "brightness": self.bri.value(), "speed": self.speed.value()}
        self.win.cfg["unified"] = u
        c = combos.unified(u["effect"], u["color"], u["brightness"], u["speed"])
        c["name"] = "Egységes szín"
        self.win.apply_combo(c)


# --------------------------------------------------------------------------- devices (scanner)
KIND_HU = {"keyboard": "Billentyűzet", "mouse": "Egér", "other": "Egyéb"}


class ManualDialog(QDialog):
    """Add a keyboard/mouse by hand: pick a detected device (or type VID:PID) and the driver to use.
    A lighting driver is accepted only if the device has the HID collection that driver talks to."""

    def __init__(self, parent, devices, preselect=None):
        super().__init__(parent)
        from .devices import scan
        self.scan = scan
        self.setWindowTitle("Eszköz hozzáadása kézzel")
        self.setMinimumWidth(520)
        lay = QVBoxLayout(self); lay.setContentsMargins(22, 20, 22, 18); lay.setSpacing(12)
        t = QLabel("Eszköz hozzáadása kézzel"); t.setObjectName("pageTitle"); t.setStyleSheet("font-size:20px;")
        lay.addWidget(t)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(10)
        self.dev = QComboBox()
        self.devices = devices
        for d in devices:
            self.dev.addItem(f"{d.title}  ({d.key})", d.key)
        self.dev.addItem("Nincs a listán – azonosító megadása…", "")
        self.vidpid = QLineEdit(); self.vidpid.setPlaceholderText("VID:PID, pl. 30FA:1040 (Eszközkezelő → Hardverazonosítók)")
        self.kind = QComboBox(); self.kind.addItem("Billentyűzet", "keyboard"); self.kind.addItem("Egér", "mouse")
        self.driver = QComboBox()
        for i, (lab, w) in enumerate((("Eszköz", self.dev), ("Azonosító", self.vidpid), ("Típus", self.kind),
                                       ("Vezérlő", self.driver))):
            l = QLabel(lab); l.setFixedWidth(80); g.addWidget(l, i, 0); g.addWidget(w, i, 1)
        lay.addLayout(g)
        self.info = QLabel(); self.info.setObjectName("hint"); self.info.setWordWrap(True); lay.addWidget(self.info)
        self.err = QLabel(); self.err.setWordWrap(True); self.err.setStyleSheet("color:#ff7b93;"); lay.addWidget(self.err)
        bb = QHBoxLayout(); bb.addStretch(1)
        cancel = QPushButton("Mégse"); cancel.setObjectName("ghost"); cancel.clicked.connect(self.reject)
        ok = QPushButton("Hozzáadás"); ok.setObjectName("primary"); ok.clicked.connect(self._accept)
        bb.addWidget(cancel); bb.addWidget(ok); lay.addLayout(bb)
        self.dev.currentIndexChanged.connect(self._dev_changed)
        self.kind.currentIndexChanged.connect(self._fill_drivers)
        self.driver.currentIndexChanged.connect(self._info)
        if preselect:
            self.dev.setCurrentIndex(max(0, self.dev.findData(preselect)))
        self._dev_changed()
        self.result_binding = None

    def _dev_changed(self):
        key = self.dev.currentData()
        self.vidpid.setEnabled(not key)
        d = next((x for x in self.devices if x.key == key), None)
        if d and d.kind in ("keyboard", "mouse"):
            self.kind.setCurrentIndex(0 if d.kind == "keyboard" else 1)
        self._fill_drivers()

    def _fill_drivers(self):
        kind = self.kind.currentData()
        self.driver.blockSignals(True); self.driver.clear()
        for drv_id, drv in self.scan.DRIVERS.items():
            if drv["kind"] == kind:
                self.driver.addItem(drv["name"], drv_id)
        self.driver.addItem("Csak rendszerbeállítások (minden eszközzel biztonságos)", "")
        self.driver.blockSignals(False)
        self._info()

    def _info(self):
        if self.driver.currentData():
            self.info.setText("A világítás-vezérlőt csak akkor rendelem hozzá, ha az eszköz ugyanazt a vezérlő "
                              "csatornát tartalmazza, amit ez a protokoll használ. Akkor válaszd, ha az eszközöd egy "
                              "támogatott típus átnevezett változata (ugyanaz a gyártó/chip).")
        else:
            self.info.setText("Az eszköz a rendszer beállításaival (érzékenység, gépelés) kezelhető, a Kheta Tool "
                              "nem küld rá parancsot.")
        self.err.clear()

    def _accept(self):
        key = self.dev.currentData() or self.vidpid.text()
        try:
            vid, pid = self.scan.parse_key(key)
        except ValueError:
            self.err.setText("Érvénytelen azonosító. Formátum: VID:PID, pl. 30FA:1040."); return
        key = self.scan.key_of(vid, pid)
        drv = self.driver.currentData()
        connected = any(d.key == key for d in self.devices)
        if drv and connected and not self.scan.compatible(vid, pid, drv):
            self.err.setText("Ez az eszköz nem kompatibilis ezzel a vezérlővel (hiányzik a vezérlő csatornája), "
                             "ezért biztonsági okból nem rendelem hozzá. Válaszd a „Csak rendszerbeállítások” "
                             "lehetőséget."); return
        self.result_binding = (key, {"driver": drv or None, "kind": self.kind.currentData()})
        self.accept()


class DevicesPage(Page):
    def __init__(self, win):
        super().__init__(win, "scan", "Eszközök", "Felismert perifériák és a támogatásuk")
        self.pill.hide()
        self.devices, self.pick = [], {}
        c, l = card("Felismert billentyűzetek és egerek")
        self.list_lay = QVBoxLayout(); self.list_lay.setSpacing(8); l.addLayout(self.list_lay)
        self.other_btn = QPushButton(); self.other_btn.setObjectName("ghost"); self.other_btn.setCheckable(True)
        self.other_btn.setCursor(Qt.PointingHandCursor); self.other_btn.toggled.connect(lambda *_: self._render())
        self.other_lay = QVBoxLayout(); self.other_lay.setSpacing(8)
        r = QHBoxLayout(); r.addWidget(self.other_btn); r.addStretch(1); l.addLayout(r); l.addLayout(self.other_lay)
        btns = QHBoxLayout()
        b = QPushButton("⟳  Újraszkennelés"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: win.rescan(manual=True)); btns.addWidget(b)
        btns.addStretch(1)
        b = QPushButton("＋  Eszköz hozzáadása kézzel"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: self.add_manual()); btns.addWidget(b)
        l.addLayout(btns)

        c2, l2 = card("Hang")
        self.audio = QLabel("Keresés…"); self.audio.setWordWrap(True); l2.addWidget(self.audio)
        c3, l3 = card("Mit jelent?")
        for color, title, text in (
                ("#5ff0a8", "Teljes támogatás", "a világítás (színek, effektek) és – egérnél – a DPI is állítható."),
                ("#ffd36b", "Alap támogatás", "a gyártó saját vezérlése nem ismert, de a rendszer beállításai "
                                              "(mutató sebesség, görgetés, gépelés, hang) állíthatók."),
                ("#9d9ab4", "Kézi hozzáadás", "ha egy eszközt nem ismer fel automatikusan (pl. átnevezett típus), "
                                              "itt hozzárendelheted egy vezérlőhöz.")):
            lab = QLabel(f"<span style='color:{color}; font-weight:700'>●&nbsp; {title}:</span> {text}")
            lab.setWordWrap(True); lab.setObjectName("hint"); l3.addWidget(lab)
        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(c2, 1); row.addWidget(c3, 2)
        c4, l4 = card("RGB eszközök (OpenRGB – minden márka)")
        self.rgb_lay = QVBoxLayout(); self.rgb_lay.setSpacing(6); l4.addLayout(self.rgb_lay)
        b = QPushButton("RGB eszközök oldal"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: win.go_page(win.rgb)); r4 = QHBoxLayout(); r4.addWidget(b); r4.addStretch(1); l4.addLayout(r4)
        self.outer.addWidget(c); self.outer.addWidget(c4); self.outer.addLayout(row); self.outer.addStretch(1)
        self.show_rgb([], False)

    def show_devices(self, devices, pick, audio_names):
        self.devices, self.pick = devices, pick
        parts = [f"<b>Kimenet:</b> {audio_names.get('out') or '—'}", f"<b>Bemenet:</b> {audio_names.get('in') or '—'}"]
        self.audio.setText("<br>".join(parts) + "<br><span style='color:#75728c'>A Fejhallgató oldalon bármely "
                                                 "hangeszközt kiválaszthatod.</span>")
        self._render()

    def _clear(self, lay):
        while lay.count():
            w = lay.takeAt(0).widget()
            if w:
                w.deleteLater()

    def _render(self):
        self._clear(self.list_lay); self._clear(self.other_lay)
        main = [d for d in self.devices if d.kind in ("keyboard", "mouse")]
        other = [d for d in self.devices if d.kind == "other"]
        for d in main:
            self.list_lay.addWidget(self._row(d))
        if not main:
            lab = QLabel("Nem találtam billentyűzetet vagy egeret."); lab.setObjectName("hint"); self.list_lay.addWidget(lab)
        self.other_btn.setText(f"{'▾' if self.other_btn.isChecked() else '▸'}  Egyéb USB eszközök ({len(other)})")
        self.other_btn.setVisible(bool(other))
        if self.other_btn.isChecked():
            for d in other:
                self.other_lay.addWidget(self._row(d))

    def _row(self, d):
        f = QFrame(); f.setObjectName("row")
        h = QHBoxLayout(f); h.setContentsMargins(14, 10, 14, 10); h.setSpacing(12)
        ic = QLabel(); ic.setPixmap(icons.nav_icon(d.kind if d.kind != "other" else "scan", "#cfcfe0", 28).pixmap(28, 28))
        h.addWidget(ic)
        t = QVBoxLayout(); t.setSpacing(1)
        active = self.pick.get(d.kind) is d
        name = QLabel(d.title + ("  · vezérelve" if active else "")); name.setStyleSheet("font-weight:600;")
        sub = QLabel(" · ".join(x for x in (KIND_HU[d.kind], d.maker, d.key, "kézzel hozzáadva" if d.manual else "") if x))
        sub.setObjectName("hint")
        t.addWidget(name); t.addWidget(sub); h.addLayout(t, 1)
        ctrl = None if d.driver else self.win.rgb_ctrl_for(d)
        if d.kind != "other" or ctrl:
            level = "full" if d.driver else "openrgb" if ctrl else "basic"
            chip = QLabel({"full": "Teljes támogatás", "openrgb": "Teljes (OpenRGB)", "basic": "Alap támogatás"}[level])
            chip.setObjectName("pill"); chip.setStyleSheet(Page.PILLS[level][1]); h.addWidget(chip)
            why = QLabel({"full": "Kheta Tool saját vezérlő: világítás, effektek" + (", DPI" if d.kind == "mouse" else ""),
                          "openrgb": f"világítás az OpenRGB-n át ({len(ctrl.leds)} LED"
                                     f"{', billentyűnként' if ctrl and ctrl.keymap else ''})" if ctrl else "",
                          "basic": "a rendszer beállításai működnek; a világítás gyártói vezérlését "
                                   + ("az OpenRGB sem ismeri" if self.win.rgb_shown or openrgb_running() else
                                      "az OpenRGB még nem vizsgálta")}[level])
            why.setObjectName("hint"); t.addWidget(why)
        if d.manual:
            b = QPushButton("Eltávolítás"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, k=d.key: self.remove_binding(k)); h.addWidget(b)
        elif not d.driver:
            b = QPushButton("Hozzárendelés…"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, k=d.key: self.add_manual(k)); h.addWidget(b)
        # vendor software launcher: for everything not fully controlled by Kheta Tool / OpenRGB
        from . import vendorapp
        va = vendorapp.get(self.win.cfg, d.key)
        if va:
            b = QPushButton("Gyári program ▸"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
            b.setToolTip(va["target"]); b.clicked.connect(lambda _=False, t=va["target"]: self._open_vendor(t)); h.addWidget(b)
        if va or not d.driver:
            b = QPushButton("⚙" if va else "Gyári program…"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.setToolTip("Gyári program vagy letöltési oldal megadása")
            b.clicked.connect(lambda _=False, d=d: self._edit_vendor(d)); h.addWidget(b)
        if d.kind in ("keyboard", "mouse") and not active:
            b = QPushButton("Ezt állítsd"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, d=d: self.win.choose_device(d.kind, d.key)); h.addWidget(b)
        return f

    def _edit_vendor(self, d):
        from . import vendorapp
        if vendorapp.VendorDialog(self, self.win.cfg, d.key, d.title).exec():
            self._render(); self.win.status("Gyári program elmentve." if vendorapp.get(self.win.cfg, d.key) else "Gyári program törölve.")

    def _open_vendor(self, target):
        from . import vendorapp
        err = vendorapp.open_target(target)
        self.win.status(err or "Gyári program megnyitva.", error=bool(err))

    def show_rgb(self, ctrls, running):
        self._clear(self.rgb_lay)
        if not running:
            from .devices import openrgb
            inst = openrgb.installed()
            lab = QLabel("Az OpenRGB nincs bekapcsolva. Bekapcsolva a Kheta Tool több mint 500 márkás eszköz világítását "
                         "is felismeri és állítja – azoknál az eszközöknél is teljes támogatást adhat, amelyek most "
                         "„Alap” szintűek.")
            lab.setWordWrap(True); self.rgb_lay.addWidget(lab)
            b = QPushButton("OpenRGB bekapcsolása" if inst else
                            "OpenRGB nincs telepítve (futtasd újra a telepítőt)" if plat.IS_WIN else "OpenRGB telepítési útmutató")
            b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda: (self.win.go_page(self.win.rgb), self.win.rgb._action()))
            w = QWidget(); r = QHBoxLayout(w); r.setContentsMargins(0, 0, 0, 0); r.addWidget(b); r.addStretch(1)
            self.rgb_lay.addWidget(w)
        elif not ctrls:
            self.rgb_lay.addWidget(QLabel("Az OpenRGB fut, de nem talált általa vezérelhető további eszközt."))
        for c in ctrls:
            name = QLabel(f"●&nbsp; <b>{self.win.rgb.title_of(c)}</b> <span style='color:#75728c'>· "
                          f"{len(c.leds)} LED{' · billentyűnként színezhető' if c.keymap else ''}</span>")
            self.rgb_lay.addWidget(name)

    def add_manual(self, key=None):
        dlg = ManualDialog(self, self.devices, key)
        if dlg.exec() == QDialog.Accepted and dlg.result_binding:
            k, b = dlg.result_binding
            self.win.cfg.setdefault("bindings", {})[k] = b; settings.save(self.win.cfg)
            self.win.status(f"{k} hozzáadva."); self.win.rescan(manual=True)

    def remove_binding(self, key):
        self.win.cfg.get("bindings", {}).pop(key, None); settings.save(self.win.cfg)
        self.win.status(f"{key} kézi hozzárendelése törölve."); self.win.rescan(manual=True)


# --------------------------------------------------------------------------- window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.cfg = settings.load()
        self._jobs = set()
        self._latest = {}
        self.pool = QThreadPool.globalInstance(); self.pool.setMaxThreadCount(1)
        self.setWindowTitle("Kheta Tool")
        self.setWindowIcon(icons.logo_icon())
        self.resize(1180, 940); self.setMinimumSize(420, 420)
        # memory: hand back everything that is free, now and then (and 2 s after the window is hidden to the tray)
        self._trim = QTimer(self); self._trim.setInterval(30000); self._trim.timeout.connect(self._trim_now)
        self._trim.start(); self._later(8000, self._trim_now)

        root = QWidget(); root.setObjectName("root"); self.setCentralWidget(root)
        lay = QHBoxLayout(root); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(0)

        side = QFrame(); side.setObjectName("sidebar"); side.setFixedWidth(236)
        self.side, self._sl = side, None
        sl = QVBoxLayout(side); sl.setContentsMargins(16, 22, 16, 16); sl.setSpacing(6); self._sl = sl
        brand_row = QHBoxLayout(); brand_row.setSpacing(10)
        logo = QLabel(); logo.setPixmap(icons.logo_pixmap(44)); brand_row.addWidget(logo)
        bt = QVBoxLayout(); bt.setSpacing(0)
        b1 = QLabel("Kheta Tool"); b1.setObjectName("brand"); b2 = QLabel("Perifériavezérlő"); b2.setObjectName("brandSub")
        bt.addWidget(b1); bt.addWidget(b2); brand_row.addLayout(bt); brand_row.addStretch(1)
        self._brand_txt = [b1, b2]
        sl.addLayout(brand_row); sl.addSpacing(18)

        self.stack = QStackedWidget()
        self.devices, self.pick, self.rgb_shown = [], {}, []
        from .pages2 import DeviceChooser, MacroPage, RgbPage
        self.kb, self.ms, self.hs, self.sy = KeyboardPage(self), MousePage(self), HeadsetPage(self), SyncPage(self)
        self.dv = DevicesPage(self)
        self.rgb, self.mc = RgbPage(self), MacroPage(self)
        from .pages3 import CaseCard, StripPage
        self.strips = StripPage(self)
        from .pages4 import SystemPage
        self.sysp = SystemPage(self)
        from .pages5 import SpeedPage
        self.speed = SpeedPage(self)
        from .pages6 import MonitorPage
        self.monitor = MonitorPage(self)
        self.case = CaseCard(self); self.rgb.outer.insertWidget(2, self.case)
        from .pages2 import HeadsetLight, OrgbLight
        for page in (self.kb, self.ms):
            page.orgb = OrgbLight(self); page.orgb.hide()
            page.outer.insertWidget(page.outer.indexOf(page.unsupported) + 1, page.orgb)
        self.hs_light = HeadsetLight(self, self.hs); self.hs.light_slot.addWidget(self.hs_light)
        self.choosers = {"keyboard": DeviceChooser(self, "keyboard"), "mouse": DeviceChooser(self, "mouse")}
        self.kb.outer.insertWidget(1, self.choosers["keyboard"]); self.ms.outer.insertWidget(1, self.choosers["mouse"])
        self.nav = QButtonGroup(self)
        self.nav_btns = []
        pages = ((self.monitor, "monitor", "Monitor"), (self.kb, "keyboard", "Billentyűzet"), (self.ms, "mouse", "Egér"),
                 (self.hs, "headset", "Fejhallgató"), (self.sy, "sync", "Szinkron"),      # peripherals + the combos
                 (self.dv, "scan", "Eszközök"),                                               # devices, alone
                 (self.rgb, "rgb", "RGB eszközök"), (self.strips, "strip", "LED-szalagok"),   # other lights
                 (self.mc, "macro", "Makrók"),
                 (self.sysp, "system", "Rendszer"), (self.speed, "speed", "Speedtest"))
        resets = {self.monitor: None,
                  self.kb: (("keyboard",), "A billentyűzet világítása (effekt, szín, fényerő, sebesség) az alapértékekre áll."),
                  self.ms: (("mouse",), "Az egér világítása és beállításai az alapértékekre állnak."),
                  self.hs: (("headset", "audio", "eq"), "A fejhallgató világítása, a kiválasztott hangeszközök és az equalizer az alapértékekre állnak."),
                  self.sy: (("unified", "combos"), "A közös (szinkron) világítás és a mentett kombók törlődnek."),
                  self.dv: (("bindings", "chosen", "scanned_once", "vendor_apps"), "A kézzel hozzáadott eszközök, a választott eszközök és a gyártói programok hivatkozásai törlődnek."),
                  self.rgb: (("openrgb",), "Az RGB eszközök mentett színei és módjai törlődnek."),
                  self.strips: (("strips",), "A felvett LED-szalagok listája és színei törlődnek."),
                  self.mc: (("macros", "macros_on"), "FIGYELEM: az összes makró törlődik."),
                  self.sysp: (("overlay", "power", "sensors_auto", "sensors_off", "datalog"),
                              "A képernyő-kijelző, az áramfogyasztás-számoló és az adatnapló beállításai az alapértékekre állnak (a már elmentett naplófájlok megmaradnak)."),
                  self.speed: (("speedtest",), "A Speedtest beállításai és a mérési előzmények törlődnek.")}
        for pg, rv in resets.items():
            if rv:
                pg.enable_reset(*rv)
        self.page_index = {}
        for i, (page, icon, name) in enumerate(pages):
            self.page_index[page] = i
            sc = QScrollArea(); sc.setWidget(page); sc.setWidgetResizable(True); sc.setFrameShape(QFrame.NoFrame)
            sc.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
            responsive.attach(sc, page)
            self.stack.addWidget(sc)
            b = QPushButton(f"  {name}"); b.setObjectName("nav"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
            b.setIcon(icons.nav_icon(icon)); b.setIconSize(QSize(22, 22))
            b._label = f"  {name}"; b.setToolTip(name)
            self.nav.addButton(b, i); sl.addWidget(b); self.nav_btns.append(b)
            if i in (0, 4, 5, 7, 8):                # lines: after the peripherals, after Devices, after the lights, after Macros
                sl.addSpacing(10)
                line = QFrame(); line.setFixedHeight(1); line.setStyleSheet("background:#24212f;"); sl.addWidget(line)
                sl.addSpacing(10)
        self.nav.idClicked.connect(self._go)
        self.nav.button(0).setChecked(True)
        sl.addStretch(1)
        self.auto = QCheckBox("Beállítások betöltése indításkor"); self.auto.setChecked(bool(self.cfg.get("apply_on_start", True)))
        self.auto.setObjectName("hint")
        self.auto.toggled.connect(self._auto_changed)
        sl.addWidget(self.auto)
        self.upd = QCheckBox("Automatikus frissítés" if plat.IS_WIN else "Új verzió jelzése")
        self.upd.setChecked(bool(self.cfg.get("auto_update", True)))
        self.upd.setObjectName("hint"); self.upd.toggled.connect(self._upd_changed); sl.addWidget(self.upd)
        if plat.IS_LINUX:  # on Windows the installer offers this; on Linux it is one switch here
            self.login = QCheckBox("Indítás bejelentkezéskor"); self.login.setObjectName("hint")
            self.login.setChecked(plat.autostart_enabled()); self.login.toggled.connect(plat.set_autostart)
            sl.addWidget(self.login)

        main = QVBoxLayout(); main.setContentsMargins(0, 0, 0, 0); main.setSpacing(0)
        main.addWidget(self.stack, 1)
        bar = QFrame(); bar.setObjectName("statusBar"); bl = QHBoxLayout(bar); bl.setContentsMargins(34, 8, 34, 8)
        self.status_lbl = QLabel("Kész."); bl.addWidget(self.status_lbl); bl.addStretch(1)
        self.upd_btn = QPushButton(); self.upd_btn.setObjectName("primary"); self.upd_btn.setCursor(Qt.PointingHandCursor)
        self.upd_btn.setStyleSheet("padding: 4px 14px; font-size: 12px;"); self.upd_btn.hide()
        self.upd_btn.clicked.connect(lambda: self.install_update(self._update_info)); bl.addWidget(self.upd_btn)
        ver = QLabel(f"v{__version__}"); ver.setObjectName("hint"); bl.addWidget(ver)
        main.addWidget(bar)
        lay.addWidget(side); lay.addLayout(main, 1)

        # Devices are scanned on a background thread: at start, whenever Windows reports a device change
        # (WM_DEVICECHANGE, no polling) and, as a safety net, every 30 s.
        self.poll_pool = QThreadPool(self); self.poll_pool.setMaxThreadCount(1)
        self._scanning = False
        self._first_scan = True
        self._rescan_timer = QTimer(self); self._rescan_timer.setSingleShot(True); self._rescan_timer.setInterval(700)
        self._rescan_timer.timeout.connect(self.rescan)
        self.timer = QTimer(self); self.timer.timeout.connect(self.rescan); self.timer.start(30000)
        self._later(0, self.rescan)
        self.tray = None
        self.sync_macros()
        # updates: first check shortly after start, then every 6 hours
        self._update_info = None
        self.upd_timer = QTimer(self); self.upd_timer.timeout.connect(lambda: self.check_update(auto=False))
        self.upd_timer.start(6 * 3600 * 1000)
        self._later(4000, lambda: self.check_update(auto=True))

    # ------------------------------------------------------------------ 2.1 features
    def go_page(self, page):
        i = self.page_index[page]
        self.nav.button(i).setChecked(True); self._go(i)

    def choose_device(self, kind, key):
        self.cfg.setdefault("chosen", {})[kind] = key; settings.save(self.cfg)
        self.status("Vezérelt eszköz átállítva."); self.rescan(manual=True)

    def has_rgb(self, dev):
        return self.rgb_ctrl_for(dev) is not None

    def rgb_ctrl_for(self, dev):
        """The OpenRGB controller of this USB device (None when OpenRGB does not control it)."""
        if not dev:
            return None
        return next((c for c in getattr(self, "rgb_shown", []) if c.vidpid == (dev.vid, dev.pid)), None)

    def rgb_changed(self, shown):
        from .devices import openrgb
        self.rgb_shown = shown
        self.dv.show_rgb(shown, openrgb.last_running)
        self.dv._render()
        # the scan decides: a headset whose light can be controlled gets its colour controls on the Headset page
        hs = next((c for c in shown if c.type == "headset"), None)
        self.hs_light.set_controller(hs)
        self.kb.set_device(self.pick.get("keyboard")); self.ms.set_device(self.pick.get("mouse"))

    def start_openrgb(self, only_if_running=False):
        """Connects to OpenRGB (starting it if enabled). Runs on the scan thread, never blocks the window."""
        from .devices import openrgb

        def job():
            if only_if_running:
                return openrgb.running()
            from .devices import tasks
            if not openrgb.running() and tasks.exists(tasks.OPENRGB):
                return openrgb.start_admin()  # installed by the setup: admin rights (motherboard / RAM too), no prompt
            return openrgb.start()

        def done(ok):
            self.rgb._update_state()
            if ok:
                self._later(1500, lambda: self.rgb.refresh(quiet=True))
                if self.cfg.get("apply_on_start", True):
                    self._later(3500, self.rgb.apply_saved)
        j = Job(job); j.setAutoDelete(False); self._orgb_job = j
        j.signals.done.connect(done)
        j.signals.failed.connect(lambda m: self.status(f"OpenRGB: {m}", error=True))
        self.poll_pool.start(j)

    def sync_macros(self):
        from . import macros
        on = self.cfg.get("macros_on", True)
        macros.engine.set_macros(self.cfg.get("macros", []) if on else [])
        macros_on = on and any(m.get("enabled") for m in self.cfg.get("macros", []))
        overlay_on = bool((self.cfg.get("overlay") or {}).get("enabled"))
        log_on = bool((self.cfg.get("datalog") or {}).get("enabled"))
        active = macros_on or overlay_on or log_on
        if active and not self.tray:
            from PySide6.QtWidgets import QSystemTrayIcon
            self.tray = QSystemTrayIcon(icons.logo_icon(), self)
            self.tray.setToolTip("Kheta Tool – a háttérben fut (makrók / képernyő-kijelző / adatnapló)")
            menu = QMenu(); menu.addAction("Megnyitás", self._restore); menu.addAction("Kilépés", self._quit)
            self.tray.setContextMenu(menu); self._tray_menu = menu
            self.tray.activated.connect(lambda r: self._restore() if r == QSystemTrayIcon.Trigger else None)
        if self.tray:
            self.tray.setVisible(active)

    def _restore(self):
        self.showNormal(); self.raise_(); self.activateWindow()

    def _quit(self):
        self._really_quit = True; self.close()

    def _later(self, ms, fn):
        """Single-shot timer owned by this window: it disappears with the window (so a replaced window never fires)."""
        t = QTimer(self); t.setSingleShot(True); t.timeout.connect(fn); t.start(ms)

    def reload_ui(self):
        """Rebuild every page from the saved settings inside the running program (used after a reset): a fresh main
        window replaces this one on the same spot and page. No restart, the process keeps running."""
        from . import macros
        from .devices import openrgb
        app = QApplication.instance()
        geo, cur, shown = self.geometry(), self.stack.currentIndex(), self.isVisible()
        app.setQuitOnLastWindowClosed(False)
        self._really_quit = True
        macros.engine.stop(); openrgb.stop()
        if getattr(self, "sysp", None) is not None and self.sysp.overlay is not None:
            self.sysp.overlay.close()
        if self.tray:
            self.tray.hide(); self.tray.deleteLater()
        new = MainWindow()
        app._kheta_win = new                      # keeps the new window alive
        new.setGeometry(geo); new._go(cur); new.nav.button(cur).setChecked(True)
        if shown:
            new.show()
        for t in self.findChildren(QTimer):
            t.stop()
        self.hide(); self.deleteLater()
        app.setQuitOnLastWindowClosed(True)

    def closeEvent(self, e):
        if self.tray and self.tray.isVisible() and not getattr(self, "_really_quit", False):
            e.ignore(); self.hide()
            if not getattr(self, "_tray_told", False):
                self._tray_told = True
                self.tray.showMessage("Kheta Tool", "A makrók, a képernyő-kijelző vagy az adatnapló miatt a tálcán fut tovább. "
                                                    "Kilépés: jobb klikk az ikonon.")
            return
        from . import macros
        from .devices import openrgb
        macros.engine.stop(); openrgb.stop()
        if getattr(self, "sysp", None) is not None and self.sysp.overlay is not None:
            self.sysp.overlay.close()
        QApplication.quit()
        super().closeEvent(e)

    def _upd_changed(self, v):
        self.cfg["auto_update"] = v; settings.save(self.cfg)

    def check_update(self, auto):
        from . import updater

        def job():
            return updater.check()

        def done(info):
            import time as _t
            self.cfg["last_update_check"] = int(_t.time()); settings.save(self.cfg)
            if not info:
                return
            self._update_info = info
            self.upd_btn.setText(f"Új verzió: v{info['version']} – frissítés"); self.upd_btn.show()
            if auto and self.cfg.get("auto_update", True) and updater.can_install():
                self.install_update(info)
        job = Job(job); job.setAutoDelete(False); self._upd_job = job
        job.signals.done.connect(done)
        job.signals.failed.connect(lambda _m: None)  # offline: try again later, silently
        self.poll_pool.start(job)

    def install_update(self, info):
        from . import updater
        if not info:
            return
        if not updater.can_install():
            import webbrowser
            webbrowser.open(updater.PAGE); return
        self.upd_btn.setEnabled(False); self.upd_btn.setText("Frissítés letöltése…")

        def job():
            return updater.download(info)

        def done(path):
            self.status(f"v{info['version']} telepítése – a Kheta Tool magától újraindul.")
            updater.install(path)
            QTimer.singleShot(800, self._quit)

        def failed(msg):
            self.upd_btn.setEnabled(True); self.upd_btn.setText(f"Új verzió: v{info['version']} – frissítés")
            self.status(f"A frissítés nem sikerült: {msg}", error=True)
        job = Job(job); job.setAutoDelete(False); self._upd_dl = job
        job.signals.done.connect(done); job.signals.failed.connect(failed)
        self.poll_pool.start(job)

    COMPACT_W = 820   # window width below which the side bar shows only icons

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._compact(e.size().width() < self.COMPACT_W)

    def _trim_now(self):
        import gc
        gc.collect(); plat.trim_memory()

    def hideEvent(self, e):
        super().hideEvent(e)
        self._later(2000, self._trim_now)

    def _compact(self, on):
        if getattr(self, "_is_compact", None) == on or not hasattr(self, "nav_btns"):
            return
        self._is_compact = on
        self.side.setFixedWidth(60 if on else 236)
        m = (8, 16, 8, 10) if on else (16, 22, 16, 16)
        self._sl.setContentsMargins(*m)
        for b in self._brand_txt:
            b.setVisible(not on)
        for cb in (self.auto, self.upd, getattr(self, "login", None)):
            if cb is not None:
                cb.setVisible(not on)
        for b in self.nav_btns:
            b.setText("" if on else b._label)

    def nativeEvent(self, event_type, message):
        if event_type == b"windows_generic_MSG":
            import ctypes.wintypes
            msg = ctypes.wintypes.MSG.from_address(int(message))
            if msg.message == 0x0219:  # WM_DEVICECHANGE: something was plugged in or out
                self._rescan_timer.start()
            elif msg.message == 0x0312:  # WM_HOTKEY: the on-screen display's on/off key
                from . import monitor
                if msg.wParam == monitor.HOTKEY_ID and hasattr(self, "sysp"):
                    self.sysp.toggle_overlay()
        return super().nativeEvent(event_type, message)

    def _go(self, i):
        self.stack.setCurrentIndex(i)
        if i == self.page_index.get(self.ms) and not getattr(self, "_dpi_loaded", False) and self.supported("mouse"):
            self._dpi_loaded = True
            self.ms.read()

    def go_devices(self):
        self.go_page(self.dv)

    def _auto_changed(self, v):
        self.cfg["apply_on_start"] = v; settings.save(self.cfg)

    def supported(self, kind):
        d = self.pick.get(kind)
        return bool(d and d.driver)

    def rescan(self, manual=False):
        if self._scanning:
            self._rescan_timer.start(); return
        self._scanning = True
        bindings = copy.deepcopy(self.cfg.get("bindings", {}))
        prefer = dict(self.cfg.get("chosen", {}))
        audio = dict(self.cfg["audio"]) if self._first_scan else None

        def job():
            from .devices import scan
            devs = scan.scan(bindings)
            pick = scan.choose(devs, prefer)
            hs = headset_mod()
            if audio is not None:
                hs.configure(audio.get("out"), audio.get("in"), audio.get("hard_mute"))
            try:
                names = hs.names()
            except Exception:  # noqa: BLE001
                names = {}
            return devs, pick, names
        job = Job(job); job.setAutoDelete(False); self._scan_job = job
        job.signals.done.connect(lambda res: self._scanned(res, manual))
        job.signals.failed.connect(lambda msg: (setattr(self, "_scanning", False), self.status(f"Hiba: {msg}", error=True)))
        self.poll_pool.start(job)

    def _scanned(self, res, manual):
        self._scanning = False
        devs, pick, names = res
        old = {k: (d.key if d else None, bool(d and d.driver)) for k, d in self.pick.items()}
        self.devices, self.pick = devs, pick
        self.kb.set_device(pick.get("keyboard")); self.ms.set_device(pick.get("mouse"))
        for kind, ch in self.choosers.items():
            ch.set_devices(devs, pick.get(kind))
        self.hs.set_names()
        self.dv.show_devices(devs, pick, names)
        first, self._first_scan = self._first_scan, False
        if first:
            # every route on: OpenRGB starts by itself when it is downloaded and a device has no own driver
            from .devices import openrgb
            need = any(not d.driver for d in devs if d.kind in ("keyboard", "mouse")) or bool(names.get("out"))
            auto = self.cfg.get("auto_routes", True) and need and openrgb.installed()
            self.start_openrgb(only_if_running=not (self.cfg["openrgb"].get("enabled") or auto))
            n_full = sum(1 for k in ("keyboard", "mouse") if self.supported(k))
            n_all = sum(1 for k in ("keyboard", "mouse") if pick.get(k)) + (1 if names.get("out") or names.get("in") else 0)
            self.status(f"{n_all} eszköz felismerve, ebből {n_full} teljes világítás-támogatással.")
            if not self.cfg.get("scanned_once"):
                self.cfg["scanned_once"] = True; settings.save(self.cfg)
                self.go_devices()  # first start: show what was found
            if self.cfg.get("apply_on_start", True):
                self.apply_saved()
                self.strips.apply_saved()
            return
        if manual:
            self.status("Újraszkennelés kész.")
        # a newly plugged-in supported mouse has lost its RAM lighting: send the saved lighting again
        if self.cfg.get("apply_on_start", True) and self.supported("mouse"):
            new = (pick["mouse"].key, True)
            if old.get("mouse") != new:
                self.run(apply_mouse, self.cfg["mouse"], ok="Egér csatlakoztatva, világítás visszaállítva.", coalesce="mouse")

    def apply_combo(self, c):
        self.cfg["keyboard"] = copy.deepcopy(c["keyboard"]); self.cfg["mouse"] = copy.deepcopy(c["mouse"])
        settings.save(self.cfg)
        self.kb.load(self.cfg["keyboard"]); self.ms.load(self.cfg["mouse"])
        k, m = self.cfg["keyboard"], self.cfg["mouse"]
        from .pages3 import apply_combo_everywhere
        extra = apply_combo_everywhere(self, c)  # OpenRGB devices (headset, case, ...) and LED strips
        if not (self.supported("mouse") or self.supported("keyboard")):
            if extra:
                self.status(f"„{c['name']}” alkalmazva ({extra} további eszközön).")
            else:
                self.status("Nincs támogatott világítású eszköz csatlakoztatva.", error=True)
            return
        # mouse first: it is instant, the keyboard needs ~0.6 s
        if self.supported("mouse"):
            self.run(apply_mouse, m, coalesce="mouse", ok=None if self.supported("keyboard") else f"„{c['name']}” alkalmazva.")
        if self.supported("keyboard"):
            self.run(apply_keyboard, k, ok=f"„{c['name']}” alkalmazva.", coalesce="kb")

    def apply_saved(self):
        k, m = self.cfg["keyboard"], self.cfg["mouse"]
        do_m, do_k = self.supported("mouse"), self.supported("keyboard")

        def job():
            msgs = []
            if do_m:
                apply_mouse(m); msgs.append("egér")
            if do_k:
                apply_keyboard(k); msgs.append("billentyűzet")
            return msgs
        if do_m or do_k:
            self.run(job, done=lambda msgs: self.status(f"Mentett világítás betöltve: {', '.join(msgs)}."))

    def status(self, text, error=False):
        self.status_lbl.setText(text)
        self.status_lbl.setStyleSheet("color: #ff7b93;" if error else "color: #5ff0a8;")

    def run(self, fn, *a, ok=None, done=None, coalesce=None, **kw):
        """Run a device job on the worker thread. Jobs with the same `coalesce` key replace each other
        while waiting, so fast slider/colour changes send only the newest state."""
        if coalesce:
            inner = fn
            token = object()
            self._latest[coalesce] = token

            def fn(*args, **kwargs):  # noqa: F811 - wraps the original
                if self._latest.get(coalesce) is not token:
                    return None  # a newer request superseded this one
                return inner(*args, **kwargs)
        job = Job(fn, *a, **kw)
        self.status_lbl.setText("Folyamatban…"); self.status_lbl.setStyleSheet("color: #9a97b0;")

        def finished(res):
            if done:
                done(res)
            if ok:
                self.status(ok)
            elif len(self._jobs) <= 1 and self.status_lbl.text() == "Folyamatban…":
                self.status_lbl.setText("")  # a silent job finished: do not leave "in progress" on screen
        self._jobs.add(job)
        job.setAutoDelete(False)
        job.signals.done.connect(finished)
        job.signals.failed.connect(lambda msg: self.status(f"Hiba: {msg}", error=True))
        job.signals.done.connect(lambda *_: self._jobs.discard(job))
        job.signals.failed.connect(lambda *_: self._jobs.discard(job))
        self.pool.start(job)


def main():
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Kheta.Tool")  # own taskbar icon
    app = QApplication(sys.argv)
    app.setApplicationName("Kheta Tool")
    responsive.install(app)
    if plat.IS_LINUX:
        app.setDesktopFileName("kheta-tool")  # matches kheta-tool.desktop: icon and name in the task bar (Wayland too)
    app.setWindowIcon(icons.logo_icon())
    app.setStyleSheet(STYLE)
    w = MainWindow()
    if "--minimized" in sys.argv:  # started with Windows: restore the lighting quietly on the taskbar
        w.showMinimized()
    else:
        w.show()
    sys.exit(app.exec())
