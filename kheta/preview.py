"""Animated live previews of the devices: they simulate the lighting the device shows for a given config.

The painters (paint_keyboard / paint_mouse / paint_headset / paint_desk) draw into any rect, so the same code
renders the big page previews, the desk scene and the small combo tiles. One shared clock drives every visible
preview; hidden ones do not repaint, so the animations cost nothing when they are off-screen.
"""
import math
import random
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import (QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap, QRadialGradient)
from PySide6.QtWidgets import QWidget

from .devices import keyboard as kb
from .devices import mouse as ms

DARK = QColor(0, 0, 0)


# --------------------------------------------------------------------------- clock
class _Clock(QObject):
    tick = Signal(float)

    def __init__(self):
        super().__init__()
        self.t0 = time.perf_counter()
        self.timer = QTimer(self); self.timer.setInterval(33); self.timer.timeout.connect(self._tick)
        self.users = 0

    def _tick(self):
        self.tick.emit(time.perf_counter() - self.t0)

    def add(self):
        self.users += 1
        if not self.timer.isActive():
            self.timer.start()

    def remove(self):
        self.users = max(0, self.users - 1)
        if not self.users:
            self.timer.stop()


_clock = None


def clock():
    global _clock
    if _clock is None:
        _clock = _Clock()
    return _clock


class Animated(QWidget):
    """Base widget: repaints on the shared clock while visible. Subclasses implement draw(p, rect, t)."""

    def __init__(self):
        super().__init__()
        self.t = 0.0
        self._on = False

    CARD_BG = QColor("#15141d")  # #card background in app.STYLE

    def showEvent(self, e):
        super().showEvent(e)
        # inside a card: paint the card colour ourselves and tell Qt the widget is opaque, so a frame repaints only
        # this widget and not the window, page and card beneath it (that cost ~10 % CPU at 30 frames a second)
        w, self._bg = self.parentWidget(), None
        while w is not None and not self._bg:
            if w.objectName() == "card":
                self._bg = self.CARD_BG
            w = w.parentWidget()
        self.setAttribute(Qt.WA_OpaquePaintEvent, self._bg is not None)
        if not self._on:
            self._on = True; clock().add(); clock().tick.connect(self._tick)

    def hideEvent(self, e):
        super().hideEvent(e)
        if self._on:
            self._on = False; clock().tick.disconnect(self._tick); clock().remove()

    def _tick(self, t):
        win = self.window()
        if win.isMinimized():
            return
        if not win.isActiveWindow():  # another program (a game) is in front: ~5 frames a second is plenty
            self._skip = (getattr(self, "_skip", 0) + 1) % 4
            if self._skip:
                return
        self.t = t
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        if getattr(self, "_bg", None) is not None:
            p.fillRect(self.rect(), self._bg)
        p.setRenderHint(QPainter.Antialiasing)
        self.draw(p, QRectF(self.rect()), self.t)


# --------------------------------------------------------------------------- colour helpers
def hue(h, v=1.0):
    return QColor.fromHsvF(h % 1.0, 1.0, max(0.0, min(1.0, v)))


def scaled(c, f):
    f = max(0.0, min(1.0, f))
    return QColor(int(c.red() * f), int(c.green() * f), int(c.blue() * f))


def _noise(i, t, rate):
    """Deterministic per-key pseudo random 0..1 that changes `rate` times a second."""
    slot = int(t * rate + (i * 0.6180339) % 1.0)
    return random.Random(i * 7919 + slot * 104729).random(), (t * rate + (i * 0.6180339) % 1.0) % 1.0


