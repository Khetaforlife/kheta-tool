"""Pages added in 2.1: RGB devices of every brand (OpenRGB), macros, equalizer, device chooser, updates."""
import copy

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import (QButtonGroup, QCheckBox, QComboBox, QDialog, QFileDialog, QFrame, QGridLayout,
                               QHBoxLayout, QLabel, QLineEdit, QPushButton, QSlider, QVBoxLayout, QWidget)

from . import macros, plat, settings
from .app import PRESET_COLORS, Page, Swatch, audio_short, card
from .devices import eq, openrgb


def _btn(text, kind="ghost", fn=None):
    b = QPushButton(text); b.setObjectName(kind); b.setCursor(Qt.PointingHandCursor)
    if fn:
        b.clicked.connect(lambda *_: fn())
    return b


def _hint(text):
    lab = QLabel(text); lab.setObjectName("hint"); lab.setWordWrap(True)
    return lab


def _clear(lay):
    while lay.count():
        it = lay.takeAt(0)
        if it.widget():
            it.widget().deleteLater()
        elif it.layout():
            _clear(it.layout())


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(c):
    return "#%02x%02x%02x" % tuple(c[:3])


# --------------------------------------------------------------------------- device chooser
class DeviceChooser(QFrame):
    """'Controlled device' selector shown on the Keyboard/Mouse pages when several are connected."""

    def __init__(self, win, kind):
        super().__init__()
        self.win, self.kind = win, kind
        self.setObjectName("row")
        h = QHBoxLayout(self); h.setContentsMargins(14, 8, 14, 8)
        h.addWidget(QLabel("Több " + ("billentyűzet" if kind == "keyboard" else "egér") + " van csatlakoztatva. Ezt állítod:"))
        self.combo = QComboBox(); self.combo.setMinimumWidth(320); h.addWidget(self.combo, 1)
        self.combo.activated.connect(self._picked)
        self.hide()

    def set_devices(self, devices, current):
        cands = [d for d in devices if d.kind == self.kind]
        self.combo.blockSignals(True); self.combo.clear()
        for d in cands:
            self.combo.addItem(f"{d.title}  ({d.key}){'  · teljes támogatás' if d.driver else ''}", d.key)
            if current is d:
                self.combo.setCurrentIndex(self.combo.count() - 1)
        self.combo.blockSignals(False)
        self.setVisible(len(cands) > 1)

    def _picked(self, i):
        self.win.choose_device(self.kind, self.combo.itemData(i))


# --------------------------------------------------------------------------- RGB (OpenRGB)
class _Bridge(QObject):
    progress = Signal(float)


