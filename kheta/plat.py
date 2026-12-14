"""Platform helpers: one place that knows whether we run on Windows or Linux, and where files live."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

IS_WIN = sys.platform == "win32"
IS_LINUX = sys.platform.startswith("linux")
APP_DIR_NAME = "Kheta Tool" if IS_WIN else "kheta-tool"


def config_dir():
    """Settings: %APPDATA%\\Kheta Tool on Windows, $XDG_CONFIG_HOME/kheta-tool (~/.config/kheta-tool) on Linux."""
    if IS_WIN:
        return Path(os.environ.get("APPDATA", Path.home())) / APP_DIR_NAME
    return Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / APP_DIR_NAME


def data_dir():
    """Downloaded add-ons: %LOCALAPPDATA%\\Kheta Tool on Windows, $XDG_DATA_HOME/kheta-tool on Linux."""
    if IS_WIN:
        return Path(os.environ.get("LOCALAPPDATA", Path.home())) / APP_DIR_NAME
    return Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / APP_DIR_NAME


def which(name):
    return shutil.which(name)


def run(args, timeout=10, **kw):
    """Runs a command without a console window, never raises. Returns (returncode, stdout) - (-1, "") when it
    cannot be started or times out."""
    flags = {"creationflags": 0x08000000} if IS_WIN else {}
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout, errors="replace", **flags, **kw)
        return p.returncode, p.stdout
    except (OSError, subprocess.SubprocessError):
        return -1, ""


def session_type():
    """'x11', 'wayland' or '' (Windows / unknown)."""
    if not IS_LINUX:
        return ""
    t = (os.environ.get("XDG_SESSION_TYPE") or "").lower()
    if t in ("x11", "wayland"):
        return t
    return "wayland" if os.environ.get("WAYLAND_DISPLAY") else ("x11" if os.environ.get("DISPLAY") else "")


def desktop():
    """Lower-case desktop environment name(s), e.g. 'gnome', 'kde', 'x-cinnamon', 'xfce'."""
    return (os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("DESKTOP_SESSION") or "").lower()


def distro():
    """(id, pretty name) from /etc/os-release, e.g. ('arch', 'Arch Linux')."""
    info = {}
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8", errors="replace").splitlines():
            k, _, v = line.partition("=")
            info[k] = v.strip().strip('"')
    except OSError:
        pass
    return info.get("ID", ""), info.get("PRETTY_NAME", "Linux")


def distro_family():
    """'arch', 'debian' or '' - by ID / ID_LIKE."""
    info = {}
    try:
        for line in Path("/etc/os-release").read_text(encoding="utf-8", errors="replace").splitlines():
            k, _, v = line.partition("=")
            info[k] = v.strip().strip('"')
    except OSError:
        return ""
    ids = [info.get("ID", "")] + info.get("ID_LIKE", "").split()
    for i in ids:
        if i in ("arch", "manjaro", "endeavouros", "cachyos"):
            return "arch"
        if i in ("debian", "ubuntu", "linuxmint", "pop"):
            return "debian"
    return ""


# Interface font: Segoe UI on Windows; on Linux the first of these that is installed (Qt falls back by itself too)
UI_FONT = "Segoe UI" if IS_WIN else "Noto Sans"
UI_FONT_STACK = "'Segoe UI'" if IS_WIN else "'Noto Sans', 'Cantarell', 'DejaVu Sans', 'Ubuntu', sans-serif"

OS_NAME = "Windows" if IS_WIN else "Linux"


# --------------------------------------------------------------------------- Linux: start at login (XDG autostart)
def _autostart_file():
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(base, "autostart", "kheta-tool.desktop")


def autostart_enabled():
    return os.path.exists(_autostart_file())


def set_autostart(on):
    """Linux: ~/.config/autostart/kheta-tool.desktop (every desktop environment reads it)."""
    path = _autostart_file()
    if not on:
        try:
            os.remove(path)
        except OSError:
            pass
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write("[Desktop Entry]\nType=Application\nName=Kheta Tool\nComment=Peripheral controller\n"
                "Exec=kheta-tool --minimized\nIcon=kheta-tool\nTerminal=false\nX-GNOME-Autostart-enabled=true\n")


def trim_memory():
    """Gives free memory back to the OS (the working set shrinks to what is actually in use). Cheap, safe to call
    often; Windows: SetProcessWorkingSetSize(-1, -1), Linux: malloc_trim."""
    try:
        if IS_WIN:
            import ctypes
            k = ctypes.windll.kernel32
            k.GetCurrentProcess.restype = ctypes.c_void_p
            k.SetProcessWorkingSetSize(ctypes.c_void_p(k.GetCurrentProcess()), ctypes.c_size_t(-1), ctypes.c_size_t(-1))
        else:
            import ctypes
            ctypes.CDLL("libc.so.6").malloc_trim(0)
    except Exception:  # noqa: BLE001 - an optimisation only
        pass
