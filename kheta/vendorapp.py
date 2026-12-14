"""Vendor software launcher: for a device Kheta Tool cannot fully control, the user can store its own vendor
program (path to an .exe / shortcut) or its download page (web link); a button then opens it from Kheta Tool.
Kheta Tool only opens what the user entered - it never downloads or runs anything by itself."""
import os

from PySide6.QtCore import Qt, QThreadPool, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QComboBox, QDialog, QFileDialog, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton,
                               QTableWidget, QTableWidgetItem, QVBoxLayout)

from . import plat, settings, vendorscan


def get(cfg, key):
    return (cfg.get("vendor_apps") or {}).get(key)


def is_url(t):
    return t.lower().startswith(("http://", "https://"))


def check(target):
    """None if usable, otherwise a Hungarian error text."""
    t = (target or "").strip().strip('"')
    if not t:
        return "Adj meg egy programot vagy egy weboldal címét."
    if is_url(t):
        return None
    if plat.IS_LINUX:
        t = os.path.expanduser(t)
        if not os.path.isabs(t):
            return "A program teljes elérési útját add meg (pl. /usr/bin/program), vagy egy https:// linket."
        if not os.path.exists(t):
            return "Ez a fájl nem létezik."
        if not (os.access(t, os.X_OK) or t.lower().endswith((".desktop", ".appimage"))):
            return "Csak futtatható programot, .desktop indítót, AppImage-et vagy https:// linket adhatsz meg."
        return None
    if not os.path.isabs(t):
        return "A program teljes elérési útját add meg (pl. C:\\Program Files\\…\\program.exe), vagy egy https:// linket."
    if not os.path.exists(t):
        return "Ez a fájl nem létezik."
    if os.path.splitext(t)[1].lower() not in (".exe", ".lnk", ".url"):
        return "Csak .exe programot, parancsikont (.lnk / .url) vagy https:// linket adhatsz meg."
    return None


