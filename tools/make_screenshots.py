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
from PySide6.QtWidgets import QApplication, QLabel  # noqa: E402

import kheta_tool as A  # noqa: E402
pages3 = A  # noqa: E402

A.MainWindow.apply_saved = lambda self: None          # never touch real devices
pages3.StripPage.apply_saved = lambda self: None
qa = QApplication(sys.argv); A.set_look(); qa.setStyleSheet(A.theme_css(A.STYLE)); A.responsive_install(qa)
w = A.MainWindow(); w.resize(1180, 780); w.show()


def wait(ms):
    loop = QEventLoop(); QTimer.singleShot(ms, loop.quit); loop.exec()


t0 = time.time()
while getattr(w, "_first_scan", False) and time.time() - t0 < 15:
    wait(50)
if hasattr(w, "speed"):
    w.speed.refresh_net = lambda: None                # no network lookups (they would show the public IP)
pages = [("monitor", "monitor"), ("keyboard", "kb"), ("mouse", "ms"), ("headset", "hs"), ("rgb", "rgb"),
         ("strips", "strips"), ("macros", "mc"), ("system", "sysp"), ("speedtest", "speed"), ("combos", "sy"), ("controller", "pads")]
n = 0
for name, attr in pages:
    pg = getattr(w, attr, None)
    if pg is None:
        continue
    n += 1
    w.go_page(pg); wait(4500 if attr in ("sysp", "monitor") else 900)
    if attr == "speed":                                    # an invented result: no real line or provider in the picture
        for k, vals in (("down", (120, 310, 420, 470, 492, 500, 503)), ("up", (40, 130, 180, 196, 201, 200, 202))):
            for i, v in enumerate(vals):
                pg._show_sample(k, .1 * (i + 1), float(v))
        pg.graph.show()
        pg._show_finished({"ts": time.time(), "down": 503.0, "up": 202.0, "ping": 9.0, "ping_min": 8.0, "jitter": 1.2, "loss": 0.0,
                           "bloat": "A", "bloat_ms": 6.0, "loaded": 15.0, "dns": 11.0, "gw": 1.0, "bytes": 40e6, "kind": "Ethernet",
                           "adapter": "", "ssid": "", "server": "", "provider": "", "link": 1000}); wait(400)
    if attr == "pads":                                     # an invented controller: the picture is the same on every computer
        q = A.PadState(); q.id, q.name, q.type, q.vid, q.pid = 1, "DualSense Wireless Controller", 6, 0x054C, 0x0CE6
        q.serial = q.guid = ""; q.wireless, q.battery, q.power, q.xinput, q.known = True, 80, 1, False, True
        q.caps, q.labels, q.gyro, q.touch = {"rumble", "trigger_rumble", "rgb_led"}, ("cross", "circle", "square", "triangle"), True, True
        q.down, q.axes = frozenset({"south", "up"}), (0.6, -0.4, 0.0, 0.0, 0.0, 0.7)
        A.pad_engine.close(*list(A.pad_engine.needs)); A.pad_engine.pads = [q]; pg.refresh(); wait(900)
    if attr == "sy":                                       # the combos are further down
        c = next(x for x in A.combos_PRESETS if x["name"] == "Lagúna")      # one is in use: its frame shows (settings only)
        w.cfg["keyboard"], w.cfg["mouse"], w.cfg["combo"] = dict(c["keyboard"]), dict(c["mouse"]), c["name"]; pg.mark_chosen()
        sc = w.stack.currentWidget(); head = next(x for x in w.findChildren(QLabel) if x.text() == "Egy szín mindenen")
        sc.verticalScrollBar().setValue(head.mapTo(sc.widget(), head.rect().topLeft()).y() - 60); wait(400)
    w.grab().save(os.path.join(OUT, f"{n:02d}-{name}.png")); print("ok", name)
w.close()

# ---- keep the README grids (between the markers) in step with the images
ALT = {"macros": ("Makrók: gyors ötletek", "Macros: quick ideas"), "combos": ("Szinkron: kész kombók", "Sync: ready-made combos"),
       "keyboard": ("Billentyűzet: effektek élő előnézettel", "Keyboard: effects with a live preview"),
       "monitor": ("Monitor: felbontás, Hz, fényerő, HDR", "Monitor: resolution, Hz, brightness, HDR"),
       "system": ("Rendszer: hőmérséklet, terhelés, fogyasztás", "System: temperatures, load, power"),
       "speedtest": ("Speedtest: internetsebesség és hálózati adatok", "Speedtest: internet speed and network details"),
       "rgb": ("RGB eszközök", "RGB devices"),
       "controller": ("Kontroller: gombok, karok, rezgés, egér mód", "Controller: buttons, sticks, vibration, mouse mode"),
       "headset": ("Fejhallgató: hang, mikrofon, equalizer", "Headset: sound, microphone, equalizer")}
SHOW = ["monitor", "system", "controller", "combos", "macros", "keyboard", "speedtest", "headset"]
files = {f.split("-", 1)[1][:-4]: f for f in os.listdir(OUT) if f.endswith(".png")}
rd = os.path.join(ROOT, "README.md"); txt = open(rd, encoding="utf-8", newline="").read()
a, b = "<!-- screenshots:start -->", "<!-- screenshots:end -->"
pos = 0
for lang in (0, 1):
    imgs = "".join(f'  <img src="docs/screenshots/{files[n]}" width="49%" alt="{ALT[n][lang]}">\n' for n in SHOW if n in files)
    i = txt.index(a, pos); j = txt.index(b, i)
    new = a + '\n<p align="center">\n' + imgs + "</p>\n"
    txt = txt[:i] + new + txt[j:]; pos = i + len(new) + len(b)
open(rd, "w", encoding="utf-8", newline="").write(txt)
