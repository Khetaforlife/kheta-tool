"""Platform switch for the Monitor page: Windows -> display_win, Linux -> display_linux (same public functions)."""
import sys

from ..plat import IS_WIN

if IS_WIN:
    from . import display_win as _impl
else:
    from . import display_linux as _impl
sys.modules[__name__] = _impl
