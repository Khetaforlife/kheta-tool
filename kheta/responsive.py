"""Responsive layout: every page fits any window width, down to a phone-sized window.

How it works (no per-page code needed):
  * Every horizontal row (QHBoxLayout) may flip to a vertical stack when its children no longer fit side by side,
    and flips back when there is room again. Rows are measured against the width the page really has (the scroll
    area's viewport), nested rows and cards included, so a page never needs a horizontal scroll bar.
  * Long labels word-wrap (set once, when a label is first shown).
  * Margins shrink on narrow windows (compact mode).
Same code on Windows and Linux.
"""
from PySide6.QtCore import QEvent, QObject, QTimer, Qt
from PySide6.QtWidgets import QBoxLayout, QComboBox, QFrame, QGridLayout, QLabel, QLayout, QPushButton, QScrollArea, QWidget

NARROW = 620      # px of page width: below this the margins shrink
_dir = {}         # id(layout) -> original direction (a layout is only ever flipped between these two)
_grid = {}        # id(layout) -> (original column count, [(item, row, col, rowspan, colspan)])


def _is_row(lay):
    return isinstance(lay, QBoxLayout) and _dir.setdefault(id(lay), lay.direction()) == QBoxLayout.LeftToRight


def _min_w(item):
    """Smallest width this item can take if every row below it flips when needed."""
    w = item.widget()
    if w is not None:
        if w.isHidden():
            return 0
        lay = w.layout()
        if lay is not None and not isinstance(w, QScrollArea):
            m = lay.contentsMargins()
            return max(_min_layout(lay) + m.left() + m.right(), w.minimumWidth())
        if w.minimumWidth() > 0:           # explicit minimum: Qt uses it instead of the size hint
            return w.minimumWidth()
        return w.minimumSizeHint().width()
    lay = item.layout()
    if lay is not None:
        m = lay.contentsMargins()
        return _min_layout(lay) + m.left() + m.right()
    return 0   # spacer


def _min_layout(lay):
    items = [lay.itemAt(i) for i in range(lay.count())]
    if isinstance(lay, QBoxLayout):
        ws = [_min_w(it) for it in items]
        if _is_row(lay) or lay.direction() == QBoxLayout.LeftToRight:
            return max(ws, default=0)           # can flip to a stack: widest child
        return max(ws, default=0)
    if isinstance(lay, QGridLayout) and _grid_info(lay):
        return max((_min_w(it) for it in items), default=0)   # can drop to one column
    return lay.minimumSize().width()            # label / value tables: as Qt measures it


def _grid_info(lay):
    """(columns, entries) of a grid whose cells are blocks (cards, buttons, ...) that may re-flow; None for the
    label / value tables, which stay as they are."""
    got = _grid.get(id(lay))
    if got is None or got[2] != lay.count():   # first look, or the page rebuilt the grid
        lay.__dict__.pop('_kheta_cols', None)
        entries = []
        for i in range(lay.count()):
            r, c, rs, cs = lay.getItemPosition(i)
            entries.append((lay.itemAt(i), r, c, rs, cs))
        blocks = [e for e in entries if not (e[0].widget() is not None and isinstance(e[0].widget(), QLabel))]
        ok = lay.columnCount() >= 2 and len(blocks) * 2 > len(entries) and len(entries) >= 2
        got = (lay.columnCount(), entries if ok else None, lay.count(), lay.columnCount())
        _grid[id(lay)] = got
    return got[1] and (got[0], got[1])


