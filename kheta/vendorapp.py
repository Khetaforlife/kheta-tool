"""Vendor software launcher: for a device Kheta Tool cannot fully control, the user can store its own vendor
program (path to an .exe / shortcut) or its download page (web link); a button then opens it from Kheta Tool.
Kheta Tool only opens what the user entered - it never downloads or runs anything by itself."""
import os

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QDialog, QFileDialog, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout

from . import plat, settings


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
        lay.addLayout(r)
        self.err = QLabel(""); self.err.setStyleSheet("color:#ff7b93;"); self.err.setWordWrap(True); lay.addWidget(self.err)
        btns = QHBoxLayout()
        if get(cfg, key):
            d = QPushButton("Törlés"); d.setObjectName("ghost"); d.clicked.connect(self._delete); btns.addWidget(d)
        btns.addStretch(1)
        c = QPushButton("Mégse"); c.setObjectName("ghost"); c.clicked.connect(self.reject); btns.addWidget(c)
        ok = QPushButton("Mentés"); ok.setObjectName("primary"); ok.setCursor(Qt.PointingHandCursor); ok.clicked.connect(self._save)
        btns.addWidget(ok); lay.addLayout(btns)

    def _browse(self):
        start = os.environ.get("ProgramFiles", "C:\\")
        p, _ = QFileDialog.getOpenFileName(self, "Gyári program kiválasztása", start, "Programok (*.exe *.lnk *.url)")
        if p:
            self.edit.setText(os.path.normpath(p))

    def _save(self):
        t = self.edit.text().strip().strip('"')
        err = check(t)
        if err:
            self.err.setText(err); return
        self.cfg.setdefault("vendor_apps", {})[self.key] = {"target": t}
        settings.save(self.cfg); self.accept()

    def _delete(self):
        self.cfg.get("vendor_apps", {}).pop(self.key, None)
        settings.save(self.cfg); self.accept()
