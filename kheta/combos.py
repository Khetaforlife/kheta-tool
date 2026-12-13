"""Unified lighting: one colour/effect for keyboard + mouse, and ready-made combos."""
from .devices import keyboard as kb

# unified effect -> (keyboard effect index, mouse mode id)
UNIFIED = {
    "steady": ("Állandó", kb.STEADY, "static"),
    "breathing": ("Lélegzés", 1, "breathing"),
    "rainbow": ("Szivárvány", 4, "rainbow"),
    "off": ("Kikapcsolva", kb.STEADY, "off"),
}


def unified(effect, color, brightness_pct=100, speed_pct=50):
    """Build keyboard + mouse configs from one colour/effect. brightness/speed are 0-100 %."""
    _, kb_effect, mouse_mode = UNIFIED[effect]
    kb_bri = 0 if effect == "off" else max(1, round(brightness_pct / 100 * kb.LEVEL_MAX))
    return {
        "keyboard": {"effect": kb_effect, "brightness": kb_bri, "speed": round(speed_pct / 100 * kb.LEVEL_MAX),
                     "color_index": kb.nearest_palette(color), "rgb": color},
        "mouse": {"mode": mouse_mode, "speed": round(speed_pct / 100 * 5), "brightness": round(brightness_pct / 100 * 7),
                  "direction": 0, "color": color},
    }


def _k(effect, rgb="#ffffff", color_index=None, brightness=4, speed=2):
    return {"effect": effect, "brightness": brightness, "speed": speed,
            "color_index": kb.nearest_palette(rgb) if color_index is None else color_index, "rgb": rgb}


def _m(mode, color="#ffffff", speed=2, brightness=7, direction=0):
    return {"mode": mode, "speed": speed, "brightness": brightness, "direction": direction, "color": color}


PRESETS = [
    {"name": "Neon lila", "keyboard": _k(kb.STEADY, "#7c5cff"), "mouse": _m("static", "#7c5cff")},
    {"name": "Kiber", "keyboard": _k(kb.STEADY, "#00e5ff"), "mouse": _m("breathing", "#ff00cc", speed=3)},
    {"name": "Tűz", "keyboard": _k(kb.STEADY, "#ff3c00"), "mouse": _m("breathing", "#ff7a00", speed=3)},
    {"name": "Óceán", "keyboard": _k(2, "#0000ff", speed=1), "mouse": _m("breathing", "#0050ff", speed=1)},
    {"name": "Mátrix", "keyboard": _k(kb.STEADY, "#00ff44"), "mouse": _m("static", "#00ff44")},
    {"name": "Szivárvány", "keyboard": _k(4, "#ffffff", color_index=kb.MULTICOLOR, speed=3), "mouse": _m("rainbow", speed=3)},
    {"name": "Hó", "keyboard": _k(kb.STEADY, "#ffffff", brightness=3), "mouse": _m("static", "#ffffff", brightness=5)},
    {"name": "Lopakodó", "keyboard": _k(kb.STEADY, "#000000", brightness=0), "mouse": _m("off")},
]


def preview_colors(combo):
    """Two colours (keyboard, mouse) to draw a combo card; 'multi' for rainbow-like effects."""
    k, m = combo["keyboard"], combo["mouse"]
    if k["brightness"] == 0:
        kc = "#202028"
    elif k["effect"] == kb.STEADY:
        kc = k["rgb"]
    elif k["effect"] in kb.PALETTE_EFFECTS and k["color_index"] < len(kb.PALETTE):
        kc = kb.PALETTE[k["color_index"]]
    else:
        kc = "multi"
    if m["mode"] == "off":
        mc = "#202028"
    elif m["mode"] in ("static", "breathing"):
        mc = m["color"]
    else:
        mc = "multi"
    return kc, mc
