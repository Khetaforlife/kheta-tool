"""Renders the README preview images (docs/screenshots/*.png) from the real UI, offscreen, with an empty config so
no personal data ends up in them.  Run:  py tools/make_screenshots.py   (from the project folder; needs PySide6)."""
import os
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "screenshots")
os.makedirs(OUT, exist_ok=True)
tmp = tempfile.mkdtemp(prefix="kheta_shots_")
os.environ["APPDATA"] = os.environ["XDG_CONFIG_HOME"] = os.environ["XDG_DATA_HOME"] = tmp
if sys.platform != "win32" and not os.environ.get("DISPLAY"):
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")   # headless Linux; Windows renders with its own fonts
sys.path.insert(0, ROOT)

from PySide6.QtCore import QEventLoop, QTimer  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from kheta import app as A, pages3, responsive  # noqa: E402

A.MainWindow.apply_saved = lambda self: None          # never touch real devices
pages3.StripPage.apply_saved = lambda self: None
qa = QApplication(sys.argv); qa.setStyleSheet(A.STYLE); responsive.install(qa)
w = A.MainWindow(); w.resize(1180, 780); w.show()


def wait(ms):
    loop = QEventLoop(); QTimer.singleShot(ms, loop.quit); loop.exec()


t0 = time.time()
while getattr(w, "_first_scan", False) and time.time() - t0 < 15:
    wait(50)
if hasattr(w, "speed"):
    w.speed.refresh_net = lambda: None                # no network lookups (they would show the public IP)
pages = [("monitor", "monitor"), ("keyboard", "kb"), ("mouse", "ms"), ("headset", "hs"), ("rgb", "rgb"),
         ("strips", "strips"), ("macros", "mc"), ("system", "sysp"), ("speedtest", "speed")]
n = 0
for name, attr in pages:
    pg = getattr(w, attr, None)
    if pg is None:
        continue
    n += 1
    w.go_page(pg); wait(3500 if attr == "sysp" else 900)
    w.grab().save(os.path.join(OUT, f"{n:02d}-{name}.png")); print("ok", name)
w.close()
