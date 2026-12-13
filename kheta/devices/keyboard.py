"""Genesis Thor 303 (USB 331A:5019 / 331A:500D) lighting control.

Protocol recovered from the official Genesis Thor 303 software (Config.exe v1.1):
  * Commands: 8-byte feature report, report ID 0x0A, vendor collection usage page 0xFF00 / usage 0x02.
  * Apply effect sequence:  0A 0F  ->  0A 0A mode brightness speed color   (verified: 0..4, 0 = off / slowest)
                            ->  (Steady: 0A 0B 00 04 R G B)  ->  0A 03 01
  * Per-key colour:         0A 0C 00 key R G B   (key = row * 23 + column)
"""
import time

import hid

VID = 0x331A
PIDS = (0x5019, 0x500D)
REPORT_CMD = 0x0A

# Effect list in the order of the official software (mode byte = index).
EFFECTS = [
    "Prismo", "Lélegzés", "Hullám balról jobbra", "Virágzás", "Szivárvány",
    "Hullám 2", "Forgás (óramutató)", "Hullám 3", "Reakció", "Forgás (ellentétes)",
    "Kígyó", "Hullám 4", "Tornádó", "Neon", "Csillagok",
    "Egyszínű reakció", "Állandó szín", "Esőcseppek", "Hullám 5",
]
STEADY = 16
# Effects where the official software passes the palette colour (others always get 7 = multicolour).
PALETTE_EFFECTS = {1, 2, 7, 10, 11, 12, 13, 14, 15, 16, 17}
PALETTE = ["#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ff00ff", "#00ffff", "#ffffff"]
MULTICOLOR = 7
LEVEL_MAX = 4  # brightness / speed steps 0..4


def nearest_palette(hex_color):
    """Index of the built-in palette colour closest to an arbitrary colour (for effects without RGB)."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))

    def dist(p):
        pr, pg, pb = (int(p[1:][i:i + 2], 16) for i in (0, 2, 4))
        return (pr - r) ** 2 + (pg - g) ** 2 + (pb - b) ** 2
    return min(range(len(PALETTE)), key=lambda i: dist(PALETTE[i]))


class KeyboardError(RuntimeError):
    pass


IDS = {(VID, p) for p in PIDS}
PROBE = (0xFF00, 0x02)  # vendor command collection this protocol needs
TARGET = None  # (vid, pid) chosen by the scanner (also manually added compatible keyboards); None = built-in ids


def find():
    for vid, pid in ([TARGET] if TARGET else sorted(IDS)):
        for d in hid.enumerate(vid, pid):
            if (d["usage_page"], d["usage"]) == PROBE:
                return d
    return None


def is_connected():
    return find() is not None


def _send(h, *payload):
    buf = bytes([REPORT_CMD, *payload])
    buf = buf + bytes(8 - len(buf))
    if h.send_feature_report(buf) < 0:
        raise KeyboardError("A billentyűzet nem fogadta a parancsot.")


def apply_effect(effect, brightness=LEVEL_MAX, speed=2, color_index=MULTICOLOR, rgb=(255, 255, 255)):
    info = find()
    if not info:
        raise KeyboardError("Nem találom a támogatott billentyűzetet.")
    if not 0 <= effect < len(EFFECTS):
        raise KeyboardError(f"Ismeretlen effekt: {effect}")
    brightness = max(0, min(LEVEL_MAX, int(brightness)))
    speed = max(0, min(LEVEL_MAX, int(speed)))
    color = color_index if effect in PALETTE_EFFECTS else MULTICOLOR
    h = hid.device()
    h.open_path(info["path"])
    try:
        _send(h, 0x0F)
        time.sleep(0.2)
        _send(h, 0x0A, effect, brightness, speed, color)
        time.sleep(0.2)
        if effect == STEADY:
            # The keyboard ignores the brightness byte in Steady mode (verified on hardware),
            # so brightness is applied by scaling the colour itself.
            scale = brightness / LEVEL_MAX
            r, g, b = (round(c * scale) for c in rgb)
            _send(h, 0x0B, 0x00, 0x04, r, g, b)
            time.sleep(0.2)
        _send(h, 0x03, 0x01)
        time.sleep(0.02)
    finally:
        h.close()
