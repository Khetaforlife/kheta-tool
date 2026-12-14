"""Page added in 2.3: 'Rendszer' - everything about this PC (hardware, live load, temperatures, fans).
2.4: power meter, and every live value can be pinned to the on-screen display (overlay)."""
import re
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox, QFrame, QGridLayout, QHBoxLayout,
                               QLabel, QSlider, QSpinBox, QToolButton, QVBoxLayout, QWidget)

from . import monitor as mon
from . import plat, settings
from .app import Job, Page, card
from .devices import sysinfo as si
from .pages2 import _btn, _clear, _hint


def temp_color(t):
    if t is None:
        return "#75728c"
    return "#5ff0a8" if t < 60 else "#ffd36b" if t < 80 else "#ff7b93"


def load_color(p):
    return "#5ff0a8" if p < 60 else "#ffd36b" if p < 85 else "#ff7b93"


def fmt(v, unit="", digits=0):
    if v is None:
        return "—"
    return f"{v:.{digits}f}".replace(".", ",") + (f" {unit}" if unit else "")


class Ring(QWidget):
    """Round gauge: percentage arc, big value in the middle, caption below."""

    def __init__(self, caption, size=128):
        super().__init__()
        self.caption, self.pct, self.big, self.small, self.color = caption, 0.0, "—", "", "#5ff0a8"
        self.setFixedSize(size, size + 6)

    def set(self, pct, big, small="", color=None):
        self.pct = max(0.0, min(100.0, pct or 0.0)); self.big, self.small = big, small
        self.color = color or load_color(self.pct)
        self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        s = self.width()
        r = QRectF(10, 10, s - 20, s - 20)
        pen = QPen(QColor("#24212f"), 11); pen.setCapStyle(Qt.RoundCap); p.setPen(pen)
        p.drawArc(r, 225 * 16, -270 * 16)
        pen.setColor(QColor(self.color)); p.setPen(pen)
        p.drawArc(r, 225 * 16, int(-270 * 16 * self.pct / 100))
        p.setPen(QColor("#ffffff")); f = QFont(self.font()); f.setPointSizeF(15); f.setBold(True); p.setFont(f)
        p.drawText(QRectF(0, s / 2 - 26, s, 30), Qt.AlignCenter, self.big)
        f.setPointSizeF(8.5); f.setBold(False); p.setFont(f); p.setPen(QColor("#a7a3c2"))
        p.drawText(QRectF(0, s / 2 + 4, s, 18), Qt.AlignCenter, self.small)
        f.setPointSizeF(8); f.setBold(True); p.setFont(f); p.setPen(QColor("#cfcfe0"))
        p.drawText(QRectF(0, s - 30, s, 22), Qt.AlignCenter, self.caption)
        p.end()


class Bar(QWidget):
    """Thin horizontal bar."""

    def __init__(self, height=8):
        super().__init__()
        self.pct, self.color = 0.0, "#5ff0a8"
        self.setFixedHeight(height); self.setMinimumWidth(60)

    def set(self, pct, color=None):
        self.pct = max(0.0, min(100.0, pct or 0.0)); self.color = color or load_color(self.pct); self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing); p.setPen(Qt.NoPen)
        h = self.height(); r = h / 2
        p.setBrush(QColor("#24212f")); p.drawRoundedRect(QRectF(0, 0, self.width(), h), r, r)
        if self.pct > 0:
            p.setBrush(QColor(self.color)); p.drawRoundedRect(QRectF(0, 0, max(h, self.width() * self.pct / 100), h), r, r)
        p.end()


class Pin(QToolButton):
    """Small screen toggle: show this value on the on-screen display (overlay)."""

    def __init__(self, page, mid, parent=None):
        super().__init__(parent)
        self.page, self.mid = page, mid
        self.setCheckable(True); self.setFixedSize(22, 22); self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("Megjelenítés a képernyőn (játék közben is)")
        self.setChecked(mid in page.ov["items"])
        self.toggled.connect(lambda on: page.pin(mid, on))
        page.pins.setdefault(mid, []).append(self)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        on, hov = self.isChecked(), self.underMouse()
        p.setPen(QPen(QColor("#8b5cff" if on or hov else "#3a3650"), 1.2))
        p.setBrush(QColor("#8b5cff") if on else Qt.NoBrush)
        p.drawEllipse(QRectF(1, 1, 20, 20))
        p.setPen(QPen(QColor("#ffffff" if on else "#9a97b0"), 1.3)); p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(QRectF(6, 6.5, 10, 7), 1.2, 1.2)
        p.drawLine(QPointF(11, 13.5), QPointF(11, 15.5)); p.drawLine(QPointF(8.5, 15.8), QPointF(13.5, 15.8))
        p.end()


def _kv(grid, row, key, value="", pin=None):
    k = QLabel(key); k.setObjectName("hint"); v = QLabel(value); v.setTextInteractionFlags(Qt.TextSelectableByMouse)
    v.setWordWrap(True); v.setProperty("key", key)
    grid.addWidget(k, row, 0, Qt.AlignTop); grid.addWidget(v, row, 1)
    if pin is not None:
        grid.addWidget(pin, row, 2, Qt.AlignTop)
    return v


def _plain(t):
    return re.sub(r"<[^>]+>", "", t or "")


def _grid():
    g = QGridLayout(); g.setHorizontalSpacing(18); g.setVerticalSpacing(6); g.setColumnStretch(1, 1)
    return g


class _Bridge(QObject):
    progress = Signal(float)


