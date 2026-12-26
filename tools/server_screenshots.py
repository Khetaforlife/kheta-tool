"""Renders the SERVER.md pictures (docs/screenshots/server-*.png) from the real pages and the real terminal view, with
invented machines, so nothing about a real computer gets into them.  Run on Windows:  py tools/server_screenshots.py"""
import copy
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import kheta_server as ks  # noqa: E402

OUT = os.path.join(ROOT, "docs", "screenshots")
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
GB, now = 1024 ** 3, time.time()


def machine(name, os_name, cpu, ram, disks, temp, load, rx, tx, checks, services, days, alerts=()):
    return {
        "machine": {"name": name, "os": os_name, "kernel": "6.12", "arch": "x86_64", "uptime": days * 86400 + 15300, "users": [],
                    "product": ks.PRODUCT, "version": ks.__version__},
        "cpu": {"percent": cpu, "load": load, "cores": 8, "model": "8 magos processzor", "freq": 3600},
        "memory": {"percent": ram, "used": int(ram * .16 * GB), "total": 16 * GB, "swap_total": 4 * GB, "swap_used": 0, "swap_percent": 0.0},
        "disks": [{"mount": m, "percent": p, "used": int(t * p / 100) * GB, "total": t * GB, "inodes_percent": 5} for m, p, t in disks],
        "network": {"rx_rate": rx, "tx_rate": tx, "connections": 42, "errors": 0, "addresses": [{"address": "10.0.0.10"}]},
        "disk_io": {"read_rate": 1.2e6, "write_rate": 3.4e6},
        "sensors": {"temps": [{"name": "CPU Package", "value": temp}, {"name": "nvme Composite", "value": temp - 9}], "fans": [{"rpm": 980}, {"rpm": 1120}]},
        "gpus": [], "services": [{"name": n, "ok": ok, "state": "active" if ok else "failed"} for n, ok in services], "failed_units": [],
        "checks": checks, "docker": {"running": 6, "total": 7, "unhealthy": []}, "updates": {"count": 4, "security": 1}, "ports": [
            {"port": p, "process": n} for p, n in ((22, "sshd"), (80, "nginx"), (443, "nginx"), (5432, "postgres"))],
        "speedtest": {"state": "idle", "last": {"state": "ok", "time": now - 5400, "download": 912, "upload": 486, "ping": 8, "jitter": 1.4, "loss": 0}},
        "processes": {"count": 214, "cpu": [{"name": n, "cpu": c, "pid": p} for n, c, p in (("postgres", 9.4, 812), ("nginx", 3.1, 640), ("node", 2.2, 1204))],
                      "mem": [{"name": n, "rss": int(r * GB), "pid": p} for n, r, p in (("postgres", 2.1, 812), ("node", .9, 1204), ("nginx", .2, 640))]},
        "alerts": [{"message": a} for a in alerts]}


def check(name, target, ms, ok=True, error="", since=400000, uptime=99.98):
    return {"name": name, "target": target, "ok": ok, "ms": ms, "error": error, "since": now - since, "uptime": uptime}


CHECKS = [check("weboldal", "https://pelda.hu", 38), check("adatbazis", "10.0.0.12:5432", 2, uptime=100.0),
          check("levelezes", "10.0.0.14:993", None, False, "időtúllépés", 720, 97.4)]
FLEET = [machine("web1", "Debian 13", 23.0, 47.0, [("/", 58.0, 240), ("/srv", 71.0, 1000)], 54, [.82, .74, .69], 4.1e6, 1.3e6, CHECKS[:2],
                 [("nginx", True), ("postgresql", True)], 41),
         machine("tarolo", "Arch Linux", 8.0, 32.0, [("/", 34.0, 120), ("/adat", 91.0, 8000)], 43, [.21, .25, .22], 2.4e5, 8.8e6, [],
                 [("smbd", True)], 12, ("Lemez /adat: 91% (határ: 90%)",)),
         machine("mentes", "Debian 13", 61.0, 66.0, [("/", 45.0, 500)], 62, [3.4, 2.9, 2.1], 1.9e7, 2.2e5, [], [("borg", True)], 88)]
EVENTS = [{"time": now - 90000, "type": "raised", "message": "Elérhetőség: weboldal (HTTP 502)"},
          {"time": now - 89700, "type": "cleared", "message": "Elérhetőség: weboldal"},
          {"time": now - 720, "type": "raised", "message": "Elérhetőség: levelezes (időtúllépés)"}]


def shoot(page, name, w, h):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        p = os.path.join(t, "p.html")
        with open(p, "w", encoding="utf-8") as f:
            f.write(page)
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", f"--user-data-dir={t}/u", "--force-device-scale-factor=1.5",
                        f"--window-size={w},{h}", "--virtual-time-budget=3000", "--screenshot=" + os.path.join(OUT, name), "file:///" + p.replace("\\", "/")],
                       check=True, capture_output=True, timeout=60)


def with_data(page, data):
    """The page as it is, only the answer of the API and the key come from here."""
    js = ("<script>sessionStorage.setItem('k','pelda');window.fetch=async()=>({status:200,json:async()=>(" + json.dumps(data) + ")});"
          "Object.defineProperty(document,'hidden',{get:()=>false});</script>")
    return page.replace("<body>", "<body>" + js, 1)


COL = {"31": "#ff6b81", "32": "#4cc38a", "33": "#e5b454", "35": "#c9a2ff", "36": "#5fc9d8", "90": "#85858b", "2": "#85858b", "1": None}


def terminal(lines):
    out = []
    for ln in lines:
        style, txt = [], ""
        for part in re.split(r"(\x1b\[[0-9;]*m)", ln):
            m = re.fullmatch(r"\x1b\[([0-9;]*)m", part)
            if m:
                codes = [c for c in m.group(1).split(";") if c]
                if not codes or "0" in codes:
                    style = []
                else:
                    last = codes[2] if codes[:2] == ["38", "5"] else None
                    style += ["color:%s" % xterm(int(last))] if last else ["font-weight:700" if c == "1" else f"color:{COL.get(c) or bright(c)}" for c in codes]
            elif part:
                txt += f'<span style="{";".join(style)}">{html.escape(part)}</span>'
        out.append(txt)
    return ("<!doctype html><meta charset=utf-8><body style='margin:0;background:#0d0d0f;color:#ededed'>"
            "<pre style=\"margin:0;padding:22px 26px;font:15px/1.42 'Cascadia Mono',Consolas,monospace\">" + "\n".join(out) + "</pre>")


def bright(c):
    return COL.get(str(int(c) - 60)) or "#ededed" if c.isdigit() and int(c) >= 90 else "#ededed"


def xterm(n):
    if n >= 232:
        v = 8 + (n - 232) * 10; return f"rgb({v},{v},{v})"
    n -= 16; q = [0, 95, 135, 175, 215, 255]
    return f"rgb({q[n // 36]},{q[n // 6 % 6]},{q[n % 6]})" if n >= 0 else "#ededed"


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    ks.USE_COLOR = True
    rows = [{"name": s["machine"]["name"], "ok": True, "status": s} for s in FLEET]
    shoot(with_data(ks.DASHBOARD_HTML, rows), "server-fleet.png", 1140, 545)
    checks = {"machine": "web1", "checks": copy.deepcopy(CHECKS), "events": EVENTS}
    shoot(with_data(ks.STATUS_HTML, checks), "server-status.png", 760, 560)
    text = ks.render_summary(rows, 0, 110) + [""] + ks.render_machine(FLEET[0], 110)
    shoot(terminal(text), "server-terminal.png", 1000, 44 + 21 * len(text) + 22)
    print("OK", OUT)