class LedEditor(QWidget):
    """Per-key / per-LED painter. Keyboards with a key map are drawn as a grid, other devices as a LED list."""

    def __init__(self, ctrl, colors):
        super().__init__()
        self.ctrl = ctrl
        self.colors = list(colors) if colors and len(colors) == len(ctrl.leds) else ["#000000"] * len(ctrl.leds)
        self.brush = "#8b5cff"
        self.buttons = {}
        lay = QVBoxLayout(self); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(8)
        top = QHBoxLayout(); top.addWidget(QLabel("Ecset:"))
        self.brush_sw = Swatch(self.brush, 28); self.brush_sw.changed.connect(self._set_brush); top.addWidget(self.brush_sw)
        for c in PRESET_COLORS:
            s = Swatch(c, 24, pickable=False); s.clicked.connect(lambda _=False, c=c: self._set_brush(c)); top.addWidget(s)
        top.addStretch(1)
        top.addWidget(_btn("Mind ilyen", fn=self.fill))
        lay.addLayout(top)
        grid = QGridLayout(); grid.setSpacing(3)
        km = ctrl.keymap
        if km:
            for y, row in enumerate(km.matrix):
                for x, idx in enumerate(row):
                    if idx < len(ctrl.leds):
                        grid.addWidget(self._led_button(idx, small=True), y, x)
        else:
            for i in range(len(ctrl.leds)):
                grid.addWidget(self._led_button(i), i // 8, i % 8)
        lay.addLayout(grid)
        lay.addWidget(_hint("Kattints a gombokra/LED-ekre az ecset színével festéshez, majd nyomd meg az Alkalmaz gombot."))

    def _led_button(self, idx, small=False):
        name = self.ctrl.leds[idx].replace("Key: ", "")
        b = QPushButton(name if len(name) <= (5 if small else 14) else name[:4] + "…")
        b.setToolTip(self.ctrl.leds[idx]); b.setCursor(Qt.PointingHandCursor)
        b.setFixedHeight(30 if small else 32)
        if small:
            b.setMinimumWidth(34)
        b.clicked.connect(lambda _=False, i=idx: self.paint(i))
        self.buttons[idx] = b; self._style(idx)
        return b

    def _style(self, idx):
        c = self.colors[idx]
        r, g, b = hex_rgb(c)
        fg = "#000" if (r * 299 + g * 587 + b * 114) / 1000 > 140 else "#fff"
        self.buttons[idx].setStyleSheet(f"background:{c}; color:{fg}; border:1px solid #2a2739; border-radius:6px;"
                                        "font-size:10px; padding:2px;")

    def _set_brush(self, c):
        self.brush = c; self.brush_sw.set_color(c)

    def paint(self, idx):
        self.colors[idx] = self.brush; self._style(idx)

    def fill(self):
        for i in range(len(self.colors)):
            self.colors[i] = self.brush; self._style(i)


class RgbDeviceCard(QFrame):
    def __init__(self, page, ctrl, saved):
        super().__init__()
        self.page, self.ctrl = page, ctrl
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 18); lay.setSpacing(10)
        head = QHBoxLayout()
        t = QLabel(page.title_of(ctrl)); t.setStyleSheet("font-size:15px; font-weight:700;"); head.addWidget(t)
        typ = {"keyboard": "Billentyűzet", "mouse": "Egér", "headset": "Fejhallgató", "mousemat": "Egérpad",
               "headset_stand": "Fejhallgató-tartó", "ledstrip": "LED-szalag", "speaker": "Hangszóró",
               "motherboard": "Alaplap", "dram": "Memória", "gpu": "Videókártya", "cooler": "Hűtő", "case": "Gépház",
               "microphone": "Mikrofon", "keypad": "Billentyűzet (kicsi)", "gamepad": "Kontroller"}.get(ctrl.type, "Eszköz")
        extra = [typ, f"{len(ctrl.leds)} LED"] + (["billentyűnként színezhető"] if ctrl.keymap else [])
        sub = QLabel(" · ".join(extra)); sub.setObjectName("hint"); head.addWidget(sub); head.addStretch(1)
        lay.addLayout(head)

        row = QHBoxLayout(); row.addWidget(QLabel("Mód"))
        self.mode = QComboBox()
        for i, m in enumerate(ctrl.modes):
            self.mode.addItem(m.name, i)
        self.mode.setCurrentIndex(max(0, saved.get("mode", ctrl.active_mode)))
        row.addWidget(self.mode, 1); row.addSpacing(16); row.addWidget(QLabel("Szín"))
        self.color = Swatch(saved.get("color", "#8b5cff"), 30); row.addWidget(self.color)
        for c in PRESET_COLORS[:7]:
            s = Swatch(c, 24, pickable=False); s.clicked.connect(lambda _=False, c=c: self.color.set_color(c)); row.addWidget(s)
        lay.addLayout(row)

        self.editor = None
        if ctrl.per_led:
            self.per = QCheckBox("Billentyűnkénti / LED-enkénti színezés")
            self.per.setChecked(bool(saved.get("leds")) or bool(ctrl.keymap and saved.get("per", False)))
            self.per.toggled.connect(self._toggle_editor); lay.addWidget(self.per)
            self.editor_box = QVBoxLayout(); lay.addLayout(self.editor_box)
            self._saved_leds = saved.get("leds")
            self._toggle_editor(self.per.isChecked())
        btns = QHBoxLayout()
        self.in_combos = QCheckBox("A kombók és a Szinkron is állítsák"); self.in_combos.setChecked(saved.get("in_combos", True))
        self.in_combos.toggled.connect(self._combos); btns.addWidget(self.in_combos); btns.addStretch(1)
        btns.addWidget(_btn("Alkalmaz", "primary", self.apply)); lay.addLayout(btns)

    def _toggle_editor(self, on):
        if on and not self.editor:
            self.editor = LedEditor(self.ctrl, self._saved_leds); self.editor_box.addWidget(self.editor)
        if self.editor:
            self.editor.setVisible(on)
        self.mode.setEnabled(not on)

    def _combos(self, on):
        key = self.page.key_of(self.ctrl)
        self.page.win.cfg["openrgb"].setdefault("devices", {}).setdefault(key, self.config())["in_combos"] = on
        settings.save(self.page.win.cfg)

    def config(self):
        c = {"mode": self.mode.currentIndex(), "color": self.color.color, "in_combos": self.in_combos.isChecked()}
        if self.editor and self.editor.isVisible():
            c["leds"] = list(self.editor.colors); c["per"] = True
        return c

    on_apply = None  # optional callback(config), e.g. the Headset page updates its picture

    def apply(self):
        c = self.config()
        self.page.apply_device(self.ctrl, c, save=True)
        if self.on_apply:
            self.on_apply(c)


class HeadsetLight(QWidget):
    """'Headset light' block on the Headset page. The scan decides: if the connected headset's lighting can be
    controlled (found through OpenRGB), its colour/effect controls appear here; otherwise the page says so."""

    def __init__(self, win, hs_page):
        super().__init__()
        self.win, self.hs_page = win, hs_page
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(0, 0, 0, 0)
        self.ctrl_key = None
        self.set_controller(None)

    def set_controller(self, ctrl):
        key = self.win.rgb.key_of(ctrl) if ctrl else None
        state = (key, openrgb.last_running)
        if state == self.ctrl_key and self.lay.count():
            return
        self.ctrl_key = state
        _clear(self.lay)
        if ctrl:
            saved = self.win.cfg["openrgb"].get("devices", {}).get(key, {})
            c = RgbDeviceCard(self.win.rgb, ctrl, saved)
            c.findChild(QLabel).setText(f"Fejhallgató fénye · {self.win.rgb.title_of(ctrl)}")
            c.on_apply = lambda cfg: self.hs_page.show_light(cfg.get("color"))
            self.lay.addWidget(c)
            if saved.get("color"):
                self.hs_page.show_light(saved["color"])
            return
        f, l = card("Fejhallgató fénye")
        if openrgb.last_running:
            l.addWidget(_hint("A szkennelés alapján a fejhallgatód fénye nem vezérelhető (sem a Kheta Tool, sem az "
                              "OpenRGB nem ismeri a vezérlését). A bal oldali kép színét kézzel állíthatod be, hogy "
                              "hasonlítson a valódira."))
        else:
            l.addWidget(_hint("A fejhallgatók fényét az OpenRGB-n keresztül ismeri fel a Kheta Tool. Kapcsold be, és a "
                              "szkennelés eldönti, hogy a tiéd vezérelhető-e – ha igen, itt állíthatod a színét."))
            r = QHBoxLayout(); r.addWidget(_btn("Felismerés bekapcsolása (RGB eszközök)", fn=lambda: self.win.go_page(self.win.rgb)))
            r.addStretch(1); l.addLayout(r)
        self.lay.addWidget(f)


