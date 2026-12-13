"""Page added in 2.3: 'Rendszer' - everything about this PC (hardware, live load, temperatures, fans)."""
from PySide6.QtCore import QObject, QRectF, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import QApplication, QCheckBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from . import settings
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


def _kv(grid, row, key, value=""):
    k = QLabel(key); k.setObjectName("hint"); v = QLabel(value); v.setTextInteractionFlags(Qt.TextSelectableByMouse)
    v.setWordWrap(True); v.setProperty("key", key)
    grid.addWidget(k, row, 0, Qt.AlignTop); grid.addWidget(v, row, 1)
    return v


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
        self.pool = QThreadPool(self); self.pool.setMaxThreadCount(1)
        self._busy = False
        self.bridge = _Bridge(); self.bridge.progress.connect(lambda f: self.lhm_btn.setText(f"Letöltés… {int(f * 100)}%"))

        # gauges
        top = QFrame(); top.setObjectName("card"); tl = QHBoxLayout(top); tl.setContentsMargins(20, 14, 20, 14)
        self.g_cpu, self.g_gpu, self.g_ram, self.g_disk = Ring("PROCESSZOR"), Ring("VIDEÓKÁRTYA"), Ring("MEMÓRIA"), Ring("C: MEGHAJTÓ")
        self.g_ctemp, self.g_gtemp = Ring("CPU HŐMÉRSÉKLET"), Ring("GPU HŐMÉRSÉKLET")
        for g in (self.g_cpu, self.g_ctemp, self.g_gpu, self.g_gtemp, self.g_ram, self.g_disk):
            tl.addWidget(g, 1, Qt.AlignCenter)
        self.outer.addWidget(top)

        # temperatures + fans
        c, l = card("Hőmérsékletek")
        self.temp_box = QVBoxLayout(); self.temp_box.setSpacing(4); l.addLayout(self.temp_box)
        self.lhm_info = _hint(""); l.addWidget(self.lhm_info)
        r = QHBoxLayout(); self.lhm_btn = _btn("", "primary", self._lhm_action); r.addWidget(self.lhm_btn)
        self.lhm_auto = QCheckBox("Bekapcsolás a Kheta Toollal együtt")
        self.lhm_auto.setChecked(bool(win.cfg.get("sensors_auto", False)))
        self.lhm_auto.toggled.connect(self._lhm_auto); r.addWidget(self.lhm_auto); r.addStretch(1)
        l.addLayout(r)
        c2, l2 = card("Ventilátorok, fogyasztás, feszültségek")
        self.fan_box = QVBoxLayout(); self.fan_box.setSpacing(4); l2.addLayout(self.fan_box)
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

    # -- background jobs (own thread: never waits for device jobs)
    def _job(self, fn, done, *a):
        j = Job(fn, *a); j.signals.done.connect(done)
        j.signals.failed.connect(lambda m: (self.win.status(f"Rendszer: {m}", error=True), self._free()))
        self.pool.start(j)

    def _free(self):
        self._busy = False

    def showEvent(self, e):
        super().showEvent(e); self.timer.start(); self.tick()

    def hideEvent(self, e):
        super().hideEvent(e); self.timer.stop()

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
        if self.sens is None and si.lhm_exe() and self.lhm_btn.text().startswith("Fut"):
            self._update_lhm_state()
        self._fill_live()

    # -- LibreHardwareMonitor
    def _update_lhm_state(self, running=None):
        running = bool(self.sens) if running is None else running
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
        self.win.cfg["sensors_auto"] = on; settings.save(self.win.cfg)

    def _lhm_action(self):
        self.lhm_btn.setEnabled(False)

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
                                             "cpu_cache": "Gyorsítótár", "cpu_socket": "Foglalat"}[k])
        self.core_grid = QGridLayout(); self.core_grid.setHorizontalSpacing(10); self.core_grid.setVerticalSpacing(4)
        self.l_cpu.addLayout(self.core_grid); self.core_bars = []

        _f, _l, g = self._card("Videókártya", 0, 1)
        names = {"gpu_name": "Típus", "gpu_driver": "Driver", "gpu_vram": "Videómemória", "gpu_clock": "Órajel (GPU / memória)",
                 "gpu_power": "Fogyasztás", "gpu_fan": "Ventilátor", "gpu_state": "Energiaállapot", "gpu_disp": "Kijelző"}
        for i, (k, t) in enumerate(names.items()):
            self.v[k] = _kv(g, i, t)

        _f, self.l_ram, g = self._card("Memória", 1, 0)
        for i, (k, t) in enumerate({"ram_total": "Összesen", "ram_used": "Használt", "ram_swap": "Lapozófájl",
                                    "ram_slots": "Foglalatok"}.items()):
            self.v[k] = _kv(g, i, t)
        self.ram_mods = QVBoxLayout(); self.ram_mods.setSpacing(3); self.l_ram.addLayout(self.ram_mods)

        _f, _l, g = self._card("Alaplap és BIOS", 1, 1)
        for i, (k, t) in enumerate({"board": "Alaplap", "pc": "Gép", "bios": "BIOS"}.items()):
            self.v[k] = _kv(g, i, t)

        _f, self.l_disk, g = self._card("Tárolók", 2, 0, 2)
        self.v["disk_io"] = _kv(g, 0, "Lemezforgalom")
        self.disk_box = QVBoxLayout(); self.disk_box.setSpacing(6); self.l_disk.addLayout(self.disk_box)
        self.vol_box = QVBoxLayout(); self.vol_box.setSpacing(6); self.l_disk.addLayout(self.vol_box)
        self._vol_keys = None

        _f, _l, g = self._card("Windows", 3, 0)
        for i, (k, t) in enumerate({"os": "Rendszer", "os_build": "Verzió", "os_inst": "Telepítve", "uptime": "Bekapcsolva",
                                    "procs": "Futó folyamatok", "pcname": "Gép neve", "battery": "Akkumulátor"}.items()):
            self.v[k] = _kv(g, i, t)

        _f, self.l_net, g = self._card("Hálózat és kijelzők", 3, 1)
        self.v["net_rate"] = _kv(g, 0, "Forgalom")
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
        # RAM
        self.g_ram.set(x["ram_percent"], f"{x['ram_percent']:.0f}%", f"{si.human_bytes(x['ram_used'])} / {si.human_bytes(x['ram_total'], 0)}")
        self.v["ram_used"].setText(f"{si.human_bytes(x['ram_used'])} ({x['ram_percent']:.0f}%) · szabad {si.human_bytes(x['ram_total'] - x['ram_used'])}")
        self.v["ram_swap"].setText(f"{si.human_bytes(x['swap_used'])} / {si.human_bytes(x['swap_total'])}")
        # storage
        c = next((v for v in x["vols"] if v["mount"].upper().startswith("C:")), x["vols"][0] if x["vols"] else None)
        if c:
            self.g_disk.caption = f"{c['mount'][:2]} MEGHAJTÓ"
            self.g_disk.set(c["percent"], f"{c['percent']:.0f}%", f"{si.human_bytes(c['free'], 0)} szabad", load_color(c["percent"]))
        self.v["disk_io"].setText(f"olvasás {si.human_rate(x['disk_read'])} · írás {si.human_rate(x['disk_write'])}")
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
        self.v["nets"].setText("<br>".join(f"{n['name']}: {n['ip']}" + (f" · {n['speed']} Mbit/s" if n["speed"] else "")
                                           for n in x["nets"]) or "—")
        self._fill_sensor_lists(x, temps, sens)

    def _rows(self, box, items, empty):
        """items: [(key, name, value_text, color, pct or None, extra)]. Rebuilt only when the set of rows changes."""
        keys = [i[0] for i in items]
        cache = self._row_cache.setdefault(id(box), {"keys": None, "w": []})
        if keys != cache["keys"]:
            _clear(box); cache["keys"], cache["w"] = keys, []
            for _k, name, _v, _c, pct, _e in items:
                r = QHBoxLayout(); r.setSpacing(10)
                n = QLabel(name); n.setMinimumWidth(200); r.addWidget(n)
                b = None
                if pct is not None:
                    b = Bar(6); r.addWidget(b, 1)
                else:
                    r.addStretch(1)
                v = QLabel(); v.setMinimumWidth(150); v.setAlignment(Qt.AlignRight | Qt.AlignVCenter); r.addWidget(v)
                box.addLayout(r); cache["w"].append((n, b, v))
            if not items:
                box.addWidget(_hint(empty))
        for (_k, name, text, color, pct, extra), (n, b, v) in zip(items, cache["w"]):
            if b is not None:
                b.set(pct, color)
            v.setText(f"<b style='color:{color}'>{text}</b>" + (f" <span style='color:#75728c'>{extra}</span>" if extra else ""))

    def _fill_sensor_lists(self, x, temps, sens):
        t_items = []
        for g in x["gpus"]:
            if g["temp"] is not None:
                t_items.append(("nv" + g["name"], f"{g['name']} · GPU", fmt(g["temp"], "°C"), temp_color(g["temp"]),
                                min(100, g["temp"]), ""))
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
            extra = f"min {fmt(s['min'])} / max {fmt(s['max'])}" if s["max"] is not None else ""
            t_items.append((str(key), f"{s['hw']} · {s['name']}", fmt(t, "°C", 1 if t % 1 else 0), temp_color(t),
                            max(0, min(100, t)), extra))
        self._rows(self.temp_box, t_items, "Nincs olvasható hőmérséklet-szenzor.")

        f_items = []
        for s in sens:
            if s["type"].lower().startswith("fan") and s["value"] is not None:
                f_items.append(("f" + s["hw"] + s["name"], f"{s['hw']} · {s['name']}", fmt(s["value"], "RPM"),
                                "#3dd6ff" if s["value"] > 0 else "#75728c", min(100, s["value"] / 30), ""))
        for g in x["gpus"]:
            if g["fan"] is not None:
                f_items.append(("gf" + g["name"], f"{g['name']} · ventilátor", fmt(g["fan"], "%"), "#3dd6ff", g["fan"], ""))
            if g["power"] is not None:
                pl = g["power_limit"] or 0
                f_items.append(("gp" + g["name"], f"{g['name']} · fogyasztás", fmt(g["power"], "W", 1), "#ffd36b",
                                g["power"] / pl * 100 if pl else None, ""))
        for s in sens:
            if s["type"].lower().startswith("power") and s["kind"] == "cpu" and "package" in s["name"].lower() and s["value"] is not None:
                f_items.append(("cp" + s["hw"], f"{s['hw']} · fogyasztás", fmt(s["value"], "W", 1), "#ffd36b", None, ""))
        volts = [s for s in sens if s["type"].lower().startswith("volt") and s["kind"] in ("cpu", "board") and s["value"]]
        for s in volts[:12]:
            f_items.append(("v" + s["hw"] + s["name"], f"{s['hw']} · {s['name']}", fmt(s["value"], "V", 3), "#cfcfe0", None, ""))
        self._rows(self.fan_box, f_items, "A ventilátorok fordulatszámához és a feszültségekhez kapcsold be a részletes "
                                          "szenzorokat (bal oldalt).")

    # -- report
    def copy_report(self):
        import re
        lines = ["Kheta Tool – rendszerjelentés", ""]
        for lab in self.v.values():
            lines.append(f"{lab.property('key')}: {lab.text().replace('<br>', '; ')}")
        for title, box in (("Hőmérsékletek", self.temp_box), ("Ventilátorok, fogyasztás", self.fan_box)):
            lines += ["", title]
            for n, _b, v in self._row_cache.get(id(box), {}).get("w", []):
                lines.append(f"  {n.text()}: {v.text()}")
        text = re.sub(r"<[^>]+>", "", "\n".join(lines))
        QApplication.clipboard().setText(text)
        self.win.status("Rendszerjelentés a vágólapra másolva.")
