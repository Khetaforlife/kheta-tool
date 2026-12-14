"""Platform switch: Windows -> winsys_win, Linux -> winsys_linux. The chosen implementation replaces this module, so
`from .devices import winsys` gives the platform's module (same public functions on both)."""
import sys

from ..plat import IS_WIN

if IS_WIN:
    from . import winsys_win as _impl
else:
    from . import winsys_linux as _impl
sys.modules[__name__] = _impl