class OrgbLight(QWidget):
    """Lighting controls of a keyboard / mouse that Kheta Tool has no own driver for but OpenRGB can control:
    shown right on that device's page, so it gets full lighting support there."""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(0, 0, 0, 0)
        self.state = None

    def set_controller(self, ctrl):
        key = self.win.rgb.key_of(ctrl) if ctrl else None
        if key == self.state:
            return
        self.state = key
        _clear(self.lay)
        if ctrl:
            c = RgbDeviceCard(self.win.rgb, ctrl, self.win.cfg["openrgb"].get("devices", {}).get(key, {}))
            c.findChild(QLabel).setText(f"Világítás · {self.win.rgb.title_of(ctrl)} (OpenRGB)")
            self.lay.addWidget(c)
        self.setVisible(bool(ctrl))


class RgbPage(Page):
    def __init__(self, win):
        super().__init__(win, "rgb", "RGB eszközök", "Minden márka világítása az OpenRGB-n keresztül")
        self.controllers = []
        self.bridge = _Bridge(); self.bridge.progress.connect(self._progress)
        c, l = card("OpenRGB kapcsolat")
        self.info = _hint(""); l.addWidget(self.info)
        r = QHBoxLayout(); self.action = _btn("", "primary", self._action); r.addWidget(self.action)
        self.refresh_btn = _btn("⟳  Újraolvasás", fn=self.refresh); r.addWidget(self.refresh_btn)
        r.addStretch(1)
        self.auto = QCheckBox("Bekapcsolás a Kheta Toollal együtt")
        self.auto.setChecked(win.cfg["openrgb"].get("enabled", False)); self.auto.toggled.connect(self._auto)
        r.addWidget(self.auto); l.addLayout(r)
        m = QHBoxLayout(); m.addWidget(QLabel("Kézi kapcsolat (cím:port)"))
        self.addr = QLineEdit(win.cfg["openrgb"].get("address", f"{openrgb.HOST}:{openrgb.PORT}")); self.addr.setMaximumWidth(220)
        m.addWidget(self.addr); m.addWidget(_btn("Kapcsolódás", fn=self._manual_connect)); m.addStretch(1)
        l.addLayout(m)
        l.addWidget(_hint("Az OpenRGB ingyenes, nyílt forrású program (openrgb.org, GPL-2.0), több mint 500 eszköz "
                          "világítását ismeri (Logitech, Razer, Corsair, SteelSeries, HyperX, Redragon, ASUS, MSI…). "
                          "A Kheta Tool a háttérben, ablak nélkül futtatja. Ha egy eszközöd itt sem jelenik meg, annak "
                          "a vezérlését még senki nem fejtette vissza. Ha az OpenRGB-t magad futtatod (SDK szerver "
                          "bekapcsolva), a kézi kapcsolattal is csatlakozhatsz."))
        self.outer.addWidget(c)
        self.list = QVBoxLayout(); self.list.setSpacing(16); self.outer.addLayout(self.list)
        self.outer.addStretch(1)
        self._update_state()

    # -- helpers
    def title_of(self, c):
        return c.name or c.vendor or c.description or "RGB eszköz"

    def key_of(self, c):
        return f"{self.title_of(c)}|{c.serial or c.location}"

    def own(self, c):
        """Devices Kheta Tool already drives itself are left out (no double control)."""
        vp = c.vidpid
        return bool(vp and any((d.vid, d.pid) == vp and d.driver for d in self.win.devices))

    def _update_state(self, text=None):
        inst, run = openrgb.installed(), openrgb.last_running
        if run:
            self.action.setText("Kapcsolódva ✓"); self.action.setEnabled(False)
        elif inst:
            self.action.setText("OpenRGB bekapcsolása"); self.action.setEnabled(True)
        else:
            self.action.setText("OpenRGB nincs telepítve" if plat.IS_WIN else "OpenRGB telepítési útmutató")
            self.action.setEnabled(not plat.IS_WIN)
        self.refresh_btn.setVisible(run)
        if text:
            self.info.setText(text)
        elif not inst and plat.IS_LINUX:
            self.info.setText("Az OpenRGB nincs telepítve. Arch: sudo pacman -S openrgb. Debian / Ubuntu / Mint: a "
                              "https://openrgb.org oldalról a hozzád való .deb csomag (sudo apt install ./fájl.deb). "
                              "Telepítés után jelentkezz ki és be (udev-szabályok), majd nyomd meg újra ezt a gombot.")
        elif not inst:
            self.info.setText("Az OpenRGB nincs telepítve – a telepítő tölti le. Futtasd újra a telepítőt (Kheta Tool Setup), és engedélyezd a kiegészítők letöltését az elején.")
        elif not run:
            self.info.setText("Az OpenRGB le van töltve, de nem fut.")
        self.set_present("full" if run and self.controllers else "basic" if run else None)

    def _auto(self, on):
        self.win.cfg["openrgb"]["enabled"] = on; settings.save(self.win.cfg)

    def _progress(self, f):
        self.action.setText(f"Letöltés… {int(f * 100)}%")

    def _action(self):
        if plat.IS_LINUX and not openrgb.installed():
            from PySide6.QtCore import QUrl
            from PySide6.QtGui import QDesktopServices
            QDesktopServices.openUrl(QUrl("https://openrgb.org/"))
            return
        if not openrgb.installed():
            self.win.status("Az OpenRGB nincs telepítve: futtasd újra a telepítőt, és engedélyezd a letöltést.", error=True)
            return
        self.action.setEnabled(False)

        def job():
            if not openrgb.start():
                raise RuntimeError("Az OpenRGB nem indult el.")
            return True
        self.win.run(job, done=lambda _: self._started(), ok="OpenRGB bekapcsolva.")
        QTimer.singleShot(200, lambda: self.action.setText("Indítás…"))

    def _started(self):
        if not self.auto.isChecked():
            self.auto.setChecked(True)
        QTimer.singleShot(1500, self.refresh)  # detection inside OpenRGB takes a moment

    def _manual_connect(self):
        try:
            host, port = self.addr.text().strip().rsplit(":", 1)
            openrgb.HOST, openrgb.PORT = host or "127.0.0.1", int(port)
        except ValueError:
            self.win.status("A cím formája: 127.0.0.1:6742", error=True); return
        self.win.cfg["openrgb"]["address"] = f"{openrgb.HOST}:{openrgb.PORT}"; settings.save(self.win.cfg)
        openrgb.reset(); self.refresh()

    # -- device list
    def refresh(self, quiet=False):
        def job():
            return openrgb.controllers()
        self.win.run(job, done=self._show, ok=None if quiet else "OpenRGB eszközök beolvasva.")

    def _show(self, ctrls):
        self.controllers = ctrls or []
        _clear(self.list)
        shown = [c for c in self.controllers if not self.own(c)]
        order = {"keyboard": 0, "mouse": 1, "headset": 2}
        shown.sort(key=lambda c: (order.get(c.type, 3), self.title_of(c).lower()))
        saved = self.win.cfg["openrgb"].get("devices", {})
        for c in shown:
            self.list.addWidget(RgbDeviceCard(self, c, saved.get(self.key_of(c), {})))
        n_own = len(self.controllers) - len(shown)
        txt = f"{len(shown)} RGB eszköz vezérelhető az OpenRGB-n keresztül."
        if n_own:
            txt += f" ({n_own} eszközt a Kheta Tool saját vezérlője kezel, azokat a saját oldalukon állítod.)"
        if not self.controllers:
            txt = "Az OpenRGB fut, de nem talált általa ismert RGB eszközt ezen a gépen."
        self._update_state(txt)
        self.win.rgb_changed(shown)

    def apply_device(self, ctrl, cfg, save=False):
        if save:
            self.win.cfg["openrgb"].setdefault("devices", {})[self.key_of(ctrl)] = cfg; settings.save(self.win.cfg)
        self.win.run(apply_openrgb, ctrl, cfg, ok=f"„{self.title_of(ctrl)}” világítása beállítva.")

    def apply_saved(self):
        saved = self.win.cfg["openrgb"].get("devices", {})
        todo = [(c, saved[self.key_of(c)]) for c in self.controllers if not self.own(c) and self.key_of(c) in saved]
        for c, cfg in todo:
            self.win.run(apply_openrgb, c, cfg)