def open_target(target):
    """Opens the stored program or page. Returns None, or an error text."""
    t = (target or "").strip().strip('"')
    err = check(t)
    if err:
        return err
    if is_url(t):
        return None if QDesktopServices.openUrl(QUrl(t)) else "A weboldal nem nyílt meg."
    if os.path.isdir(os.path.expanduser(t)):
        return None if QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.expanduser(t))) else "A mappa nem nyílt meg."
    try:
        if plat.IS_LINUX:  # the user's own choice, same as double-clicking it
            import subprocess
            t = os.path.expanduser(t)
            cmd = [t] if os.access(t, os.X_OK) and not t.endswith(".desktop") else ["gio", "launch", t] \
                if t.endswith(".desktop") else ["xdg-open", t]
            subprocess.Popen(cmd, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            os.startfile(t)  # noqa: S606 - same as double-clicking it
    except OSError as e:
        return f"A program nem indult el: {e.strerror or e}"
    return None


class VendorDialog(QDialog):
    def __init__(self, parent, cfg, key, title):
        super().__init__(parent)
        self.cfg, self.key = cfg, key
        self.setWindowTitle(f"Gyári program – {title}")
        self.setMinimumWidth(560)
        lay = QVBoxLayout(self); lay.setSpacing(10)
        h = QLabel("Ha a Kheta Tool ezt az eszközt nem tudja teljesen vezérelni, itt megadhatod a gyártó saját programját "
                   "vagy a letöltési oldalát. Utána egy gombbal megnyithatod innen. A Kheta Tool csak azt nyitja meg, "
                   "amit itt megadsz; magától semmit nem tölt le és nem futtat.")
        h.setWordWrap(True); h.setObjectName("hint"); lay.addWidget(h)
        r = QHBoxLayout()
        self.edit = QLineEdit((get(cfg, key) or {}).get("target", ""))
        self.edit.setPlaceholderText("C:\\Program Files\\Gyártó\\program.exe   vagy   https://gyarto.hu/letoltes")
        r.addWidget(self.edit, 1)
        b = QPushButton("Tallózás…"); b.setObjectName("ghost"); b.clicked.connect(self._browse); r.addWidget(b)
        b2 = QPushButton("Mappa…"); b2.setObjectName("ghost"); b2.clicked.connect(self._browse_dir); r.addWidget(b2)
        lay.addLayout(r)
        r = QHBoxLayout()
        self.read_btn = QPushButton("Beolvasás és módosítás a Kheta Toolban…"); self.read_btn.setObjectName("primary")
        self.read_btn.setCursor(Qt.PointingHandCursor); self.read_btn.clicked.connect(self._read)
        r.addWidget(self.read_btn); r.addStretch(1); lay.addLayout(r)
        h2 = QLabel("A beolvasás megkeresi a program beállítás-fájljait (a telepítési mappájában és a szokásos adatmappákban), "
                    "és itt át tudod írni az értékeket – a Kheta Tool minden fájlról előbb biztonsági mentést készít, "
                    "amit bármikor visszaállíthatsz. Csak szöveges beállítás-fájlokat (JSON, INI, conf, YAML) lehet így "
                    "módosítani; ami zárt formátumban tárol, azt a program saját felületén kell állítani.")
        h2.setWordWrap(True); h2.setObjectName("hint"); lay.addWidget(h2)
        self.err = QLabel(""); self.err.setStyleSheet("color:#ff7b93;"); self.err.setWordWrap(True); lay.addWidget(self.err)
        btns = QHBoxLayout()
        if get(cfg, key):
            d = QPushButton("Törlés"); d.setObjectName("ghost"); d.clicked.connect(self._delete); btns.addWidget(d)
        btns.addStretch(1)
        c = QPushButton("Mégse"); c.setObjectName("ghost"); c.clicked.connect(self.reject); btns.addWidget(c)
        ok = QPushButton("Mentés"); ok.setObjectName("primary"); ok.setCursor(Qt.PointingHandCursor); ok.clicked.connect(self._save)
        btns.addWidget(ok); lay.addLayout(btns)

    def _start_dir(self):
        cur = self.edit.text().strip().strip('"')
        if cur and not is_url(cur) and os.path.exists(os.path.dirname(cur)):
            return os.path.dirname(cur)
        return os.environ.get("ProgramFiles", "C:\\") if plat.IS_WIN else "/usr/share"

    def _browse(self):
        filt = ("Programok (*.exe *.lnk *.url);;Minden fájl (*)" if plat.IS_WIN else
                "Programok és indítók (*.desktop *.AppImage *.appimage);;Minden fájl (*)")
        p, _ = QFileDialog.getOpenFileName(self, "Gyári program kiválasztása", self._start_dir(), filt)
        if p:
            self.edit.setText(os.path.normpath(p))

    def _browse_dir(self):
        p = QFileDialog.getExistingDirectory(self, "A program mappájának kiválasztása", self._start_dir())
        if p:
            self.edit.setText(os.path.normpath(p))

    def _read(self):
        t = self.edit.text().strip().strip('"')
        if not t or is_url(t) or not os.path.exists(os.path.expanduser(t)):
            self.err.setText("Előbb tallózd be a programot (vagy a mappáját) – weboldalt nem lehet beolvasni."); return
        self.err.setText("")
        VendorEditor(self, t).exec()

    def _save(self):
        t = self.edit.text().strip().strip('"')
        err = check(t) if not os.path.isdir(os.path.expanduser(t)) else None   # a folder is fine (it is only read)
        if err:
            self.err.setText(err); return
        self.cfg.setdefault("vendor_apps", {})[self.key] = {"target": t}
        settings.save(self.cfg); self.accept()

    def _delete(self):
        self.cfg.get("vendor_apps", {}).pop(self.key, None)
        settings.save(self.cfg); self.accept()


class VendorEditor(QDialog):
    """Lists the settings files of a vendor program and edits their values (see vendorscan.py)."""

    def __init__(self, parent, target):
        super().__init__(parent)
        self.setWindowTitle("Gyári program beolvasása"); self.resize(820, 560); self.setMinimumSize(420, 360)
        self.program, self.folder = vendorscan.resolve(target)
        self.files, self.entries, self.path, self.changes = [], [], None, {}
        lay = QVBoxLayout(self); lay.setSpacing(8)
        self.info = QLabel("Beolvasás…"); self.info.setWordWrap(True); self.info.setObjectName("hint"); lay.addWidget(self.info)
        self.warn = QLabel(""); self.warn.setWordWrap(True); self.warn.setStyleSheet("color:#ffd36b;"); lay.addWidget(self.warn)
        self.combo = QComboBox(); self.combo.currentIndexChanged.connect(self._open_file); lay.addWidget(self.combo)
        self.find = QLineEdit(); self.find.setPlaceholderText("Keresés az értékek között…"); self.find.textChanged.connect(self._fill)
        lay.addWidget(self.find)
        self.table = QTableWidget(0, 2); self.table.setHorizontalHeaderLabels(["Beállítás", "Érték"])
        self.table.horizontalHeader().setStretchLastSection(True); self.table.setColumnWidth(0, 260)
        self.table.verticalHeader().hide(); self.table.itemChanged.connect(self._edited)
        lay.addWidget(self.table, 1)
        self.err = QLabel(""); self.err.setWordWrap(True); self.err.setStyleSheet("color:#ff7b93;"); lay.addWidget(self.err)
        def btn(txt, fn, name="ghost"):
            b = QPushButton(txt); b.setObjectName(name); b.setCursor(Qt.PointingHandCursor); b.clicked.connect(fn)
            b.setMinimumWidth(b.fontMetrics().horizontalAdvance(txt) + 46)    # never clip the caption
            return b
        r = QHBoxLayout()
        self.save_btn = btn("Módosítások mentése", self._save, "primary"); self.save_btn.setEnabled(False); r.addWidget(self.save_btn)
        self.rest_btn = btn("Eredeti visszaállítása", self._restore); r.addWidget(self.rest_btn); r.addStretch(1)
        lay.addLayout(r)
        r = QHBoxLayout()
        for txt, fn in (("Fájl megnyitása", self._open_in_editor), ("Mappa megnyitása", self._open_folder),
                        ("Program megnyitása", self._launch)):
            r.addWidget(btn(txt, fn))
        r.addStretch(1); r.addWidget(btn("Bezárás", self.close))
        lay.addLayout(r)
        from .app import Job   # background scan: the window stays responsive
        j = Job(vendorscan.find_files, self.program, self.folder); j.signals.done.connect(self._scanned)
        j.signals.failed.connect(lambda m: self.info.setText(f"A beolvasás nem sikerült: {m}"))
        QThreadPool.globalInstance().start(j)
        if self.program and vendorscan.running(self.program):
            self.warn.setText("A program most fut. Zárd be mentés előtt, különben kilépéskor felülírhatja a módosításokat.")

    def _scanned(self, files):
        self.files = files
        name = os.path.basename(self.program or self.folder)
        if not files:
            self.info.setText(f"„{name}”: nem találtam módosítható beállítás-fájlt (JSON, INI, conf, YAML, XML). "
                              "A program valószínűleg zárt formátumban tárolja a beállításait – ezt csak a saját felületén "
                              "lehet állítani; a „Program megnyitása” gombbal indíthatod innen.")
            return
        ed = sum(1 for f in files if vendorscan.kind_of(f) in ("json", "ini"))
        self.info.setText(f"„{name}”: {len(files)} beállítás-fájl, ebből {ed} módosítható itt. Kattints egy értékre és írd át, "
                          "aztán „Módosítások mentése”.")
        self.combo.blockSignals(True)
        for f in files:
            self.combo.addItem(f"{'' if vendorscan.kind_of(f) in ('json', 'ini') else '[csak olvasható] '}{f}", f)
        self.combo.blockSignals(False)
        self._open_file(0)

    def _open_file(self, i):
        if self.changes and QMessageBox.question(self, "Nem mentett módosítás", "Eldobod a nem mentett módosításokat?") != QMessageBox.Yes:
            return
        self.path = self.combo.itemData(i)
        if not self.path:
            return
        self.changes = {}; self.err.setText(""); self.save_btn.setEnabled(False)
        try:
            kind, self.entries, note = vendorscan.load(self.path)
        except OSError as e:
            self.entries, kind, note = [], None, f"Nem olvasható: {e.strerror or e}"
        self.editable = kind in ("json", "ini")
        self.err.setText(note)
        self.rest_btn.setEnabled(os.path.exists(vendorscan.backup_path(self.path)))
        self._fill()

    def _fill(self):
        q = self.find.text().strip().lower()
        rows = [e for e in self.entries if not q or q in e[1].lower() or q in e[2].lower()]
        self.table.blockSignals(True); self.table.setRowCount(len(rows))
        for r, (eid, label, value) in enumerate(rows):
            k = QTableWidgetItem(label); k.setFlags(Qt.ItemIsEnabled); k.setToolTip(label)
            v = QTableWidgetItem(self.changes.get(eid, value)); v.setData(Qt.UserRole, eid)
            v.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | (Qt.ItemIsEditable if self.editable else Qt.NoItemFlags))
            self.table.setItem(r, 0, k); self.table.setItem(r, 1, v)
        self.table.blockSignals(False)

    def _edited(self, item):
        if item.column() != 1:
            return
        eid = item.data(Qt.UserRole)
        orig = next((e[2] for e in self.entries if e[0] == eid), None)
        if item.text() == orig:
            self.changes.pop(eid, None)
        else:
            self.changes[eid] = item.text()
        self.save_btn.setEnabled(bool(self.changes))

    def _save(self):
        try:
            vendorscan.save(self.path, self.changes)
        except ValueError as e:
            self.err.setText(f"Hibás érték: {e}"); return
        except PermissionError:
            self.err.setText("Nincs jogosultság a fájl írásához. Indítsd a Kheta Toolt rendszergazdaként, vagy módosítsd "
                             "a program saját felületén."); return
        except OSError as e:
            self.err.setText(f"Nem sikerült menteni: {e.strerror or e}"); return
        n = len(self.changes); self.changes = {}
        self._open_file(self.combo.currentIndex())
        self.err.setText(f"{n} módosítás elmentve (az eredeti mentése: {os.path.basename(vendorscan.backup_path(self.path))}).")
        self.err.setStyleSheet("color:#5ff0a8;")

    def _restore(self):
        if QMessageBox.question(self, "Visszaállítás", "Visszaállítod a fájl eredeti tartalmát (a Kheta Tool első módosítása "
                                "előtti állapotot)?") != QMessageBox.Yes:
            return
        try:
            vendorscan.restore(self.path)
        except OSError as e:
            self.err.setText(f"Nem sikerült: {e.strerror or e}"); return
        self.changes = {}; self._open_file(self.combo.currentIndex()); self.err.setText("Az eredeti tartalom visszaállítva.")

    def _open_in_editor(self):
        if self.path:
            QDesktopServices.openUrl(QUrl.fromLocalFile(self.path))

    def _open_folder(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(self.path) if self.path else self.folder))

    def _launch(self):
        err = open_target(self.program) if self.program else "Mappát adtál meg – programot nem lehet indítani."
        if err:
            self.err.setText(err)