class SystemPage(Page):
    def __init__(self, win):
        super().__init__(win, "system", "Rendszer", "Minden a gépedről: hőmérsékletek, terhelés, alkatrészek")
        self.pill.hide()
        self.static, self.last, self.sens = None, None, None
        self._row_cache = {}
        self.ov = mon.ocfg(win.cfg)
        self.pins, self.metrics, self.mnames = {}, {}, {}
        self.overlay = None
        self.energy_wh, self.energy_s, self.peak_w, self._last_t, self.wall_w = 0.0, 0.0, 0.0, None, None
        self.pool = QThreadPool(self); self.pool.setMaxThreadCount(1)
        self._busy = False
        self.bridge = _Bridge(); self.bridge.progress.connect(lambda f: self.lhm_btn.setText(f"Letöltés… {int(f * 100)}%"))

        # gauges
        top = QFrame(); top.setObjectName("card"); tl = QGridLayout(top); tl.setContentsMargins(20, 14, 20, 14)  # wraps on narrow windows
        self.g_cpu, self.g_gpu, self.g_ram, self.g_disk = Ring("PROCESSZOR"), Ring("VIDEÓKÁRTYA"), Ring("MEMÓRIA"), Ring("C: MEGHAJTÓ")
        self.g_ctemp, self.g_gtemp = Ring("CPU HŐMÉRSÉKLET"), Ring("GPU HŐMÉRSÉKLET")
        for gi, (g, mid) in enumerate(((self.g_cpu, "cpu"), (self.g_ctemp, "cpu_temp"), (self.g_gpu, "gpu"),
                                       (self.g_gtemp, "gpu_temp"), (self.g_ram, "ram"), (self.g_disk, "disk"))):
            tl.addWidget(g, 0, gi, Qt.AlignCenter); tl.setColumnStretch(gi, 1)
            Pin(self, mid, g).move(g.width() - 24, 0)
        self.outer.addWidget(top)

        # power meter
        c, l = card("Fogyasztásmérő")
        h = QHBoxLayout(); h.setSpacing(28)
        self.pw_wall_lbl, self.pw_dc_lbl, self.pw_peak_lbl = QLabel("—"), QLabel("—"), QLabel("—")
        for lab, cap, mid in ((self.pw_wall_lbl, "A konnektorból (egész gép)", "pw_wall"),
                              (self.pw_dc_lbl, "Alkatrészek összesen", "pw_dc"), (self.pw_peak_lbl, "Csúcs (mérés óta)", None)):
            box = QVBoxLayout(); box.setSpacing(0)
            top_row = QHBoxLayout(); cl = QLabel(cap); cl.setObjectName("hint"); top_row.addWidget(cl)
            if mid:
                top_row.addWidget(Pin(self, mid))
            top_row.addStretch(1); box.addLayout(top_row)
            lab.setStyleSheet("font-size: 22px; font-weight: 700; color: #ffd36b;"); box.addWidget(lab); h.addLayout(box)
        h.addStretch(1); l.addLayout(h)
        self.pw_box = QVBoxLayout(); self.pw_box.setSpacing(4); l.addLayout(self.pw_box)
        r = QHBoxLayout(); r.setSpacing(10)
        self.pw_energy = QLabel("—"); r.addWidget(self.pw_energy); r.addWidget(Pin(self, "pw_energy")); r.addStretch(1)
        pc = win.cfg.get("power") or {}
        r.addWidget(QLabel("Áram ára:"))
        self.price = QDoubleSpinBox(); self.price.setRange(0, 500); self.price.setDecimals(1); self.price.setSuffix(" Ft/kWh")
        self.price.setValue(float(pc.get("price", 36.0))); self.price.valueChanged.connect(self._power_cfg); r.addWidget(self.price)
        r.addWidget(QLabel("Tápegység hatásfoka:"))
        self.eff = QSpinBox(); self.eff.setRange(50, 99); self.eff.setSuffix(" %"); self.eff.setValue(int(pc.get("eff", 87)))
        self.eff.valueChanged.connect(self._power_cfg); r.addWidget(self.eff)
        b = _btn("Nullázás", fn=self._reset_energy); r.addWidget(b)
        l.addLayout(r)
        l.addWidget(_hint("A „szenzor” értékeket a gép méri, a „becsült” értékek az adott alkatrész szokásos fogyasztása. "
                          "A konnektorból felvett teljesítmény = alkatrészek ÷ tápegység-hatásfok (80 Plus Bronze ≈ 85 %, "
                          "Gold ≈ 90 %). A monitor fogyasztása nincs benne. Az energia és a költség addig számolódik, "
                          "amíg a Kheta Tool mér (ez az oldal nyitva van, vagy be van kapcsolva a képernyő-kijelző)."))
        self.outer.addWidget(c)

        # on-screen display
        self._build_overlay_card()
        from .logcard import LogCard   # imported here: logcard imports this package's helpers
        self.logcard = LogCard(self); self.outer.addWidget(self.logcard)

        # temperatures + fans
        c, l = card("Hőmérsékletek")
        self.temp_box = QVBoxLayout(); self.temp_box.setSpacing(4); l.addLayout(self.temp_box)
        self.temp_more_w = QWidget(); self.temp_more = QVBoxLayout(self.temp_more_w)
        self.temp_more.setContentsMargins(0, 0, 0, 0); self.temp_more.setSpacing(4); self.temp_more_w.setVisible(False)
        self.temp_more_btn = _btn("", fn=self._toggle_temp_more); self._temp_more_n = 0
        l.addWidget(self.temp_more_btn); l.addWidget(self.temp_more_w)
        self.lhm_info = _hint(""); l.addWidget(self.lhm_info)
        r = QHBoxLayout(); self.lhm_btn = _btn("", "primary", self._lhm_action); r.addWidget(self.lhm_btn)
        self.lhm_auto = QCheckBox("Bekapcsolás a Kheta Toollal együtt")
        self.lhm_auto.setChecked(bool(win.cfg.get("sensors_auto", False)))
        self.lhm_auto.toggled.connect(self._lhm_auto); r.addWidget(self.lhm_auto); r.addStretch(1)
        l.addLayout(r)
        c2, l2 = card("Ventilátorok és feszültségek")
        self.fan_box = QVBoxLayout(); self.fan_box.setSpacing(4); l2.addLayout(self.fan_box)
        self.fan_more_w = QWidget(); self.fan_more = QVBoxLayout(self.fan_more_w)
        self.fan_more.setContentsMargins(0, 0, 0, 0); self.fan_more.setSpacing(4); self.fan_more_w.setVisible(False)
        self.fan_more_btn = _btn("", fn=self._toggle_fan_more); self._fan_more_n = 0
        l2.addWidget(self.fan_more_btn); l2.addWidget(self.fan_more_w)
        self.outer.addWidget(c); self.outer.addWidget(c2)

        # hardware cards (filled when the static info arrives)
        self.cards = QGridLayout(); self.cards.setSpacing(16); self.cards.setColumnStretch(0, 1); self.cards.setColumnStretch(1, 1)
        self.outer.addLayout(self.cards)
        self.v = {}
        self._build_cards()

        b = QHBoxLayout(); b.addStretch(1)
        b.addWidget(_btn("Jelentés másolása a vágólapra", fn=self.copy_report))
        b.addWidget(_btn("⟳  Alkatrészek újraolvasása", fn=self.load_static)); self.outer.addLayout(b)
        self.outer.addStretch(1)

        self.timer = QTimer(self); self.timer.setInterval(2000); self.timer.timeout.connect(self.tick)
        self._update_lhm_state()
        QTimer.singleShot(1500, self.load_static)
        if self.lhm_auto.isChecked() and si.lhm_exe():
            QTimer.singleShot(2500, self._lhm_start)
        elif not win.cfg.get("sensors_off") and si.lhm_exe():
            # installed by the setup with its no-prompt task: detailed sensors start by themselves (until turned off)
            QTimer.singleShot(2500, lambda: self._job(si.lhm_no_prompt, self._auto_sensors))
        QTimer.singleShot(0, self._register_hotkey)
        if self.ov.get("enabled") or self.logcard.enabled():
            QTimer.singleShot(1200, self._start_overlay)   # starts the measuring (overlay and / or data log)

    # -- background jobs (own thread: never waits for device jobs)
    def _job(self, fn, done, *a):
        j = Job(fn, *a); j.signals.done.connect(done)
        j.signals.failed.connect(lambda m: (self.win.status(f"Rendszer: {m}", error=True), self._free()))
        self.pool.start(j)

    def _free(self):
        self._busy = False

    def showEvent(self, e):
        super().showEvent(e); self._timer_update(); self.tick()

    def hideEvent(self, e):
        super().hideEvent(e); self._timer_update()

    def _timer_update(self):
        """Measures while this page is open, or all the time while the on-screen display is on."""
        from math import gcd
        vis, ov = self.isVisible(), bool(self.ov.get("enabled"))
        lg = getattr(self, "logcard", None) is not None and self.logcard.enabled()
        if not vis and not ov and not lg:
            self.timer.stop(); self._last_t = None
            return
        secs = ([2] if vis else []) + ([int(self.ov.get("interval", 2))] if ov else []) + \
               ([self.logcard.interval_s()] if lg else [])
        iv = 0
        for s in secs:
            iv = gcd(iv, s)               # one tick that lines up with every consumer (e.g. 2 s and 5 s -> 1 s)
        self.timer.setInterval(max(1, iv) * 1000)
        if not self.timer.isActive():
            self.timer.start()

    def load_static(self):
        self._job(si.static_info, self._got_static)

    def _got_static(self, d):
        self.static = d
        self._fill_static()
        if self.last:
            self._fill_live()

    def tick(self):
        if self._busy:
            return
        self._busy = True

        def job():
            return si.live(), si.sensors()
        self._job(job, self._got_live)

    def _got_live(self, res):
        self._busy = False
        self.last, self.sens = res
        if plat.IS_WIN and bool(self.sens) != self.lhm_btn.text().startswith("Fut"):  # started or stopped outside Kheta Tool too
            self._update_lhm_state()
        self._fill_live()

    # -- values for the on-screen display
    KV_PINS = {"cpu_clock": "CPU órajel", "gpu_vram": "VRAM", "gpu_clock": "GPU órajel", "gpu_fan": "GPU ventilátor",
               "ram_swap": "Lapozófájl", "disk_io": "Lemez", "net_rate": "Hálózat", "uptime": "Bekapcsolva",
               "procs": "Folyamatok", "battery": "Akku"}

    def _kvpin(self, k):
        return Pin(self, k) if k in self.KV_PINS else None

    def _m(self, mid, short, text, color="#ffffff", name=None):
        self.metrics[mid] = (short, text, color)
        self.mnames[mid] = name or short

    def pin(self, mid, on):
        items = [i for i in self.ov["items"] if i != mid]
        if on:
            items.append(mid)
        self.ov["items"] = items
        self._sync_pins(mid, on)
        self._save_ov()
        self._render_ov_list()
        if on and not self.ov.get("enabled"):
            self.ov_on.setChecked(True)  # pinning something means: show it
            hk = self.ov.get("hotkey")
            self.win.status("Képernyő-kijelző bekapcsolva" + (f" – ki/be: {hk}" if hk and hk != "Nincs" else "") + ".")
        else:
            self._push_overlay()

    def _sync_pins(self, mid, on):
        from shiboken6 import isValid
        alive = [b for b in self.pins.get(mid, []) if isValid(b)]
        self.pins[mid] = alive
        for b in alive:
            if b.isChecked() != on:
                b.blockSignals(True); b.setChecked(on); b.blockSignals(False); b.update()

    def _save_ov(self):
        self.win.cfg["overlay"] = dict(self.ov); settings.save(self.win.cfg)

    def _build_overlay_card(self):
        c, l = card("Képernyő-kijelző (játék közben)")
        r = QHBoxLayout(); r.setSpacing(10)
        self.ov_on = QCheckBox("Bekapcsolva"); self.ov_on.setChecked(bool(self.ov.get("enabled")))
        self.ov_on.toggled.connect(lambda on: self._ov_set("enabled", on)); r.addWidget(self.ov_on); r.addSpacing(16)
        r.addWidget(QLabel("Ki/be gyorsbillentyű:"))
        self.ov_hk = QComboBox()
        for k in mon.HOTKEYS:
            self.ov_hk.addItem(k, k)
        self.ov_hk.setCurrentIndex(max(0, self.ov_hk.findData(self.ov.get("hotkey"))))
        self.ov_hk.currentIndexChanged.connect(lambda _i: self._ov_set("hotkey", self.ov_hk.currentData())); r.addWidget(self.ov_hk)
        r.addStretch(1); l.addLayout(r)

        r = QHBoxLayout(); r.setSpacing(10)

        def combo(label, items, key):
            r.addWidget(QLabel(label)); cb = QComboBox()
            for data, text in items:
                cb.addItem(text, data)
            cb.setCurrentIndex(max(0, cb.findData(self.ov.get(key))))
            cb.currentIndexChanged.connect(lambda _i: self._ov_set(key, cb.currentData())); r.addWidget(cb)
            return cb
        combo("Hely:", list(mon.CORNERS.items()), "corner")
        screens = QApplication.screens()
        combo("Monitor:", [(i, f"{i + 1}." + (" (fő)" if sc == QApplication.primaryScreen() else "") +
                            f" {sc.geometry().width()}×{sc.geometry().height()}") for i, sc in enumerate(screens)], "screen")
        combo("Méret:", [(k, v[0]) for k, v in mon.SIZES.items()], "size")
        combo("Frissítés:", list(mon.INTERVALS.items()), "interval")
        r.addStretch(1); l.addLayout(r)

        r = QHBoxLayout(); r.setSpacing(10)
        r.addWidget(QLabel("Háttér:"))
        sl = QSlider(Qt.Horizontal); sl.setRange(0, 100); sl.setValue(int(self.ov.get("opacity", 60))); sl.setFixedWidth(160)
        val = QLabel(f"{sl.value()}%"); val.setMinimumWidth(40)
        sl.valueChanged.connect(lambda v: (val.setText(f"{v}%"), self._ov_set("opacity", v)))
        r.addWidget(sl); r.addWidget(val); r.addSpacing(12)
        for key, text in (("labels", "Címkék"), ("colors", "Színes értékek"), ("row", "Egy sorban")):
            cb = QCheckBox(text); cb.setChecked(bool(self.ov.get(key)))
            cb.toggled.connect(lambda on, k=key: self._ov_set(k, on)); r.addWidget(cb)
        r.addStretch(1); l.addLayout(r)

        t = QLabel("Megjelenített értékek (sorrendben)"); t.setStyleSheet("font-weight: 600; margin-top: 6px;"); l.addWidget(t)
        self.ov_list = QVBoxLayout(); self.ov_list.setSpacing(3); l.addLayout(self.ov_list)
        l.addWidget(_hint("Bármelyik értéket a mellette lévő kis képernyő gombbal teheted ki vagy veheted le – a mérőórákon, a "
                          "fogyasztásmérőben, a hőmérsékleteknél, a ventilátoroknál és a kártyákon is. A kijelző "
                          "átlátszó, nem vesz el kattintást, és a játék felett marad ablakos vagy keret nélküli "
                          "(borderless) teljes képernyős módban. Kizárólagos teljes képernyős (exclusive fullscreen) "
                          "módban a Windows nem enged más ablakot a játék fölé – ott állítsd a játékot keret nélkülire."
                          if plat.IS_WIN else
                          "A kijelző átlátszó, nem vesz el kattintást. X11 alatt (és XWaylanden) a játék felett marad; "
                          "tiszta Waylanden a kompozitor dönti el, ezért ott a játékot keret nélküli ablakos módban "
                          "futtasd. A gyorsbillentyű mindkét esetben működik (a bemeneti eszközöket olvassa)."))
        self.outer.addWidget(c)
        self._ovlist_sig = None
        self._render_ov_list()

    def _render_ov_list(self):
        items = self.ov["items"]
        sig = tuple((m, self.mnames.get(m)) for m in items)
        if sig == self._ovlist_sig:
            return
        self._ovlist_sig = sig
        _clear(self.ov_list)
        if not items:
            self.ov_list.addWidget(_hint("Még nincs kiválasztott érték."))
        for i, mid in enumerate(items):
            r = QHBoxLayout(); r.setSpacing(6)
            name = self.mnames.get(mid) or "(most nem mérhető)"
            r.addWidget(QLabel(f"{i + 1}.  {name}"), 1)
            for txt, fn, en in (("↑", lambda _=False, i=i: self._move(i, -1), i > 0),
                                ("↓", lambda _=False, i=i: self._move(i, 1), i < len(items) - 1),
                                ("✕", lambda _=False, m=mid: self.pin(m, False), True)):
                b = _btn(txt); b.setFixedSize(30, 26); b.setStyleSheet("padding: 0px; font-size: 13px;")
                b.setEnabled(en); b.clicked.connect(fn); r.addWidget(b)
            self.ov_list.addLayout(r)

    def _move(self, i, d):
        it = self.ov["items"]; j = i + d
        if 0 <= j < len(it):
            it[i], it[j] = it[j], it[i]
            self._save_ov(); self._render_ov_list(); self._push_overlay()

    def _ov_set(self, key, value):
        if self.ov.get(key) == value:
            return
        self.ov[key] = value; self._save_ov()
        if key == "hotkey":
            self._register_hotkey()
        if key == "enabled":
            self.win.sync_macros()  # keeps running in the tray while the display is on
            if value:
                self._start_overlay()
            elif self.overlay:
                self.overlay.hide()
            self._timer_update()
            return
        if key == "interval":
            self._timer_update()
        self._push_overlay()

    def toggle_overlay(self):
        self.ov_on.setChecked(not self.ov_on.isChecked())

    def _start_overlay(self):
        self._timer_update(); self._push_overlay(); self.tick()   # also used to start measuring for the data log

    def _push_overlay(self):
        if not self.ov.get("enabled"):
            return
        if self.overlay is None:
            self.overlay = mon.Overlay()
        self.overlay.configure(self.ov)
        self.overlay.set_rows([self.metrics.get(m, (self.mnames.get(m, "…"), "—", "#75728c")) for m in self.ov["items"]])
        if not self.overlay.isVisible():
            self.overlay.show()

    def _register_hotkey(self):
        name = self.ov.get("hotkey") or "Nincs"
        if not mon.register_hotkey(int(self.win.winId()), name):
            if plat.IS_LINUX and mon.hotkey_error:
                self.win.status("A kijelző gyorsbillentyűje nem működik: " + mon.hotkey_error, error=True)
            else:
                self.win.status(f"A(z) {name} billentyűt már egy másik program használja – válassz másikat a "
                                f"Rendszer → Képernyő-kijelző részben.", error=True)
        elif plat.IS_LINUX and not getattr(self, "_hk_connected", False):
            self._hk_connected = True
            mon.hotkey_signal().connect(self.toggle_overlay)

    # -- power meter
    def _power_cfg(self):
        self.win.cfg["power"] = {"price": self.price.value(), "eff": self.eff.value()}; settings.save(self.win.cfg)
        if self.last:
            self._fill_power(self.last, self.sens or [], count=False)

    def _reset_energy(self):
        self.energy_wh, self.energy_s, self.peak_w = 0.0, 0.0, 0.0
        if self.last:
            self._fill_power(self.last, self.sens or [], count=False)

    def _fill_power(self, x, sens, count=True):
        parts = mon.power_parts(x, sens, self.static)
        dc, wall, complete = mon.power_total(parts, self.eff.value())
        pre = "" if complete else "legalább "
        now = time.monotonic()
        if count:
            if self._last_t is not None:
                dt = min(now - self._last_t, 15.0)
                self.energy_wh += wall * dt / 3600; self.energy_s += dt
            self._last_t = now
            self.peak_w = max(self.peak_w, wall)
        self.wall_w = wall
        self.pw_wall_lbl.setText(f"{pre}{fmt(wall, 'W')}"); self.pw_dc_lbl.setText(f"{pre}{fmt(dc, 'W')}")
        self.pw_peak_lbl.setText(fmt(self.peak_w, "W") if self.peak_w else "—")
        self._m("pw_wall", "Gép", f"{fmt(wall, 'W')}", "#ffd36b", "Fogyasztás: egész gép (konnektorból)")
        self._m("pw_dc", "Alkatrészek", f"{fmt(dc, 'W')}", "#ffd36b", "Fogyasztás: alkatrészek összesen")
        short = {"pw_cpu": "CPU W", "pw_gpu": "GPU W", "pw_ram": "RAM W", "pw_disk": "Lemez W", "pw_fan": "Vent. W",
                 "pw_board": "Alaplap W"}
        items = []
        for prt in parts:
            w = prt["watts"]
            col = "#ffd36b" if prt["measured"] else "#cfcfe0"
            items.append({"id": prt["id"], "name": f"{prt['name']}", "short": short.get(prt["id"], prt["name"]),
                          "text": fmt(w, "W", 1) if w is not None else "—", "color": col if w is not None else "#75728c",
                          "pct": (w / dc * 100) if (w is not None and dc) else 0, "extra": prt["detail"]})
            self._m(prt["id"], short.get(prt["id"], prt["name"]), fmt(w, "W") if w is not None else "—", col,
                    f"Fogyasztás: {prt['name']}")
        self._rows(self.pw_box, items, "")
        price = self.price.value()
        kwh = self.energy_wh / 1000
        mins = int(self.energy_s // 60)
        dur = f"{mins // 60} ó {mins % 60} p" if mins >= 60 else f"{mins} perc"
        self.pw_energy.setText(f"Mérés óta ({dur}): <b>{fmt(kwh, 'kWh', 3)}</b> · <b>{fmt(kwh * price, 'Ft', 1)}</b> "
                               f"<span style='color:#75728c'>· most óránként {fmt(wall / 1000 * price, 'Ft', 1)}</span>")
        self._m("pw_energy", "Energia", f"{fmt(kwh, 'kWh', 3)} · {fmt(kwh * price, 'Ft', 1)}", "#ffd36b",
                "Fogyasztás: energia és költség a mérés óta")

    # -- LibreHardwareMonitor
    def _update_lhm_state(self, running=None):
        running = bool(self.sens) if running is None else running
        if plat.IS_LINUX:  # the kernel provides the sensors: no extra program; only the CPU energy counter needs a nudge
            txt, need = si.sensor_sources()
            self.lhm_info.setText(txt)
            self.lhm_auto.hide()
            self.lhm_btn.setText("CPU-fogyasztás engedélyezése (jelszót kér)"); self.lhm_btn.setVisible(need)
            self.lhm_btn.setEnabled(need)
            return
        if running:
            self.lhm_btn.setText("Fut ✓ (LibreHardwareMonitor)"); self.lhm_btn.setEnabled(False)
            self.lhm_info.setText("A CPU, az alaplap, a memória és a lemezek szenzorait a LibreHardwareMonitor olvassa "
                                  "(a tálcán fut, rendszergazdaként).")
        elif si.lhm_exe():
            self.lhm_btn.setText("Részletes szenzorok bekapcsolása"); self.lhm_btn.setEnabled(True)
            self.lhm_info.setText("A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a "
                                  "lemezek hőmérsékletéhez és a ventilátorokhoz a LibreHardwareMonitor kell (le van "
                                  "töltve). Rendszergazdaként indul (Windows-jóváhagyás); első indításkor felajánlja a "
                                  "PawnIO driver telepítését – fogadd el, enélkül a CPU-hőmérséklet nem olvasható.")
        else:
            self.lhm_btn.setText("Részletes szenzorok: LibreHardwareMonitor letöltése (6,6 MB)"); self.lhm_btn.setEnabled(True)
            self.lhm_info.setText("A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a "
                                  "lemezek hőmérsékletét a Windows csak driveren keresztül adja ki. Ehhez az ingyenes, "
                                  "nyílt forrású LibreHardwareMonitor kell (MPL-2.0): egy kattintással letöltöm a hivatalos "
                                  "GitHub-oldalról (ellenőrzött fájl), és rendszergazdaként elindítom.")

    def _lhm_auto(self, on):
        self.win.cfg["sensors_auto"] = on; self.win.cfg["sensors_off"] = not on; settings.save(self.win.cfg)

    def _auto_sensors(self, no_prompt):
        if no_prompt and not self.lhm_auto.isChecked():
            self.lhm_auto.blockSignals(True); self.lhm_auto.setChecked(True); self.lhm_auto.blockSignals(False)
            self._lhm_start()

    def _lhm_action(self):
        self.lhm_btn.setEnabled(False)
        if plat.IS_LINUX:
            self._job(si.rapl_enable, lambda ok: (self._update_lhm_state(),
                                                  self.win.status("A processzor fogyasztása olvasható." if ok
                                                                  else "A jogosultság nem sikerült.", error=not ok)))
            return

        def job():
            if not si.lhm_exe():
                si.lhm_download(self.bridge.progress.emit)
            return si.lhm_start()
        self._lhm_start(job)

    def _lhm_start(self, job=None):
        self.lhm_btn.setText("Indítás… (Windows-jóváhagyás)")

        def done(ok):
            self._update_lhm_state(ok)
            if ok:
                if not self.lhm_auto.isChecked():
                    self.lhm_auto.setChecked(True)
                self.win.status("Részletes szenzorok bekapcsolva.")
            else:
                self.win.status("A LibreHardwareMonitor nem indult el (a Windows-jóváhagyás elmaradt?).", error=True)
        self._job(job or si.lhm_start, done)

    # -- cards
    def _card(self, title, r, c, span=1):
        f, l = card(title); l.setAlignment(Qt.AlignTop); g = _grid(); l.addLayout(g); self.cards.addWidget(f, r, c, 1, span)
        return f, l, g

    def _build_cards(self):
        _f, self.l_cpu, g = self._card("Processzor", 0, 0)
        for k in ("cpu_name", "cpu_cores", "cpu_clock", "cpu_cache", "cpu_socket"):
            self.v[k] = _kv(g, len(self.v), {"cpu_name": "Típus", "cpu_cores": "Magok / szálak", "cpu_clock": "Órajel",
                                             "cpu_cache": "Gyorsítótár", "cpu_socket": "Foglalat"}[k], pin=self._kvpin(k))
        self.core_grid = QGridLayout(); self.core_grid.setHorizontalSpacing(10); self.core_grid.setVerticalSpacing(4)
        self.l_cpu.addLayout(self.core_grid); self.core_bars = []

        _f, _l, g = self._card("Videókártya", 0, 1)
        names = {"gpu_name": "Típus", "gpu_driver": "Driver", "gpu_vram": "Videómemória", "gpu_clock": "Órajel (GPU / memória)",
                 "gpu_power": "Fogyasztás", "gpu_fan": "Ventilátor", "gpu_state": "Energiaállapot", "gpu_disp": "Kijelző"}
        for i, (k, t) in enumerate(names.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))

        _f, self.l_ram, g = self._card("Memória", 1, 0)
        for i, (k, t) in enumerate({"ram_total": "Összesen", "ram_used": "Használt", "ram_swap": "Lapozófájl",
                                    "ram_slots": "Foglalatok"}.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))
        self.ram_mods = QVBoxLayout(); self.ram_mods.setSpacing(3); self.l_ram.addLayout(self.ram_mods)

        _f, _l, g = self._card("Alaplap és BIOS", 1, 1)
        for i, (k, t) in enumerate({"board": "Alaplap", "pc": "Gép", "bios": "BIOS"}.items()):
            self.v[k] = _kv(g, i, t)

        _f, self.l_disk, g = self._card("Tárolók", 2, 0, 2)
        self.v["disk_io"] = _kv(g, 0, "Lemezforgalom", pin=self._kvpin("disk_io"))
        self.disk_box = QVBoxLayout(); self.disk_box.setSpacing(6); self.l_disk.addLayout(self.disk_box)
        self.vol_box = QVBoxLayout(); self.vol_box.setSpacing(6); self.l_disk.addLayout(self.vol_box)
        self._vol_keys = None

        _f, _l, g = self._card(plat.OS_NAME, 3, 0)
        for i, (k, t) in enumerate({"os": "Rendszer", "os_build": "Verzió", "os_inst": "Telepítve", "uptime": "Bekapcsolva",
                                    "procs": "Futó folyamatok", "pcname": "Gép neve", "battery": "Akkumulátor"}.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))

        _f, self.l_net, g = self._card("Hálózat és kijelzők", 3, 1)
        self.v["net_rate"] = _kv(g, 0, "Forgalom", pin=self._kvpin("net_rate"))
        self.v["nets"] = _kv(g, 1, "Csatolók")
        self.v["mons"] = _kv(g, 2, "Monitorok")

    def _fill_static(self):
        d = self.static
        if d["cpu"]:
            c = d["cpu"][0]
            self.v["cpu_name"].setText(c.get("name", ""))
            self.v["cpu_cores"].setText(f"{c.get('cores')} mag / {c.get('threads')} szál" + (f" ({len(d['cpu'])} processzor)" if len(d["cpu"]) > 1 else ""))
            l2, l3 = c.get("l2") or 0, c.get("l3") or 0
            self.v["cpu_cache"].setText(f"L2 {l2 // 1024 if l2 >= 1024 else l2} {'MB' if l2 >= 1024 else 'KB'} · L3 {l3 // 1024} MB" if l3 else "—")
            self.v["cpu_socket"].setText(c.get("socket") or "—")
        b = d["board"]
        self.v["board"].setText(f"{b.get('maker', '')} {b.get('model', '')}".strip() or "—")
        self.v["pc"].setText(f"{b.get('pc_maker', '')} {b.get('pc_model', '')}".strip() or "—")
        self.v["bios"].setText(f"{b.get('bios', '')} ({b.get('bios_date', '')}) · {b.get('bios_maker', '')}".strip(" ·"))
        o = d["os"]
        self.v["os"].setText(f"{o.get('name', '')} · {o.get('arch', '')}")
        self.v["os_build"].setText(f"{o.get('version', '')} (build {o.get('build', '')})")
        self.v["os_inst"].setText(o.get("installed") or "—")
        self.v["pcname"].setText(o.get("computer") or "—")
        self.v["ram_total"].setText(si.human_bytes(sum(m.get("size") or 0 for m in d["ram"])) if d["ram"] else "—")
        self.v["ram_slots"].setText(f"{len(d['ram'])} / {d.get('ram_slots') or '?'} foglalt")
        _clear(self.ram_mods)
        for m in d["ram"]:
            sp = m.get("speed") or m.get("max_speed")
            lab = QLabel(f"<b>{si.human_bytes(m.get('size'), 0)}</b> {m.get('type', '')} {sp or ''} MT/s · {m.get('maker', '')} "
                         f"{m.get('part', '')} <span style='color:#75728c'>· {m.get('slot', '')}</span>")
            lab.setTextInteractionFlags(Qt.TextSelectableByMouse); self.ram_mods.addWidget(lab)
        _clear(self.disk_box)
        self.disk_temp = {}
        for k in d["disks"]:
            h = k.get("health", "")
            col = "#5ff0a8" if h == "Egészséges" else "#ffd36b" if h == "Figyelmeztetés" else "#ff7b93" if h == "Hibás" else "#a7a3c2"
            lab = QLabel(f"<b>{k.get('name', '')}</b> · {k.get('media', '')} {k.get('bus', '')} · {si.human_bytes(k.get('size'), 0)} "
                         f"· <span style='color:{col}'>{h}</span>")
            lab.setTextInteractionFlags(Qt.TextSelectableByMouse)
            t = QLabel(""); t.setObjectName("hint")
            r = QHBoxLayout(); r.addWidget(lab, 1); r.addWidget(t); self.disk_box.addLayout(r)
            self.disk_temp[k.get("name", "")] = t
        gp = d["gpu"]
        real = d.get("gpu_real") or gp
        self.v["gpu_vram"].setText(" / ".join(si.human_bytes(g["vram"], 0) for g in real if g.get("vram")) or "—")
        self.v["gpu_disp"].setText(" · ".join(f"{g['w']}×{g['h']} @ {g['hz']} Hz" for g in gp if g.get("w")) or "—")
        if real and not (self.last and self.last["gpus"]):
            self.v["gpu_name"].setText(" / ".join(g["name"] for g in real))
            self.v["gpu_driver"].setText(" / ".join(f"{g.get('driver', '')} ({g.get('driver_date', '')})" for g in real))
        mons = [f"{m.get('name') or 'Monitor'}" for m in d["monitors"]]
        self.v["mons"].setText(", ".join(mons) or "—")

    def _fill_live(self):
        x, sens = self.last, self.sens or []
        temps = [s for s in sens if s["type"].lower().startswith("temp") and s["value"] is not None]
        # CPU
        cpu_t = next((s["value"] for s in temps if s["kind"] == "cpu" and ("package" in s["name"].lower() or "tctl" in s["name"].lower())),
                     None) or next((s["value"] for s in temps if s["kind"] == "cpu"), None)
        lhm_clock = [s["value"] for s in sens if s["kind"] == "cpu" and s["type"].lower().startswith("clock")
                     and "core" in s["name"].lower() and s["value"]]
        clock = max(lhm_clock) if lhm_clock else x["freq"]
        self.g_cpu.set(x["cpu"], f"{x['cpu']:.0f}%", fmt(clock / 1000 if clock else None, "GHz", 2))
        self.g_ctemp.set(cpu_t or 0, fmt(cpu_t, "°C"), "processzor" if cpu_t else "szenzor kell", temp_color(cpu_t) if cpu_t else "#3a3650")
        self._m("cpu", "CPU", f"{x['cpu']:.0f}%", load_color(x["cpu"]), "Processzor terhelés")
        self._m("cpu_temp", "CPU hő", fmt(cpu_t, "°C"), temp_color(cpu_t), "Processzor hőmérséklet")
        self._m("cpu_clock", "CPU órajel", fmt(clock / 1000 if clock else None, "GHz", 2), "#ffffff", "Processzor órajel")
        base = x.get("freq_base")
        self.v["cpu_clock"].setText(f"{fmt(clock, 'MHz')} most · alap {fmt(base, 'MHz')}")
        if len(self.core_bars) != len(x["cores"]):
            _clear(self.core_grid); self.core_bars = []
            for i in range(len(x["cores"])):
                lab = QLabel(f"{i}"); lab.setObjectName("hint"); bar = Bar(6)
                self.core_grid.addWidget(lab, i // 2, (i % 2) * 2); self.core_grid.addWidget(bar, i // 2, (i % 2) * 2 + 1)
                self.core_bars.append(bar)
        for bar, v in zip(self.core_bars, x["cores"]):
            bar.set(v)
        # GPU
        g = x["gpus"][0] if x["gpus"] else None
        lhm_gpu_t = next((s["value"] for s in temps if s["kind"] == "gpu"), None)
        if g:
            self.g_gpu.set(g["load"] or 0, fmt(g["load"], "%"), f"{fmt(g['mem_used'] / 1024 if g['mem_used'] else None, 'GB', 1)} VRAM")
            self.g_gtemp.set(g["temp"] or 0, fmt(g["temp"], "°C"), "videókártya", temp_color(g["temp"]))
            others = [r["name"] for r in ((self.static or {}).get("gpu_real") or []) if r["name"] != g["name"]]
            self.v["gpu_name"].setText(g["name"] + (f" (+ {', '.join(others)})" if others else ""))
            self.v["gpu_driver"].setText(f"NVIDIA {g['driver']}")
            self.v["gpu_vram"].setText(f"{fmt(g['mem_used'], 'MB')} / {fmt(g['mem_total'], 'MB')} használt")
            self.v["gpu_clock"].setText(f"{fmt(g['clock'], 'MHz')} / {fmt(g['mem_clock'], 'MHz')}")
            self.v["gpu_power"].setText(f"{fmt(g['power'], 'W', 1)} (korlát {fmt(g['power_limit'], 'W')})")
            self.v["gpu_fan"].setText(f"{fmt(g['fan'], '%')}" + (" (áll – kis terhelésnél normális)" if g["fan"] == 0 else ""))
            self.v["gpu_state"].setText(f"{g['pstate']} (P0 = teljes teljesítmény, P8 = pihen)")
            self._m("gpu", "GPU", fmt(g["load"], "%"), load_color(g["load"] or 0), "Videókártya terhelés")
            self._m("gpu_temp", "GPU hő", fmt(g["temp"], "°C"), temp_color(g["temp"]), "Videókártya hőmérséklet")
            self._m("gpu_vram", "VRAM", fmt(g["mem_used"] / 1024 if g["mem_used"] is not None else None, "GB", 1), "#ffffff",
                    "Videómemória használat")
            self._m("gpu_clock", "GPU órajel", fmt(g["clock"], "MHz"), "#ffffff", "Videókártya órajel")
            self._m("gpu_fan", "GPU vent.", fmt(g["fan"], "%"), "#3dd6ff", "Videókártya ventilátor")
        else:  # AMD / Intel / other: Windows' own GPU counters (+ LibreHardwareMonitor when it runs)
            w = x.get("gpu_win") or []
            main = w[0] if w else None
            real = (self.static or {}).get("gpu_real") or []
            gs = real[0] if real else {}
            gl = main["load"] if main else next((s["value"] for s in sens if s["kind"] == "gpu"
                                                 and s["type"].lower().startswith("load")), None)
            used = main["mem_used"] if main else None
            total = gs.get("vram")
            self.g_gpu.set(gl or 0, fmt(gl, "%"), f"{si.human_bytes(used)} VRAM" if used else "terhelés")
            self.g_gtemp.set(lhm_gpu_t or 0, fmt(lhm_gpu_t, "°C"), "videókártya" if lhm_gpu_t else "szenzor kell",
                             temp_color(lhm_gpu_t) if lhm_gpu_t else "#3a3650")
            self.v["gpu_vram"].setText(f"{si.human_bytes(used)} / {si.human_bytes(total)} használt" if used is not None and total
                                       else si.human_bytes(total) if total else "—")
            def lhm(typ, word):
                return next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith(typ)
                             and word in s["name"].lower()), None)
            gc, gm = lhm("clock", "core"), lhm("clock", "memory")
            self.v["gpu_clock"].setText(f"{fmt(gc, 'MHz')} / {fmt(gm, 'MHz')}" if gc else "— (részletes szenzorokkal)")
            gp = next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith("power")), None)
            self.v["gpu_power"].setText(fmt(gp, "W", 1) if gp is not None else "— (részletes szenzorokkal)")
            gf = next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith("fan")), None)
            self.v["gpu_fan"].setText(fmt(gf, "RPM") if gf is not None else "—")
            self.v["gpu_state"].setText("—")
            self._m("gpu", "GPU", fmt(gl, "%"), load_color(gl or 0), "Videókártya terhelés")
            self._m("gpu_temp", "GPU hő", fmt(lhm_gpu_t, "°C"), temp_color(lhm_gpu_t), "Videókártya hőmérséklet")
            self._m("gpu_vram", "VRAM", si.human_bytes(used) if used is not None else "—", "#ffffff", "Videómemória használat")
            self._m("gpu_clock", "GPU órajel", fmt(gc, "MHz"), "#ffffff", "Videókártya órajel")
            self._m("gpu_fan", "GPU vent.", fmt(gf, "RPM"), "#3dd6ff", "Videókártya ventilátor")
        # RAM
        self.g_ram.set(x["ram_percent"], f"{x['ram_percent']:.0f}%", f"{si.human_bytes(x['ram_used'])} / {si.human_bytes(x['ram_total'], 0)}")
        self.v["ram_used"].setText(f"{si.human_bytes(x['ram_used'])} ({x['ram_percent']:.0f}%) · szabad {si.human_bytes(x['ram_total'] - x['ram_used'])}")
        self.v["ram_swap"].setText(f"{si.human_bytes(x['swap_used'])} / {si.human_bytes(x['swap_total'])}")
        self._m("ram", "RAM", f"{x['ram_percent']:.0f}%", load_color(x["ram_percent"]), "Memória használat")
        self._m("ram_swap", "Lapozó", si.human_bytes(x["swap_used"]), "#ffffff", "Lapozófájl")
        # storage
        c = next((v for v in x["vols"] if v["mount"].upper().startswith("C:") or v["mount"] == "/"),
                 x["vols"][0] if x["vols"] else None)
        if c:
            dn = c["mount"][:2] if plat.IS_WIN else c["mount"][:10]  # "C:" / "/" or "/home"
            self.g_disk.caption = f"{dn} MEGHAJTÓ"
            self.g_disk.set(c["percent"], f"{c['percent']:.0f}%", f"{si.human_bytes(c['free'], 0)} szabad", load_color(c["percent"]))
            self._m("disk", dn, f"{si.human_bytes(c['free'], 0)} szabad", load_color(c["percent"]), f"{dn} meghajtó")
        self.v["disk_io"].setText(f"olvasás {si.human_rate(x['disk_read'])} · írás {si.human_rate(x['disk_write'])}")
        self._m("disk_io", "Lemez", f"R {si.human_rate(x['disk_read'])} · W {si.human_rate(x['disk_write'])}", "#ffffff", "Lemezforgalom")
        keys = [v["mount"] for v in x["vols"]]
        if keys != self._vol_keys:
            self._vol_keys = keys; _clear(self.vol_box); self.vol_rows = []
            for v in x["vols"]:
                r = QHBoxLayout(); lab = QLabel(); lab.setMinimumWidth(300); bar = Bar(8)
                r.addWidget(lab); r.addWidget(bar, 1); self.vol_box.addLayout(r); self.vol_rows.append((lab, bar))
        for (lab, bar), v in zip(self.vol_rows, x["vols"]):
            lab.setText(f"<b>{v['mount']}</b> {v['fs']} · {si.human_bytes(v['used'])} / {si.human_bytes(v['total'], 0)} "
                        f"<span style='color:#75728c'>({si.human_bytes(v['free'], 0)} szabad)</span>")
            bar.set(v["percent"])
        for name, lab in getattr(self, "disk_temp", {}).items():
            t = next((s["value"] for s in temps if s["kind"] == "disk" and (s["hw"] in name or name in s["hw"])), None)
            lab.setText(f"<span style='color:{temp_color(t)}'>{fmt(t, '°C')}</span>" if t is not None else "")
        # Windows, network
        self.v["uptime"].setText(si.human_uptime(x["uptime"]))
        self.v["procs"].setText(str(x["procs"]))
        b = x.get("battery")
        self.v["battery"].setText(f"{b['percent']:.0f}% · {'töltőn' if b['plugged'] else 'akkumulátorról'}" if b
                                  else "nincs (asztali gép)")
        self.v["net_rate"].setText(f"↓ {si.human_rate(x['net_down'])} · ↑ {si.human_rate(x['net_up'])}")
        self._m("net_rate", "Net", f"↓ {si.human_rate(x['net_down'])} ↑ {si.human_rate(x['net_up'])}", "#ffffff", "Hálózati forgalom")
        self._m("uptime", "Bekapcsolva", si.human_uptime(x["uptime"]), "#ffffff", "Bekapcsolva óta")
        self._m("procs", "Folyamatok", str(x["procs"]), "#ffffff", "Futó folyamatok")
        if b:
            self._m("battery", "Akku", f"{b['percent']:.0f}%", load_color(100 - b["percent"]), "Akkumulátor")
        self.v["nets"].setText("<br>".join(f"{n['name']}: {n['ip']}" + (f" · {n['speed']} Mbit/s" if n["speed"] else "")
                                           for n in x["nets"]) or "—")
        self._fill_sensor_lists(x, temps, sens)
        self._fill_power(x, sens)
        self._render_ov_list()
        if self.ov.get("enabled"):
            self._push_overlay()
        self.logcard.tick(self.metrics, self.mnames)

    def _rows(self, box, items, empty):
        """items: [{id, name, short, text, color, pct or None, extra}]. Rebuilt only when the set of rows changes;
        every row has a pin for the on-screen display."""
        keys = [i["id"] for i in items]
        cache = self._row_cache.setdefault(id(box), {"keys": None, "w": []})
        if keys != cache["keys"]:
            _clear(box); cache["keys"], cache["w"] = keys, []
            from shiboken6 import isValid
            for mid in list(self.pins):  # forget pins of rows that were removed
                self.pins[mid] = [b for b in self.pins[mid] if isValid(b) and b.parent() is not None]
            for it in items:
                r = QHBoxLayout(); r.setSpacing(10)
                n = QLabel(it["name"]); n.setMinimumWidth(200); r.addWidget(n)
                if it.get("tip"):
                    n.setToolTip(it["tip"])
                b = None
                if it["pct"] is not None:
                    b = Bar(6); r.addWidget(b, 1)
                else:
                    r.addStretch(1)
                v = QLabel(); v.setMinimumWidth(150); v.setAlignment(Qt.AlignRight | Qt.AlignVCenter); r.addWidget(v)
                r.addWidget(Pin(self, it["id"]))
                box.addLayout(r); cache["w"].append((n, b, v))
            if not items and empty:
                box.addWidget(_hint(empty))
        for it, (n, b, v) in zip(items, cache["w"]):
            if b is not None:
                b.set(it["pct"], it["color"])
            v.setText(f"<b style='color:{it['color']}'>{it['text']}</b>" +
                      (f" <span style='color:#75728c'>{it['extra']}</span>" if it.get("extra") else ""))
            if it["id"] not in self.metrics or it["id"].startswith(("t:", "f:", "v:")):
                self._m(it["id"], it["short"], it["text"], it["color"], it["name"])

    @staticmethod
    def _short(kind, hw, name):
        if kind == "cpu":
            return name if name.lower().startswith("cpu") else f"CPU {name}"
        if kind == "gpu":
            return name if name.lower().startswith("gpu") else f"GPU {name}"
        if kind == "disk":
            return f"{(hw.split() or ['Lemez'])[0]} {name.replace('Temperature', '').strip() or 'hő'}".strip()
        return name

    def _toggle_temp_more(self):
        self.temp_more_w.setVisible(not self.temp_more_w.isVisible()); self._temp_more_label()

    def _toggle_fan_more(self):
        self.fan_more_w.setVisible(not self.fan_more_w.isVisible()); self._fan_more_label()

    def _fan_more_label(self):
        n = self._fan_more_n
        self.fan_more_btn.setVisible(n > 0)
        self.fan_more_btn.setText("▲  Részletek elrejtése" if self.fan_more_w.isVisible()
                                  else f"▼  Álló ventilátorok és feszültségek mutatása ({n})")

    @staticmethod
    def _fan_name(name):
        m = re.match(r"(.*?)(?:system )?fan\s*#?(\d+)?$", name.strip(), re.I)
        low = name.lower()
        if "cpu fan" in low: return "Ventilátor – processzor"
        if "pump" in low: return "Ventilátor – vízpumpa"
        if m and "fan" in low:
            return f"Ventilátor – {'gépház' if 'system' in low else 'egyéb'} {m.group(2) or ''}".strip()
        return name

    def _temp_more_label(self):
        n = self._temp_more_n
        self.temp_more_btn.setVisible(n > 0)
        self.temp_more_btn.setText(("▲  Részletek elrejtése" if self.temp_more_w.isVisible()
                                    else f"▼  További szenzorok mutatása ({n}): CPU-magok, alaplap, lemezek…"))

    @staticmethod
    def _disk_kind(hw):
        u = hw.upper()
        if re.match(r"ST\d|WDC|WD\d|HDD|TOSHIBA|HGST|MQ|DT0", u):
            return "HDD"
        if any(k in u for k in ("SSD", "NVME", "M.2", "SNV", "WDS", "SAMSUNG", "CRUCIAL", "KINGSTON", "SA400", "MZ-")):
            return "SSD"
        return "Lemez"

    @classmethod
    def _friendly(cls, kind, hw, name):
        """(readable name, is it a main value?) – the full sensor name stays in the tooltip."""
        n, low = name, name.lower()
        if kind == "cpu":
            m = re.search(r"core #?(\d+)", low)
            if "package" in low or "tctl" in low:
                return "Processzor (CPU)", True
            if "max" in low:
                return "CPU – legmelegebb mag", False
            if "average" in low:
                return "CPU – átlag", False
            if m:
                return f"CPU – {m.group(1)}. mag", False
            return f"CPU – {n}", False
        if kind == "gpu":
            if "hot spot" in low:
                return "Videókártya (GPU) – hotspot", True
            if "memory" in low:
                return "Videókártya (GPU) – memória", False
            return "Videókártya (GPU)", True
        if kind == "disk":
            model = re.sub(r"\s+", " ", hw).strip()
            first = "composite" in low or low.strip() in ("temperature", "temperature 1", "assembly")
            return f"{cls._disk_kind(hw)} · {model}" + ("" if first else f" ({n.replace('Temperature', 'szenzor').strip()})"), first
        if kind == "board":
            names = {"cpu": "Alaplap – CPU-hőmérséklet", "system": "Alaplap", "vrm mos": "Alaplap – tápellátás (VRM)",
                     "pch": "Alaplap – lapkakészlet (PCH)", "cpu socket": "Alaplap – CPU-foglalat",
                     "m2 #1": "Alaplap – M.2 foglalat"}
            return names.get(low, f"Alaplap – {n}"), low in ("system", "vrm mos", "cpu")
        return f"{hw} · {n}", False

    def _fill_sensor_lists(self, x, temps, sens):
        t_items, more = [], []
        for g in x["gpus"]:
            if g["temp"] is not None:
                t_items.append({"id": "t:nv|" + g["name"], "name": f"Videókártya (GPU) – {re.sub('NVIDIA |GeForce |AMD |Radeon ', '', g['name']).strip()}",
                                "tip": g["name"], "short": "GPU",
                                "text": fmt(g["temp"], "°C"), "color": temp_color(g["temp"]), "pct": min(100, g["temp"]),
                                "extra": ""})
        seen = set()
        order = {"cpu": 0, "gpu": 1, "board": 2, "ram": 3, "disk": 4}
        for s in sorted(temps, key=lambda s: order.get(s["kind"], 5)):
            if s["kind"] == "gpu" and x["gpus"] and "hot spot" not in s["name"].lower() and "memory" not in s["name"].lower():
                continue  # nvidia-smi already shows the GPU core temperature
            key = (s["hw"], s["name"])
            if key in seen:
                continue
            seen.add(key)
            t = s["value"]
            extra = f"max {fmt(s['max'])}" if s["max"] else ""
            label, main = self._friendly(s["kind"], s["hw"], s["name"])
            (t_items if main else more).append({"id": f"t:{s['hw']}|{s['name']}", "name": label, "tip": f"{s['hw']} · {s['name']}",
                            "short": self._short(s["kind"], s["hw"], s["name"]), "text": fmt(t, "°C", 1 if t % 1 else 0),
                            "color": temp_color(t), "pct": max(0, min(100, t)), "extra": extra})
        self._rows(self.temp_box, t_items, "Nincs olvasható hőmérséklet-szenzor.")
        self._rows(self.temp_more, more, "")
        self._temp_more_n = len(more); self._temp_more_label()

        f_items, f_more = [], []
        for s in sens:
            if s["type"].lower().startswith("fan") and s["value"] is not None:
                (f_items if s["value"] > 0 else f_more).append({"id": f"f:{s['hw']}|{s['name']}", "name": self._fan_name(s["name"]),
                                "tip": f"{s['hw']} · {s['name']}", "short": s["name"],
                                "text": fmt(s["value"], "RPM"), "color": "#3dd6ff" if s["value"] > 0 else "#75728c",
                                "pct": min(100, s["value"] / 30), "extra": ""})
        for g in x["gpus"]:
            if g["fan"] is not None:
                f_items.append({"id": "f:nv|" + g["name"], "name": "Ventilátor – videókártya", "tip": g["name"], "short": "GPU vent.",
                                "text": fmt(g["fan"], "%"), "color": "#3dd6ff", "pct": g["fan"], "extra": ""})
        volts = [s for s in sens if s["type"].lower().startswith("volt") and s["kind"] in ("cpu", "board") and s["value"]]
        for s in volts[:12]:
            f_more.append({"id": f"v:{s['hw']}|{s['name']}", "name": f"Feszültség – {s['name']}", "tip": f"{s['hw']} · {s['name']}", "short": s["name"],
                            "text": fmt(s["value"], "V", 3), "color": "#cfcfe0", "pct": None, "extra": ""})
        self._rows(self.fan_box, f_items, "A ventilátorok fordulatszámához és a feszültségekhez kapcsold be a részletes "
                                          "szenzorokat (fent, a Hőmérsékletek alatt).")
        self._rows(self.fan_more, f_more, "")
        self._fan_more_n = len(f_more); self._fan_more_label()

    # -- report
    def copy_report(self):
        import re
        lines = ["Kheta Tool – rendszerjelentés", ""]
        for lab in self.v.values():
            lines.append(f"{lab.property('key')}: {lab.text().replace('<br>', '; ')}")
        for title, box in (("Fogyasztás", self.pw_box), ("Hőmérsékletek", self.temp_box), ("További hőmérsékletek", self.temp_more), ("További ventilátorok, feszültségek", self.fan_more),
                           ("Ventilátorok, feszültségek", self.fan_box)):
            lines += ["", title]
            for n, _b, v in self._row_cache.get(id(box), {}).get("w", []):
                lines.append(f"  {n.text()}: {v.text()}")
        text = re.sub(r"<[^>]+>", "", "\n".join(lines))
        QApplication.clipboard().setText(text)
        self.win.status("Rendszerjelentés a vágólapra másolva.")
