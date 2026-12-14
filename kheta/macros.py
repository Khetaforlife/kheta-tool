"""Platform switch: Windows -> macros_win (low-level hooks + SendInput), Linux -> macros_linux (evdev + uinput)."""
import sys

from .plat import IS_WIN

if IS_WIN:
    from . import macros_win as _impl
else:
    from . import macros_linux as _impl
sys.modules[__name__] = _impl
