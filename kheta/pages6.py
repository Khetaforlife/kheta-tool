"""Monitor page: every display setting Windows has (and the monitor's own menu over DDC/CI), in three tabs.
Reading and writing is in devices/display (Windows: Win32 APIs; Linux: xrandr). All slow calls run in worker threads."""
import threading
import time

from PySide6.QtCore import QObject, QRectF, QTime, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QMessageBox, QPushButton, QSlider, QStackedWidget, QTimeEdit, QVBoxLayout, QWidget)

from . import plat, settings
from .app import Page, card
from .devices import display as dp
from .pages2 import _btn, _clear, _hint

CHIP_CSS = ("QPushButton{background:#1a1824;border:1px solid #2a2739;border-radius:8px;padding:7px 14px;color:#cfcfe0;}"
            "QPushButton:hover{border-color:#4a4466;}"
            "QPushButton:checked{background:#2a1f55;border-color:#8b5cff;color:#ffffff;}")
TAB_CSS = ("QPushButton{background:transparent;border:none;border-bottom:2px solid transparent;border-radius:0;"
           "padding:9px 16px;color:#a7a3c2;font-size:14px;}QPushButton:hover{color:#ffffff;}"
           "QPushButton:checked{color:#ffffff;border-bottom:2px solid #8b5cff;}")
INPUTS = {1: "VGA 1", 2: "VGA 2", 3: "DVI 1", 4: "DVI 2", 5: "Kompozit", 6: "S-Video", 7: "Tuner", 15: "DisplayPort 1",
          16: "DisplayPort 2", 17: "HDMI 1", 18: "HDMI 2", 19: "HDMI 3", 27: "USB-C"}
PRESETS = {1: "sRGB", 2: "Natív", 3: "4000 K (meleg)", 4: "5000 K", 5: "6500 K (normál)", 6: "7500 K", 7: "8200 K",
           8: "9300 K (hideg)", 9: "10000 K", 10: "11500 K", 11: "Felhasználói"}


