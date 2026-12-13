"""ISY IGM-4000 (Instant chip, USB 30FA:1040) lighting and DPI control.

Protocol after open-isy4500-customizer (MIT, Copyright (c) 2026 Buho Corps Systems),
which documents the same chip (ISY IGM 4500, 30FA:1040):
  * 8-byte feature reports, report ID 0x07, vendor collection usage page 0xFF01.
  * Lighting lives in RAM (lost on unplug); DPI is stored in the mouse's config memory.
"""
import time

import hid

VID = 0x30FA
PID = 0x1040
RID = 0x07
LEVELS = 6
SPEED_MAX = 5
BRIGHTNESS_MAX = 7
DPI_BLOCK = 0x10
STATE_BLOCK = 0x18
DPI_CODES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
DPI_VALUES = [c * 200 for c in DPI_CODES]

# id, name, value, uses colour, speed, brightness, direction
MODES = [
    ("static", "Állandó", 0x0A, True, False, True, False),
    ("breathing", "Lélegzés", 0x08, True, True, False, False),
    ("breathing-multi", "Lélegzés (többszínű)", 0x09, False, True, False, False),
    ("rainbow", "Szivárvány hullám", 0x07, False, True, False, True),
    ("spectrum", "Színciklus", 0x06, False, True, False, False),
    ("fill", "Feltöltés", 0x03, False, True, True, True),
    ("loop", "Körbefutás", 0x04, False, True, True, True),
    ("enraptured", "Extázis", 0xBB, False, True, False, False),
    ("flicker", "Villódzás", 0xB8, False, True, False, False),
    ("ripple", "Hullámzás", 0xBA, False, True, False, True),
    ("startrek", "Star Trek", 0xB9, False, False, False, False),
    ("off", "Kikapcsolva", 0x0A, False, False, False, False),
]
MODE_IDS = [m[0] for m in MODES]


class MouseError(RuntimeError):
    pass


IDS = {(VID, PID)}
PROBE = (0xFF01, None)  # vendor collection (any usage) carrying feature report 0x07
TARGET = None  # (vid, pid) chosen by the scanner (also manually added compatible mice); None = built-in ids


def find():
    for vid, pid in ([TARGET] if TARGET else sorted(IDS)):
        for d in hid.enumerate(vid, pid):
            if d["usage_page"] == PROBE[0]:
                return d
    return None


def is_connected():
    return find() is not None


class _Conn:
    def __enter__(self):
        info = find()
        if not info:
            raise MouseError("Nem találom a támogatott egeret.")
        self.h = hid.device()
        self.h.open_path(info["path"])
        return self

    def __exit__(self, *exc):
        self.h.close()

    def send(self, pkt):
        pkt = list(pkt) + [0] * (8 - len(pkt))
        if self.h.send_feature_report(bytes(pkt)) < 0:
            raise MouseError("Az egér nem fogadta a parancsot.")

    def get(self):
        return self.h.get_feature_report(RID, 8)

    # --- config memory -------------------------------------------------
    def read_block(self, addr, n=8):
        out = []
        for i in range(n):
            self.send([RID, 0x18, 0x05, i, addr & 0xFF, addr >> 8, 0, n - 1])
            time.sleep(0.002)
            out.append(self.get()[1])
        self.send([RID, 0x18, 0, 0, 0, 0, 0, 0])
        time.sleep(0.002)
        return out

    def write_block(self, addr, data):
        if addr not in (DPI_BLOCK, STATE_BLOCK):
            raise MouseError("Csak a DPI és az aktív szint blokk írható.")
        n = len(data)
        for i, b in enumerate(data):
            self.send([RID, 0x18, 0x03, i, addr & 0xFF, addr >> 8, b, n - 1])
        time.sleep(0.004)
        self.send([RID, 0x18, 0x09, 0, addr & 0xFF, addr >> 8, 0, n - 1])
        time.sleep(0.002)
        self.send([RID, 0x18, 0, 0, addr & 0xFF, addr >> 8, 0, 0])
        time.sleep(0.002)

    def reload(self):
        self.send([RID, 0x18, 0x10, 0, 0, 0, 0, 0])
        time.sleep(0.005)
        self.send([RID, 0x18, 0, 0, 0, 0, 0, 0])
        time.sleep(0.05)


