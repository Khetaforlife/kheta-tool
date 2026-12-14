"""General Windows input settings that work with every keyboard and mouse (no vendor protocol needed).

All values are written with SPIF_UPDATEINIFILE | SPIF_SENDCHANGE, exactly like the Windows Settings app,
so they persist and apply to every program immediately.
"""
import ctypes
from ctypes import wintypes

_user32 = ctypes.windll.user32
_SPI = _user32.SystemParametersInfoW
_SPI.argtypes = [wintypes.UINT, wintypes.UINT, ctypes.c_void_p, wintypes.UINT]
_SPI.restype = wintypes.BOOL
_PERSIST = 0x01 | 0x02

SPI_GETMOUSE, SPI_SETMOUSE = 0x0003, 0x0004
SPI_GETKEYBOARDSPEED, SPI_SETKEYBOARDSPEED = 0x000A, 0x000B
SPI_GETKEYBOARDDELAY, SPI_SETKEYBOARDDELAY = 0x0016, 0x0017
SPI_GETWHEELSCROLLLINES, SPI_SETWHEELSCROLLLINES = 0x0068, 0x0069
SPI_GETMOUSESPEED, SPI_SETMOUSESPEED = 0x0070, 0x0071


class WinSysError(RuntimeError):
    pass


def _get_uint(action):
    v = wintypes.UINT()
    if not _SPI(action, 0, ctypes.byref(v), 0):
        raise WinSysError("A Windows beállítás nem olvasható.")
    return v.value


def _set(action, ui_param=0, pv=None):
    if not _SPI(action, ui_param, pv, _PERSIST):
        raise WinSysError("A Windows nem fogadta el a beállítást.")


# --- mouse -------------------------------------------------------------
def mouse_settings():
    acc = (ctypes.c_int * 3)()
    _SPI(SPI_GETMOUSE, 0, acc, 0)
    return {"speed": _get_uint(SPI_GETMOUSESPEED),            # 1..20 (Windows default 10)
            "precision": bool(acc[2]),                        # "Enhance pointer precision"
            "wheel": _get_uint(SPI_GETWHEELSCROLLLINES),      # lines per notch
            "double_click": _user32.GetDoubleClickTime(),     # ms
            "swap": bool(_user32.GetSystemMetrics(23))}       # SM_SWAPBUTTON


def set_mouse_speed(v):
    _set(SPI_SETMOUSESPEED, 0, ctypes.c_void_p(max(1, min(20, int(v)))))


def set_precision(on):
    acc = (ctypes.c_int * 3)(6, 10, 1) if on else (ctypes.c_int * 3)(0, 0, 0)  # Windows' own values
    _set(SPI_SETMOUSE, 0, acc)


def set_wheel_lines(n):
    _set(SPI_SETWHEELSCROLLLINES, max(1, min(100, int(n))), None)


def set_double_click(ms):
    if not _user32.SetDoubleClickTime(max(200, min(900, int(ms)))):
        raise WinSysError("A Windows nem fogadta el a dupla kattintás sebességét.")
    # store it like the Control Panel does so it survives a restart
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Mouse", 0, winreg.KEY_SET_VALUE) as k:
        winreg.SetValueEx(k, "DoubleClickSpeed", 0, winreg.REG_SZ, str(max(200, min(900, int(ms)))))


def set_swap_buttons(on):
    _user32.SwapMouseButton(bool(on))
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Mouse", 0, winreg.KEY_SET_VALUE) as k:
        winreg.SetValueEx(k, "SwapMouseButtons", 0, winreg.REG_SZ, "1" if on else "0")


# --- keyboard ----------------------------------------------------------
def keyboard_settings():
    return {"delay": _get_uint(SPI_GETKEYBOARDDELAY),   # 0..3 (250..1000 ms)
            "rate": _get_uint(SPI_GETKEYBOARDSPEED)}    # 0..31 (~2.5..30 characters/s)


def set_keyboard_delay(v):
    _set(SPI_SETKEYBOARDDELAY, max(0, min(3, int(v))), None)


def set_keyboard_rate(v):
    _set(SPI_SETKEYBOARDSPEED, max(0, min(31, int(v))), None)
