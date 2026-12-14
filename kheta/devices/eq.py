"""Platform switch: Windows -> eq_win, Linux -> eq_linux. The chosen implementation replaces this module, so
`from .devices import eq` gives the platform's module (same public functions on both)."""
import sys

from ..plat import IS_WIN

if IS_WIN:
    from . import eq_win as _impl
else:
    from . import eq_linux as _impl
sys.modules[__name__] = _impl