class Chips(QWidget):
    """Exclusive choice buttons that re-flow to the available width."""
    chosen = Signal(object)

    def __init__(self, items, current=None):
        super().__init__()
        self.grid = QGridLayout(self); self.grid.setContentsMargins(0, 0, 0, 0); self.grid.setSpacing(6)
        self.btns = []
        for label, value in items:
            b = QPushButton(label); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor); b.setStyleSheet(CHIP_CSS)
            b.setChecked(value == current); b._v = value
            b.clicked.connect(lambda _c=False, bb=b: self._pick(bb))
            self.btns.append(b)
        wide = max([b.sizeHint().width() for b in self.btns] + [60])
        cols = max(1, min(len(self.btns), 4 if wide > 90 else 6))     # responsive.py re-flows the grid on narrow windows
        for i, b in enumerate(self.btns):
            self.grid.addWidget(b, i // cols, i % cols)
        for c in range(cols):
            self.grid.setColumnStretch(c, 1)

    def _pick(self, b):
        for x in self.btns:
            x.setChecked(x is b)
        self.chosen.emit(b._v)


class Layout(QWidget):
    """Little picture of the monitor arrangement; click a monitor to select it."""
    picked = Signal(int)

    def __init__(self):
        super().__init__()
        self.mons, self.sel = [], 0
        self.setMinimumHeight(120); self.setCursor(Qt.PointingHandCursor)

    def set(self, mons, sel):
        self.mons, self.sel = mons, sel; self.update()

    def _rects(self):
        if not self.mons:
            return []
        xs = [m["x"] for m in self.mons]; ys = [m["y"] for m in self.mons]
        x2 = [m["x"] + m["cur"].get("w", 1920) for m in self.mons]; y2 = [m["y"] + m["cur"].get("h", 1080) for m in self.mons]
        x0, y0, w, h = min(xs), min(ys), max(x2) - min(xs), max(y2) - min(ys)
        sc = min((self.width() - 20) / w, (self.height() - 20) / h)
        ox, oy = (self.width() - w * sc) / 2, (self.height() - h * sc) / 2
        return [QRectF(ox + (m["x"] - x0) * sc, oy + (m["y"] - y0) * sc, m["cur"].get("w", 1920) * sc - 3,
                       m["cur"].get("h", 1080) * sc - 3) for m in self.mons]

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        f = QFont(self.font()); f.setPointSizeF(10); p.setFont(f)
        for i, r in enumerate(self._rects()):
            p.setPen(QPen(QColor("#8b5cff" if i == self.sel else "#3a3650"), 2))
            p.setBrush(QColor("#2a1f55" if i == self.sel else "#1a1824")); p.drawRoundedRect(r, 6, 6)
            p.setPen(QColor("#ffffff")); m = self.mons[i]
            p.drawText(r, Qt.AlignCenter, f"{i + 1}" + (" · fő" if m["primary"] else ""))

    def mousePressEvent(self, e):
        for i, r in enumerate(self._rects()):
            if r.contains(e.position()):
                self.picked.emit(i); return


class _Bridge(QObject):
    ret = Signal(object, object)


def _switch(title, desc, checked, fn):
    f = QFrame(); l = QHBoxLayout(f); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(12)
    box = QVBoxLayout(); box.setSpacing(1)
    t = QLabel(title); t.setStyleSheet("font-size:14px;font-weight:600;"); t.setWordWrap(True); box.addWidget(t)
    if desc:
        box.addWidget(_hint(desc))
    l.addLayout(box, 1)
    c = QCheckBox(); c.setChecked(bool(checked)); c.toggled.connect(fn); l.addWidget(c, 0, Qt.AlignVCenter)
    f.check = c
    return f


def _title(text, desc=""):
    w = QWidget(); l = QVBoxLayout(w); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(1)
    t = QLabel(text); t.setStyleSheet("font-size:14px;font-weight:600;"); l.addWidget(t)
    if desc:
        l.addWidget(_hint(desc))
    return w


class MonitorPage(Page):
    def __init__(self, win):
        super().__init__(win, "monitor", "Monitor", "A Windows kijelzőbeállításai egy helyen, átláthatóan" if plat.IS_WIN
                         else "A Linux képernyő-beállításai egy helyen, átláthatóan")
        self.pill.hide()
        self.cfg = win.cfg.setdefault("display", {})
        self.bridge = _Bridge(); self.bridge.ret.connect(lambda cb, r: cb(r) if cb else None)
        self.mons, self.sel, self.ctrl, self.topo, self.sysopts = [], 0, {}, "single", {}
        self.profiles, self.cur_profile = [], {}
        self._loaded_at, self._busy, self._undo, self._left = 0.0, False, None, 0
        self._timers = []

        # confirmation bar (shown after a risky change)
        self.bar = QFrame(); self.bar.setObjectName("card"); self.bar.setStyleSheet("#card{border:1px solid #ffd36b;}")
        bl = QHBoxLayout(self.bar); bl.setContentsMargins(16, 10, 16, 10)
        self.bar_lbl = QLabel(""); self.bar_lbl.setWordWrap(True); bl.addWidget(self.bar_lbl, 1)
        bl.addWidget(_btn("Megtartom", "primary", self._keep)); bl.addWidget(_btn("Visszaállítom", fn=self._revert))
        self.bar.hide(); self.outer.addWidget(self.bar)
        self.tick = QTimer(self); self.tick.setInterval(1000); self.tick.timeout.connect(self._tick)

        # monitor chooser + one-line info
        top = QHBoxLayout(); top.setSpacing(8)
        self.chooser = QHBoxLayout(); self.chooser.setSpacing(8); top.addLayout(self.chooser); top.addStretch(1)
        for b in ([_btn("Azonosítás", fn=self.identify)] if "identify" in dp.FEATURES else []) + [_btn("⟳  Frissítés", fn=self.refresh)]:
            b.setMinimumWidth(b.fontMetrics().horizontalAdvance(b.text()) + 44); top.addWidget(b)
        self.outer.addLayout(top)
        self.info = QLabel(""); self.info.setObjectName("hint"); self.info.setWordWrap(True); self.outer.addWidget(self.info)

        # tabs
        tabs = QHBoxLayout(); tabs.setSpacing(0)
        self.tabbtns = []
        for i, name in enumerate(("Kép", "Felbontás és Hz", "Több monitor")):
            b = QPushButton(name); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor); b.setStyleSheet(TAB_CSS)
            b.clicked.connect(lambda _c=False, n=i: self._tab(n)); tabs.addWidget(b); self.tabbtns.append(b)
        tabs.addStretch(1); self.outer.addLayout(tabs)
        line = QFrame(); line.setFixedHeight(1); line.setStyleSheet("background:#24212f;"); self.outer.addWidget(line)
        self.stack = QStackedWidget(); self.panes = []
        for _ in range(3):
            w = QWidget(); l = QVBoxLayout(w); l.setContentsMargins(0, 8, 0, 0); l.setSpacing(14)
            self.stack.addWidget(w); self.panes.append(l)
        self.outer.addWidget(self.stack); self.outer.addStretch(1)
        self._tab(int(self.cfg.get("tab", 0)))
        self.ftimer = QTimer(self); self.ftimer.setInterval(60000); self.ftimer.timeout.connect(self.apply_filter)
        self.ftimer.start(); QTimer.singleShot(4000, self.apply_filter)
        self.enable_reset((), "A fényerő, a kontraszt, a színek, a felbontás, a frissítés, a méret, a HDR és a többi beállítás "
                              "visszaáll arra, amit a program az első megnyitáskor a monitoron talált. A Kheta éjszakai szűrője kikapcsol.",
                          custom=self.reset_original)

    # ------------------------------------------------------------------ plumbing
    def run(self, fn, cb=None):
        def work():
            try:
                r = fn()
            except Exception as e:  # noqa: BLE001 - a display call must never kill the page
                r = e
            self.bridge.ret.emit(cb, r)
        threading.Thread(target=work, daemon=True).start()

    def say(self, text, err=False):
        self.win.status(text, error=err)

    def _tab(self, n):
        self.stack.setCurrentIndex(n)
        for i, b in enumerate(self.tabbtns):
            b.setChecked(i == n)
        self.cfg["tab"] = n

    def showEvent(self, e):
        super().showEvent(e)
        if time.time() - self._loaded_at > 8:
            self.refresh()

    def refresh(self, then=None):
        if self._busy:
            return
        self._busy = True

        def read():
            ms = dp.monitors()
            ctrl = {m["dev"]: dp.controls(m["dev"]) for m in ms}
            sysopts = {}
            if "text" in dp.FEATURES:
                sysopts["text"] = dp.text_scale()
            if "cleartype" in dp.FEATURES:
                sysopts["cleartype"] = dp.cleartype()
            if "gpu" in dp.FEATURES:
                sysopts.update({k: dp.gpu_option(v) for k, v in dp.GPU_OPTIONS.items()})
            profile = {}
            for m in ms:
                if "profile" in dp.FEATURES and m.get("path"):
                    profile[m["dev"]] = dp.current_profile(m["path"])
            return ms, ctrl, dp.topology(), sysopts, dp.color_profiles() if "profile" in dp.FEATURES else [], profile

        def done(r):
            self._busy = False
            if isinstance(r, Exception):
                self.say(f"A monitorok beolvasása nem sikerült: {r}", True); return
            self.mons, self.ctrl, self.topo, self.sysopts, self.profiles, self.cur_profile = r
            self._snapshot()
            self._loaded_at = time.time()
            self.sel = min(self.sel, max(0, len(self.mons) - 1))
            self.rebuild()
            if then:
                then()
        self.run(read, done)

    # ------------------------------------------------------------------ original values (reset)
    CTL_KEYS = ("brightness", "contrast", "red", "green", "blue", "sharpness", "preset")

    def _snapshot(self):
        """Remember the monitor's values the first time we ever see them: that is what 'Alaphelyzet' restores."""
        if self.cfg.get("original") or not self.mons:
            return
        mons = {}
        for m in self.mons:
            c, ctl = m["cur"], self.ctrl.get(m["dev"], {})
            mons[m["dev"]] = {"ctl": {k: ctl[k][0] for k in self.CTL_KEYS if k in ctl}, "laptop": "laptop" in ctl,
                              "mode": [c.get("w"), c.get("h"), c.get("hz"), c.get("orient", 0)],
                              "scale": (m.get("scale") or {}).get("cur"),
                              "hdr": (m.get("hdr") or {}).get("enabled"),
                              "sdr": round(m["sdr"] * 80 / 1000) if m.get("sdr") else None}
        self.cfg["original"] = {"mons": mons, "sys": {k: v for k, v in self.sysopts.items()}}
        settings.save(self.win.cfg)

    def reset_original(self):
        orig = self.cfg.get("original")
        if not orig:
            self.say("Még nincs mentett eredeti állapot ehhez a monitorhoz.", True); return
        self.cfg["filter"] = {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False, "from": "21:00",
                              "to": "07:00", "touched": True, "applied": True}
        settings.save(self.win.cfg); self.apply_filter()
        cur = {m["dev"]: m for m in self.mons}

        def work():
            for dev, o in orig["mons"].items():
                m = cur.get(dev)
                if not m:
                    continue
                now = dp.controls(dev)       # write only what differs: RGB writes make monitors switch to their 'user' colour mode
                order = [k for k in o["ctl"] if k != "preset"] + (["preset"] if "preset" in o["ctl"] else [])
                for k in order:
                    v = o["ctl"][k]
                    if k in now and now[k][0] == v:
                        continue
                    if k == "preset":
                        time.sleep(0.6)
                    dp.set_control(dev, k, v, o.get("laptop", False))
                if "hdr" in dp.FEATURES and o.get("hdr") is not None and (m.get("hdr") or {}).get("enabled") != o["hdr"]:
                    dp.set_hdr(dev, o["hdr"])
                if "sdr" in dp.FEATURES and o.get("sdr") and m.get("sdr"):
                    dp.set_sdr_level(dev, o["sdr"])
                if "scale" in dp.FEATURES and o.get("scale") and o["scale"] != (m.get("scale") or {}).get("cur"):
                    dp.set_scale(dev, o["scale"])
            so = orig.get("sys", {})
            if "text" in dp.FEATURES and so.get("text"):
                dp.set_text_scale(so["text"])
            if "cleartype" in dp.FEATURES and so.get("cleartype") is not None:
                dp.set_cleartype(so["cleartype"])
            for k, name in getattr(dp, "GPU_OPTIONS", {}).items():
                if so.get(k) is not None:
                    dp.set_gpu_option(name, so[k])
            return True

        def done(_r):
            self.say("A monitor beállításai visszaálltak az eredetire.")
            diff = [(d, o["mode"]) for d, o in orig["mons"].items() if d in cur and
                    [cur[d]["cur"].get("w"), cur[d]["cur"].get("h"), cur[d]["cur"].get("hz"), cur[d]["cur"].get("orient", 0)] != o["mode"]]
            if diff:
                d, md = diff[0]; c0 = dict(cur[d]["cur"])
                self._risky("A felbontás és a frissítés visszaállt az eredetire.", lambda: dp.set_mode(d, md[0], md[1], md[2], md[3]),
                            lambda: dp.set_mode(d, c0.get("w"), c0.get("h"), c0.get("hz"), c0.get("orient", 0)))
            else:
                self.refresh()
        self.run(work, done)

    # ------------------------------------------------------------------ risky changes with 15 s undo
    def _risky(self, text, do, undo):
        def done(r):
            ok, msg = (r if isinstance(r, tuple) else (bool(r), ""))
            if isinstance(r, Exception) or not ok:
                self.say(msg or "A módosítás nem sikerült.", True); self.refresh(); return
            self._undo, self._left, self._txt = undo, 15, text
            self._show_bar(); self.tick.start()
            self.refresh()
        self.run(do, done)

    def _show_bar(self):
        self.bar_lbl.setText(f"{self._txt} Megtartod? Visszaáll {self._left} mp múlva."); self.bar.show()

    def _tick(self):
        self._left -= 1
        if self._left <= 0:
            self._revert()
        else:
            self._show_bar()

    def _keep(self):
        self.tick.stop(); self.bar.hide(); self._undo = None; self.say("A beállítás megmaradt.")

    def _revert(self):
        self.tick.stop(); self.bar.hide()
        u, self._undo = self._undo, None
        if u:
            self.run(u, lambda _r: (self.say("Visszaállítva az előző állapot."), self.refresh()))

    # ------------------------------------------------------------------ building the page
    def cur(self):
        return self.mons[self.sel] if self.mons else None

    def rebuild(self):
        _clear(self.chooser)
        for i, m in enumerate(self.mons):
            b = QPushButton(f"{i + 1} · {m['label']}" + (" (fő)" if m["primary"] else "")); b.setCheckable(True)
            b.setStyleSheet(CHIP_CSS); b.setChecked(i == self.sel); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _c=False, n=i: self._select(n)); self.chooser.addWidget(b)
        for lay in self.panes:
            _clear(lay)
        for t in self._timers:
            t.stop(); t.deleteLater()
        self._timers = []
        m = self.cur()
        if not m:
            self.info.setText("Nem találtam csatlakoztatott monitort."); return
        c = m["cur"]
        bits = [m["label"], f"{m['inch']:.1f} hüvelyk".replace(".", ",") if m.get("inch") else "", m.get("tech", ""),
                f"{c.get('w', '?')}×{c.get('h', '?')}, {c.get('hz', '?')} Hz", str(m["year"]) if m.get("year") else ""]
        self.info.setText(" · ".join(x for x in bits if x))
        self._tab_image(m); self._tab_mode(m); self._tab_multi(m)
        for lay in self.panes:
            lay.addStretch(1)

    def _select(self, n):
        self.sel = n; self.rebuild()

    def _slider_row(self, lay, title, desc, lo, hi, val, fmt, commit):
        box = QVBoxLayout(); box.setSpacing(4); box.addWidget(_title(title, desc))
        row = QHBoxLayout(); s = QSlider(Qt.Horizontal); s.setRange(lo, hi); s.setValue(int(val)); row.addWidget(s, 1)
        lab = QLabel(fmt(val)); lab.setMinimumWidth(64); lab.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        lab.setStyleSheet("font-size:15px;font-weight:600;"); row.addWidget(lab)
        box.addLayout(row); lay.addLayout(box)
        tm = QTimer(self); tm.setSingleShot(True); tm.setInterval(220)
        tm.timeout.connect(lambda: commit(s.value())); self._timers.append(tm)
        s.valueChanged.connect(lambda v: (lab.setText(fmt(v)), tm.start()))
        return s

    # ---------------------------------------------------------------- tab 1: picture
    def _tab_image(self, m):
        L = self.panes[0]; dev = m["dev"]; ctl = self.ctrl.get(dev, {})
        c, l = card("Fényerő és kép")
        if ctl:
            lap = "laptop" in ctl
            sets = (("brightness", "Fényerő", "Mennyire világít a kép.", "%"),
                    ("contrast", "Kontraszt", "A világos és a sötét részek közti különbség.", "%"),
                    ("sharpness", "Élesség", "A kép élessége a monitor saját beállításában.", ""),
                    ("volume", "Hangerő", "A monitor beépített hangszórója (ha van).", "%"))
            for key, name, desc, suf in sets:
                if key in ctl:
                    cur, mx = ctl[key]
                    self._slider_row(l, name, desc, 0, mx, cur, lambda v, s=suf: f"{v}{s}",
                                     lambda v, k=key, d=dev, lp=lap: self.run(lambda: dp.set_control(d, k, v, lp)))
            if "preset" in ctl:
                l.addWidget(_title("Színmód (a monitor saját előbeállítása)", "A monitor menüjében lévő színhőmérséklet-előbeállítások."))
                cb = QComboBox(); cur = ctl["preset"][0]
                for k, v in PRESETS.items():
                    if k <= ctl["preset"][1] or k == cur:
                        cb.addItem(v, k)
                cb.setCurrentIndex(max(0, cb.findData(cur)))
                cb.activated.connect(lambda _i, d=dev, w=cb: self.run(lambda: dp.set_control(d, "preset", w.currentData())))
                l.addWidget(cb)
            if all(k in ctl for k in ("red", "green", "blue")):
                l.addWidget(_title("Szín-egyensúly (piros, zöld, kék)", "Ha a kép túl sárgás vagy kékes, itt finomíthatod. Középen (50) a gyári."))
                for key, name in (("red", "Piros"), ("green", "Zöld"), ("blue", "Kék")):
                    cur, mx = ctl[key]
                    self._slider_row(l, name, "", 0, mx, cur, str,
                                     lambda v, k=key, d=dev: self.run(lambda: dp.set_control(d, k, v)))
            if "input" in ctl:
                l.addWidget(_title("Bemenet", "Melyik csatlakozóról jöjjön a kép. Ha jel nélküli bemenetre váltasz, a kép eltűnik; a monitor gombjaival válthatsz vissza."))
                cb = QComboBox(); cur = ctl["input"][0]
                for k, v in INPUTS.items():
                    cb.addItem(v, k)
                if cb.findData(cur) < 0:
                    cb.addItem(f"Bemenet {cur}", cur)
                cb.setCurrentIndex(cb.findData(cur)); cb._cur = cur
                cb.activated.connect(lambda _i, d=dev, w=cb: self._input(d, w))
                l.addWidget(cb)
        else:
            l.addWidget(_hint("Ez a monitor nem engedi a kábelen át (DDC/CI) a beállítást. Kapcsold be a monitor saját menüjében a „DDC/CI” "
                              "opciót, vagy használd a monitor gombjait." + (" Laptopnál a fényerő a Windowsnál állítható." if plat.IS_WIN else "")))
        if "winpages" in dp.FEATURES:
            l.addWidget(_btn("Windows kijelzőbeállítások megnyitása", fn=lambda: dp.open_windows_page("display")))
        L.addWidget(c)

        if "filter" in dp.FEATURES:
            f = self.cfg.setdefault("filter", {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False,
                                               "from": "21:00", "to": "07:00"})
            c, l = card("Éjszakai szűrő és színhőmérséklet")
            l.addWidget(_hint("A Kheta saját szűrője minden monitoron: melegebb, kevésbé fárasztó színek este."
                              + (" A Windows saját éjszakai fénye külön működik, a kettő együtt is használható." if plat.IS_WIN else "")))
            l.addWidget(_switch("Szűrő bekapcsolva", "Azonnal érvényesül.", f["on"], lambda on: self._filter("on", on)))
            self._slider_row(l, "Színhőmérséklet", "Balra melegebb (narancsos), jobbra hidegebb (kékesebb).", 1900, 6500, f["kelvin"],
                             lambda v: f"{v} K" if v < 6500 else "Normál", lambda v: self._filter("kelvin", v))
            self._slider_row(l, "Fényerő (szoftveres)", "A képet sötétebbé teszi akkor is, ha a monitor már a legkisebbre van állítva.", 30, 100,
                             f["dim"], lambda v: f"{v}%", lambda v: self._filter("dim", v))
            self._slider_row(l, "Gamma", "A középtónusok világossága. 1,0 a normál.", 60, 220, f["gamma"],
                             lambda v: f"{v / 100:.2f}".replace(".", ","), lambda v: self._filter("gamma", v))
            l.addWidget(_switch("Automatikus ütemezés", "A szűrő magától be- és kikapcsol a megadott időpontokban.", f["auto"],
                                lambda on: self._filter("auto", on)))
            row = QHBoxLayout(); row.addWidget(QLabel("Ettől:")); a = QTimeEdit(QTime.fromString(f["from"], "HH:mm")); row.addWidget(a)
            row.addWidget(QLabel("Eddig:")); b = QTimeEdit(QTime.fromString(f["to"], "HH:mm")); row.addWidget(b); row.addStretch(1)
            a.timeChanged.connect(lambda t: self._filter("from", t.toString("HH:mm"))); b.timeChanged.connect(lambda t: self._filter("to", t.toString("HH:mm")))
            l.addLayout(row)
            if "winpages" in dp.FEATURES:
                l.addWidget(_btn("Windows éjszakai fény megnyitása", fn=lambda: dp.open_windows_page("nightlight")))
            L.addWidget(c)

        if "hdr" in dp.FEATURES:
            c, l = card("HDR és színek")
            h = m.get("hdr")
            if h and h["supported"]:
                l.addWidget(_switch("HDR", "Élénkebb fények és színek HDR-es tartalomnál (filmek, játékok).", h["enabled"],
                                    lambda on, d=dev: self._hdr(d, on)))
                if h["enabled"] and m.get("sdr"):
                    nits = round(m["sdr"] * 80 / 1000)
                    self._slider_row(l, "Hagyományos (SDR) tartalom fényereje", "HDR bekapcsolva ennyire fényes a hagyományos kép.", 80, 480, nits,
                                     lambda v: f"{v} nit", lambda v, d=dev: self.run(lambda: dp.set_sdr_level(d, v)))
            else:
                l.addWidget(_hint("Ez a monitor (vagy a kábel / a videókártya) nem támogatja a HDR-t."))
            if "gpu" in dp.FEATURES:
                l.addWidget(_switch("Automatikus HDR", "A Windows a régi játékokat is HDR-ré alakítja.", bool(self.sysopts.get("autohdr")),
                                    lambda on: self._gpu("autohdr", on)))
            if m.get("bits_color"):
                l.addWidget(_title("Színmélység", f"{m['bits_color']} bit csatornánként. Ezt a videókártya vezérlője állítja (NVIDIA / AMD / Intel), a Windows csak kijelzi."))
            if self.profiles:
                l.addWidget(_title("Színprofil", "Az ICC-profil, amit a Windows ehhez a monitorhoz használ."))
                cb = QComboBox(); cur = self.cur_profile.get(dev, "")
                for p in self.profiles:
                    cb.addItem(p, p)
                if cur and cb.findData(cur) < 0:
                    cb.insertItem(0, cur, cur)
                cb.setCurrentIndex(max(0, cb.findData(cur)))
                cb.activated.connect(lambda _i, mm=m, w=cb: self._profile(mm, w.currentData()))
                l.addWidget(cb)
            if "winpages" in dp.FEATURES:
                r = QHBoxLayout(); r.setSpacing(8)
                r.addWidget(_btn("HDR-beállítások a Windowsban", fn=lambda: dp.open_windows_page("hdr")))
                r.addWidget(_btn("Színkalibráció indítása", fn=lambda: dp.run_tool("dccw"))); r.addStretch(1); l.addLayout(r)
            L.addWidget(c)

    def _input(self, dev, cb):
        if QMessageBox.question(self, "Bemenet váltása", f"Átváltod a monitort erre: {cb.currentText()}?\nHa nincs rajta jel, a kép eltűnik.") \
                != QMessageBox.Yes:
            cb.setCurrentIndex(cb.findData(cb._cur)); return
        cb._cur = cb.currentData()
        self.run(lambda: dp.set_control(dev, "input", cb.currentData()))

    def _profile(self, m, prof):
        self.run(lambda: dp.set_profile(m["path"], prof),
                 lambda ok: self.say("Színprofil beállítva." if ok is True else "A színprofilt nem sikerült beállítani.", ok is not True))

    def _hdr(self, dev, on):
        self.run(lambda: dp.set_hdr(dev, on),
                 lambda ok: (self.say(("HDR bekapcsolva." if on else "HDR kikapcsolva.") if ok is True else "A HDR-t nem sikerült átkapcsolni.",
                                      ok is not True), self.refresh()))

    def _gpu(self, key, on):
        self.run(lambda: dp.set_gpu_option(dp.GPU_OPTIONS[key], on),
                 lambda ok: self.say("Beállítva." if ok is True else "Nem sikerült.", ok is not True))

    def _filter(self, key, value):
        f = self.cfg.setdefault("filter", {}); f[key] = value; f["touched"] = True
        settings.save(self.win.cfg); self.apply_filter()

    def apply_filter(self):
        f = self.cfg.get("filter")
        if not f or not f.get("touched") or "filter" not in dp.FEATURES:
            return
        on = f.get("on")
        if f.get("auto"):
            now = QTime.currentTime(); a = QTime.fromString(f["from"], "HH:mm"); b = QTime.fromString(f["to"], "HH:mm")
            on = (a <= now or now < b) if a > b else (a <= now < b)
        k, g, d = (f["kelvin"], f["gamma"] / 100, f["dim"] / 100) if on else (6500, 1.0, 1.0)
        if not on and not f.get("applied"):
            return
        f["applied"] = bool(on)
        self.run(lambda: [dp.set_color_filter(x["dev"], k, g, d) for x in dp.monitors()])

    # ---------------------------------------------------------------- tab 2: resolution and refresh
    def _tab_mode(self, m):
        L = self.panes[1]; dev = m["dev"]; c = m["cur"]
        if "mode" in dp.FEATURES:
            res = sorted({(w, h) for w, h, _ in m["modes"] if w >= 800}, key=lambda t: t[0] * t[1], reverse=True)
            nat = res[0] if res else (c.get("w"), c.get("h"))
            ar = nat[0] / nat[1] if nat[1] else 1.78
            main = [r for r in res if abs(r[0] / r[1] - ar) < 0.03 and r[0] >= 1024][:8]
            card_, l = card("Felbontás")
            l.addWidget(_hint("Minél nagyobb a felbontás, annál élesebb a kép, de annál kisebb a szöveg. A legnagyobb a monitor saját (natív) felbontása."))
            items = [(f"{w} × {h}" + ("  · natív" if (w, h) == nat else ""), (w, h)) for w, h in main]
            ch = Chips(items, (c.get("w"), c.get("h"))); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, w=v[0], h=v[1]))
            rest = [r for r in res if r not in main]
            if rest:
                cb = QComboBox(); cb.addItem("Másik felbontás…", None)
                for w, h in rest:
                    cb.addItem(f"{w} × {h}", (w, h))
                cb.activated.connect(lambda _i, w=cb, d=dev, mm=m: w.currentData() and self._set_mode(d, mm, w=w.currentData()[0], h=w.currentData()[1]))
                l.addWidget(cb)
            L.addWidget(card_)

            card_, l = card("Frissítési frekvencia")
            l.addWidget(_hint("Minél több Hz, annál simább a mozgás (játékhoz és görgetéshez a legnagyobb a legjobb). Nagyobb Hz több áramot fogyaszthat."))
            hzs = sorted({hz for w, h, hz in m["modes"] if (w, h) == (c.get("w"), c.get("h"))}, reverse=True)
            hzs = [x for x in hzs if x + 1 not in hzs]
            ch = Chips([(f"{x} Hz", x) for x in hzs], c.get("hz")); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, hz=v))
            L.addWidget(card_)

        if m.get("scale") and m["scale"]["list"]:
            card_, l = card("Méret (nagyítás)")
            sc = m["scale"]
            l.addWidget(_hint("A szövegek, ikonok és ablakok mérete. Egyes programok csak újraindítás után igazodnak."))
            ch = Chips([(f"{p} %" + ("  · ajánlott" if p == sc["recommended"] else ""), p) for p in sc["list"]], sc["cur"]); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, o=sc["cur"]: self._risky(f"A méret {v} % lett.", lambda: dp.set_scale(d, v),
                                                                       lambda: dp.set_scale(d, o)))
            L.addWidget(card_)

        if "orient" in dp.FEATURES:
            card_, l = card("Tájolás")
            ch = Chips([(n, i) for i, n in dp.ORIENT_NAMES.items()], c.get("orient", 0)); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, orient=v))
            L.addWidget(card_)

        if "text" in dp.FEATURES or "cleartype" in dp.FEATURES or "gpu" in dp.FEATURES:
            card_, l = card("Szöveg és játékok")
            if self.sysopts.get("text"):
                self._slider_row(l, "Szöveg mérete", "Csak a szöveg nagysága, a többit nem változtatja (Windows: Kisegítő lehetőségek).",
                                 100, 225, self.sysopts["text"], lambda v: f"{v}%",
                                 lambda v: self.run(lambda: dp.set_text_scale(v),
                                                    lambda ok: self.say("A szöveg mérete beállítva." if ok is True else "Nem sikerült.", ok is not True)))
            if self.sysopts.get("cleartype") is not None:
                l.addWidget(_switch("ClearType", "A betűk szélének élesítése, olvashatóbb szöveg.", self.sysopts["cleartype"],
                                    lambda on: self.run(lambda: dp.set_cleartype(on))))
            if "gpu" in dp.FEATURES:
                l.addWidget(_switch("Változó frissítési frekvencia", "A játék és a monitor szinkronban frissít (kevesebb szaggatás), ha a monitor támogatja.",
                                    bool(self.sysopts.get("vrr")), lambda on: self._gpu("vrr", on)))
                l.addWidget(_switch("Optimalizálás ablakos játékokhoz", "Az ablakban futó játékok is a modern, gyorsabb módot használják.",
                                    self.sysopts.get("windowed") is not False, lambda on: self._gpu("windowed", on)))
            L.addWidget(card_)

        if "winpages" in dp.FEATURES:
            card_, l = card("Még több Windows-beállítás")
            l.addWidget(_hint("Ezek a Windows saját oldalait nyitják meg: dinamikus frissítés, automatikus fényerő, alkalmazásonkénti grafika."))
            r = QHBoxLayout(); r.setSpacing(8)
            r.addWidget(_btn("Haladó kijelzőbeállítások", fn=lambda: dp.open_windows_page("advanced")))
            r.addWidget(_btn("Grafikai beállítások", fn=lambda: dp.open_windows_page("graphics")))
            r.addWidget(_btn("ClearType-hangolás", fn=lambda: dp.run_tool("cttune"))); r.addStretch(1); l.addLayout(r)
            L.addWidget(card_)

    def _set_mode(self, dev, m, w=None, h=None, hz=None, orient=None):
        c = dict(m["cur"])
        if w and hz is None:                       # new resolution: keep the refresh rate if offered
            rates = sorted({r for x, y, r in m["modes"] if (x, y) == (w, h)}, reverse=True)
            hz = c.get("hz") if c.get("hz") in rates else (rates[0] if rates else None)
        txt = "A felbontás megváltozott." if w else "A frissítés megváltozott." if hz else "A tájolás megváltozott."
        self._risky(txt, lambda: dp.set_mode(dev, w, h, hz, orient),
                    lambda: dp.set_mode(dev, c.get("w"), c.get("h"), c.get("hz"), c.get("orient", 0)))

    # ---------------------------------------------------------------- tab 3: several monitors
    def _tab_multi(self, m):
        L = self.panes[2]; dev = m["dev"]
        card_, l = card("Elrendezés")
        lay = Layout(); lay.set(self.mons, self.sel); lay.picked.connect(self._select); l.addWidget(lay)
        l.addWidget(_hint("Kattints egy monitorra a kiválasztásához. A számok a monitorok sorszámai (az „Azonosítás” gomb mutatja a képernyőn)."
                          if len(self.mons) > 1 else "Egy monitor van csatlakoztatva."))
        L.addWidget(card_)
        if len(self.mons) > 1 and "topology" in dp.FEATURES:
            card_, l = card("Mit mutassanak a monitorok?")
            ch = Chips([("Kiterjesztés (két külön képernyő)", "extend"), ("Másolás (ugyanaz a kép)", "clone"),
                        ("Csak az 1. monitor", "internal"), ("Csak a 2. monitor", "external")], self.topo)
            l.addWidget(ch)
            snap = self.topo
            ch.chosen.connect(lambda v, o=snap: self._risky("A kijelzők módja megváltozott.", lambda: dp.set_topology(v),
                                                            lambda: dp.set_topology("extend" if o in ("single", "extend") else o)))
            L.addWidget(card_)
        if len(self.mons) > 1:
            if "primary" in dp.FEATURES:
                card_, l = card("Fő monitor")
                l.addWidget(_hint("A tálca és a legtöbb új ablak a fő monitoron jelenik meg."))
                old = next((x["dev"] for x in self.mons if x["primary"]), None)
                ch = Chips([(f"{i + 1} · {x['label']}", x["dev"]) for i, x in enumerate(self.mons)], old); l.addWidget(ch)
                ch.chosen.connect(lambda d, o=old: self._risky("A fő monitor megváltozott.", lambda: dp.set_primary(d),
                                                               lambda: dp.set_primary(o)))
                L.addWidget(card_)
            if "place" in dp.FEATURES and not m["primary"]:
                ref = next((x for x in self.mons if x["primary"]), self.mons[0])
                card_, l = card(f"A(z) {self.sel + 1}. monitor helye")
                l.addWidget(_hint("A fő monitorhoz képest hol legyen ez a monitor."))
                ch = Chips([("Jobbra", "right"), ("Balra", "left"), ("Fölötte", "above"), ("Alatta", "below")], None); l.addWidget(ch)
                old = dict(m)
                ch.chosen.connect(lambda side, d=dev, r=ref, o=old: self._risky(
                    "A monitor helye megváltozott.", lambda: dp.place(d, side, r),
                    lambda: dp.set_enabled(d, True, o["x"], o["y"]) if "enable" in dp.FEATURES else True))
                L.addWidget(card_)
            if "enable" in dp.FEATURES:
                card_, l = card("Ez a monitor")
                ox, oy = m["x"], m["y"]
                l.addWidget(_switch("Bekapcsolva", "Kikapcsolva a Windows nem használja, de a kábel marad. Legalább egy monitornak be kell maradnia.", True,
                                    lambda on, d=dev, x=ox, y=oy: on or self._risky("A monitor ki lett kapcsolva.", lambda: dp.set_enabled(d, False),
                                                                                    lambda: dp.set_enabled(d, True, x, y))))
                L.addWidget(card_)
        card_, l = card("A monitor adatai")
        g = QGridLayout(); g.setHorizontalSpacing(18); g.setVerticalSpacing(6)
        rows = [("Típus", m.get("model") or m["name"]), ("Gyártó (kód)", m.get("maker")),
                ("Képátló", f"{m['inch']:.1f} hüvelyk".replace(".", ",") if m.get("inch") else ""),
                ("Fizikai méret", "{} × {} cm".format(*m["size_cm"]) if m.get("size_cm") and all(m["size_cm"]) else ""),
                ("Csatlakozó", m.get("tech")), ("Gyártás éve", m.get("year")), ("Sorozatszám", m.get("serial")),
                ("Színmélység", f"{m['bits_color']} bit" if m.get("bits_color") else ""),
                ("Név a rendszerben", m["dev"])]
        i = 0
        for k, v in rows:
            if v:
                a = QLabel(k); a.setObjectName("hint"); g.addWidget(a, i, 0); b = QLabel(str(v)); b.setTextInteractionFlags(Qt.TextSelectableByMouse)
                g.addWidget(b, i, 1); i += 1
        g.setColumnStretch(1, 1); l.addLayout(g); L.addWidget(card_)

    # ------------------------------------------------------------------ identify
    def identify(self):
        self._labels = []
        for i, m in enumerate(self.mons):
            scr = next((s for s in QApplication.screens() if s.name() == m["dev"]), None)
            lab = QLabel(str(i + 1)); lab.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
            lab.setAlignment(Qt.AlignCenter); lab.setStyleSheet("background:#8b5cff;color:white;font-size:96px;font-weight:700;")
            lab.resize(200, 200)
            g = scr.geometry() if scr else None
            lab.move(*((g.x() + 40, g.y() + 40) if g else (m["x"] + 40, m["y"] + 40))); lab.show(); self._labels.append(lab)
        QTimer.singleShot(2500, lambda: [x.close() for x in self._labels])