def apply_openrgb(ctrl, cfg):
    cl = openrgb.client()
    if not cl:
        raise RuntimeError("Az OpenRGB nem fut.")
    if cfg.get("leds"):
        cl.direct(ctrl.index)
        cl.set_leds(ctrl.index, [hex_rgb(h) for h in cfg["leds"]])
    else:
        cl.set_mode(ctrl, cfg.get("mode", 0), color=hex_rgb(cfg.get("color", "#ffffff")))
        m = ctrl.modes[cfg.get("mode", 0)]
        if m.name.lower() in ("direct", "static", "custom") and len(ctrl.leds) and not m.raw[1]:
            cl.set_leds(ctrl.index, [hex_rgb(cfg.get("color", "#ffffff"))] * len(ctrl.leds))


# --------------------------------------------------------------------------- macros
ACTIONS = [("keys", "Billentyűkombináció"), ("text", "Szöveg beírása"), ("sequence", "Felvett billentyűsorozat"),
           ("media", "Médiavezérlés"), ("run", "Program / weboldal megnyitása"), ("disable", "Gomb letiltása")]
ACTION_HU = dict(ACTIONS)


def action_text(a):
    t, v = a.get("type"), a.get("value")
    if t == "keys":
        return f"Kombináció: {v}"
    if t == "text":
        return f"Szöveg: „{(v or '')[:24]}{'…' if v and len(v) > 24 else ''}”"
    if t == "sequence":
        return f"Sorozat ({len([e for e in v or [] if e[1] == 'down'])} leütés)"
    if t == "media":
        return macros.MEDIA_HU.get(v, v)
    if t == "run":
        return f"Megnyitás: {v}"
    return "Letiltva"


