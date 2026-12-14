"""Speedtest page: internet speed (download, upload, ping, jitter, packet loss, ping under load), what the
connection is good for, the local network picture and a history. Same on Windows and Linux; the measuring code is in
devices/nettest.py."""
import csv
import threading
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (QApplication, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

from . import settings
from .app import Page, card
from .devices import nettest
from .pages2 import _btn, _clear, _hint
from .pages4 import Ring, _grid, _kv

GREEN, YELLOW, RED, CYAN, VIOLET = "#5ff0a8", "#ffd36b", "#ff7b93", "#3dd6ff", "#8b5cff"
SCALES = (10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000)
LENGTHS = {"Gyors (kb. 15 mp)": (4, 4, 14), "Normál (kb. 30 mp)": (8, 8, 20), "Alapos (kb. 1 perc)": (16, 16, 30)}
MAX_HISTORY = 100


def mbit_text(v, unit):
    if v is None:
        return "—"
    if unit == "MB/s":
        v = v / 8
    s = f"{v:.0f}" if v >= 100 else f"{v:.1f}"
    return s.replace(".", ",")


def pct_of(v):
    for sc in SCALES:
        if v <= sc:
            return 100.0 * v / sc
    return 100.0


class _Bridge(QObject):
    phase = Signal(str)
    sample = Signal(str, float, float)      # kind, seconds, Mbit/s
    done = Signal(dict)
    failed = Signal(str)
    info = Signal(dict)


class Graph(QWidget):
    """Line graph: series = {name: (colour, [(x, y), ...])}; y axis scales to the largest value."""

    def __init__(self, height=130, unit_label=""):
        super().__init__()
        self.series, self.unit = {}, unit_label
        self.setMinimumHeight(height); self.setMinimumWidth(120)

    def set_series(self, series):
        self.series = series; self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        left, top, bottom = 44, 8, 18
        pts = [pt for _c, data in self.series.values() for pt in data]
        ymax = max([y for _x, y in pts] + [1.0]); xmax = max([x for x, _y in pts] + [1.0])
        for sc in SCALES + (20000,):
            if ymax <= sc:
                ymax = sc; break
        p.setPen(QPen(QColor("#24212f"), 1)); f = QFont(self.font()); f.setPointSizeF(7.5); p.setFont(f)
        for i in range(5):
            y = top + (h - top - bottom) * i / 4
            p.drawLine(QPointF(left, y), QPointF(w - 4, y))
            p.setPen(QColor("#75728c")); p.drawText(QRectF(0, y - 8, left - 6, 16), Qt.AlignRight | Qt.AlignVCenter,
                                                       f"{ymax * (4 - i) / 4:g}")
            p.setPen(QPen(QColor("#24212f"), 1))
        for color, data in self.series.values():
            if len(data) < 2:
                continue
            path = QPainterPath()
            for i, (x, y) in enumerate(data):
                px = left + (w - left - 6) * x / xmax; py = top + (h - top - bottom) * (1 - min(y, ymax) / ymax)
                path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
            p.setPen(QPen(QColor(color), 2)); p.setBrush(Qt.NoBrush); p.drawPath(path)
        p.setPen(QColor("#75728c")); p.drawText(QRectF(left, h - 16, w - left, 14), Qt.AlignLeft,
                                                 self.unit)
        p.end()


def _tile(title):
    f = QFrame(); f.setObjectName("card")
    l = QVBoxLayout(f); l.setContentsMargins(14, 10, 14, 10); l.setSpacing(2)
    t = QLabel(title); t.setObjectName("hint"); l.addWidget(t)
    v = QLabel("—"); v.setStyleSheet("font-size: 22px; font-weight: 700;"); l.addWidget(v)
    s = QLabel(""); s.setObjectName("hint"); s.setWordWrap(True); l.addWidget(s)
    f.value, f.sub = v, s
    f.setMinimumWidth(150)
    return f


def _set_tile(t, text, color="#ffffff", sub=""):
    t.value.setText(text); t.value.setStyleSheet(f"font-size: 22px; font-weight: 700; color: {color};"); t.sub.setText(sub)


def grade_color(g):
    return {"A": GREEN, "B": GREEN, "C": YELLOW, "D": YELLOW, "F": RED}.get(g, "#ffffff")


class SpeedPage(Page):
    def __init__(self, win):
        super().__init__(win, "speed", "Speedtest", "Internetsebesség, ping és a hálózatod minden adata")
        self.pill.hide()
        self.cfg = win.cfg.setdefault("speedtest", {})
        self.unit = self.cfg.get("unit", "Mbit/s")
        self.bridge = _Bridge()
        self.bridge.phase.connect(self._phase); self.bridge.sample.connect(self._sample)
        self.bridge.done.connect(self._finished); self.bridge.failed.connect(self._failed); self.bridge.info.connect(self._got_info)
        self._stop, self._thread, self.result, self.live = threading.Event(), None, None, {"down": [], "up": []}
        self.net = {}

        # ---- the test
        c, l = card("Internetsebesség mérése")
        top = QHBoxLayout(); top.setSpacing(24)
        self.ring = Ring("SEBESSÉG", 210); self.ring.set(0, "—", self.unit, "#3a3650"); top.addWidget(self.ring)
        right = QVBoxLayout(); right.setSpacing(10)
        self.phase_lbl = QLabel("Készen áll a mérésre."); self.phase_lbl.setStyleSheet("font-size: 15px; font-weight: 600;")
        self.phase_lbl.setWordWrap(True); right.addWidget(self.phase_lbl)
        self.live_lbl = _hint("Egy kattintás: megméri a letöltést, a feltöltést és a pinget, és elmondja, mire elég a "
                              "kapcsolatod. A mérés a Cloudflare nyilvános mérőszervereit használja, fiók nem kell."); right.addWidget(self.live_lbl)
        self.start_btn = _btn("▶  Mérés indítása", "primary", self.toggle); right.addWidget(self.start_btn)
        opt = QHBoxLayout(); opt.setSpacing(8)
        opt.addWidget(QLabel("Mértékegység:"))
        self.unit_cb = QComboBox(); self.unit_cb.addItem("Mbit/s (az internetszolgáltatók így adják meg)", "Mbit/s")
        self.unit_cb.addItem("MB/s (ennyi a fájlletöltés sebessége)", "MB/s")
        self.unit_cb.setCurrentIndex(max(0, self.unit_cb.findData(self.unit)))
        self.unit_cb.currentIndexChanged.connect(self._unit_changed); opt.addWidget(self.unit_cb)
        opt.addWidget(QLabel("Mérés hossza:"))
        self.len_cb = QComboBox()
        for k in LENGTHS:
            self.len_cb.addItem(k, k)
        self.len_cb.setCurrentIndex(max(0, self.len_cb.findData(self.cfg.get("length", "Normál (kb. 30 mp)"))))
        self.len_cb.currentIndexChanged.connect(lambda _i: self._save_cfg()); opt.addWidget(self.len_cb)
        opt.addStretch(1); right.addLayout(opt)
        right.addWidget(_hint("Figyelem: a mérés néhány száz megabájt adatot használ el (mobilnetnél vagy korlátos "
                              "csomagnál érdemes a „Gyors” hosszt választani). Közben ne töltsön semmi más a gépen."))
        right.addStretch(1)
        top.addLayout(right, 1); l.addLayout(top)
        self.graph = Graph(130, "másodperc"); l.addWidget(self.graph)
        self.outer.addWidget(c)

        # ---- numbers
        c, l = card("Eredmények")
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(12)
        self.t_down, self.t_up, self.t_ping = _tile("Letöltés"), _tile("Feltöltés"), _tile("Ping (késés)")
        self.t_jit, self.t_loss, self.t_bloat = _tile("Jitter (ingadozás)"), _tile("Csomagvesztés"), _tile("Ping terhelés alatt (A–F)")
        self.t_dns, self.t_gw, self.t_data = _tile("DNS-keresés"), _tile("Router elérése"), _tile("Elhasznált adat")
        for i, t in enumerate((self.t_down, self.t_up, self.t_ping, self.t_jit, self.t_loss, self.t_bloat,
                               self.t_dns, self.t_gw, self.t_data)):
            g.addWidget(t, i // 3, i % 3); g.setColumnStretch(i % 3, 1)
        l.addLayout(g)
        self.verdict = QLabel(""); self.verdict.setWordWrap(True); self.verdict.setStyleSheet("font-size: 14px; font-weight: 600;")
        l.addWidget(self.verdict)
        r = QHBoxLayout(); r.setSpacing(8)
        r.addWidget(_btn("Eredmény másolása", fn=self.copy_result)); r.addStretch(1); l.addLayout(r)
        self.outer.addWidget(c)

        # ---- what is it good for
        c, l = card("Mire elég a kapcsolatod?")
        self.uses = QVBoxLayout(); self.uses.setSpacing(6); l.addLayout(self.uses)
        self.tips = QVBoxLayout(); self.tips.setSpacing(6); l.addLayout(self.tips)
        self.uses.addWidget(_hint("A mérés után itt látod, melyik feladathoz elég a sebesség és a késés."))
        self.outer.addWidget(c)

        # ---- the network
        c, l = card("A kapcsolatod adatai")
        self.kv = _grid(); l.addLayout(self.kv)
        self.v = {}
        for i, key in enumerate(("Hálózat típusa", "Adapter", "Kapcsolati sebesség", "Wi-Fi neve", "Wi-Fi jelerőssége",
                                 "Wi-Fi sáv / szabvány", "Helyi IP-cím", "MAC-cím", "Router (átjáró)", "DNS-kiszolgálók",
                                 "Nyilvános IP-cím", "Internetszolgáltató", "Helyed (a szolgáltató szerint)",
                                 "Mérőszerver", "IPv6")):
            self.v[key] = _kv(self.kv, i, key, "—")
        r = QHBoxLayout(); r.addWidget(_btn("⟳  Hálózati adatok frissítése", fn=self.refresh_net)); r.addStretch(1); l.addLayout(r)
        l.addWidget(_hint("A nyilvános IP-címet és a szolgáltatót a mérőszerver adja vissza; semmi más nem megy ki rólad."))
        self.outer.addWidget(c)

        # ---- history
        c, l = card("Előzmények")
        self.trend = Graph(110, "korábbi mérések (balról jobbra: régebbi → újabb) – kék: letöltés, lila: feltöltés")
        l.addWidget(self.trend)
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["Mikor", "Letöltés", "Feltöltés", "Ping", "Jitter", "Hálózat"])
        self.table.horizontalHeader().setStretchLastSection(True); self.table.verticalHeader().hide()
        self.table.setEditTriggers(QTableWidget.NoEditTriggers); self.table.setMinimumHeight(180)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        l.addWidget(self.table)
        r = QHBoxLayout(); r.setSpacing(8)
        r.addWidget(_btn("Mentés CSV-fájlba", fn=self.export_csv)); r.addWidget(_btn("Előzmények törlése", fn=self.clear_history))
        r.addStretch(1); l.addLayout(r)
        self.outer.addWidget(c)
        self.outer.addStretch(1)
        self._fill_history()
        self._net_loaded = False

    # ------------------------------------------------------------------ settings
    def _save_cfg(self):
        self.cfg["unit"], self.cfg["length"] = self.unit, self.len_cb.currentData()
        settings.save(self.win.cfg)

    def _unit_changed(self, _i):
        self.unit = self.unit_cb.currentData(); self._save_cfg()
        self.ring.small = self.unit; self.ring.update()
        if self.result:
            self._show_result(self.result, False)
        self._fill_history()

    # ------------------------------------------------------------------ the test
    def toggle(self):
        if self._thread and self._thread.is_alive():
            self._stop.set(); self.start_btn.setEnabled(False); self.phase_lbl.setText("Megállítás…")
            return
        self._stop.clear(); self.live = {"down": [], "up": []}; self.graph.set_series({})
        self.start_btn.setText("■  Megállítás")
        self.ring.set(0, "—", self.unit, CYAN)
        ping_n, secs_d, secs_u = LENGTHS[self.len_cb.currentData()][0] * 3, LENGTHS[self.len_cb.currentData()][1], \
            LENGTHS[self.len_cb.currentData()][2] - LENGTHS[self.len_cb.currentData()][1]
        self._thread = threading.Thread(target=self._work, args=(ping_n, secs_d, max(4, secs_u)), daemon=True)
        self._thread.start()

    def _work(self, ping_n, secs_d, secs_u):
        b, stop = self.bridge, self._stop.is_set
        try:
            r0 = nettest.traffic_now()
            b.phase.emit("Hálózat felmérése…")
            loc = nettest.local_info(); inet = nettest.internet_info()
            b.info.emit({"local": loc, "inet": inet})
            gw = nettest.gateway_ping(loc.get("gateway")); dns = nettest.dns_time()
            b.phase.emit("Ping mérése…")
            pg = nettest.ping(ping_n, stop, lambda i, n: b.sample.emit("ping", float(i), float(n)))
            b.phase.emit("Letöltés mérése…")
            dl, dbytes, dload = nettest.download(secs_d, 4, stop, lambda t, v: b.sample.emit("down", t, v))
            b.phase.emit("Feltöltés mérése…")
            ul, ubytes, uload = nettest.upload(secs_u, 3, stop, lambda t, v: b.sample.emit("up", t, v))
            grade, extra = nettest.bufferbloat(pg["avg"], dload + uload)
            rx, tx = nettest.traffic_now()
            b.done.emit({"ts": time.time(), "down": dl, "up": ul, "ping": pg["avg"], "ping_min": pg["min"],
                         "jitter": pg["jitter"], "loss": pg["loss"], "bloat": grade, "bloat_ms": extra,
                         "loaded": (sum(dload + uload) / len(dload + uload)) if (dload + uload) else None,
                         "dns": dns, "gw": gw, "bytes": dbytes + ubytes, "kind": loc.get("kind", ""),
                         "adapter": loc.get("adapter", ""), "ssid": loc.get("wifi", {}).get("ssid", ""),
                         "server": inet.get("server", ""), "provider": inet.get("provider", ""),
                         "link": loc.get("speed", 0)})
        except nettest.Cancelled:
            b.failed.emit("")
        except OSError as e:
            b.failed.emit(str(e) or "A mérés nem sikerült (nincs internetkapcsolat?).")
        except Exception as e:  # noqa: BLE001 - never leave the page stuck
            b.failed.emit(f"A mérés nem sikerült: {e}")

    def _phase(self, text):
        self.phase_lbl.setText(text)

    def _sample(self, kind, t, v):
        if kind == "ping":
            self.live_lbl.setText(f"Ping mérése… {int(t)}/{int(v)} minta"); return
        self.live[kind].append((t, v if self.unit == "Mbit/s" else v / 8))
        color = CYAN if kind == "down" else VIOLET
        self.ring.set(pct_of(v), mbit_text(v, self.unit), self.unit, color)
        self.graph.unit = f"másodperc · {self.unit}"
        self.graph.set_series({"Letöltés": (CYAN, self.live["down"]), "Feltöltés": (VIOLET, self.live["up"])})
        self.live_lbl.setText(("Letöltés" if kind == "down" else "Feltöltés") + f": {mbit_text(v, self.unit)} {self.unit}")

    def _failed(self, msg):
        self.start_btn.setEnabled(True); self.start_btn.setText("▶  Mérés indítása")
        self.ring.set(0, "—", self.unit, "#3a3650")
        self.phase_lbl.setText(msg or "A mérést megállítottad.")
        self.live_lbl.setText("Újra elindíthatod." if not msg else msg)

    def _finished(self, r):
        self.start_btn.setEnabled(True); self.start_btn.setText("▶  Új mérés")
        self.result = r
        self.ring.set(pct_of(r["down"]), mbit_text(r["down"], self.unit), f"letöltés · {self.unit}", GREEN)
        self.phase_lbl.setText("Kész! Itt vannak az eredményeid.")
        self.live_lbl.setText("")
        hist = self.cfg.setdefault("history", [])
        hist.append({k: r[k] for k in ("ts", "down", "up", "ping", "jitter", "loss", "kind", "server")})
        del hist[:-MAX_HISTORY]
        settings.save(self.win.cfg)
        self._show_result(r, True)
        self._fill_history()
        self.win.status(f"Speedtest: ↓ {mbit_text(r['down'], self.unit)} · ↑ {mbit_text(r['up'], self.unit)} {self.unit} · "
                        f"ping {r['ping']:.0f} ms")

    # ------------------------------------------------------------------ showing results
    def _show_result(self, r, with_uses):
        u = self.unit
        _set_tile(self.t_down, f"{mbit_text(r['down'], u)} {u}", CYAN)
        _set_tile(self.t_up, f"{mbit_text(r['up'], u)} {u}", VIOLET)
        pc = GREEN if r["ping"] < 30 else YELLOW if r["ping"] < 80 else RED
        _set_tile(self.t_ping, f"{r['ping']:.0f} ms", pc, f"legjobb: {r['ping_min']:.0f} ms")
        jc = GREEN if r["jitter"] < 10 else YELLOW if r["jitter"] < 30 else RED
        _set_tile(self.t_jit, f"{r['jitter']:.1f} ms".replace(".", ","), jc, "Kisebb = egyenletesebb")
        lc = GREEN if r["loss"] == 0 else YELLOW if r["loss"] < 2 else RED
        _set_tile(self.t_loss, f"{r['loss']:.0f} %", lc, "Elveszett kérések")
        if r.get("bloat"):
            _set_tile(self.t_bloat, f"{r['bloat']}", grade_color(r["bloat"]),
                      f"+{r['bloat_ms']:.0f} ms, ha tele a vonal" if r["bloat_ms"] else "Nem lassul be teli vonalon sem")
        else:
            _set_tile(self.t_bloat, "—")
        _set_tile(self.t_dns, "—" if r.get("dns") is None else f"{r['dns']:.0f} ms", "#ffffff", "Weboldal-nevek feloldása")
        _set_tile(self.t_gw, "—" if r.get("gw") is None else f"{r['gw']:.0f} ms", "#ffffff",
                  "A routered válaszideje" if r.get("gw") is not None else "A router nem válaszol erre")
        _set_tile(self.t_data, f"{r['bytes'] / 1e6:.0f} MB", "#ffffff", "ennyi adat ment el a méréssel")
        score = self._score(r)
        self.verdict.setText(f"{score[0]} – {score[1]}"); self.verdict.setStyleSheet(
            f"font-size: 14px; font-weight: 600; color: {score[2]};")
        if with_uses:
            self._fill_uses(r)

    @staticmethod
    def _score(r):
        d, p, j = r["down"], r["ping"], r["jitter"]
        if d >= 100 and p < 40 and j < 15 and r["loss"] < 1:
            return "Kiváló kapcsolat", "bármilyen feladathoz bőven elég.", GREEN
        if d >= 25 and p < 80 and r["loss"] < 2:
            return "Jó kapcsolat", "a mindennapi használathoz, streameléshez és játékhoz is megfelel.", GREEN
        if d >= 5 and p < 150:
            return "Közepes kapcsolat", "böngészéshez és HD videóhoz elég, a nagy feladatoknál lassú lehet.", YELLOW
        return "Gyenge kapcsolat", "érdemes megnézni a lenti tippeket, vagy felhívni a szolgáltatót.", RED

    def _fill_uses(self, r):
        _clear(self.uses); _clear(self.tips)
        d, u, p, j, loss = r["down"], r["up"], r["ping"], r["jitter"], r["loss"]

        def row(ok, title, why):
            mark, col = ("✔", GREEN) if ok is True else ("●", YELLOW) if ok is None else ("✖", RED)
            lab = QLabel(f"<span style='color:{col}; font-weight:700'>{mark}</span>  <b>{title}</b>  "
                         f"<span style='color:#8f8aa8'>{why.replace('<', '&lt;')}</span>")
            lab.setWordWrap(True); self.uses.addWidget(lab)

        def lvl(v, good, ok):
            return True if v >= good else None if v >= ok else False
        row(lvl(d, 3, 1), "Weboldalak, közösségi média", "legalább 3 Mbit/s kell")
        row(lvl(d, 8, 4), "HD videó (YouTube, Netflix)", f"8 Mbit/s kell · nálad {d:.0f}")
        row(lvl(d, 30, 15), "4K videó", f"30 Mbit/s kell · nálad {d:.0f}")
        row(True if (d >= 5 and u >= 4 and p < 120 and j < 40) else None if (d >= 3 and u >= 2 and p < 200) else False,
            "Videóhívás (Teams, Meet, Zoom)", f"letöltés ≥ 5, feltöltés ≥ 4 Mbit/s, kis késés · feltöltés {u:.0f}, ping {p:.0f} ms")
        row(True if (p < 40 and j < 15 and loss < 1) else None if (p < 80 and j < 35 and loss < 3) else False,
            "Online játék", f"ping < 40 ms, jitter < 15 ms, nincs csomagvesztés · nálad {p:.0f} ms / {j:.0f} ms")
        row(lvl(u, 10, 5), "Streamelés (Twitch, YouTube Live)", f"10 Mbit/s feltöltés kell · nálad {u:.0f}")
        row(lvl(u, 50, 15), "Felhőmentés, nagy fájlok küldése", f"50+ Mbit/s feltöltés ajánlott · nálad {u:.0f}")
        row(lvl(d, 150, 60), "Több eszköz egyszerre (család)", f"150+ Mbit/s ajánlott · nálad {d:.0f}")
        tips = []
        if r["kind"] == "Wi-Fi" and (d < 100 or j >= 15):
            tips.append("Wi-Fin mérsz: kábellel (Ethernet) általában gyorsabb és stabilabb. Wi-Fin menj közelebb a routerhez.")
        if r.get("link") and r["kind"] != "Wi-Fi" and d < 0.6 * r["link"] and d < 900:
            tips.append(f"A hálózati kártyád {r['link']} Mbit/s-ot tudna, de csak {d:.0f} jön át: ennyit ad az előfizetésed, "
                        "vagy gyenge a kábel / router. Próbálj másik kábelt, és mérj közvetlenül a routerhez dugva.")
        if r.get("bloat") in ("C", "D", "F"):
            tips.append("Teli vonalon nagyon megugrik a késés (bufferbloat): ilyenkor a letöltés közben a játék és a "
                        "videóhívás is akadozik. Ha a routered tudja, kapcsold be az SQM / Smart Queue / QoS funkciót.")
        if loss >= 1:
            tips.append("Csomagvesztés van: gyenge Wi-Fi-jel, rossz kábel vagy túlterhelt vonal okozhatja. Mérj kábelen, és próbáld újra.")
        if j >= 30:
            tips.append("A késés ingadozik (nagy jitter): más is használja a hálózatot, vagy gyenge a Wi-Fi.")
        if r.get("gw") is not None and r["gw"] > (15 if r["kind"] == "Wi-Fi" else 60):
            tips.append(f"Már a router is lassan válaszol ({r['gw']:.0f} ms): a gép és a router közötti szakasz lassít "
                        + ("(Wi-Fi)." if r["kind"] == "Wi-Fi" else "(kábel vagy túlterhelt router)."))
        if r.get("dns") is not None and r["dns"] > 120:
            tips.append("A DNS-kiszolgáló lassú: állíts be gyorsabbat (pl. 1.1.1.1 vagy 8.8.8.8) a hálózati beállításokban.")
        if not tips:
            self.tips.addWidget(_hint("Nincs tipp: a kapcsolatod rendben van."))
        else:
            hd = QLabel("Tippek"); hd.setStyleSheet("font-weight: 600; margin-top: 6px;"); self.tips.addWidget(hd)
            for t in tips:
                lab = QLabel("• " + t); lab.setWordWrap(True); lab.setStyleSheet("color:#ffd36b;"); self.tips.addWidget(lab)

    # ------------------------------------------------------------------ network facts
    def showEvent(self, e):
        super().showEvent(e)
        if not self._net_loaded:
            self._net_loaded = True; self.refresh_net()

    def refresh_net(self):
        def job():
            self.bridge.info.emit({"local": nettest.local_info(), "inet": nettest.internet_info(),
                                   "v6": nettest.ipv6_available()})
        threading.Thread(target=job, daemon=True).start()

    def _got_info(self, d):
        loc, inet = d.get("local", {}), d.get("inet", {})
        w = loc.get("wifi", {})
        sp = loc.get("speed") or 0

        def put(k, v):
            if v:
                self.v[k].setText(str(v))
        for k in self.v:
            if k not in ("IPv6",):
                pass
        put("Hálózat típusa", loc.get("kind")); put("Adapter", loc.get("adapter"))
        put("Kapcsolati sebesség", f"{sp} Mbit/s (a kártya / a Wi-Fi sebessége, nem az internet)" if sp else
            (f"{w['rx']} Mbit/s" if w.get("rx") else ""))
        put("Wi-Fi neve", w.get("ssid")); put("Wi-Fi jelerőssége", w.get("signal"))
        put("Wi-Fi sáv / szabvány", " · ".join(x for x in (w.get("band"), w.get("standard"),
                                                           f"{w['channel']}. csatorna" if w.get("channel") else "") if x))
        put("Helyi IP-cím", loc.get("ip")); put("MAC-cím", loc.get("mac")); put("Router (átjáró)", loc.get("gateway"))
        put("DNS-kiszolgálók", ", ".join(loc.get("dns", [])))
        put("Nyilvános IP-cím", inet.get("ip"))
        put("Internetszolgáltató", f"{inet['provider']} (AS{inet['asn']})" if inet.get("provider") else "")
        put("Helyed (a szolgáltató szerint)", ", ".join(x for x in (inet.get("city"), inet.get("region"), inet.get("country")) if x))
        put("Mérőszerver", inet.get("server"))
        if "v6" in d:
            self.v["IPv6"].setText("Igen, elérhető" if d["v6"] else "Nem elérhető")

    # ------------------------------------------------------------------ history
    def _fill_history(self):
        hist = self.cfg.get("history", [])
        rows = list(reversed(hist))[:30]
        self.table.setRowCount(len(rows))
        for i, h in enumerate(rows):
            vals = (time.strftime("%Y-%m-%d %H:%M", time.localtime(h["ts"])), f"{mbit_text(h['down'], self.unit)} {self.unit}",
                    f"{mbit_text(h['up'], self.unit)} {self.unit}", f"{h['ping']:.0f} ms", f"{h['jitter']:.1f} ms", h.get("kind", ""))
            for c, v in enumerate(vals):
                self.table.setItem(i, c, QTableWidgetItem(v))
        conv = (lambda v: v) if self.unit == "Mbit/s" else (lambda v: v / 8)
        last = hist[-30:]
        self.trend.set_series({"d": (CYAN, [(i, conv(h["down"])) for i, h in enumerate(last)]),
                               "u": (VIOLET, [(i, conv(h["up"])) for i, h in enumerate(last)])})
        self.trend.unit = f"korábbi mérések – kék: letöltés, lila: feltöltés ({self.unit})"

    def clear_history(self):
        self.cfg["history"] = []; settings.save(self.win.cfg); self._fill_history()
        self.win.status("Az előzmények törölve.")

    def export_csv(self):
        hist = self.cfg.get("history", [])
        if not hist:
            self.win.status("Még nincs mentett mérés.", error=True); return
        p, _ = QFileDialog.getSaveFileName(self, "Előzmények mentése", "kheta-speedtest.csv", "CSV (*.csv)")
        if not p:
            return
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Idő", "Letöltés (Mbit/s)", "Feltöltés (Mbit/s)", "Ping (ms)", "Jitter (ms)", "Csomagvesztés (%)",
                        "Hálózat", "Mérőszerver"])
            for h in hist:
                w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(h["ts"])), f"{h['down']:.2f}".replace(".", ","),
                            f"{h['up']:.2f}".replace(".", ","), f"{h['ping']:.1f}".replace(".", ","),
                            f"{h['jitter']:.1f}".replace(".", ","), f"{h['loss']:.0f}", h.get("kind", ""), h.get("server", "")])
        self.win.status(f"{len(hist)} mérés elmentve: {p}")

    def copy_result(self):
        r = self.result
        if not r:
            self.win.status("Még nincs eredmény: indíts egy mérést.", error=True); return
        QApplication.clipboard().setText(
            f"Speedtest ({time.strftime('%Y-%m-%d %H:%M', time.localtime(r['ts']))}): letöltés {r['down']:.1f} Mbit/s, "
            f"feltöltés {r['up']:.1f} Mbit/s, ping {r['ping']:.0f} ms, jitter {r['jitter']:.1f} ms, "
            f"csomagvesztés {r['loss']:.0f} % ({r.get('kind', '')}, {r.get('provider', '')})")
        self.win.status("Az eredmény a vágólapra másolva.")