# --------------------------------------------------------------------------- keyboard
def _kb_layout():
    """Full-size keyboard: list of (x, y, w, h) in key units (23 x 6.5)."""
    keys = []

    def row(y, items, x=0.0):
        for w in items:
            if w < 0:
                x += -w
            else:
                keys.append((x, y, w, 1.0)); x += w
    row(0, [1, -1, 1, 1, 1, 1, -0.5, 1, 1, 1, 1, -0.5, 1, 1, 1, 1, -0.5, 1, 1, 1])
    y = 1.5
    row(y, [1] * 13 + [2, -0.5, 1, 1, 1, -0.5, 1, 1, 1, 1])
    row(y + 1, [1.5] + [1] * 12 + [1.5, -0.5, 1, 1, 1, -0.5, 1, 1, 1])
    keys.append((21.75 - 0.25 + 0.5, y + 1, 1, 2))  # numpad +
    row(y + 2, [1.75] + [1] * 11 + [2.25, -4.0, 1, 1, 1])
    row(y + 3, [2.25] + [1] * 10 + [2.75, -1.5, 1, -1.5, 1, 1, 1])
    keys.append((21.75 - 0.25 + 0.5, y + 3, 1, 2))  # numpad enter
    row(y + 4, [1.25, 1.25, 1.25, 6.25, 1.25, 1.25, 1.25, 1.25, -0.5, 1, 1, 1, -0.5, 2, 1])
    return keys


KB_KEYS = _kb_layout()
KB_W, KB_H = 23.0, 6.5


def kb_base(cfg):
    """Base colour of the keyboard config, or None for multicolour."""
    e = cfg["effect"]
    if e == kb.STEADY:
        return QColor(cfg["rgb"])
    if e in kb.PALETTE_EFFECTS and cfg["color_index"] < len(kb.PALETTE):
        return QColor(kb.PALETTE[cfg["color_index"]])
    return None


def kb_key_color(cfg, i, x, y, t):
    """Colour of key i at normalised position (x, y) at time t for the keyboard config."""
    bri = cfg["brightness"] / kb.LEVEL_MAX
    if bri <= 0:
        return DARK
    e, sp = cfg["effect"], 0.25 + cfg["speed"] * 0.35
    base = kb_base(cfg)

    def col(h, v=1.0):  # palette colour or rainbow hue
        return scaled(base, v * bri) if base is not None else hue(h, v * bri)
    if e == kb.STEADY:
        return scaled(base, bri)
    if e == 1:  # breathing
        return col(t * 0.05, 0.12 + 0.88 * (0.5 - 0.5 * math.cos(t * sp * 2)))
    if e == 0 or e == 13:  # prismo / neon: whole board colour cycle
        return hue(t * sp * 0.12, bri) if base is None or e == 0 else col(0, 0.6 + 0.4 * math.sin(t * sp * 2))
    if e in (2, 5, 7, 11, 18, 4):
        dx, dy = {2: (1, 0), 5: (-1, 0), 7: (0, 1), 11: (0.7, 0.7), 18: (-0.7, 0.7), 4: (1, 0)}[e]
        ph = x * dx + y * dy * 0.3 - t * sp * 0.35
        if base is not None:
            return col(0, 0.15 + 0.85 * (0.5 + 0.5 * math.sin(ph * math.tau)))
        return hue(ph, bri)
    if e in (6, 9, 12):  # rotation / tornado
        ang = math.atan2((y - 0.5) * 0.35, x - 0.5) / math.tau
        d = math.hypot(x - 0.5, (y - 0.5) * 0.35)
        s = -1 if e == 9 else 1
        ph = ang * s - t * sp * 0.25 + (d * 2 if e == 12 else 0)
        return hue(ph, bri) if base is None else col(0, 0.15 + 0.85 * (0.5 + 0.5 * math.sin(ph * math.tau)))
    if e == 3:  # bloom
        d = math.hypot(x - 0.5, (y - 0.5) * 0.35)
        return hue(d * 1.5 - t * sp * 0.3, bri)
    if e in (8, 15):  # reactive: simulated typing
        r, ph = _noise(i, t, 0.35)
        v = max(0.0, 1 - ph * 3) if r < 0.25 else 0.0
        c = col(r * 3 + t * 0.02, v) if e == 8 or base is None else scaled(base, v * bri)
        return c
    if e == 14:  # stars
        r, ph = _noise(i, t, 0.6 * sp)
        v = math.sin(ph * math.pi) if r < 0.3 else 0.0
        return col(r * 5, v)
    if e == 10:  # snake along the rows
        pos = (y * 23 + x * 23) / 46
        head = (t * sp * 0.25) % 1.0
        d = (head - pos) % 1.0
        return col(pos + t * 0.05, max(0.0, 1 - d * 8))
    if e == 17:  # raindrops falling down the columns
        r = random.Random(int(x * 40) * 31).random()
        p_ = (t * sp * 0.4 + r) % 1.4
        v = max(0.0, 1 - abs(y - p_) * 3)
        return col(r + t * 0.03, v)
    return col(x + t * 0.1)