def _grid_flow(lay, avail):
    info = _grid_info(lay)
    if not info:
        return False
    cols, entries = info
    colw = max((_min_w(e[0]) for e in entries), default=0)
    sp = lay.horizontalSpacing() if lay.horizontalSpacing() >= 0 else 6
    fit = max(1, min(cols, int((avail + sp) // (colw + sp)))) if colw else cols
    if getattr(lay, "_kheta_cols", cols) == fit:
        return True
    for _ in range(lay.count()):
        lay.takeAt(0)
    if fit == cols:
        for it, r, c, rs, cs in entries:
            lay.addItem(it, r, c, rs, cs)
    else:
        pos = 0
        for it, r, c, rs, cs in sorted(entries, key=lambda e: (e[1], e[2])):
            span = min(cs, fit)
            if pos % fit + span > fit:
                pos += fit - pos % fit
            lay.addItem(it, pos // fit, pos % fit, 1, span)
            pos += span
    lay._kheta_cols = fit
    return True


def _apply(lay, avail, narrow):
    """Decide the direction of `lay` and its descendants for `avail` pixels of width."""
    m = lay.contentsMargins()
    avail -= m.left() + m.right()
    items = [lay.itemAt(i) for i in range(lay.count())]
    if isinstance(lay, QBoxLayout) and _is_row(lay):
        mins = [_min_w(it) for it in items]
        shown = [it for it in items if (it.widget() is None or not it.widget().isHidden())
                 and (it.widget() is not None or it.layout() is not None)]
        need = sum(_min_w(it) for it in shown) + lay.spacing() * max(0, len(shown) - 1)
        # a row of one thing or only spacers never needs to flip
        if lay.direction() == QBoxLayout.LeftToRight:
            lay._kheta_hmin = lay.minimumSize().width()      # the real width of the row laid out horizontally
        hmin = getattr(lay, "_kheta_hmin", 0)                # (remembered, so a flipped row does not flip back and forth)
        horizontal = (need <= avail and hmin <= avail + m.left() + m.right()) or len(shown) < 2
        want = QBoxLayout.LeftToRight if horizontal else QBoxLayout.TopToBottom
        if lay.direction() != want:
            lay.setDirection(want)
        share = (avail - need) / max(1, len(shown)) if horizontal else 0
        for it, mn in zip(items, mins):
            sub = (mn + share) if horizontal else avail
            _child(it, max(sub, 0), narrow)
    else:
        if isinstance(lay, QGridLayout) and _grid_flow(lay, avail):
            items = [lay.itemAt(i) for i in range(lay.count())]
            cols = max(1, getattr(lay, "_kheta_cols", lay.columnCount()))
            for it in items:
                _child(it, avail / cols, narrow)
            return
        for it in items:
            _child(it, avail, narrow)


def _child(it, avail, narrow):
    w = it.widget()
    if w is not None:
        _squeeze(w, narrow)
        lay = w.layout()
        if lay is not None and not isinstance(w, QScrollArea):
            _margins(w, lay, narrow)
            _apply(lay, avail, narrow)
        return
    lay = it.layout()
    if lay is not None:
        _apply(lay, avail, narrow)


def _squeeze(w, narrow):
    """Labels that reserve a wide column (to line values up on wide windows) give that up on narrow ones."""
    if isinstance(w, QLabel) and w.minimumWidth() != w.maximumWidth():
        base = w.property("kheta_minw")
        if base is None and w.minimumWidth() > 120:
            base = w.minimumWidth(); w.setProperty("kheta_minw", base)
        if base:
            w.setMinimumWidth(0 if narrow else base)


def _margins(w, lay, narrow):
    if w.objectName() == "card":
        lay.setContentsMargins(*((12, 12, 12, 14) if narrow else (20, 16, 20, 18)))


def reflow(page, width):
    """Lay `page` out for a viewport `width`."""
    narrow = width < NARROW
    lay = page.layout()
    if lay is None:
        return
    lay.setContentsMargins(*((12, 14, 12, 12) if narrow else (34, 26, 34, 20)))
    _apply(lay, width, narrow)
    page.updateGeometry()


class _Wrap(QObject):
    """Application-wide: wraps long labels when they are first shown."""

    def eventFilter(self, obj, ev):
        if ev.type() == QEvent.Polish and isinstance(obj, QLabel):
            if obj.pixmap() is None or obj.pixmap().isNull():
                if obj.minimumWidth() != obj.maximumWidth() and obj.objectName() not in ("pill", "brand", "brandSub"):
                    obj.setWordWrap(True)
        elif ev.type() == QEvent.Polish and isinstance(obj, QPushButton):
            if obj.objectName() != "nav" and obj.minimumWidth() == 0 and obj.maximumWidth() > 1000:
                obj.setMinimumWidth(min(obj.sizeHint().width(), 200))   # long captions may be clipped, never overflow
        elif ev.type() == QEvent.Polish and isinstance(obj, QComboBox):
            obj.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
            obj.setMinimumContentsLength(8)
        return False


class Responsive(QObject):
    """Watches one scroll area + page and re-flows the page when the viewport width changes or content changes."""

    def __init__(self, scroll, page):
        super().__init__(scroll)
        self.scroll, self.page = scroll, page
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(40)
        self._timer.timeout.connect(self.run)
        self._busy = False
        scroll.viewport().installEventFilter(self)
        page.installEventFilter(self)

    def eventFilter(self, obj, ev):
        if ev.type() in (QEvent.Resize, QEvent.Show, QEvent.LayoutRequest) and not self._busy:
            self._timer.start()
        return False

    def run(self):
        self._busy = True
        try:
            reflow(self.page, self.scroll.viewport().width())
        finally:
            self._busy = False


def install(app):
    app._kheta_wrap = _Wrap(app)
    app.installEventFilter(app._kheta_wrap)


def attach(scroll, page):
    scroll._kheta_responsive = Responsive(scroll, page)
    scroll._kheta_responsive.run()