class _Capture(QObject):
    got = Signal(dict)


class MacroDialog(QDialog):
    def __init__(self, parent, macro=None):
        super().__init__(parent)
        self.setWindowTitle("Makró")
        self.setMinimumWidth(560)
        self.m = copy.deepcopy(macro) if macro else {"name": "", "enabled": True, "trigger": None,
                                                    "action": {"type": "keys", "value": ""}, "block": True}
        self.cap = _Capture(); self.cap.got.connect(self._got)
        lay = QVBoxLayout(self); lay.setContentsMargins(22, 20, 22, 18); lay.setSpacing(12)
        t = QLabel("Makró / gombkiosztás"); t.setStyleSheet("font-size:18px; font-weight:700;"); lay.addWidget(t)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(10)
        self.name = QLineEdit(self.m.get("name", "")); self.name.setPlaceholderText("pl. Discord némítás")
        g.addWidget(QLabel("Név"), 0, 0); g.addWidget(self.name, 0, 1)
        tr = QHBoxLayout()
        self.trig = QLabel(macros.trigger_text(self.m.get("trigger"))); self.trig.setStyleSheet("font-weight:600;")
        self.trig_btn = _btn("Gomb felvétele…", fn=self._capture)
        tr.addWidget(self.trig, 1); tr.addWidget(self.trig_btn)
        g.addWidget(QLabel("Indító gomb"), 1, 0); g.addLayout(tr, 1, 1)
        self.kind = QComboBox()
        for k, label in ACTIONS:
            self.kind.addItem(label, k)
        self.kind.setCurrentIndex([k for k, _ in ACTIONS].index(self.m["action"]["type"]))
        g.addWidget(QLabel("Művelet"), 2, 0); g.addWidget(self.kind, 2, 1)
        self.val_row = QHBoxLayout()
        self.value = QLineEdit(); self.media = QComboBox()
        for k, label in macros.MEDIA_HU.items():
            self.media.addItem(label, k)
        self.rec_btn = _btn("● Felvétel", fn=self._record); self.browse = _btn("Tallózás…", fn=self._browse)
        self.rec_info = QLabel("")
        for w in (self.value, self.media, self.rec_info, self.rec_btn, self.browse):
            self.val_row.addWidget(w)
        g.addWidget(QLabel("Érték"), 3, 0); g.addLayout(self.val_row, 3, 1)
        lay.addLayout(g)
        self.block = QCheckBox("Az eredeti gomb funkciója ne működjön (átállítás)")
        self.block.setChecked(self.m.get("block", True)); lay.addWidget(self.block)
        self.help = _hint(""); lay.addWidget(self.help)
        self.err = QLabel(""); self.err.setStyleSheet("color:#ff7b93;"); lay.addWidget(self.err)
        b = QHBoxLayout(); b.addStretch(1); b.addWidget(_btn("Mégse", fn=self.reject)); b.addWidget(_btn("Mentés", "primary", self._ok))
        lay.addLayout(b)
        a = self.m["action"]
        if a["type"] in ("keys", "text", "run"):
            self.value.setText(a.get("value") or "")
        elif a["type"] == "media":
            self.media.setCurrentIndex(max(0, self.media.findData(a.get("value"))))
        self._seq = a.get("value") if a["type"] == "sequence" else []
        self.kind.currentIndexChanged.connect(self._kind_changed); self._kind_changed()

    def _kind_changed(self, *_):
        k = self.kind.currentData()
        self.value.setVisible(k in ("keys", "text", "run")); self.media.setVisible(k == "media")
        self.rec_btn.setVisible(k == "sequence"); self.rec_info.setVisible(k == "sequence")
        self.browse.setVisible(k == "run")
        self.value.setPlaceholderText({"keys": "pl. ctrl+shift+m  vagy  alt+f4  vagy  f13",
                                       "text": "a beírandó szöveg", "run": "pl. C:\\Games\\game.exe vagy https://…" if plat.IS_WIN
                                       else "pl. /usr/bin/steam vagy https://…"}.get(k, ""))
        self.rec_info.setText(f"{len([e for e in self._seq if e[1] == 'down'])} leütés felvéve" if self._seq else "nincs felvétel")
        self.help.setText({
            "keys": "Gombnevek: ctrl, shift, alt, win, enter, esc, tab, space, f1–f24, nyilak (up/down/left/right), "
                    "betűk és számok. Pl. a Discord némítás gyorsgombjához.",
            "sequence": "Nyomd meg a Felvétel gombot, gépeld be a sorozatot (az időzítést is rögzíti), majd Stop.",
            "disable": "A gomb semmit nem csinál, amíg a Kheta Tool fut (pl. a Windows / Super gomb letiltása játékhoz).",
        }.get(k, "") + " A makrók minden márkájú billentyűzettel és egérrel működnek, amíg a Kheta Tool fut "
                       "(a tálcán is). Egyes játékok csalásvédelme tilthatja a makrókat.")

    def _capture(self):
        self.trig.setText("Nyomd meg a gombot (billentyű, középső vagy oldalsó egérgomb)…")
        macros.engine.start_capture(self.cap.got.emit)

    def _got(self, t):
        self.m["trigger"] = t; self.trig.setText(macros.trigger_text(t))
        self.parent().win.sync_macros()

    def _record(self):
        if macros.engine.recorder is None:
            macros.engine.start_recording(); self.rec_btn.setText("■ Stop"); self.rec_info.setText("felvétel…")
        else:
            seq = macros.engine.stop_recording()
            while plat.IS_WIN and seq and seq[-1][0] == 0x01:
                seq.pop()
            self._seq = seq; self.rec_btn.setText("● Felvétel"); self._kind_changed()
            self.parent().win.sync_macros()

    def _browse(self):
        p, _ = QFileDialog.getOpenFileName(self, "Program kiválasztása", "", "Programok (*.exe *.lnk *.bat);;Minden fájl (*)"
                                              if plat.IS_WIN else "Minden fájl (*)")
        if p:
            self.value.setText(p)

    def _ok(self):
        k = self.kind.currentData()
        if not self.m.get("trigger"):
            self.err.setText("Vedd fel az indító gombot."); return
        if k == "keys":
            try:
                macros.parse_combo(self.value.text())
            except ValueError as e:
                self.err.setText(f"Ismeretlen gomb a kombinációban: {e}"); return
            val = self.value.text().strip().lower()
        elif k in ("text", "run"):
            val = self.value.text()
            if not val:
                self.err.setText("Add meg az értéket."); return
        elif k == "media":
            val = self.media.currentData()
        elif k == "sequence":
            if not self._seq:
                self.err.setText("Vegyél fel egy sorozatot."); return
            val = self._seq
        else:
            val = None
        self.m.update(name=self.name.text().strip() or macros.trigger_text(self.m["trigger"]),
                      action={"type": k, "value": val}, block=self.block.isChecked())
        self.accept()

    def reject(self):
        macros.engine.capture = None
        if macros.engine.recorder is not None:
            macros.engine.stop_recording()
        super().reject()


