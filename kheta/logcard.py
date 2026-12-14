"""The "Adatnapló" card of the System page: switches the text-file data log on, chooses what is logged, how often,
and the limits above which a value is flagged critical (see datalog.py). Same on Windows and Linux."""
import os

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QCheckBox, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLabel, QSpinBox,
                               QVBoxLayout)

from . import datalog, settings
from .app import card
from .pages2 import _btn, _clear, _hint


class LogCard(QFrame):
    def __init__(self, page):
        super().__init__()
        self.page, self.win = page, page.win
        self.cfg = datalog.cfg_of(self.win.cfg)
        self.log = datalog.DataLog(self.cfg)
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 18); lay.setSpacing(12)
        t = QLabel("ADATNAPLÓ (SZÖVEGFÁJLBA)"); t.setObjectName("cardTitle"); lay.addWidget(t)
        lay.addWidget(_hint("Folyamatosan fájlba írja a kiválasztott értékeket (fogyasztás, terhelés, hőmérsékletek, "
                            "ventilátorok…), soronként egy mintát. A kritikus értéket külön kiemeli a fájlban "
                            "(„!!! KRITIKUS”), és üzenetet is küld. Naponta új fájl készül; a régieket törli."))
        r = QHBoxLayout(); r.setSpacing(10)
        self.on = QCheckBox("Naplózás bekapcsolva"); self.on.setChecked(bool(self.cfg["enabled"]))
        self.on.toggled.connect(lambda v: self._set("enabled", v)); r.addWidget(self.on)
        r.addWidget(QLabel("Mintavétel:"))
        self.iv = QComboBox()
        for k, v in datalog.INTERVALS.items():
            self.iv.addItem(v, k)
        self.iv.setCurrentIndex(max(0, self.iv.findData(self.cfg["interval"])))
        self.iv.currentIndexChanged.connect(lambda _i: self._set("interval", self.iv.currentData())); r.addWidget(self.iv)
        r.addWidget(QLabel("Megőrzés:"))
        self.keep = QSpinBox(); self.keep.setRange(1, 365); self.keep.setSuffix(" nap"); self.keep.setToolTip("Ennél régebbi napi fájlokat törli (csak azokat)."); self.keep.setValue(int(self.cfg["keep_days"]))
        self.keep.valueChanged.connect(lambda v: self._set("keep_days", v)); r.addWidget(self.keep)
        r.addStretch(1); lay.addLayout(r)

        self.where = _hint(""); lay.addWidget(self.where)
        r = QHBoxLayout(); r.setSpacing(8)
        r.addWidget(_btn("Napló megnyitása (mai)", "primary", self.open_file))
        r.addWidget(_btn("Mappa megnyitása", fn=self.open_folder))
        r.addWidget(_btn("Mappa módosítása…", fn=self.pick_folder))
        r.addStretch(1); lay.addLayout(r)

        sub = QLabel("Kritikus határok (ennél nagyobb értéknél kiemeli)"); sub.setStyleSheet("font-weight: 600; margin-top: 6px;")
        lay.addWidget(sub)
        g = QGridLayout(); g.setHorizontalSpacing(10); g.setVerticalSpacing(6)
        self.limit_boxes = {}
        for i, (k, (name, unit)) in enumerate(datalog.LIMIT_NAMES.items()):
            lab = QLabel(name); lab.setObjectName("hint")
            sb = QSpinBox(); sb.setRange(0, 5000 if unit == "W" else 150); sb.setSuffix(f" {unit}")
            sb.setValue(int(self.cfg["limits"].get(k, 0))); sb.valueChanged.connect(lambda v, k=k: self._limit(k, v))
            g.addWidget(lab, i, 0); g.addWidget(sb, i, 1); g.setColumnStretch(0, 1)
            self.limit_boxes[k] = sb
        lay.addLayout(g)
        lay.addWidget(_hint("A processzor és a memória terhelése akkor számít kritikusnak, ha 3 mintán át a határ fölött "
                            "marad (egy rövid kiugrás nem). A hőmérséklet azonnal kritikus. A határt figyeli akkor is, ha "
                            "az adott érték nincs kijelölve a naplóba."))

        sub = QLabel("Mi kerüljön a naplóba"); sub.setStyleSheet("font-weight: 600; margin-top: 6px;"); lay.addWidget(sub)
        r = QHBoxLayout(); r.setSpacing(8)
        self.all = QCheckBox("Minden mért érték"); self.all.setChecked(bool(self.cfg["all"]))
        self.all.toggled.connect(lambda v: (self._set("all", v), self._items_enabled())); r.addWidget(self.all)
        r.addWidget(_btn("Alap", fn=lambda: self._preset(datalog.DEFAULTS["items"])))
        r.addWidget(_btn("Egyik sem", fn=lambda: self._preset([])))
        r.addStretch(1); lay.addLayout(r)
        self.grid = QGridLayout(); self.grid.setHorizontalSpacing(14); self.grid.setVerticalSpacing(4); lay.addLayout(self.grid)
        self._ids = None; self.boxes = {}
        self.empty = _hint("Az értékek az első mérés után jelennek meg (nyisd meg a Rendszer oldalt, vagy várj egy kicsit).")
        lay.addWidget(self.empty)
        self._refresh_where()

    # -- settings
    def _save(self):
        self.win.cfg["datalog"] = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v)
                                   for k, v in self.cfg.items()}
        settings.save(self.win.cfg)
        self.log.configure(self.cfg)

    def _set(self, key, value):
        if self.cfg.get(key) == value:
            return
        self.cfg[key] = value; self._save(); self._refresh_where()
        if key in ("enabled", "interval"):
            self.win.sync_macros()          # keeps running in the tray while the log is on
            self.page._timer_update()
            if key == "enabled" and value:
                self.page.tick()

    def _limit(self, key, value):
        self.cfg["limits"][key] = value; self._save()

    def _preset(self, items):
        self.cfg["items"] = list(items); self._save()
        for k, b in self.boxes.items():
            b.blockSignals(True); b.setChecked(k in items); b.blockSignals(False)

    def _toggle(self, mid, on):
        items = [i for i in self.cfg["items"] if i != mid]
        if on:
            items.append(mid)
        self.cfg["items"] = items; self._save()

    def _items_enabled(self):
        for b in self.boxes.values():
            b.setEnabled(not self.all.isChecked())

    # -- list of values (rebuilt when the set of measured values changes)
    def update_values(self, metrics, names):
        ids = tuple(sorted(metrics))
        if ids == self._ids:
            return
        self._ids = ids
        _clear(self.grid); self.boxes = {}
        self.empty.setVisible(not ids)
        cols = 2
        for i, mid in enumerate(sorted(ids, key=lambda m: (m.split(":")[0] in ("t", "f", "v"), names.get(m, m).lower()))):
            full = names.get(mid) or metrics[mid][0]
            cb = QCheckBox(full if len(full) <= 30 else full[:29] + "…"); cb.setToolTip(full)   # a check box cannot wrap
            cb.setChecked(mid in self.cfg["items"])
            cb.toggled.connect(lambda on, mid=mid: self._toggle(mid, on))
            self.grid.addWidget(cb, i // cols, i % cols); self.boxes[mid] = cb
        self._items_enabled()

    # -- files
    def _refresh_where(self):
        p = self.log.path or os.path.join(self.log.folder(), "kheta-" + __import__("time").strftime("%Y-%m-%d") + ".txt")
        err = f"  ⚠ Nem írható: {self.log.error}" if self.log.error else ""
        soft = p.replace("\\", "\\\u200b").replace("/", "/\u200b")   # lets a long path wrap at its separators
        self.where.setText(f"Fájl: {soft}{err}")

    def open_file(self):
        p = self.log.path or self.log._file(__import__("time").time())
        if os.path.exists(p):
            QDesktopServices.openUrl(QUrl.fromLocalFile(p))
        else:
            self.win.status("Még nincs mai napló: kapcsold be a naplózást, és várj egy mintavételt.")

    def open_folder(self):
        os.makedirs(self.log.folder(), exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(self.log.folder()))

    def pick_folder(self):
        d = QFileDialog.getExistingDirectory(self, "Napló mappája", self.log.folder())
        if d:
            self._set("dir", d)

    # -- called by the System page after every measurement
    def enabled(self):
        return bool(self.cfg["enabled"])

    def interval_s(self):
        return max(1, int(self.cfg["interval"]))

    def tick(self, metrics, names):
        self.update_values(metrics, names)
        if not self.enabled():
            return
        started = self.log.sample(metrics, names)
        if self.log.error:
            self._refresh_where()
        elif started is not None:
            self._refresh_where()
        if started:
            text = "; ".join(t for _m, t in started)
            self.win.status("KRITIKUS: " + text, error=True)
            tray = getattr(self.win, "tray", None)
            if tray is not None and tray.isVisible():
                tray.showMessage("Kheta Tool – kritikus érték", text)
