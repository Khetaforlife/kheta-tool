"""Platform switch: Windows -> headset_win, Linux -> headset_linux. The chosen implementation replaces this module, so
`from .devices import headset` gives the platform's module (same public functions on both)."""
import sys

from ..plat import IS_WIN

if IS_WIN:
    from . import headset_win as _impl
else:
    from . import headset_linux as _impl
sys.modules[__name__] = _impl