class _MacroAccessMixin:
    """Linux only: the macros need access to the input devices (opt-in udev rule)."""

    def _access_state(self):
        why = macros.unavailable_reason()
        self.access.setVisible(bool(why))
        if why:
            self.access_txt.setText(why + " Egy kattintással megadhatod: a Kheta Tool beír egy udev-szabályt, ami a "
                                    "bejelentkezett felhasználónak hozzáférést ad a billentyűzet- és egéresemények "
                                    "olvasásához (és egy virtuális billentyűzet írásához). Bármikor visszavonható: "
                                    "kheta-tool --remove-input.")

    def _grant(self):
        from . import inputsetup
        self.access_btn.setEnabled(False)

        def done(_):
            self.access_btn.setEnabled(True)
            self.access_txt.setText("A hozzáférés be van állítva. Jelentkezz ki és be újra (vagy indítsd újra a gépet), "
                                    "utána a makrók és a képernyő-kijelző gyorsbillentyűje működik.")
            self.access_btn.hide()
        self.win.run(inputsetup.enable, done=done, ok="A makró-hozzáférés beállítva – jelentkezz ki és be.")
        QTimer.singleShot(6000, lambda: self.access_btn.setEnabled(True))


class MacroPage(_MacroAccessMixin, Page):
    def __init__(self, win):
        super().__init__(win, "macro", "Makrók", "Gombkiosztás és makrók – bármilyen billentyűzethez és egérhez")
        c, l = card("Makrók")
        top = QHBoxLayout()
        self.on = QCheckBox("Makrók bekapcsolva"); self.on.setChecked(win.cfg.get("macros_on", True))
        self.on.toggled.connect(self._on); top.addWidget(self.on); top.addStretch(1)
        top.addWidget(_btn("＋  Új makró", "primary", self.add)); l.addLayout(top)
        if plat.IS_LINUX:
            self.access = QFrame(); al = QVBoxLayout(self.access); al.setContentsMargins(0, 0, 0, 0)
            self.access_txt = _hint(""); al.addWidget(self.access_txt)
            self.access_btn = _btn("Makró-hozzáférés engedélyezése (jelszót kér)", "primary", self._grant)
            ar = QHBoxLayout(); ar.addWidget(self.access_btn); ar.addStretch(1); al.addLayout(ar)
            l.addWidget(self.access); self._access_state()
        self.list = QVBoxLayout(); self.list.setSpacing(8); l.addLayout(self.list)
        l.addWidget(_hint("Bármely billentyűhöz, a középső és az oldalsó egérgombokhoz rendelhetsz billentyűkombinációt, "
                          "szöveget, felvett sorozatot, médiavezérlést, program indítását, vagy letilthatod a gombot. "
                          "Módosítóval (Ctrl/Shift/Alt) együtt külön makró adható. Ha a makrók be vannak kapcsolva, az "
                          "ablak bezárásakor a Kheta Tool a tálcán (az óra mellett) fut tovább."))
        self.outer.addWidget(c)
        q, ql = card("Gyors ötletek")
        qr = QGridLayout(); qr.setSpacing(8)
        ideas = [("Oldalgomb (előre) → Másolás", {"dev": "mouse", "code": "x2", "mods": []}, "keys", "ctrl+c"),
                 ("Oldalgomb (hátra) → Beillesztés", {"dev": "mouse", "code": "x1", "mods": []}, "keys", "ctrl+v"),
                 ("Középső gomb → Lejátszás/szünet", {"dev": "mouse", "code": "middle", "mods": []}, "media", "playpause"),
                 (("Windows" if plat.IS_WIN else "Super") + " gomb letiltása (játék)",
                  {"dev": "key", "code": 0x5B if plat.IS_WIN else 125, "mods": []}, "disable", None)]
        for i, (label, trig, typ, val) in enumerate(ideas):
            b = _btn(label, "chip")
            b.clicked.connect(lambda _=False, a=(label, trig, typ, val): self._idea(*a)); qr.addWidget(b, i // 2, i % 2)
        ql.addLayout(qr)
        self.outer.addWidget(q); self.outer.addStretch(1)
        self.render()

    def _on(self, v):
        self.win.cfg["macros_on"] = v; settings.save(self.win.cfg); self.win.sync_macros()

    def _idea(self, label, trig, typ, val):
        self.win.cfg["macros"].append({"name": label.split(" → ")[-1] if "→" in label else label, "enabled": True,
                                       "trigger": trig, "action": {"type": typ, "value": val}, "block": True})
        self._saved(f"„{label}” hozzáadva.")

    def _saved(self, msg=None):
        settings.save(self.win.cfg); self.render(); self.win.sync_macros()
        if msg:
            self.win.status(msg)

    def add(self):
        d = MacroDialog(self)
        if d.exec() == QDialog.Accepted:
            self.win.cfg["macros"].append(d.m); self._saved("Makró mentve.")
        self.win.sync_macros()

    def edit(self, i):
        d = MacroDialog(self, self.win.cfg["macros"][i])
        if d.exec() == QDialog.Accepted:
            self.win.cfg["macros"][i] = d.m; self._saved("Makró mentve.")
        self.win.sync_macros()

    def delete(self, i):
        self.win.cfg["macros"].pop(i); self._saved("Makró törölve.")

    def toggle(self, i, on):
        self.win.cfg["macros"][i]["enabled"] = on; self._saved()

    def render(self):
        _clear(self.list)
        ms = self.win.cfg["macros"]
        if not ms:
            self.list.addWidget(_hint("Még nincs makró. Kattints az „Új makró” gombra, vagy válassz egy ötletet lent."))
        for i, m in enumerate(ms):
            f = QFrame(); f.setObjectName("row"); h = QHBoxLayout(f); h.setContentsMargins(14, 8, 14, 8)
            cb = QCheckBox(); cb.setChecked(m.get("enabled", True)); cb.toggled.connect(lambda v, i=i: self.toggle(i, v))
            h.addWidget(cb)
            t = QVBoxLayout(); t.setSpacing(1)
            n = QLabel(m.get("name", "")); n.setStyleSheet("font-weight:600;")
            s = QLabel(f"{macros.trigger_text(m.get('trigger'))}  →  {action_text(m['action'])}"); s.setObjectName("hint")
            t.addWidget(n); t.addWidget(s); h.addLayout(t, 1)
            h.addWidget(_btn("Szerkesztés", fn=lambda i=i: self.edit(i)))
            h.addWidget(_btn("Törlés", fn=lambda i=i: self.delete(i)))
            self.list.addWidget(f)
        self.set_present("full" if self.on.isChecked() and any(m.get("enabled") for m in ms) else "basic")
        self.pill.setText("● Aktív" if self.on.isChecked() and any(m.get("enabled") for m in ms) else "○ Nincs aktív makró")


# --------------------------------------------------------------------------- equalizer
class EqCard(QFrame):
    def __init__(self, win):
        super().__init__()
        self.win = win
        self.cfg = win.cfg["eq"]
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 18); lay.setSpacing(12)
        t = QLabel("HANGSZÍNSZABÁLYZÓ (EQ)"); t.setObjectName("cardTitle"); lay.addWidget(t)
        self.state = _hint(""); lay.addWidget(self.state)
        r = QHBoxLayout(); self.action = _btn("", "primary", self._action); r.addWidget(self.action)
        self.selector = _btn("Eszközök kiválasztása (Equalizer APO)" if plat.IS_WIN else "Hangbeállítások megnyitása",
                             fn=eq.open_configurator); r.addWidget(self.selector)
        r.addStretch(1); lay.addLayout(r)

        self.body = QWidget(); bl = QVBoxLayout(self.body); bl.setContentsMargins(0, 0, 0, 0); bl.setSpacing(10)
        top = QHBoxLayout()
        self.enabled = QCheckBox("EQ bekapcsolva"); self.enabled.setChecked(self.cfg.get("enabled", False))
        self.enabled.toggled.connect(self._changed); top.addWidget(self.enabled)
        self.only = QCheckBox("Csak a kiválasztott kimeneten"); self.only.setChecked(self.cfg.get("device_only", True))
        self.only.toggled.connect(self._changed); top.addWidget(self.only); top.addStretch(1)
        bl.addLayout(top)
        pr = QHBoxLayout(); pr.setSpacing(8)
        self.presets = QButtonGroup(self); self.presets.setExclusive(True)
        for i, name in enumerate(eq.PRESETS):
            b = QPushButton(name); b.setObjectName("chip"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
            b.setChecked(name == self.cfg.get("preset")); self.presets.addButton(b, i); pr.addWidget(b)
        self.presets.idClicked.connect(self._preset); pr.addStretch(1); bl.addLayout(pr)
        g = QGridLayout(); g.setHorizontalSpacing(2)
        self.sliders, self.vals = [], []
        for i, f in enumerate(eq.BANDS):
            s = QSlider(Qt.Vertical); s.setRange(-12, 12); s.setValue(int(self.cfg["gains"][i])); s.setMinimumHeight(140)
            v = QLabel(f"{s.value():+d}"); v.setAlignment(Qt.AlignCenter); v.setObjectName("hint")
            lab = QLabel(f"{f // 1000}k" if f >= 1000 else str(f)); lab.setAlignment(Qt.AlignCenter); lab.setObjectName("hint")
            s.valueChanged.connect(lambda val, v=v: (v.setText(f"{val:+d}"), self._manual()))
            g.addWidget(v, 0, i); g.addWidget(s, 1, i, Qt.AlignHCenter); g.addWidget(lab, 2, i)
            self.sliders.append(s)
        bl.addLayout(g)
        bl.addWidget(_hint("dB értékek, Hz-ben. A változás azonnal hallható. A torzítás ellen a Kheta Tool "
                           "automatikusan csökkenti az alapszintet, ha valamit felhúzol."))
        lay.addWidget(self.body)
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(150)
        self._timer.timeout.connect(self.write)
        self._busy = False
        self.update_state()
        if plat.IS_LINUX and self.cfg.get("enabled"):  # a restarted sound server starts flat: apply the saved sound
            QTimer.singleShot(2500, self.write)

    def update_state(self):
        inst, ok = eq.installed(), eq.linked()
        self.body.setVisible(ok); self.selector.setVisible(inst)
        if plat.IS_LINUX:
            if not inst:
                self.state.setText(eq.TEXT_NOT_INSTALLED); self.action.hide()
            elif not ok:
                self.state.setText(eq.TEXT_NOT_LINKED); self.action.setText("Összekapcsolás"); self.action.show()
            else:
                self.state.setText(eq.TEXT_LINKED); self.action.hide()
            return
        if not inst:
            self.state.setText("A Windowsnak nincs beépített hangszínszabályzója. Az ingyenes, nyílt forrású "
                               "Equalizer APO-val bármilyen fejhallgatóhoz és hangszóróhoz lesz 10 sávos EQ. "
                               "A Kheta Tool telepítője magától telepíti; jelöld be a fejhallgatódat, a hangszolgáltatást pedig újraindítja (gép-újraindítás nem kell).")
            self.action.setText("Equalizer APO nincs telepítve"); self.action.setEnabled(False); self.action.show()
        elif not ok:
            self.state.setText("Az Equalizer APO telepítve van. Egyszeri összekapcsolás kell (a Windows "
                               "rendszergazdai jóváhagyást kér), utána a Kheta Tool állítja az EQ-t.")
            self.action.setText("Összekapcsolás"); self.action.show()
        else:
            self.state.setText("Az EQ az Equalizer APO-n keresztül működik. Ha nem hallod a változást, az "
                               "„Eszközök kiválasztása” gombbal ellenőrizd, hogy a fejhallgatód be van-e jelölve "
                               "(a változás azonnal él, ha nem, kapcsold ki-be a hangeszközt).")
            self.action.hide()

    def _action(self):
        self.action.setEnabled(False)
        if not eq.installed():
            self.win.status("Az Equalizer APO nincs telepítve: futtasd újra a telepítőt.", error=True)
        else:
            self.win.run(eq.link, done=lambda _: (self._after(), self.write()), ok="EQ összekapcsolva.")
        QTimer.singleShot(4000, lambda: self.action.setEnabled(True))

    def _after(self):
        self.action.setEnabled(True); self.update_state()

    def _preset(self, i):
        name = list(eq.PRESETS)[i]
        self.presets.button(i).setChecked(True)
        self._busy = True
        for s, g in zip(self.sliders, eq.PRESETS[name]):
            s.setValue(g)
        self._busy = False
        self.cfg["preset"] = name
        if not self.enabled.isChecked():
            self.enabled.setChecked(True)
        self._changed()

    def _manual(self):
        if self._busy:
            return
        b = self.presets.checkedButton()
        if b:
            self.presets.setExclusive(False); b.setChecked(False); self.presets.setExclusive(True)
        self.cfg["preset"] = None
        self._changed()

    def _changed(self, *_):
        self.cfg.update(enabled=self.enabled.isChecked(), device_only=self.only.isChecked(),
                        gains=[s.value() for s in self.sliders])
        settings.save(self.win.cfg)
        self._timer.start()

    def write(self):
        if not eq.linked():
            return
        dev = None
        if self.cfg.get("device_only"):
            try:
                from .app import headset_mod
                dev = audio_short(headset_mod().names().get("out"))
            except Exception:  # noqa: BLE001
                dev = None
        try:
            eq.write(self.cfg["gains"], self.cfg.get("enabled"), dev)
        except OSError as e:
            self.win.status(f"Nem sikerült az EQ-t írni: {e}", error=True)