# --- lighting ----------------------------------------------------------
# LED zone mask: 0x0B lights only the bottom strip on the IGM-4000; 0x0F adds the wheel and the ISY logo
# (verified on hardware).
LED_MASK = 0x0F


def _mode_packet(value, speed, brightness, direction):
    return [RID, 0x13, 0xFF, ((value << 4) & 0xFF) | (speed & 0xF), ((direction & 1) << 4) | LED_MASK,
            0xF - (brightness & 0xF), value & 0xF0, 0x00]


def _color_packet(level, hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (0xF - (int(h[i:i + 2], 16) >> 4) for i in (0, 2, 4))
    return [RID, 0x14, ((level * 2) << 4) | g, (r << 4) | b, 0, 0, 0, 0]


def _lighting_packets(mode_id, speed, brightness, direction, colors):
    m = MODES[MODE_IDS.index(mode_id)]
    _, _, value, use_color, use_speed, use_bri, use_dir = m
    if mode_id == "off":
        return [_mode_packet(value, 0, 0, 0)] + [_color_packet(i, "#000000") for i in range(LEVELS)]
    pkts = [_mode_packet(value,
                         max(0, min(SPEED_MAX, speed)) if use_speed else 0,
                         max(0, min(BRIGHTNESS_MAX, brightness)) if use_bri else 0,
                         max(0, min(1, direction)) if use_dir else 0)]
    if use_color:
        pkts += [_color_packet(i, colors[i]) for i in range(LEVELS)]
    return pkts


def apply_lighting(mode_id="static", speed=2, brightness=BRIGHTNESS_MAX, direction=0, color="#22e3ff"):
    """One colour for the whole mouse: it is written to every DPI level so it never changes with DPI."""
    colors = [color] * LEVELS
    with _Conn() as c:
        for p in _lighting_packets(mode_id, speed, brightness, direction, colors):
            c.send(p)


# --- DPI ---------------------------------------------------------------
def _decode_dpi(block):
    lo = [block[5] >> 4, block[5] & 15, block[6] >> 4, block[6] & 15, block[7] >> 4, block[7] & 15]
    return [l | (((block[3] >> i) & 1) << 4) for i, l in enumerate(lo)]


def _encode_dpi(block, codes):
    for c in codes:
        if c not in DPI_CODES:
            raise MouseError(f"Érvénytelen DPI kód: {c}")
    b = list(block)
    bits = 0
    for i, c in enumerate(codes):
        bits |= ((c >> 4) & 1) << i
    b[3] = (block[3] & 0xC0) | bits
    b[5] = ((codes[0] & 15) << 4) | (codes[1] & 15)
    b[6] = ((codes[2] & 15) << 4) | (codes[3] & 15)
    b[7] = ((codes[4] & 15) << 4) | (codes[5] & 15)
    return b


def read_dpi():
    """Returns (dpi values per level, active level 0-5, enabled-level mask)."""
    with _Conn() as c:
        dpi = c.read_block(DPI_BLOCK)
        state = c.read_block(STATE_BLOCK)
    return [code * 200 for code in _decode_dpi(dpi)], state[0] & 7, state[1] & 0x3F


def write_dpi(values, active=None):
    """Store DPI values (and optionally the active level) with read-back verification."""
    codes = [max(DPI_CODES, key=lambda c: -abs(c * 200 - v)) for v in values]
    with _Conn() as c:
        before = c.read_block(DPI_BLOCK)
        after = _encode_dpi(before, codes)
        if after != before:
            c.write_block(DPI_BLOCK, after)
            check = c.read_block(DPI_BLOCK)
            if check != after:
                c.write_block(DPI_BLOCK, before)
                raise MouseError("Az egér nem mentette el jól a DPI-t, visszaállítottam az előzőt.")
        if active is not None:
            sb = c.read_block(STATE_BLOCK)
            if not (sb[1] >> active) & 1:
                raise MouseError(f"A(z) {active + 1}. DPI szint ki van kapcsolva az egérben.")
            sa = list(sb)
            sa[0] = (sb[0] & 0xF8) | active
            if sa != sb:
                c.write_block(STATE_BLOCK, sa)
                if c.read_block(STATE_BLOCK) != sa:
                    c.write_block(STATE_BLOCK, sb)
                    raise MouseError("Az egér nem mentette el az aktív szintet, visszaállítottam.")
        c.reload()  # reload clears RAM lighting: caller must re-apply lighting
    return [code * 200 for code in codes]
