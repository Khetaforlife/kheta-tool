"""Linux (X11, via xrandr): resolution, refresh rate, rotation, main monitor, placement, extend/clone and a software
night filter (gamma / brightness). Wayland sessions without XWayland xrandr and DDC/CI are not covered here.
Same public functions as display_win; features that do not exist return None / False and are listed missing in FEATURES."""
import re
import shutil
import subprocess

IS_SUPPORTED = shutil.which("xrandr") is not None
FEATURES = {"mode", "orient", "filter", "topology", "primary", "place", "identify"} if IS_SUPPORTED else set()
ORIENT_NAMES = {0: "Fekvő", 1: "Álló", 2: "Fekvő, fordított", 3: "Álló, fordított"}
DPI_LIST = ()
GPU_OPTIONS = {}
_ROT = {0: "normal", 1: "left", 2: "inverted", 3: "right"}
_ROT_BACK = {v: k for k, v in _ROT.items()}


def _x(*args):
    try:
        r = subprocess.run(["xrandr", *args], capture_output=True, text=True, timeout=10)
        return r.returncode == 0, r.stdout
    except (OSError, subprocess.SubprocessError):
        return False, ""


def monitors():
    ok, txt = _x("--query")
    out, cur = [], None
    for line in txt.splitlines():
        m = re.match(r"^(\S+) connected( primary)? (?:(\d+)x(\d+)\+(\d+)\+(\d+))?\s*(normal|left|right|inverted)?", line)
        if m:
            cur = {"dev": m.group(1), "primary": bool(m.group(2)), "x": int(m.group(5) or 0), "y": int(m.group(6) or 0),
                   "cur": {}, "modes": [], "name": m.group(1), "label": m.group(1), "maker": "", "model": "",
                   "inch": None, "serial": "", "year": None, "tech": m.group(1).split("-")[0], "hdr": None,
                   "bits_color": None, "scale": None, "sdr": None, "active": bool(m.group(3)),
                   "rot": _ROT_BACK.get(m.group(7) or "normal", 0)}
            out.append(cur)
            continue
        if re.match(r"^\S+ disconnected", line):
            cur = None
            continue
        mm = re.match(r"^\s+(\d+)x(\d+)i?\s+(.*)$", line)
        if cur and mm:
            w, h = int(mm.group(1)), int(mm.group(2))
            for tok in re.findall(r"(\d+\.\d+)([*+ ]{0,2})", mm.group(3)):
                hz = round(float(tok[0]))
                cur["modes"].append((w, h, hz))
                if "*" in tok[1]:
                    cur["cur"] = {"w": w, "h": h, "hz": hz, "bits": 32, "orient": cur["rot"]}
    for d in out:
        d["modes"] = sorted(set(d["modes"]), reverse=True)
    return [d for d in out if d["active"]]


def topology():
    ms = monitors()
    if len(ms) <= 1:
        return "single"
    return "clone" if len({(m["x"], m["y"]) for m in ms}) == 1 else "extend"


def set_mode(dev, w=None, h=None, hz=None, orient=None):
    args = ["--output", dev]
    if w and h:
        args += ["--mode", f"{w}x{h}"]
    if hz:
        args += ["--rate", str(hz)]
    if orient is not None:
        args += ["--rotate", _ROT[orient]]
    ok, _ = _x(*args)
    return ok, "" if ok else "Az xrandr elutasította."


def set_primary(dev):
    return _x("--output", dev, "--primary")[0]


def place(dev, side, ref):
    flag = {"right": "--right-of", "left": "--left-of", "above": "--above", "below": "--below"}[side]
    return _x("--output", dev, flag, ref["dev"])[0]


def set_topology(kind):
    ms = monitors()
    if len(ms) < 2 or kind not in ("extend", "clone", "internal", "external"):
        return False
    a, b = ms[0]["dev"], ms[1]["dev"]
    if kind == "clone":
        return _x("--output", b, "--same-as", a)[0]
    if kind == "extend":
        return _x("--output", b, "--right-of", a)[0]
    keep, drop = (a, b) if kind == "internal" else (b, a)
    return _x("--output", drop, "--off", "--output", keep, "--auto")[0]


def set_color_filter(dev, kelvin=6500, gamma=1.0, dim=1.0):
    t = max(0.0, min(1.0, (kelvin - 1900) / 4600.0))
    r, g, b = 1.0, 0.55 + 0.45 * t, 0.25 + 0.75 * t
    return _x("--output", dev, "--gamma", f"{r / gamma:.3f}:{g / gamma:.3f}:{b / gamma:.3f}", "--brightness",
              f"{dim:.2f}")[0]


def controls(dev):
    return {}


def set_control(dev, name, value, laptop=False):
    return False


def gpu_option(name):
    return None


def set_gpu_option(name, on):
    return False


def text_scale():
    return None


def cleartype():
    return None


def color_profiles():
    return []
