"""Vector-drawn logo and menu icons (no image files needed)."""
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

C1, C2 = QColor("#8b5cff"), QColor("#00d4ff")


def _hexagon(cx, cy, r):
    import math
    return QPolygonF([QPointF(cx + r * math.cos(math.radians(60 * i - 90)),
                              cy + r * math.sin(math.radians(60 * i - 90))) for i in range(6)])


def logo_pixmap(size=256):
    pm = QPixmap(size, size); pm.fill(Qt.transparent)
    s = size / 256.0
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    # squircle background with diagonal gradient
    g = QLinearGradient(0, 0, size, size); g.setColorAt(0, QColor("#1b1433")); g.setColorAt(1, QColor("#0b1a2b"))
    p.setPen(Qt.NoPen); p.setBrush(g)
    p.drawRoundedRect(QRectF(8 * s, 8 * s, 240 * s, 240 * s), 58 * s, 58 * s)
    # gradient hexagon ring
    ring = QLinearGradient(40 * s, 30 * s, 216 * s, 226 * s); ring.setColorAt(0, C1); ring.setColorAt(1, C2)
    pen = QPen(ring, 14 * s); pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen); p.setBrush(Qt.NoBrush)
    p.drawPolygon(_hexagon(128 * s, 128 * s, 86 * s))
    # stylised K: vertical bar + two angled strokes
    path = QPainterPath()
    path.moveTo(98 * s, 82 * s); path.lineTo(98 * s, 174 * s)
    path.moveTo(160 * s, 82 * s); path.lineTo(112 * s, 128 * s); path.lineTo(160 * s, 174 * s)
    kp = QPen(ring, 18 * s); kp.setCapStyle(Qt.RoundCap); kp.setJoinStyle(Qt.RoundJoin)
    p.setPen(kp); p.drawPath(path)
    p.end()
    return pm


def logo_icon():
    ic = QIcon()
    for sz in (16, 24, 32, 48, 64, 128, 256):
        ic.addPixmap(logo_pixmap(sz))
    return ic


def _canvas(size):
    pm = QPixmap(size, size); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    return pm, p