_caps_cache = {}


def _caps_layer(p, rect, ox, oy, s, pad, gap):
    """The keycaps never change: drawn once into a transparent image of the widget's size and reused every frame
    (halves the drawing work of the animated preview)."""
    dev = p.device()
    dpr = dev.devicePixelRatioF() if hasattr(dev, "devicePixelRatioF") else 1.0
    key = (round(ox, 2), round(oy, 2), round(s, 3), dpr, int(rect.right()) + 2, int(rect.bottom()) + 2)
    pm = _caps_cache.get(key)
    if pm is None:
        if len(_caps_cache) > 8:
            _caps_cache.clear()
        pm = QPixmap(int(key[4] * dpr), int(key[5] * dpr)); pm.setDevicePixelRatio(dpr); pm.fill(Qt.transparent)
        q = QPainter(pm); q.setRenderHint(QPainter.Antialiasing); q.setPen(Qt.NoPen)
        cap, topc = QColor("#1b1a21"), QColor("#25242d")
        for (x, y, kw, kh) in KB_KEYS:
            r = QRectF(ox + pad + x * s + gap, oy + pad + y * s + gap, kw * s - 2 * gap, kh * s - 2 * gap)
            q.setBrush(cap); q.drawRoundedRect(r, s * 0.13, s * 0.13)
            q.setBrush(topc); q.drawRoundedRect(r.adjusted(s * 0.08, s * 0.05, -s * 0.08, -s * 0.16), s * 0.1, s * 0.1)
        q.end()
        _caps_cache[key] = pm
    return pm


