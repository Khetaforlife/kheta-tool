"""General pointer and typing settings on Linux that work with every keyboard and mouse (no vendor protocol).

The desktop owns these settings, so they are written where the desktop reads them:
  * GNOME, Budgie, Cinnamon, Pantheon, COSMIC ... (GSettings `...desktop.peripherals`)  - pointer speed, acceleration,
    left-handed, double-click time, key repeat delay / rate;
  * any X11 session without those schemas: key repeat through `xset r rate`.
Where a setting does not exist (mouse wheel lines, KDE and Xfce pointer settings) the value is None / the call raises
WinSysError with an explanation, and the page hides or explains the control. The names and the scales (speed 1..20,
repeat delay 0..3, repeat rate 0..31) match winsys_win, so the pages are shared.
"""
import re

from .. import plat


class WinSysError(RuntimeError):
    pass


_SCHEMAS = ("org.gnome.desktop.peripherals", "org.cinnamon.desktop.peripherals")
_found = {}
DELAYS_MS = [250, 500, 750, 1000]


def _schema_base():
    if "base" not in _found:
        _found["base"] = None
        rc, out = plat.run(["gsettings", "list-schemas"], timeout=6)
        if rc == 0:
            have = set(out.split())
            for b in _SCHEMAS:
                if f"{b}.mouse" in have and f"{b}.keyboard" in have:
                    _found["base"] = b
                    break
    return _found["base"]


def _get(schema, key):
    rc, out = plat.run(["gsettings", "get", schema, key], timeout=6)
    if rc != 0:
        raise WinSysError("A beállítás nem olvasható (gsettings).")
    out = out.strip()
    if out.startswith("uint32 "):
        out = out[7:]
    return out


def _set(schema, key, value):
    rc, _ = plat.run(["gsettings", "set", schema, key, str(value)], timeout=6)
    if rc != 0:
        raise WinSysError("Az asztali környezet nem fogadta el a beállítást.")


def _need_gs():
    b = _schema_base()
    if not b:
        raise WinSysError("Ez az asztali környezet nem GNOME-kompatibilis (GSettings): állítsd a rendszerbeállításokban "
                          "(KDE: Rendszerbeállítások → Egér / Billentyűzet).")
    return b


# --- mouse -------------------------------------------------------------
def mouse_settings():
    s = _need_gs() + ".mouse"
    speed = float(_get(s, "speed"))                       # -1.0 .. 1.0
    return {"speed": max(1, min(20, round(speed * 9.5 + 10.5))),
            "precision": _get(s, "accel-profile").strip("'") != "flat",
            "wheel": None,                                # the desktop has no "lines per notch" setting
            "double_click": int(_get(s, "double-click")),
            "swap": _get(s, "left-handed") == "true"}


def set_mouse_speed(v):
    _set(_need_gs() + ".mouse", "speed", round((max(1, min(20, int(v))) - 10.5) / 9.5, 3))


def set_precision(on):
    _set(_need_gs() + ".mouse", "accel-profile", "adaptive" if on else "flat")


def set_wheel_lines(_n):
    raise WinSysError("A görgetés soronkénti beállítása Linuxon nem létezik.")


def set_double_click(ms):
    _set(_need_gs() + ".mouse", "double-click", max(200, min(900, int(ms))))


def set_swap_buttons(on):
    _set(_need_gs() + ".mouse", "left-handed", "true" if on else "false")


# --- keyboard ----------------------------------------------------------
def _xset_rate():
    """(delay ms, rate per second) from `xset q`, or None."""
    rc, out = plat.run(["xset", "q"], timeout=4)
    m = re.search(r"auto repeat delay:\s*(\d+)\s+repeat rate:\s*(\d+)", out or "")
    return (int(m.group(1)), int(m.group(2))) if rc == 0 and m else None


def keyboard_settings():
    b = _schema_base()
    if b:
        k = b + ".keyboard"
        delay = int(_get(k, "delay"))
        interval = max(1, int(_get(k, "repeat-interval")))
        cps = 1000.0 / interval
    else:
        xr = _xset_rate()
        if not xr:
            raise WinSysError("A billentyű-ismétlés itt nem olvasható (nincs GSettings, nincs X11 xset).")
        delay, cps = xr[0], float(xr[1])
    d_idx = min(range(4), key=lambda i: abs(DELAYS_MS[i] - delay))
    return {"delay": d_idx, "rate": max(0, min(31, round((cps - 2.5) * 31 / 27.5)))}


def _cps(rate):
    return 2.5 + max(0, min(31, int(rate))) * 27.5 / 31


def set_keyboard_delay(v):
    ms = DELAYS_MS[max(0, min(3, int(v)))]
    if _schema_base():
        _set(_schema_base() + ".keyboard", "delay", ms)
    else:
        xr = _xset_rate() or (500, 30)
        _xset(ms, xr[1])


def set_keyboard_rate(v):
    cps = _cps(v)
    if _schema_base():
        _set(_schema_base() + ".keyboard", "repeat-interval", max(1, round(1000 / cps)))
    else:
        xr = _xset_rate() or (500, 30)
        _xset(xr[0], round(cps))


def _xset(delay, rate):
    rc, _ = plat.run(["xset", "r", "rate", str(delay), str(rate)], timeout=4)
    if rc != 0:
        raise WinSysError("Az X11 nem fogadta el a billentyű-ismétlést (xset).")