def nav_icon(kind, color="#cfcfe0", size=40):
    pm, p = _canvas(size)
    s = size / 24.0
    pen = QPen(QColor(color), 1.7 * s); pen.setCapStyle(Qt.RoundCap); pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen); p.setBrush(Qt.NoBrush)
    if kind == "keyboard":
        p.drawRoundedRect(QRectF(2.5 * s, 6 * s, 19 * s, 12 * s), 2.5 * s, 2.5 * s)
        for x in (6, 9, 12, 15, 18):
            p.drawPoint(QPointF(x * s, 10 * s))
        p.drawLine(QPointF(8 * s, 14.2 * s), QPointF(16 * s, 14.2 * s))
    elif kind == "mouse":
        p.drawRoundedRect(QRectF(6.5 * s, 3 * s, 11 * s, 18 * s), 5.5 * s, 5.5 * s)
        p.drawLine(QPointF(12 * s, 6.5 * s), QPointF(12 * s, 10 * s))
    elif kind == "headset":
        path = QPainterPath(); path.moveTo(4 * s, 15 * s); path.cubicTo(4 * s, 3 * s, 20 * s, 3 * s, 20 * s, 15 * s)
        p.drawPath(path)
        p.drawRoundedRect(QRectF(3 * s, 13 * s, 4 * s, 7 * s), 1.5 * s, 1.5 * s)
        p.drawRoundedRect(QRectF(17 * s, 13 * s, 4 * s, 7 * s), 1.5 * s, 1.5 * s)
    elif kind == "scan":  # magnifier over a chip: device scanner
        p.drawRoundedRect(QRectF(3 * s, 3 * s, 12 * s, 12 * s), 2.5 * s, 2.5 * s)
        for k in (6, 9, 12):
            p.drawLine(QPointF(k * s, 1 * s), QPointF(k * s, 3 * s)); p.drawLine(QPointF(1 * s, k * s), QPointF(3 * s, k * s))
        p.setPen(QPen(C2, 1.9 * s, Qt.SolidLine, Qt.RoundCap)); p.setBrush(QColor("#0d0d12"))
        p.drawEllipse(QPointF(15 * s, 15 * s), 4.3 * s, 4.3 * s)
        p.drawLine(QPointF(18.2 * s, 18.2 * s), QPointF(21.5 * s, 21.5 * s))
    elif kind == "sync":
        for (x, y, c) in ((9, 9.5, "#ff4d6d"), (15, 9.5, "#3dd6ff"), (12, 14.5, "#8b5cff")):
            p.setPen(QPen(QColor(c), 1.7 * s)); p.drawEllipse(QPointF(x * s, y * s), 5 * s, 5 * s)
    elif kind == "rgb":  # light bulb with colour rays: lighting of every brand
        p.drawEllipse(QPointF(12 * s, 10 * s), 5 * s, 5 * s)
        p.drawLine(QPointF(10 * s, 17 * s), QPointF(14 * s, 17 * s)); p.drawLine(QPointF(10.5 * s, 20 * s), QPointF(13.5 * s, 20 * s))
        for (x1, y1, x2, y2, c) in ((3, 10, 1, 10, "#ff4d6d"), (21, 10, 23, 10, "#3dd6ff"), (12, 1.5, 12, 0, "#ffd36b"),
                                    (5.5, 4, 4, 2.5, "#5ff0a8"), (18.5, 4, 20, 2.5, "#8b5cff")):
            p.setPen(QPen(QColor(c), 1.7 * s, Qt.SolidLine, Qt.RoundCap)); p.drawLine(QPointF(x1 * s, y1 * s), QPointF(x2 * s, y2 * s))
    elif kind == "strip":  # wavy LED strip with coloured dots
        path = QPainterPath(); path.moveTo(2 * s, 14 * s)
        path.cubicTo(7 * s, 4 * s, 11 * s, 22 * s, 16 * s, 12 * s); path.cubicTo(18 * s, 8 * s, 20 * s, 8 * s, 22 * s, 10 * s)
        p.drawPath(path)
        p.setPen(Qt.NoPen)
        for (x, y, c) in ((4.5, 10.2, "#ff4d6d"), (9.5, 13.2, "#ffd36b"), (13.6, 14.2, "#5ff0a8"), (18.5, 9.0, "#3dd6ff")):
            p.setBrush(QColor(c)); p.drawEllipse(QPointF(x * s, y * s), 1.6 * s, 1.6 * s)
    elif kind == "system":  # thermometer next to a chip: temperatures and hardware
        p.drawRoundedRect(QRectF(2.5 * s, 6 * s, 11 * s, 11 * s), 2 * s, 2 * s)
        for k in (5.5, 9.5):
            p.drawLine(QPointF(k * s, 3.5 * s), QPointF(k * s, 6 * s)); p.drawLine(QPointF(k * s, 17 * s), QPointF(k * s, 19.5 * s))
        p.drawRoundedRect(QRectF(16.5 * s, 2.5 * s, 4 * s, 13 * s), 2 * s, 2 * s)
        p.setPen(Qt.NoPen); p.setBrush(QColor("#ff4d6d"))
        p.drawEllipse(QPointF(18.5 * s, 18.5 * s), 3 * s, 3 * s); p.drawRect(QRectF(17.7 * s, 8 * s, 1.6 * s, 9 * s))
        p.setBrush(QColor("#3dd6ff")); p.drawRect(QRectF(5.5 * s, 9 * s, 5 * s, 5 * s))
    elif kind == "speed":  # speedometer: arc with a needle
        p.drawArc(QRectF(2.5 * s, 4.5 * s, 19 * s, 19 * s), 25 * 16, -205 * 16)
        p.setPen(QPen(C2, 1.9 * s, Qt.SolidLine, Qt.RoundCap)); p.drawLine(QPointF(12 * s, 14 * s), QPointF(17 * s, 8.5 * s))
        p.setPen(Qt.NoPen); p.setBrush(QColor("#8b5cff")); p.drawEllipse(QPointF(12 * s, 14 * s), 1.8 * s, 1.8 * s)
    elif kind == "monitor":  # screen on a stand
        p.drawRoundedRect(QRectF(3 * s, 4 * s, 18 * s, 12.5 * s), 2 * s, 2 * s)
        p.setPen(QPen(C2, 1.9 * s, Qt.SolidLine, Qt.RoundCap)); p.drawLine(QPointF(12 * s, 16.5 * s), QPointF(12 * s, 20 * s))
        p.drawLine(QPointF(8 * s, 20 * s), QPointF(16 * s, 20 * s))
    elif kind == "macro":  # key with a play arrow
        p.drawRoundedRect(QRectF(2.5 * s, 4 * s, 19 * s, 16 * s), 3 * s, 3 * s)
        path = QPainterPath(); path.moveTo(10 * s, 8.5 * s); path.lineTo(16 * s, 12 * s); path.lineTo(10 * s, 15.5 * s)
        path.closeSubpath(); p.setBrush(C2); p.setPen(Qt.NoPen); p.drawPath(path)
    p.end()
    return QIcon(pm)