def paint_keyboard(p, rect, cfg, t, detail=True):
    """Draw a lit full-size keyboard fitted into rect."""
    s = min(rect.width() / (KB_W + 1.2), rect.height() / (KB_H + 1.2))
    w, h = (KB_W + 1.2) * s, (KB_H + 1.2) * s
    ox, oy = rect.center().x() - w / 2, rect.center().y() - h / 2
    body = QRectF(ox, oy, w, h)
    colors = [kb_key_color(cfg, i, (x + kw / 2) / KB_W, (y + kh / 2) / KB_H, t)
              for i, (x, y, kw, kh) in enumerate(KB_KEYS)]
    # ambient glow on the desk below the keyboard
    avg = QColor(sum(c.red() for c in colors) // len(colors), sum(c.green() for c in colors) // len(colors),
                 sum(c.blue() for c in colors) // len(colors))
    if detail:  # soft light spill on the desk around the keyboard
        g = QLinearGradient(body.topLeft(), body.bottomLeft())
        for edge in (body.adjusted(-s * 0.5, -s * 0.35, s * 0.5, s * 0.35), body.adjusted(-s * 0.25, -s * 0.18, s * 0.25, s * 0.18)):
            a = QColor(avg); a.setAlpha(40)
            p.setPen(Qt.NoPen); p.setBrush(a); p.drawRoundedRect(edge, s * 0.9, s * 0.9)
    bg = QLinearGradient(body.topLeft(), body.bottomLeft())
    bg.setColorAt(0, QColor("#24232b")); bg.setColorAt(1, QColor("#111015"))
    p.setPen(QPen(QColor("#33313d"), max(1.0, s * 0.06))); p.setBrush(bg)
    p.drawRoundedRect(body, s * 0.45, s * 0.45)
    pad = s * 0.6
    gap = s * 0.09
    if not detail:  # small thumbnails: plain tinted keys, no antialiasing (5x cheaper)
        p.setRenderHint(QPainter.Antialiasing, False)
        cap = QColor("#1b1a21")
        for (x, y, kw, kh), c in zip(KB_KEYS, colors):
            k = QColor((cap.red() + c.red() * 2) // 3, (cap.green() + c.green() * 2) // 3, (cap.blue() + c.blue() * 2) // 3)
            p.fillRect(QRectF(ox + pad + x * s + gap, oy + pad + y * s + gap, kw * s - 2 * gap, kh * s - 2 * gap), k)
        p.setRenderHint(QPainter.Antialiasing, True)
        return
    lit_keys = []
    p.setPen(Qt.NoPen)
    for (x, y, kw, kh), c in zip(KB_KEYS, colors):
        if c.red() + c.green() + c.blue() > 12:  # backlight bleeding around the keycap
            r = QRectF(ox + pad + x * s + gap, oy + pad + y * s + gap, kw * s - 2 * gap, kh * s - 2 * gap)
            glow = QColor(c); glow.setAlpha(150); p.setBrush(glow)
            p.drawRoundedRect(r.adjusted(-gap * 0.9, -gap * 0.9, gap * 0.9, gap * 0.9), s * 0.18, s * 0.18)
            lit_keys.append((r, c))
    p.drawPixmap(0, 0, _caps_layer(p, rect, ox, oy, s, pad, gap))
    for r, c in lit_keys:  # light shining through the legend
        leg = QColor(c); leg.setAlpha(235); p.setBrush(leg)
        lw = min(r.width() * 0.32, s * 0.32)
        p.drawRoundedRect(QRectF(r.left() + s * 0.16, r.top() + s * 0.14, lw, s * 0.09), s * 0.04, s * 0.04)
    # three status LEDs
    for k in range(3):
        p.setBrush(QColor("#3a3946")); p.drawEllipse(QPointF(ox + w - pad - s * (2.6 - k * 0.9), oy + pad * 0.5), s * 0.07,
                                                      s * 0.07)


# --------------------------------------------------------------------------- mouse
def mouse_zone_color(cfg, s, t):
    """Colour of the mouse light at position s (0..1 along the strip; wheel=0.0)."""
    mode = cfg["mode"]
    if mode == "off":
        return DARK
    base = QColor(cfg["color"])
    bri = 0.25 + 0.75 * cfg["brightness"] / ms.BRIGHTNESS_MAX
    sp = 0.3 + cfg["speed"] * 0.35
    d = -1 if cfg.get("direction") else 1
    if mode == "static":
        return scaled(base, bri)
    if mode == "breathing":
        return scaled(base, 0.08 + 0.92 * (0.5 - 0.5 * math.cos(t * sp * 2)))
    if mode == "breathing-multi":
        k = int(t * sp * 2 / math.tau)
        return hue(k * 0.17, 0.08 + 0.92 * (0.5 - 0.5 * math.cos(t * sp * 2)))
    if mode == "rainbow":
        return hue(s * d - t * sp * 0.2)
    if mode == "spectrum":
        return hue(t * sp * 0.1)
    if mode == "fill":
        f = (t * sp * 0.25) % 2.0
        k = int(t * sp * 0.125)
        on = s < f if f <= 1 else s >= f - 1
        return hue(k * 0.23, bri if on else 0.0)
    if mode == "loop":
        head = (t * sp * 0.3 * d) % 1.0
        dist = min((s - head) % 1.0, (head - s) % 1.0)
        return hue(t * 0.05, bri * max(0.0, 1 - dist * 6))
    if mode == "enraptured":
        return hue(math.floor(t * sp * 3) * 0.29, 1.0 if (t * sp * 3) % 1 < 0.6 else 0.15)
    if mode == "flicker":
        r = random.Random(int(t * 12 * sp)).random()
        return hue(t * 0.07, 0.2 + 0.8 * r)
    if mode == "ripple":
        return hue(t * 0.05, 0.2 + 0.8 * (0.5 + 0.5 * math.sin((s * d * 3 - t * sp) * math.tau / 2)))
    if mode == "startrek":
        return QColor("#ff1a1a") if (t * 2 + s) % 1 < 0.5 else QColor("#1a3cff")
    return scaled(base, bri)


def _mouse_path(r):
    """Top-down outline of the mouse fitted to rect r."""
    w, h = r.width(), r.height()
    x, y = r.left(), r.top()
    path = QPainterPath()
    path.moveTo(x + w * 0.5, y)
    path.cubicTo(x + w * 0.92, y, x + w, y + h * 0.22, x + w, y + h * 0.45)
    path.cubicTo(x + w, y + h * 0.78, x + w * 0.86, y + h, x + w * 0.5, y + h)
    path.cubicTo(x + w * 0.14, y + h, x, y + h * 0.78, x, y + h * 0.45)
    path.cubicTo(x, y + h * 0.22, x + w * 0.08, y, x + w * 0.5, y)
    return path


def paint_mouse(p, rect, cfg, t, detail=True):
    h = min(rect.height(), rect.width() * 1.75)
    w = h / 1.75
    r = QRectF(rect.center().x() - w / 2, rect.center().y() - h / 2, w, h)
    path = _mouse_path(r)
    n = 36 if detail else 12
    pts = [path.pointAtPercent(i / n) for i in range(n + 1)]
    cols = [mouse_zone_color(cfg, i / n, t) for i in range(n)]
    pen_w = max(1.5, w * 0.035)
    # light strip around the bottom edge: soft glow = a few wide translucent strokes, then the strip itself.
    # When the whole strip has one colour (most modes) the outline is stroked in one go: far cheaper.
    uniform = all(c == cols[0] for c in cols)
    passes = ((w * 0.30, 28), (w * 0.17, 45), (w * 0.08, 90)) if detail else ((w * 0.2, 45),)
    for width, alpha in passes + ((pen_w, 255),):
        if uniform:
            c = QColor(cols[0]) if cols[0].red() + cols[0].green() + cols[0].blue() >= 10 else None
            if c is None and alpha < 255:
                continue
            c = c or QColor("#2a2933"); c.setAlpha(alpha)
            p.setPen(QPen(c, width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)); p.setBrush(Qt.NoBrush); p.drawPath(path)
            continue
        for i, c in enumerate(cols):
            lit = c.red() + c.green() + c.blue() >= 10
            if not lit and alpha < 255:
                continue
            c = QColor(c) if lit else QColor("#2a2933"); c.setAlpha(alpha)
            p.setPen(QPen(c, width, Qt.SolidLine, Qt.FlatCap if alpha < 255 else Qt.RoundCap))
            p.drawLine(pts[i], pts[i + 1])
    inner = _mouse_path(r.adjusted(w * 0.05, h * 0.03, -w * 0.05, -h * 0.03))
    body = QLinearGradient(r.topLeft(), r.bottomRight())
    body.setColorAt(0, QColor("#2b2a33")); body.setColorAt(1, QColor("#121117"))
    p.setPen(Qt.NoPen); p.setBrush(body); p.drawPath(inner)
    # button split and side buttons
    p.setPen(QPen(QColor("#0b0b0f"), max(1.0, w * 0.015)))
    p.drawLine(QPointF(r.center().x(), r.top() + h * 0.04), QPointF(r.center().x(), r.top() + h * 0.36))
    p.drawLine(QPointF(r.left() + w * 0.08, r.top() + h * 0.38), QPointF(r.right() - w * 0.08, r.top() + h * 0.38))
    # scroll wheel
    wc = mouse_zone_color(cfg, 0.0, t)
    wheel = QRectF(r.center().x() - w * 0.07, r.top() + h * 0.1, w * 0.14, h * 0.18)
    if wc.red() + wc.green() + wc.blue() >= 10:
        g = QRadialGradient(wheel.center(), w * 0.2)
        a = QColor(wc); a.setAlpha(150); g.setColorAt(0, a); a.setAlpha(0); g.setColorAt(1, a)
        p.setPen(Qt.NoPen); p.setBrush(g); p.drawEllipse(wheel.center(), w * 0.2, w * 0.2)
    p.setPen(QPen(wc if wc.red() + wc.green() + wc.blue() >= 10 else QColor("#2a2933"), max(1.0, w * 0.02)))
    p.setBrush(QColor("#0e0e12")); p.drawRoundedRect(wheel, w * 0.06, w * 0.06)
    if detail:
        p.setPen(QPen(QColor("#2c2b35"), 1))
        for k in range(1, 6):
            yy = wheel.top() + wheel.height() * k / 6 + (t * 6) % (wheel.height() / 6) * 0
            p.drawLine(QPointF(wheel.left() + 3, yy), QPointF(wheel.right() - 3, yy))
    # DPI button
    p.setPen(Qt.NoPen); p.setBrush(QColor("#0d0d11"))
    p.drawRoundedRect(QRectF(r.center().x() - w * 0.05, r.top() + h * 0.31, w * 0.1, h * 0.04), 2, 2)


# --------------------------------------------------------------------------- headset
def headset_light(color, t):
    if color == "multi":
        return hue(t * 0.08)
    return QColor(color)


def paint_headset(p, rect, t, light="multi", mic=0.0, spk=0.0, mic_muted=False, detail=True):
    """Headset with lit ear cups; mic and speaker levels animate the sound waves."""
    s = min(rect.width() / 1.15, rect.height() / 1.1)
    cx, cy = rect.center().x(), rect.center().y() + s * 0.05
    lc = headset_light(light, t)
    band = QPainterPath()
    band.moveTo(cx - s * 0.36, cy + s * 0.02)
    band.cubicTo(cx - s * 0.40, cy - s * 0.52, cx + s * 0.40, cy - s * 0.52, cx + s * 0.36, cy + s * 0.02)
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(QColor("#2a2933"), s * 0.075, Qt.SolidLine, Qt.RoundCap)); p.drawPath(band)
    p.setPen(QPen(QColor("#3a3946"), s * 0.02, Qt.SolidLine, Qt.RoundCap)); p.drawPath(band)
    # speaker sound rings
    if detail and spk > 0.01:
        for side in (-1, 1):
            for k in range(3):
                ph = (t * 1.2 + k / 3) % 1.0
                a = int(160 * (1 - ph) * min(1.0, spk ** 0.5 * 2))
                c = QColor(lc); c.setAlpha(a)
                p.setPen(QPen(c, s * 0.012)); p.setBrush(Qt.NoBrush)
                rr = s * (0.16 + ph * 0.18)
                p.drawArc(QRectF(cx + side * s * 0.40 - rr, cy + s * 0.12 - rr, rr * 2, rr * 2),
                          (130 if side < 0 else -50) * 16, 100 * 16)
    for side in (-1, 1):
        ex = cx + side * s * 0.36
        cup = QRectF(ex - s * 0.12, cy - s * 0.06, s * 0.24, s * 0.36)
        g = QRadialGradient(cup.center(), s * 0.30)
        a = QColor(lc); a.setAlpha(110); g.setColorAt(0, a); a.setAlpha(0); g.setColorAt(1, a)
        p.setPen(Qt.NoPen); p.setBrush(g); p.drawEllipse(cup.center(), s * 0.30, s * 0.32)
        body = QLinearGradient(cup.topLeft(), cup.bottomRight())
        body.setColorAt(0, QColor("#2d2c36")); body.setColorAt(1, QColor("#121117"))
        p.setBrush(body); p.setPen(QPen(QColor("#3b3a47"), 1)); p.drawRoundedRect(cup, s * 0.1, s * 0.1)
        ring = cup.adjusted(s * 0.035, s * 0.05, -s * 0.035, -s * 0.05)
        p.setPen(QPen(lc, s * 0.022)); p.setBrush(Qt.NoBrush); p.drawRoundedRect(ring, s * 0.07, s * 0.07)
        p.setPen(Qt.NoPen); p.setBrush(QColor("#17161c")); p.drawRoundedRect(ring.adjusted(s * 0.03, s * 0.03, -s * 0.03, -s * 0.03),
                                                                           s * 0.05, s * 0.05)
    # microphone boom on the left cup
    boom = QPainterPath()
    bx, by = cx - s * 0.40, cy + s * 0.22
    tip = QPointF(cx - s * 0.12, cy + s * 0.46)
    boom.moveTo(bx, by); boom.quadTo(cx - s * 0.38, cy + s * 0.46, tip.x(), tip.y())
    p.setPen(QPen(QColor("#2a2933"), s * 0.03, Qt.SolidLine, Qt.RoundCap)); p.setBrush(Qt.NoBrush); p.drawPath(boom)
    mc = QColor("#ff4d6d") if mic_muted else QColor("#3ddc84")
    p.setPen(Qt.NoPen); p.setBrush(QColor("#1d1c24")); p.drawEllipse(tip, s * 0.035, s * 0.035)
    lvl = 0.0 if mic_muted else min(1.0, mic ** 0.5 * 1.6)
    if lvl > 0.04:
        for k in range(3):
            rr = s * (0.05 + k * 0.035)
            c = QColor(mc); c.setAlpha(int(220 * lvl * (1 - k / 3)))
            p.setPen(QPen(c, s * 0.012)); p.drawArc(QRectF(tip.x() - rr, tip.y() - rr, rr * 2, rr * 2), -50 * 16, 100 * 16)
    if mic_muted:
        p.setPen(QPen(mc, s * 0.014)); p.drawLine(QPointF(tip.x() - s * 0.05, tip.y() - s * 0.05), QPointF(tip.x() + s * 0.05, tip.y() + s * 0.05))


# --------------------------------------------------------------------------- desk scene
def paint_desk(p, rect, kcfg, mcfg, t, light="multi", detail=True):
    """All three devices on a small desk."""
    r = rect
    desk = QRectF(r.left(), r.top() + r.height() * 0.30, r.width(), r.height() * 0.70)
    g = QLinearGradient(desk.topLeft(), desk.bottomLeft())
    g.setColorAt(0, QColor("#1a1822")); g.setColorAt(1, QColor("#0f0e14"))
    p.setPen(Qt.NoPen); p.setBrush(g); p.drawRoundedRect(desk, 10, 10)
    if detail:  # desk mat
        mat = desk.adjusted(desk.width() * 0.04, desk.height() * 0.12, -desk.width() * 0.04, -desk.height() * 0.12)
        p.setBrush(QColor("#121118")); p.drawRoundedRect(mat, 8, 8)
    kw = r.width() * 0.58
    paint_keyboard(p, QRectF(r.left() + r.width() * 0.05, desk.top() + desk.height() * 0.2, kw, desk.height() * 0.62),
                   kcfg, t, detail)
    paint_mouse(p, QRectF(r.left() + r.width() * 0.68, desk.top() + desk.height() * 0.22, r.width() * 0.09,
                          desk.height() * 0.58), mcfg, t, detail)
    paint_headset(p, QRectF(r.left() + r.width() * 0.79, r.top(), r.width() * 0.2, r.height() * 0.62), t, light,
                  detail=detail)


# --------------------------------------------------------------------------- widgets
class KeyboardView(Animated):
    def __init__(self, cfg_fn):
        super().__init__(); self.cfg_fn = cfg_fn; self.setMinimumHeight(180)

    def draw(self, p, r, t):
        paint_keyboard(p, r.adjusted(10, 8, -10, -8), self.cfg_fn(), t)


class MouseView(Animated):
    def __init__(self, cfg_fn):
        super().__init__(); self.cfg_fn = cfg_fn; self.setMinimumSize(150, 230)

    def draw(self, p, r, t):
        paint_mouse(p, r.adjusted(20, 16, -20, -16), self.cfg_fn(), t)


class HeadsetView(Animated):
    def __init__(self, state_fn):
        super().__init__(); self.state_fn = state_fn; self.setMinimumSize(220, 200)

    def draw(self, p, r, t):
        st = self.state_fn()
        paint_headset(p, r.adjusted(8, 8, -8, -8), t, **st)


class DeskView(Animated):
    def __init__(self, cfg_fn):
        super().__init__(); self.cfg_fn = cfg_fn; self.setMinimumHeight(200)

    def draw(self, p, r, t):
        k, m, light = self.cfg_fn()
        paint_desk(p, r.adjusted(4, 4, -4, -4), k, m, t, light)
