# Kheta Tool - peripheral controller and system monitor (developer: Khetaforlife, MIT licence).
# The whole program lives in this one file: shared basics first, then every part (devices, pages, windows) in
# dependency order, and the entry point (--selftest, --setup-input, --version, normal start) at the very end.
# Platform pairs (Windows / Linux) are the `if IS_WIN: ... else: ...` blocks.

class _Ns:
    # stands in for a former module when it was passed around as a value: attributes resolve to the merged names
    def __init__(self, mapping):
        self._m = mapping

    def __getattr__(self, n):
        try:
            return globals()[self._m[n]]
        except KeyError:
            raise AttributeError(n) from None

    def __setattr__(self, n, v):
        # writing a name that stands for a merged global (e.g. TARGET) must change that global, as it did on the module
        if n != "_m" and n in self._m:
            globals()[self._m[n]] = v
        else:
            object.__setattr__(self, n, v)


_ns_display = _Ns({'GPU_OPTIONS': 'display_GPU_OPTIONS', '_MAKERS': '_display_MAKERS', 'set_mode': 'display_set_mode', '_set_info': '_display_set_info', 'open_windows_page': 'display_open_windows_page', '_edid': '_display_edid', 'TGT_NAME': 'display_TGT_NAME', '_paths': '_display_paths', 'IS_SUPPORTED': 'display_IS_SUPPORTED', 'place': 'display_place', 'ADV_COLOR': 'display_ADV_COLOR', 'VCP': 'display_VCP', 'CDS_NORESET': 'display_CDS_NORESET', '_TECH': '_display_TECH', 'WINDOWS_PAGES': 'display_WINDOWS_PAGES', 'PATH': 'display_PATH', 'current_profile': 'display_current_profile', 'CDS_UPDATEREGISTRY': 'display_CDS_UPDATEREGISTRY', 'set_gpu_option': 'display_set_gpu_option', 'user32': 'display_user32', '_ROT_BACK': '_display_ROT_BACK', '_Phys': '_display_Phys', 'SET_ADV': 'display_SET_ADV', '_GPU_VAL': '_display_GPU_VAL', 'set_primary': 'display_set_primary', 'FEATURES': 'display_FEATURES', 'color_profiles': 'display_color_profiles', '_input_list': '_display_input_list', 'DPI_SET': 'display_DPI_SET', 'DPI_GET': 'display_DPI_GET', 'dxva2': 'display_dxva2', 'P': 'display_P', 'run_tool': 'display_run_tool', 'DM_FREQ': 'display_DM_FREQ', 'set_cleartype': 'display_set_cleartype', 'set_text_scale': 'display_set_text_scale', 'MODE_T': 'display_MODE_T', 'set_topology': 'display_set_topology', 'set_control': 'display_set_control', 'DM_POSITION': 'display_DM_POSITION', 'set_profile': 'display_set_profile', '_gdi_for_path': '_display_gdi_for_path', '_dm': '_display_dm', '_apply': '_display_apply', 'set_enabled': 'display_set_enabled', 'DM_H': 'display_DM_H', 'HDR': 'display_HDR', '_parse_edid': '_display_parse_edid', 'MONITORINFOEX': 'display_MONITORINFOEX', 'controls': 'display_controls', '_gpu_flags': '_display_gpu_flags', '_info': '_display_info', 'SDR_WHITE': 'display_SDR_WHITE', 'ORIENT_NAMES': 'display_ORIENT_NAMES', 'gpu_option': 'display_gpu_option', 'TOPO': 'display_TOPO', 'gdi32': 'display_gdi32', 'DISPLAY_DEVICE': 'display_DISPLAY_DEVICE', 'CDS_SET_PRIMARY': 'display_CDS_SET_PRIMARY', '_ROT': '_display_ROT', '_x': '_display_x', 'LUID': 'display_LUID', '_one': '_display_one', 'set_hdr': 'display_set_hdr', 'DM_W': 'display_DM_W', 'PHYS': 'display_PHYS', 'DEVMODE': 'display_DEVMODE', 'monitors': 'display_monitors', 'cleartype': 'display_cleartype', '_GPU': '_display_GPU', 'DISP_CHANGE_OK': 'display_DISP_CHANGE_OK', 'topology': 'display_topology', 'DPI_LIST': 'display_DPI_LIST', '_ICC_DIR': '_display_ICC_DIR', 'DM_BITS': 'display_DM_BITS', 'text_scale': 'display_text_scale', '_kelvin_rgb': '_display_kelvin_rgb', '_info_raw': '_display_info_raw', 'DM_ORIENT': 'display_DM_ORIENT', 'set_scale': 'display_set_scale', '_path_for': '_display_path_for', 'set_color_filter': 'display_set_color_filter', 'RECT': 'display_RECT', 'NO_WINDOW': 'display_NO_WINDOW', 'SRC_NAME': 'display_SRC_NAME', 'set_sdr_level': 'display_set_sdr_level', '_wmi_ps': '_display_wmi_ps', 'CDS_TEST': 'display_CDS_TEST', 'subprocess': 'subprocess', 'shutil': 'shutil', 're': 're', 'os': 'os', 'winreg': 'winreg', 'ctypes': 'ctypes', 'W': 'W', 'math': 'math'})
_ns_headset = _Ns({'_target': '_headset_target', '_peaks': '_headset_peaks', '_default': '_headset_default', '_devices': '_headset_devices', 'real_output': 'headset_real_output', 'HeadsetError': 'headset_HeadsetError', '_env': '_headset_env', 'current_ids': 'headset_current_ids', '_lock': '_headset_lock', 'hard_mute_for': 'headset_hard_mute_for', 'STATE_DISABLED': 'headset_STATE_DISABLED', '_set_visible': '_headset_set_visible', 'STATE_ACTIVE': 'headset_STATE_ACTIVE', '_Peak': '_headset_Peak', 'speaker_peak': 'headset_speaker_peak', 'MicMonitor': 'headset_MicMonitor', 'set_default': 'headset_set_default', 'mic_muted': 'headset_mic_muted', '_pactl': '_headset_pactl', '_json': '_headset_json', '_ensure_com': '_headset_ensure_com', 'get_state': 'headset_get_state', '_default_id': '_headset_default_id', '_device': '_headset_device', '_saved_vol': '_headset_saved_vol', '_activate': '_headset_activate', 'is_connected': 'headset_is_connected', '_vol': '_headset_vol', 'EQ_SINK': 'headset_EQ_SINK', '_IAudioCaptureClient': '_headset_IAudioCaptureClient', '_cfg': '_headset_cfg', 'set_volume': 'headset_set_volume', '_peak': '_headset_peak', '_peak_for': '_headset_peak_for', 'ROLES': 'headset_ROLES', 'IGNORES_MUTE': 'headset_IGNORES_MUTE', 'configure': 'headset_configure', '_endpoints': '_headset_endpoints', 'set_mute': 'headset_set_mute', 'mic_peak': 'headset_mic_peak', 'names': 'headset_names', 'list_devices': 'headset_list_devices', '_local': '_headset_local', '_gen': '_headset_gen', 'os': 'os', 'json': 'json', 'subprocess': 'subprocess', 'threading': 'threading', 'time': 'time', 'CLSCTX_ALL': 'CLSCTX_ALL', 'ctypes': 'ctypes', 'POINTER': 'POINTER', 'comtypes': 'comtypes', 'ERole': 'ERole', 'IAudioMeterInformation': 'IAudioMeterInformation', 'AudioUtilities': 'AudioUtilities', 'EDataFlow': 'EDataFlow'})
_ns_keyboard = _Ns({'PALETTE_EFFECTS': 'PALETTE_EFFECTS', 'is_connected': 'keyboard_is_connected', 'REPORT_CMD': 'REPORT_CMD', 'PALETTE': 'PALETTE', 'PIDS': 'PIDS', 'IDS': 'keyboard_IDS', 'find': 'keyboard_find', 'nearest_palette': 'nearest_palette', 'EFFECTS': 'EFFECTS', 'PROBE': 'keyboard_PROBE', 'apply_effect': 'apply_effect', 'STEADY': 'STEADY', 'MULTICOLOR': 'MULTICOLOR', 'KeyboardError': 'KeyboardError', 'TARGET': 'keyboard_TARGET', 'DRIVER': 'keyboard_DRIVER', 'VID': 'keyboard_VID', '_send': '_send', 'LEVEL_MAX': 'LEVEL_MAX', 'hid': 'hid', 'time': 'time'})
_ns_macros = _Ns({'MEDIA': 'macros_MEDIA', 'parse_combo': 'macros_parse_combo', '_out_lock': '_macros_out_lock', 'MOD_CODES': 'macros_MOD_CODES', 'vk_name': 'macros_vk_name', 'close_output': 'macros_close_output', 'HOOKPROC': 'macros_HOOKPROC', 'KEYEVENTF_EXTENDEDKEY': 'macros_KEYEVENTF_EXTENDEDKEY', 'VK_WIN': 'macros_VK_WIN', 'MOD_VKS': 'macros_MOD_VKS', 'LLKHF_INJECTED': 'macros_LLKHF_INJECTED', 'WM_KEYDOWN': 'macros_WM_KEYDOWN', 'WM_XBUTTONDOWN': 'macros_WM_XBUTTONDOWN', 'KEYBDINPUT': 'macros_KEYBDINPUT', '_mods_down': '_macros_mods_down', 'MEDIA_HU': 'macros_MEDIA_HU', 'user32': 'macros_user32', 'WM_KEYUP': 'macros_WM_KEYUP', 'KEYEVENTF_UNICODE': 'macros_KEYEVENTF_UNICODE', 'WM_MBUTTONDOWN': 'macros_WM_MBUTTONDOWN', 'send': 'macros_send', 'NAMED': 'macros_NAMED', 'trigger_text': 'macros_trigger_text', 'LLMHF_INJECTED': 'macros_LLMHF_INJECTED', 'Engine': 'macros_Engine', '_k': '_macros_k', '_US': '_macros_US', 'type_text': 'macros_type_text', 'WM_QUIT': 'macros_WM_QUIT', '_c': '_macros_c', 'engine': 'macros_engine', '_wanted': '_macros_wanted', 'MOUSE_HU': 'macros_MOUSE_HU', 'WH_KEYBOARD_LL': 'macros_WH_KEYBOARD_LL', '_output': '_macros_output', 'MOUSE_CODES': 'macros_MOUSE_CODES', 'WM_SYSKEYUP': 'macros_WM_SYSKEYUP', 'KEYEVENTF_KEYUP': 'macros_KEYEVENTF_KEYUP', 'press_combo': 'macros_press_combo', 'VK_CTRL': 'macros_VK_CTRL', 'WH_MOUSE_LL': 'macros_WH_MOUSE_LL', 'WM_MBUTTONUP': 'macros_WM_MBUTTONUP', 'MSLLHOOKSTRUCT': 'macros_MSLLHOOKSTRUCT', 'INPUT': 'macros_INPUT', 'VK_SHIFT': 'macros_VK_SHIFT', 'MOUSEINPUT': 'macros_MOUSEINPUT', 'KBDLLHOOKSTRUCT': 'macros_KBDLLHOOKSTRUCT', '_i': '_macros_i', 'ec': 'macros_ec', '_out': '_macros_out', 'kernel32': 'macros_kernel32', 'EXTENDED': 'macros_EXTENDED', '_INPUTUNION': '_macros_INPUTUNION', 'WM_XBUTTONUP': 'macros_WM_XBUTTONUP', 'WM_SYSKEYDOWN': 'macros_WM_SYSKEYDOWN', '_key_input': '_macros_key_input', 'unavailable_reason': 'macros_unavailable_reason', 'run_action': 'macros_run_action', 'evdev': 'macros_evdev', 'VK_ALT': 'macros_VK_ALT', 'LRESULT': 'macros_LRESULT', '_s': '_macros_s', 'ULONG_PTR': 'macros_ULONG_PTR', 'os': 'os', 'subprocess': 'subprocess', 'threading': 'threading', 'select': 'select', 'shutil': 'shutil', 'time': 'time', 'wt': 'wt', 'ctypes': 'ctypes'})
_ns_mouse = _Ns({'DPI_VALUES': 'DPI_VALUES', 'DPI_CODES': 'DPI_CODES', 'LED_MASK': 'LED_MASK', 'LEVELS': 'LEVELS', 'is_connected': 'mouse_is_connected', 'apply_lighting': 'apply_lighting', 'RID': 'RID', 'write_dpi': 'write_dpi', '_Conn': '_Conn', 'MODES': 'MODES', 'PID': 'PID', 'BRIGHTNESS_MAX': 'BRIGHTNESS_MAX', '_decode_dpi': '_decode_dpi', 'IDS': 'mouse_IDS', '_lighting_packets': '_lighting_packets', '_encode_dpi': '_encode_dpi', 'find': 'mouse_find', 'PROBE': 'mouse_PROBE', 'MouseError': 'MouseError', 'MODE_IDS': 'MODE_IDS', 'DPI_BLOCK': 'DPI_BLOCK', 'TARGET': 'mouse_TARGET', 'STATE_BLOCK': 'STATE_BLOCK', 'read_dpi': 'read_dpi', '_mode_packet': '_mode_packet', 'SPEED_MAX': 'SPEED_MAX', 'VID': 'mouse_VID', '_color_packet': '_color_packet', 'hid': 'hid', 'time': 'time'})
_ns_scan = _Ns({'KNOWN_NAMES': 'KNOWN_NAMES', 'key_of': 'key_of', 'choose': 'choose', 'KIND_NAMES': 'KIND_NAMES', 'Device': 'Device', 'DRIVERS': 'DRIVERS', 'parse_key': 'parse_key', 'scan': 'scan', 'compatible': 'compatible', 'hid': 'hid', 'dataclass': 'dataclass', 'field': 'field'})
_ns_winsys = _Ns({'set_precision': 'winsys_set_precision', '_xset': '_winsys_xset', 'SPI_SETWHEELSCROLLLINES': 'winsys_SPI_SETWHEELSCROLLLINES', '_xset_rate': '_winsys_xset_rate', '_set': '_winsys_set', 'SPI_GETMOUSESPEED': 'winsys_SPI_GETMOUSESPEED', 'SPI_SETMOUSE': 'winsys_SPI_SETMOUSE', '_PERSIST': '_winsys_PERSIST', 'set_mouse_speed': 'winsys_set_mouse_speed', 'SPI_GETWHEELSCROLLLINES': 'winsys_SPI_GETWHEELSCROLLLINES', 'set_keyboard_delay': 'winsys_set_keyboard_delay', '_found': '_winsys_found', 'SPI_GETMOUSE': 'winsys_SPI_GETMOUSE', '_schema_base': '_winsys_schema_base', 'SPI_SETKEYBOARDSPEED': 'winsys_SPI_SETKEYBOARDSPEED', '_SCHEMAS': '_winsys_SCHEMAS', '_user32': '_winsys_user32', '_need_gs': '_winsys_need_gs', 'set_keyboard_rate': 'winsys_set_keyboard_rate', 'WinSysError': 'winsys_WinSysError', '_SPI': '_winsys_SPI', 'SPI_SETKEYBOARDDELAY': 'winsys_SPI_SETKEYBOARDDELAY', 'set_wheel_lines': 'winsys_set_wheel_lines', '_get_uint': '_winsys_get_uint', 'keyboard_settings': 'winsys_keyboard_settings', '_cps': '_winsys_cps', 'set_double_click': 'winsys_set_double_click', 'SPI_SETMOUSESPEED': 'winsys_SPI_SETMOUSESPEED', 'SPI_GETKEYBOARDSPEED': 'winsys_SPI_GETKEYBOARDSPEED', '_get': '_winsys_get', 'SPI_GETKEYBOARDDELAY': 'winsys_SPI_GETKEYBOARDDELAY', 'set_swap_buttons': 'winsys_set_swap_buttons', 'DELAYS_MS': 'winsys_DELAYS_MS', 'mouse_settings': 'winsys_mouse_settings', 're': 're', 'ctypes': 'ctypes', 'wintypes': 'wintypes'})


# ==============================================================================
# __init__.py
# ==============================================================================
__version__ = "2.18.1"


# ==============================================================================
# plat.py
# ==============================================================================
# Platform helpers: one place that knows whether we run on Windows or Linux, and where files live.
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


def plat_run(args, timeout=10, **kw):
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


# ==============================================================================
# settings.py
# ==============================================================================
import json
import os
import time
from pathlib import Path


DIR = config_dir()
FILE = DIR / "settings.json"

settings_DEFAULTS = {
    "keyboard": {"effect": 16, "brightness": 4, "speed": 2, "color_index": 7, "rgb": "#7c5cff"},
    "mouse": {"mode": "static", "speed": 2, "brightness": 7, "direction": 0, "color": "#7c5cff"},
    "mouse_pure": 0,                      # colour correction of the mouse, 0-10
    "unified": {"effect": "steady", "color": "#7c5cff", "brightness": 100, "speed": 50},
    "combos": [],
    "headset": {"light": "multi"},
    "audio": {"out": None, "in": None, "hard_mute": None},  # controlled audio devices (None = Windows default/auto)
    "bindings": {},  # devices added by hand: {"VID:PID": {"driver": id or None, "kind": "keyboard"/"mouse"}}
    "scanned_once": False,
    "apply_on_start": True,
    "chosen": {},  # {"keyboard": "VID:PID", "mouse": "VID:PID"} when several are connected
    "openrgb": {"enabled": False, "devices": {}},  # devices: {id: {"mode", "color", "leds": [hex,...]}}
    "macros": [],
    "vendor_apps": {},  # {"VID:PID": {"target": path to the vendor program or https link}}
    "strips": [],  # WiFi/Bluetooth LED strips: [{"dev": Strip dict, "color", "brightness", "on", "in_combos"}]
    "eq": {"enabled": False, "gains": [0] * 10, "preset": "Sík", "device_only": True},
    "auto_update": True,
    "overlay": {},  # on-screen display; defaults in monitor.OVERLAY_DEFAULTS
    "power": {"price": 36.0, "eff": 87},  # power meter: electricity price (Ft/kWh), power supply efficiency (%)
    "sensors_auto": False,  # start LibreHardwareMonitor (detailed temperatures) together with Kheta Tool
    "last_update_check": 0,
    "language": None,  # "hu" / "en"; None = from the installer / the system
    "theme": "dark",  # "dark" / "light"
}


def _settings_read():
    """The stored settings: the file itself, or - when it is missing / damaged (power cut while writing) - its backup."""
    for f in (FILE, FILE.with_name(FILE.name + ".bak")):
        try:
            stored = json.loads(f.read_text(encoding="utf-8-sig"))
            if isinstance(stored, dict):
                return stored
        except (OSError, ValueError):
            continue
    return {}


def settings_load():
    data = json.loads(json.dumps(settings_DEFAULTS))
    stored = _settings_read()
    for k, v in stored.items():
        if isinstance(v, dict) and isinstance(data.get(k), dict):
            data[k].update(v)
        elif not isinstance(data.get(k), (dict, list)) or isinstance(v, type(data[k])):
            data[k] = v                       # a section of the wrong kind (damaged file) keeps its default
    m = data["mouse"]
    if "colors" in m:  # older versions stored one colour per DPI level
        m.setdefault("color", (m.pop("colors") or [settings_DEFAULTS["mouse"]["color"]])[0])
    return data


_settings_lock = __import__("threading").RLock()


def settings_save(data):
    """Atomic: the new content is written beside the file and swapped in, so a crash or a power cut never leaves a
    half-written settings file; the previous good version is kept as settings.json.bak."""
    text = json.dumps(data, indent=2, ensure_ascii=False)
    with _settings_lock:
        DIR.mkdir(parents=True, exist_ok=True)
        tmp = FILE.with_name(FILE.name + ".tmp")
        tmp.write_text(text, encoding="utf-8")
        bak = FILE.with_name(FILE.name + ".bak")
        try:
            if FILE.exists() and (not bak.exists() or time.time() - bak.stat().st_mtime > 30):
                if isinstance(json.loads(FILE.read_text(encoding="utf-8-sig")), dict):
                    shutil.copy2(FILE, bak)
        except (OSError, ValueError):
            pass
        os.replace(tmp, FILE)


# ==============================================================================
# i18n.py - language (Hungarian / English) and theme (dark / light)
# ==============================================================================
# The program's own texts are Hungarian. English is a display-time translation: every text that reaches the screen
# goes through tr() (Qt setters are wrapped once, widgets get a pass when they are polished), so the Hungarian text
# stays the key everywhere in the code and in the saved settings. The light theme maps the dark palette's colours.
import re as _re

import PySide6.QtGui as _qg

LANG = "hu"
THEME = "dark"


EN_TEXT = {
    "Ez a makró már szerepel a listában.": "This macro is already in the list.",
    "A szűrőt nem minden monitor engedi beállítani.": "Not every monitor lets the filter be set.",
    "A Windows ennél melegebb vagy sötétebb képet nem enged, a lehető legerősebb szűrő van beállítva.":
        "Windows does not allow a warmer or darker picture; the strongest possible filter is set.",
    'Lámpa': 'Lamp',
    'A Kheta Tool a helyi hálózaton és Bluetooth-on keresi a szalagokat, nem kell hozzá fiók. WiFi-n ismeri: WLED, Philips Hue, LIFX, WiZ, TP-Link Kasa, Nanoleaf, Twinkly, Elgato, Shelly, Tasmota, Magic Home / Zengge, Govee (az appban kapcsold be a „LAN Control”-t), Yeelight („LAN vezérlés”). Bluetooth-on: ELK-BLEDOM / duoCo / Lotus Lantern, Triones / Happy Lighting, iLink, LEDnetWF, Govee, SP LED (SP6xxE), SP110E, BJ_LED, LEDDMX, iDeal LED, Playbulb, Hello Fairy. Bluetooth-nál a telefonos app ne legyen épp csatlakozva a lámpához.':
        'Kheta Tool looks for strips on the local network and over Bluetooth, no account is needed. Known over WiFi: WLED, Philips Hue, LIFX, WiZ, TP-Link Kasa, Nanoleaf, Twinkly, Elgato, Shelly, Tasmota, Magic Home / Zengge, Govee (turn on "LAN Control" in the app), Yeelight ("LAN control"). Over Bluetooth: ELK-BLEDOM / duoCo / Lotus Lantern, Triones / Happy Lighting, iLink, LEDnetWF, Govee, SP LED (SP6xxE), SP110E, BJ_LED, LEDDMX, iDeal LED, Playbulb, Hello Fairy. With Bluetooth the phone app must not be connected to the lamp at the same time.',
    'A Beolvasás gombbal kérdezi le az eszközt. Addig a program nem küld neki semmit.':
        'The Read button asks the device. Until then the program sends nothing to it.',
    'A Hue-hídat a „Csatlakozás” gombbal add hozzá.': 'Add the Hue bridge with the "Connect" button.',
    'A Hue-hídhoz még nincs lámpa párosítva.': 'No lamp is paired with the Hue bridge yet.',
    'A Tasmota-eszköz nem érti a parancsot, vagy jelszót kér.':
        'The Tasmota device does not understand the command, or asks for a password.',
    'A WiZ-lámpa elutasította a kérést. Az appban kapcsold be a helyi vezérlést („Allow local communication”).':
        'The WiZ lamp refused the request. Turn on local control in the app ("Allow local communication").',
    'A billentyűzet VIA-változata túl régi, vagy nincs benne a VIA bekapcsolva.':
        'The VIA version of the keyboard is too old, or VIA is not enabled in it.',
    'A billentyűzet saját (QMK/VIA) beállításai; a billentyűzetben maradnak, más gépen is érvényesek.':
        "The keyboard's own (QMK/VIA) settings; they stay in the keyboard and apply on other computers too.",
    'A fejhallgató ki van kapcsolva, vagy nincs a vevő közelében.':
        'The headset is switched off or not near its receiver.',
    'A fejhallgató nem ismeri ezt a beállítást.': 'The headset does not know this setting.',
    'A fejhallgató nem árulja el, mire van állítva; az itt beállított érték érvényes.':
        'The headset does not tell what it is set to; the value set here applies.',
    'A lámpa jelszót kér, vagy elutasította a kérést.': 'The lamp asks for a password or refused the request.',
    'A lámpa érthetetlen választ adott.': 'The lamp gave an answer that makes no sense.',
    'A vevőhöz párosított, bekapcsolt eszközöket mutatja. Ha a gyári program (G HUB, Options+) profilt használ, az visszaállíthatja az értékeket.':
        "Shows the devices that are paired with the receiver and switched on. If the maker's program (G HUB, Options+) uses a profile, it can set the values back.",
    'Ha a gyári program (G HUB, Options+) profilt használ, az visszaállíthatja az értékeket.':
        "If the maker's program (G HUB, Options+) uses a profile, it can set the values back.",
    'Alsó fény': 'Underglow',
    'Billentyűfény': 'Key lighting',
    'Háttérfény': 'Backlight',
    'LED-mátrix': 'LED matrix',
    'Az SP LED vezérlőnek nem ismerem a típusát. Írd be a nevébe (pl. SP611E), és add hozzá újra.':
        'The type of this SP LED controller is not known. Put it into its name (e.g. SP611E) and add it again.',
    'Az egér nem ismeri ezt a beállítást.': 'The mouse does not know this setting.',
    'Az eszköz most nem engedi ezt a beállítást (a gyári program profilja lehet az ok).':
        "The device does not allow this setting now (a profile of the maker's program may be the reason).",
    'Az eszköz nem válaszol. Kapcsold be, ébreszd fel (mozdítsd meg), majd próbáld újra.':
        'The device does not answer. Switch it on, wake it up (move it), then try again.',
    'Beolvasás': 'Read',
    'Beszélő visszajelzés': 'Voice prompts',
    'Bővített támogatás': 'Extended support',
    '● Bővített támogatás': '● Extended support',
    'Egy párosított eszköz sem válaszolt. Kapcsold be, mozdítsd meg, majd próbáld újra. (A 2010 előtti típusok nem tudják ezt.)':
        'None of the paired devices answered. Switch it on, move it, then try again. (Models from before 2010 cannot do this.)',
    'Ennek a billentyűzetnek nincs VIA-ból állítható világítása.':
        'This keyboard has no lighting that can be set through VIA.',
    'Erős': 'Strong',
    'Halvány': 'Dim',
    'Ez a Govee-lámpa Bluetooth-on titkosítva beszél, így nem vezérelhető. Ha tud WiFi-t, kapcsold be az appban a „LAN Control”-t, és a WiFi-s keresővel add hozzá.':
        'This Govee lamp uses encrypted Bluetooth, so it cannot be controlled. If it has WiFi, turn on "LAN Control" in the app and add it with the WiFi search.',
    'Ez a Shelly-eszköz nem lámpa.': 'This Shelly device is not a lamp.',
    'Ez az egér nem árulja el a mostani beállításait, csak állítani lehet. A DPI minden szintje ezt az egy értéket kapja.':
        'This mouse does not tell its present settings, they can only be set. Every DPI level gets this one value.',
    'Fények': 'Lights',
    'Kikapcsolás tétlenül': 'Turn off when idle',
    'Lekérdezés': 'Polling rate',
    'Saját hang': 'Sidetone',
    'Logitech eszköz': 'Logitech device',
    'Logitech vevő': 'Logitech receiver',
    'QMK / VIA billentyűzet': 'QMK / VIA keyboard',
    'Nem sikerült megnyitni az eszközt. Zárd be a gyári programját, majd próbáld újra.':
        "The device could not be opened. Close the maker's program, then try again.",
    'Nincs jog az eszközhöz: húzd ki és dugd vissza (a telepítő udev-szabálya után).':
        'No permission for the device: unplug it and plug it back in (after the installer has set up the udev rule).',
    'Nyomd meg a Hue-híd nagy gombját, majd fél percen belül kattints újra a „Csatlakozás”-ra.':
        'Press the big button of the Hue bridge, then click "Connect" again within half a minute.',
    'Tartsd nyomva a Nanoleaf bekapcsológombját 5-7 másodpercig, amíg villogni nem kezd, majd fél percen belül kattints újra a „Csatlakozás”-ra.':
        'Hold the power button of the Nanoleaf for 5-7 seconds until it starts to blink, then click "Connect" again within half a minute.',
    'Philips Hue (híd)': 'Philips Hue (bridge)',
    'Shelly RGB / fényerő (WiFi)': 'Shelly RGB / dimmer (WiFi)',
    'Tasmota-lámpa (WiFi)': 'Tasmota lamp (WiFi)',
    'az eszköz saját beállításai (akkumulátor, DPI, lekérdezés, saját hang, szín – amit tud) az Egér, Billentyűzet, Fejhallgató vagy LED-szalagok oldalon.':
        "the device's own settings (battery, DPI, polling rate, sidetone, colour – whatever it can do) on the Mouse, Keyboard, Headset or LED strips page.",
    'az eszköz saját beállításai a saját oldalán (DPI, akkumulátor… – amit az eszköz tud)':
        "the device's own settings on its own page (DPI, battery… – whatever it can do)",
    'nincs adat': 'no data',
    'töltés alatt': 'charging',
    'Soha': 'Never',
    'Alkalmaz': 'Apply',
    'bekapcsolva': 'turned on',
    'Mind ilyen': 'All like this',
    'Mappa…': 'Folder…',
    'Tippek': 'Tips',
    'LED-szalag': 'LED strip',
    'Kontroller': 'Controller',
    'Jobbra': 'Right',
    'Balra': 'Left',
    'Alatta': 'Below',
    'HDR bekapcsolva.': 'HDR turned on.',
    'HDR kikapcsolva.': 'HDR turned off.',
    'OpenRGB bekapcsolva.': 'OpenRGB turned on.',
    'Mit mutassanak a monitorok?': 'What should the monitors show?',
    'Gyenge kapcsolat': 'Weak connection',
    'Lemez': 'Disk',
    'Lemez W': 'Disk W',
    'Folyamatok': 'Processes',
    'Energia': 'Energy',
    'Ismeretlen': 'Unknown',
    'lemez': 'disk',
    'szenzor kell': 'needs a sensor',
    'Igen': 'Yes',
    'az OpenRGB sem ismeri': 'OpenRGB does not know it either',
    'pl. C:\\Games\\game.exe vagy https://…': 'e.g. C:\\Games\\game.exe or https://…',
    "<span style='color:#e5b454'>fut</span>": "<span style='color:#e5b454'>running</span>",
    'A Bluetooth-modul hiányzik: telepítsd a python3-bleak (Arch: python-bleak) csomagot.':
        'The Bluetooth module is missing: install the python3-bleak (Arch: python-bleak) package.',
    'Az eszköz nem válaszol: ellenőrizd, hogy be van-e kapcsolva, és ugyanazon a hálózaton van-e.':
        'The device does not answer: check that it is switched on and on the same network.',
    'Mikor': 'When',
    'Adatnapló (szövegfájlba)': 'Data log (to a text file)',
    'Kisebb = egyenletesebb': 'Lower = steadier',
    '● Kapcsolódva': '● Connected',
    '● Fut (LibreHardwareMonitor)': '● Running (LibreHardwareMonitor)',
    '▲  Értékek elrejtése': '▲  Hide the values',
    'A mérés után itt látod az értékeket, és hogy mire elég a kapcsolatod': 'After the test you see the values here, and what your connection is good for',
    'Az első mérés után itt látod, hogyan változik a sebesség': 'After the first test you see here how the speed changes',
    'Gépház RGB (alaplap, ventilátorok, memória, videókártya)': 'Case RGB (motherboard, fans, memory, graphics card)',
    '○ Nincs vezérelhető eszköz': '○ No controllable device',
    'Monitorok beolvasása…': 'Reading the monitors…',
    'Hangszórók': 'Speakers',
    'CPU hőmérséklet': 'CPU temperature',
    'GPU hőmérséklet': 'GPU temperature',
    'C: meghajtó': 'Drive C:',
    'Kész': 'Ready',
    'Feloldás (mozgatható lesz)': 'Unlock (can be moved)',
    'A kijelző zárolva: a bal klikk átmegy rajta. Feloldás: jobb klikk a kijelzőn.': 'The display is locked: left clicks pass through it. To unlock: right-click the display.',
    'Jobb klikk a kijelzőn: zárolás / feloldás és gyors beállítások. Zárolva a bal klikk átmegy rajta, és nem mozdul el.': 'Right-click the display: lock / unlock and quick settings. When locked, left clicks pass through it and it stays in place.',
    'Zárolás (átkattintható lesz)': 'Lock (clicks pass through)',
    'Méret': 'Size',
    'Háttér': 'Background',
    'Hely': 'Position',
    'Alapbeállítások visszaállítása': 'Restore default settings',
    'Kijelző kikapcsolása': 'Turn the display off',
    'Képernyő-kijelző zárolva': 'Display locked',
    'Zárolva (átkattintható)': 'Locked (clicks pass through)',
    'A kijelző zárolva: átkattinthatsz rajta. Feloldás: tálcaikon jobb klikk, vagy Rendszer → Képernyő-kijelző.': 'The display is locked: clicks pass through it. To unlock: right-click the tray icon, or System → On-screen display.',
    'Jobb klikk a kijelzőn: zárolás (átkattinthatóvá tétel) és gyors beállítások. Zárolt állapotban a tálcaikon menüjében (jobb klikk) vagy itt lehet feloldani.': 'Right-click the display: lock (clicks pass through) and quick settings. When locked, unlock it from the tray icon menu (right-click) or here.',
    '  · ajánlott': '  · recommended',
    '  · natív': '  · native',
    '  · teljes támogatás': '  · full support',
    ' · vezérelve': ' · controlled',
    ' (fő)': ' (main)',
    ' (áll – kis terhelésnél normális)': ' (stopped – normal at low load)',
    ' A Windows saját éjszakai fénye külön működik, a kettő együtt is használható.': " Windows' own night light works separately; the two can be used together.",
    ' A makrók minden márkájú billentyűzettel és egérrel működnek, amíg a Kheta Tool fut (a tálcán is). Egyes játékok csalásvédelme tilthatja a makrókat.': ' Macros work with keyboards and mice of any brand while Kheta Tool is running (also in the tray). The anti-cheat of some games may forbid macros.',
    ' A processzor fogyasztását a kernel csak rendszergazdának engedi olvasni; az alábbi gombbal megadhatod a jogot magadnak (újraindításig érvényes).': ' The kernel lets only an administrator read the CPU power; use the button below to grant yourself the right (valid until restart).',
    ' Egy kattintással megadhatod: a Kheta Tool beír egy udev-szabályt, ami a bejelentkezett felhasználónak hozzáférést ad a billentyűzet- és egéresemények olvasásához (és egy virtuális billentyűzet írásához). Bármikor visszavonható: kheta-tool --remove-input.': ' You can grant it with one click: Kheta Tool writes a udev rule that gives the signed-in user access to read keyboard and mouse events (and to write a virtual keyboard). It can be revoked any time: kheta-tool --remove-input.',
    ' gomb letiltása (játék)': ' button disabled (gaming)',
    ' nap': ' days',
    ' van csatlakoztatva. Ezt állítod:': ' is connected. You are setting:',
    ' · billentyűnként színezhető': ' · can be coloured per key',
    ' · fő': ' · main',
    ' · jobb klikk: törlés': ' · right-click: delete',
    '(kábel vagy túlterhelt router).': '(a cable or an overloaded router).',
    '(most nem mérhető)': '(cannot be measured now)',
    '). Válassz protokollt kézzel – kipróbálhatod egyiket a másik után.': '). Choose a protocol manually – you can try one after the other.',
    ', billentyűnként': ', per key',
    '1 mp': '1 s',
    '1 perc': '1 min',
    '10 mp': '10 s',
    '2 mp': '2 s',
    '30 mp': '30 s',
    '4K videó': '4K video',
    '5 mp': '5 s',
    '5 perc': '5 min',
    '6500 K (normál)': '6500 K (normal)',
    "<br><span style='color:#85858b'>A Fejhallgató oldalon bármely hangeszközt kiválaszthatod.</span>": "<br><span style='color:#85858b'>On the Headset page you can choose any sound device.</span>",
    "<span style='color:#4cc38a'>elérhető</span>": "<span style='color:#4cc38a'>reachable</span>",
    "<span style='color:#4cc38a'>telepítve</span>": "<span style='color:#4cc38a'>installed</span>",
    "<span style='color:#f2777a'>nem elérhető</span>": "<span style='color:#f2777a'>not reachable</span>",
    "<span style='color:#f2777a'>nincs telepítve</span>": "<span style='color:#f2777a'>not installed</span>",
    'A /dev/input nem olvasható.': '/dev/input cannot be read.',
    'A /dev/uinput nem létezik: töltsd be az uinput modult (sudo modprobe uinput).': '/dev/uinput does not exist: load the uinput module (sudo modprobe uinput).',
    'A Bluetooth nem érhető el: kapcsold be a rendszer Bluetooth-beállításaiban (vagy ennek a gépnek nincs Bluetooth-adaptere).': "Bluetooth is not available: turn it on in the system's Bluetooth settings (or this computer has no Bluetooth adapter).",
    'A Bluetooth-modul hiányzik ebből a változatból.': 'The Bluetooth module is missing from this version.',
    'A CPU, az alaplap, a memória és a lemezek szenzorait a LibreHardwareMonitor olvassa (a tálcán fut, rendszergazdaként).': 'The sensors of the CPU, motherboard, memory and disks are read by LibreHardwareMonitor (it runs in the tray, as administrator).',
    'A DNS-kiszolgáló lassú: állíts be gyorsabbat (pl. 1.1.1.1 vagy 8.8.8.8) a hálózati beállításokban.': 'The DNS server is slow: set a faster one (e.g. 1.1.1.1 or 8.8.8.8) in the network settings.',
    'A HDR-t nem sikerült átkapcsolni.': 'HDR could not be switched.',
    'A Kheta Tool EQ kimenet nem jelent meg a PipeWire újraindítása után. Nézd meg: journalctl --user -u pipewire': 'The Kheta Tool EQ output did not appear after PipeWire restarted. Check: journalctl --user -u pipewire',
    'A Kheta saját szűrője minden monitoron: melegebb, kevésbé fárasztó színek este.': "Kheta's own filter on every monitor: warmer, less tiring colours in the evening.",
    'A Linux képernyő-beállításai egy helyen': 'Linux screen settings in one place',
    'A PipeWire megvan. Egyszeri összekapcsolás kell: a Kheta Tool beír egy kis beállításfájlt a saját mappádba, és újraindítja a hangszervert (egy másodpercnyi csend). Nem kell hozzá rendszergazdai jog.': 'PipeWire is installed. A one-time link-up is needed: Kheta Tool writes a small config file into your own folder and restarts the sound server (a second of silence). No administrator rights needed.',
    'A PipeWire nem indult újra (systemctl --user). Jelentkezz ki és be újra.': 'PipeWire did not restart (systemctl --user). Sign out and back in.',
    'A Speedtest beállításai és a mérési előzmények törlődnek.': 'The Speedtest settings and the test history are deleted.',
    'A Windows a régi játékokat is HDR-ré alakítja.': 'Windows also turns old games into HDR.',
    'A Windows beállítás nem olvasható.': 'The Windows setting cannot be read.',
    'A Windows kijelzőbeállításai egy helyen': 'Windows display settings in one place',
    'A Windows nem fogadta el a beállítást.': 'Windows did not accept the setting.',
    'A Windows nem fogadta el a dupla kattintás sebességét.': 'Windows did not accept the double-click speed.',
    'A Windows nem hajtotta végre a mikrofon némítását.': 'Windows did not carry out the microphone mute.',
    'A Windows nem hajtotta végre a némítást.': 'Windows did not carry out the mute.',
    'A Windowsnak nincs beépített hangszínszabályzója. Az ingyenes, nyílt forrású Equalizer APO-val bármilyen fejhallgatóhoz és hangszóróhoz lesz 10 sávos EQ. A Kheta Tool telepítője magától telepíti; jelöld be a fejhallgatódat, a hangszolgáltatást pedig újraindítja (gép-újraindítás nem kell).': 'Windows has no built-in equalizer. With the free, open-source Equalizer APO any headset or speaker gets a 10-band EQ. The Kheta Tool installer installs it by itself; tick your headset, and the audio service is restarted (no computer restart needed).',
    'A beolvasás megkeresi a program beállítás-fájljait (a telepítési mappájában és a szokásos adatmappákban), és itt át tudod írni az értékeket – a Kheta Tool minden fájlról előbb biztonsági mentést készít, amit bármikor visszaállíthatsz. Csak szöveges beállítás-fájlokat (JSON, INI, conf, YAML) lehet így módosítani; ami zárt formátumban tárol, azt a program saját felületén kell állítani.': "Reading in finds the program's config files (in its install folder and the usual data folders), and here you can change the values – Kheta Tool first makes a backup of every file, which you can restore any time. Only plain-text config files (JSON, INI, conf, YAML) can be edited this way; what is stored in a closed format must be changed in the program's own interface.",
    'A betűk szélének élesítése, olvashatóbb szöveg.': 'Sharpens the edges of letters for more readable text.',
    'A beállítás megmaradt.': 'The setting was kept.',
    'A beállítás nem olvasható (gsettings).': 'The setting cannot be read (gsettings).',
    'A beállítást megszakítottad (rendszergazdai jóváhagyás kellett volna).': 'The setup was cancelled (administrator approval was needed).',
    'A billentyű-ismétlés itt nem olvasható (nincs GSettings, nincs X11 xset).': 'Key repeat cannot be read here (no GSettings, no X11 xset).',
    'A billentyűzet nem fogadta a parancsot.': 'The keyboard did not accept the command.',
    'A billentyűzet világítása (effekt, szín, fényerő, sebesség) az alapértékekre áll.': 'The keyboard lighting (effect, colour, brightness, speed) returns to the defaults.',
    'A cím formája: 127.0.0.1:6742': 'The address format: 127.0.0.1:6742',
    'A fejhallgató világítása, a kiválasztott hangeszközök és az equalizer az alapértékekre állnak.': 'The headset lighting, the chosen sound devices and the equalizer return to the defaults.',
    'A fejhallgatók fényét az OpenRGB-n keresztül ismeri fel a Kheta Tool. Kapcsold be, és a szkennelés eldönti, hogy a tiéd vezérelhető-e – ha igen, itt állíthatod a színét.': 'Kheta Tool recognises headset lighting through OpenRGB. Turn it on, and the scan decides whether yours can be controlled – if so, you can set its colour here.',
    'A felbontás megváltozott.': 'The resolution changed.',
    'A felbontás és a frissítés visszaállt az eredetire.': 'The resolution and refresh rate returned to the original.',
    'A felvett LED-szalagok listája és színei törlődnek.': 'The list of added LED strips and their colours are deleted.',
    'A fenti keresés csak a felismert szalagokat mutatja. Itt minden Bluetooth-eszköz és minden eszköz látszik a WiFi-hálózaton (a tévék, telefonok is) – ha a szalagod olyan telefonos appot kér, amit nem ismerünk, itt kiválaszthatod, és kipróbálhatod vele a vezérlést.': 'The search above shows only recognised strips. Here every Bluetooth device and every device on the WiFi network is listed (TVs and phones too) – if your strip needs a phone app we do not know, you can select it here and try controlling it.',
    'A frissítés megváltozott.': 'The refresh rate changed.',
    'A futó gyári RGB-programok átállíthatják a színeket, amit a Kheta Tool beállít. Ha a Kheta Toollal vezérled a gépházat, zárd be őket (vagy kapcsold ki bennük a világítás vezérlését).': 'Running factory RGB programs may change the colours Kheta Tool sets. If you control the case with Kheta Tool, close them (or turn off their lighting control).',
    'A fényerő, a kontraszt, a színek, a felbontás, a frissítés, a méret, a HDR és a többi beállítás visszaáll arra, amit a program az első megnyitáskor a monitoron talált. A Kheta éjszakai szűrője kikapcsol.': "Brightness, contrast, colours, resolution, refresh rate, size, HDR and the other settings return to what the program found on the monitor when first opened. Kheta's night filter turns off.",
    'A fő monitor megváltozott.': 'The main monitor changed.',
    'A fő monitorhoz képest hol legyen ez a monitor': 'Where this monitor should be relative to the main monitor',
    'A gomb semmit nem csinál, amíg a Kheta Tool fut (pl. a Windows / Super gomb letiltása játékhoz).': 'The button does nothing while Kheta Tool is running (e.g. disabling the Windows / Super key for gaming).',
    'A gép adatait (terhelés, memória, hőmérséklet, hálózat) egy telefon vagy másik gép böngészője is mutathatja ugyanazon a hálózaton. Csak olvasható, alapból ki van kapcsolva, a cím egy véletlen titkot tartalmaz. A Windows tűzfala egyszer engedélyt kérhet.': "A phone or another computer's browser on the same network can show the computer's data (load, memory, temperature, network). It is read-only, off by default, and the address contains a random secret. Windows Firewall may ask for permission once.",
    'A görgetés soronkénti beállítása Linuxon nem létezik.': 'Setting the scroll lines does not exist on Linux.',
    'A hangszerver nem fogadta el a hangerőt.': 'The sound server did not accept the volume.',
    'A hangszerver nem fogadta el az eszközt.': 'The sound server did not accept the device.',
    'A hangszerver nem hajtotta végre a némítást.': 'The sound server did not carry out the mute.',
    'A hangszerver nem érhető el (pactl). Telepítsd a pulseaudio-utils csomagot, és ellenőrizd, hogy fut a PipeWire vagy a PulseAudio.': 'The sound server cannot be reached (pactl). Install the pulseaudio-utils package and check that PipeWire or PulseAudio is running.',
    'A hangszerver nem érhető el (pw-cli).': 'The sound server cannot be reached (pw-cli).',
    'A hangszínszabályzóhoz a PipeWire hangszerver kell (a mai Debian, Ubuntu, Mint és Arch asztalok alapból ezt használják). Telepítsd: Debian/Ubuntu: sudo apt install pipewire pipewire-pulse wireplumber – Arch: sudo pacman -S pipewire pipewire-pulse wireplumber.': "The equalizer needs the PipeWire sound server (today's Debian, Ubuntu, Mint and Arch desktops use it by default). Install it: Debian/Ubuntu: sudo apt install pipewire pipewire-pulse wireplumber – Arch: sudo pacman -S pipewire pipewire-pulse wireplumber.",
    'A hozzáférés be van állítva. Jelentkezz ki és be újra (vagy indítsd újra a gépet), utána a makrók és a képernyő-kijelző gyorsbillentyűje működik.': 'Access is set up. Sign out and back in (or restart the computer); then macros and the on-screen display hotkey will work.',
    'A hőmérsékleteket, ventilátorokat, feszültségeket és a teljesítményt közvetlenül a Linux kernel (hwmon) adja – nincs szükség külön programra. Ha egy érték hiányzik, a kernelmodulja nincs betöltve (pl. az alaplap chipjéhez: sudo sensors-detect, lm-sensors csomag).': 'Temperatures, fans, voltages and power come straight from the Linux kernel (hwmon) – no extra program is needed. If a value is missing, its kernel module is not loaded (e.g. for the motherboard chip: sudo sensors-detect, lm-sensors package).',
    'A jogosultság megadása nem sikerült (megszakítottad a jelszókérést?).': 'Granting the permission failed (did you cancel the password prompt?).',
    'A jogosultság megadása nem sikerült (megszakítottad, vagy hiányzik a pkexec / setfacl).': 'Granting the permission failed (you cancelled, or pkexec / setfacl is missing).',
    'A jogosultság nem sikerült.': 'The permission failed.',
    'A játék és a monitor szinkronban frissít (kevesebb szaggatás), ha a monitor támogatja.': 'The game and the monitor refresh in sync (less stutter) if the monitor supports it.',
    'A kapcsolatod adatai': 'Your connection details',
    'A kijelző gyorsbillentyűje nem működik: ': 'The display hotkey does not work: ',
    'A kijelző az egérrel bárhová húzható, a helyét megjegyzi. X11 alatt (és XWaylanden) a játék felett marad; tiszta Waylanden a kompozitor dönti el, ezért ott a játékot keret nélküli ablakos módban futtasd. A gyorsbillentyű mindkét esetben működik (a bemeneti eszközöket olvassa).': 'The display can be dragged anywhere with the mouse, remembers its place. On X11 (and XWayland) it stays above the game; on pure Wayland the compositor decides, so run the game in borderless windowed mode there. The hotkey works in both cases (it reads the input devices).',
    'A kijelzők módja megváltozott.': 'The display mode changed.',
    'A kijelölt szint az aktív. A DPI gombbal az egéren ezek között lépkedsz.': 'The selected level is the active one. The DPI button on the mouse steps through these.',
    'A kisebb szám sötétebbé, a nagyobb világosabbá teszi ezt a monitort.': 'A lower number makes this monitor darker, a higher one brighter.',
    'A kombó neve:': 'Name of the combo:',
    'A kombók és a Szinkron is állítsák': 'Combos and Sync also control it',
    'A konnektorból (egész gép)': 'From the wall (whole computer)',
    'A kép élessége a monitor saját beállításában.': "The picture sharpness in the monitor's own setting.",
    'A képernyő-kijelző, az áramfogyasztás-számoló és az adatnapló beállításai az alapértékekre állnak (a már elmentett naplófájlok megmaradnak).': 'The on-screen display, the power meter and the data log settings return to the defaults (already saved log files are kept).',
    'A képet sötétebbé teszi akkor is, ha a monitor már a legkisebbre van állítva.': 'Makes the picture darker even when the monitor is already set to the lowest.',
    'A késés ingadozik (nagy jitter): más is használja a hálózatot, vagy gyenge a Wi-Fi.': 'Latency fluctuates (high jitter): someone else is using the network, or the Wi-Fi is weak.',
    'A kézzel hozzáadott eszközök, a választott eszközök és a gyártói programok hivatkozásai törlődnek.': 'The manually added devices, the chosen devices and the links to manufacturer programs are deleted.',
    'A középtónusok világossága. 1,0 a normál.': 'The lightness of the midtones. 1.0 is normal.',
    'A közös (szinkron) világítás és a mentett kombók törlődnek.': 'The shared (sync) lighting and the saved combos are deleted.',
    'A letöltési oldalon vagy a csomagkezelővel frissíthetsz.': 'You can update on the download page or with the package manager.',
    'A letöltött fájl ellenőrzőkódja nem egyezik, ezért töröltem.': "The downloaded file's checksum does not match, so I deleted it.",
    'A makró-hozzáférés beállítva – jelentkezz ki és be.': 'Macro access is set up – sign out and back in.',
    'A makrók, a képernyő-kijelző vagy az adatnapló miatt a tálcán fut tovább. Kilépés: jobb klikk az ikonon.': 'Because of the macros, the on-screen display or the data log it keeps running in the tray. Quit: right-click the icon.',
    'A makrókhoz a python-evdev csomag kell (Debian: python3-evdev, Arch: python-evdev).': 'Macros need the python-evdev package (Debian: python3-evdev, Arch: python-evdev).',
    'A mappa nem nyílt meg.': 'The folder did not open.',
    'A mentett beállítások visszaálltak': 'The saved settings are back',
    'A monitor adatai': 'Monitor details',
    'A monitor beállításai visszaálltak az eredetire.': 'The monitor settings returned to the original.',
    'A monitor beépített hangszórója (ha van).': "The monitor's built-in speaker (if it has one).",
    'A monitor helye megváltozott.': "The monitor's position changed.",
    'A monitor ki lett kapcsolva.': 'The monitor was turned off.',
    'A monitor menüjében lévő színhőmérséklet-előbeállítások.': "The colour-temperature presets in the monitor's menu.",
    'A monitor nem engedi a beállítást': 'The monitor does not allow this setting',
    'A monitor nem olvasható.': 'The monitor cannot be read.',
    'A monitort a program ablaka nélkül, bárhonnan állíthatod: Fel / Le nyíl: fényerő (minden monitoron), PageUp / PageDown: a monitor hangereje, N: éjszakai szűrő be/ki.': "You can adjust the monitor from anywhere, without the program window: Up / Down arrow: brightness (on every monitor), PageUp / PageDown: the monitor's volume, N: night filter on/off.",
    'A mérés nem sikerült (nincs internetkapcsolat?).': 'The test failed (no internet connection?).',
    'A mérés után itt látod, melyik feladathoz elég a sebesség és a késés.': 'After the test you see here which tasks your speed and latency are enough for.',
    'A mérést megállítottad.': 'You stopped the test.',
    'A mérőszerver most túl sok kérést kapott tőled (429) – próbáld újra pár perc múlva.': 'The test server got too many requests from you (429) – try again in a few minutes.',
    'A módosítás nem sikerült.': 'The change failed.',
    'A nyelv és a téma váltásához a program újratölti magát.': 'The program reloads itself to change the language or theme.',
    'A nyilvános IP-címet és a szolgáltatót a mérőszerver adja vissza; semmi más nem megy ki rólad': 'The public IP address and provider are returned by the test server; nothing else leaves your computer',
    'A pkexec nem található (polkit csomag). Futtasd ezt rendszergazdaként: kheta-tool --setup-input': 'pkexec was not found (polkit package). Run this as administrator: kheta-tool --setup-input',
    'A processzor fogyasztása olvasható.': 'The CPU power can be read.',
    'A processzor és a memória terhelése akkor számít kritikusnak, ha 3 mintán át a határ fölött marad (egy rövid kiugrás nem). A hőmérséklet azonnal kritikus. A határt figyeli akkor is, ha az adott érték nincs kijelölve a naplóba.': 'CPU and memory load count as critical if they stay above the limit for 3 samples (a short spike does not). Temperature is critical at once. The limit is watched even if the value is not selected for the log.',
    'A program mappájának kiválasztása': "Choose the program's folder",
    'A program most fut. Zárd be mentés előtt, különben kilépéskor felülírhatja a módosításokat.': 'The program is running now. Close it before saving, otherwise it may overwrite the changes when it exits.',
    'A program teljes elérési útját add meg (pl. /usr/bin/program), vagy egy https:// linket.': 'Enter the full path of the program (e.g. /usr/bin/program), or an https:// link.',
    'A program teljes elérési útját add meg (pl. C:\\Program Files\\…\\program.exe), vagy egy https:// linket.': 'Enter the full path of the program (e.g. C:\\\\Program Files\\\\…\\\\program.exe), or an https:// link.',
    'A router nem válaszol erre': 'The router does not answer this',
    'A routered válaszideje': "Your router's response time",
    'A szkennelés alapján a fejhallgatód fénye nem vezérelhető (sem a Kheta Tool, sem az OpenRGB nem ismeri a vezérlését). A bal oldali kép színét kézzel állíthatod be, hogy hasonlítson a valódira.': "According to the scan, your headset's light cannot be controlled (neither Kheta Tool nor OpenRGB knows its control). You can set the colour of the picture on the left by hand so it resembles the real one.",
    'A szín minden támogatott világítású eszközre kerül (billentyűzet, egér). A billentyűzet a Lélegzés effektnél a hozzá legközelebbi beépített színt használja.': 'The colour goes to every device with supported lighting (keyboard, mouse). With the Breathing effect the keyboard uses the nearest built-in colour.',
    'A színprofilt nem sikerült beállítani.': 'The colour profile could not be set.',
    'A szöveg mérete beállítva.': 'The text size was set.',
    'A szövegek, ikonok és ablakok mérete. Egyes programok csak újraindítás után igazodnak.': 'The size of text, icons and windows. Some programs adjust only after a restart.',
    'A szűrő magától be- és kikapcsol a megadott időpontokban.': 'The filter turns on and off by itself at the given times.',
    'A talált szalagok már mind hozzá vannak adva': 'All the strips found are already added',
    'A tájolás megváltozott.': 'The orientation changed.',
    'A tálca és a legtöbb új ablak a fő monitoron jelenik meg': 'The taskbar and most new windows appear on the main monitor',
    'A ventilátor-, szalag- és videókártya-vezérlőket (Corsair, NZXT, Lian Li, Thermaltake, ASUS/MSI/Gigabyte USB-s vezérlők) az OpenRGB magától látja – fent, az eszközlistában jelennek meg. Az alaplapon és a memórián lévő fényhez az OpenRGB-nek rendszergazdaként kell futnia, és kell hozzá a PawnIO driver.': 'Fan, strip and graphics-card controllers (Corsair, NZXT, Lian Li, Thermaltake, ASUS/MSI/Gigabyte USB controllers) are seen by OpenRGB on its own – they appear above, in the device list. For the lighting on the motherboard and memory OpenRGB must run as administrator and needs the PawnIO driver.',
    'A ventilátor-, szalag- és videókártya-vezérlőket az OpenRGB magától látja – fent, az eszközlistában jelennek meg. Az alaplapon és a memórián lévő fényhez a Linux i2c-dev modulja és az openrgb udev-szabályai kellenek (a Kheta Tool csomag ezeket beállítja; utána jelentkezz ki és be, majd nyomj Újrafelismerést).': 'Fan, strip and graphics-card controllers are seen by OpenRGB on its own – they appear above, in the device list. For the lighting on the motherboard and memory Linux needs the i2c-dev module and the openrgb udev rules (the Kheta Tool package sets these up; then sign out and back in and press Detect again).',
    'A ventilátorok fordulatszámához és a feszültségekhez kapcsold be a részletes szenzorokat (fent, a Hőmérsékletek alatt).': 'For fan speeds and voltages, turn on the detailed sensors (above, under Temperatures).',
    'A világos és a sötét részek közti különbség.': 'The difference between the light and dark parts.',
    'A világítás-vezérlőt csak akkor rendelem hozzá, ha az eszköz ugyanazt a vezérlő csatornát tartalmazza, amit ez a protokoll használ. Akkor válaszd, ha az eszközöd egy támogatott típus átnevezett változata (ugyanaz a gyártó/chip).': 'The lighting controller is only assigned if the device has the same control channel this protocol uses. Choose it if your device is a renamed version of a supported type (same manufacturer/chip).',
    'A weboldal nem nyílt meg.': 'The website did not open.',
    'A „szenzor” értékeket a gép méri, a „becsült” értékek az adott alkatrész szokásos fogyasztása. A konnektorból felvett teljesítmény = alkatrészek ÷ tápegység-hatásfok (80 Plus Bronze ≈ 85%, Gold ≈ 90%). A monitor fogyasztása nincs benne. Az energia és a költség addig számolódik, amíg a Kheta Tool mér (ez az oldal nyitva van, vagy be van kapcsolva a képernyő-kijelző).': 'The "sensor" values are measured by the computer, the "estimated" values are the typical consumption of that component. Power drawn from the wall = components ÷ power supply efficiency (80 Plus Bronze ≈ 85%, Gold ≈ 90%). The monitor\'s consumption is not included. Energy and cost are counted as long as Kheta Tool is measuring (this page is open, or the on-screen display is on).',
    'ADATNAPLÓ (SZÖVEGFÁJLBA)': 'DATA LOG (TO A TEXT FILE)',
    'Add meg a program nevét (pl. game.exe).': 'Enter the program name (e.g. game.exe).',
    'Add meg a szalag címét.': "Enter the strip's address.",
    'Add meg az értéket.': 'Enter the value.',
    'Adj meg egy programot (pl. egy játékot), és hogy ilyenkor mi változzon: a világítás, a monitor fényereje és kontrasztja, az éjszakai szűrő, a hangszínszabályzó. Amint a program elindul, ezek érvényesülnek; amikor kilép, minden visszaáll arra, ami előtte volt (a mentett beállításra).': 'Pick a program (e.g. a game) and what should change then: the lighting, the monitor brightness and contrast, the night filter, the equalizer. As soon as the program starts these apply; when it quits everything goes back to what it was before (the saved settings).',
    'Adj meg egy programot vagy egy weboldal címét.': 'Enter a program or a website address.',
    'Akkumulátor': 'Battery',
    'Alap': 'Basic',
    'Alap támogatás': 'Basic support',
    'Alaphelyzet': 'Defaults',
    'Alaplap': 'Motherboard',
    'Alaplap és BIOS': 'Motherboard and BIOS',
    'Alaplap – CPU-foglalat': 'Motherboard – CPU socket',
    'Alaplap – CPU-hőmérséklet': 'Motherboard – CPU temperature',
    'Alaplap – M.2 foglalat': 'Motherboard – M.2 slot',
    'Alaplap – PCIe x1': 'Motherboard – PCIe x1',
    'Alaplap – lapkakészlet (PCH)': 'Motherboard – chipset (PCH)',
    'Alaplap – tápellátás (VRM)': 'Motherboard – power delivery (VRM)',
    'Alaplap, chipset, USB': 'Motherboard, chipset, USB',
    'Alkalmazás': 'Apply',
    'Alkalmazás mindenre': 'Apply to everything',
    'Alkatrészek': 'Components',
    'Alkatrészek összesen': 'Components in total',
    'Amikor ez a program elindul, a profil érvényesül; amikor kilép, minden visszaáll.': 'The profile applies when this program starts; everything is restored when it quits.',
    'Automatikus HDR': 'Automatic HDR',
    'Automatikus felismerés': 'Automatic detection',
    'Automatikus frissítés': 'Automatic update',
    'Automatikus ütemezés': 'Automatic schedule',
    'Az EQ a PipeWire beépített szűrőláncán keresztül működik. Bekapcsolva a „Kheta Tool EQ” lesz az alapértelmezett kimenet, és az a kiválasztott hangeszközre játszik; kikapcsolva az eredeti kimenet áll vissza.': 'The EQ works through PipeWire\'s built-in filter chain. When on, "Kheta Tool EQ" becomes the default output and plays on the selected sound device; when off, the original output is restored.',
    'Az EQ az Equalizer APO-n keresztül működik. Ha nem hallod a változást, az „Eszközök kiválasztása” gombbal ellenőrizd, hogy a fejhallgatód be van-e jelölve (a változás azonnal él, ha nem, kapcsold ki-be a hangeszközt).': 'The EQ works through Equalizer APO. If you do not hear the change, use "Choose devices" to check that your headset is ticked (the change applies at once; if not, switch the sound device off and on).',
    'Az Equalizer APO nincs telepítve.': 'Equalizer APO is not installed.',
    'Az Equalizer APO nincs telepítve: futtasd újra a telepítőt.': 'Equalizer APO is not installed: run the installer again.',
    'Az Equalizer APO telepítve van. Egyszeri összekapcsolás kell (a Windows rendszergazdai jóváhagyást kér), utána a Kheta Tool állítja az EQ-t.': 'Equalizer APO is installed. A one-time link-up is needed (Windows asks for administrator approval), after which Kheta Tool sets the EQ.',
    'Az ICC-profil, amit a Windows ehhez a monitorhoz használ.': 'The ICC profile Windows uses for this monitor.',
    'Az OpenRGB fut, de nem talált általa ismert RGB eszközt ezen a gépen.': 'OpenRGB is running but found no RGB device it knows on this computer.',
    'Az OpenRGB fut, de nem talált általa vezérelhető további eszközt': 'OpenRGB is running but found no further device it can control',
    'Az OpenRGB ingyenes, nyílt forrású program (openrgb.org, GPL-2.0), több mint 500 eszköz világítását ismeri (Logitech, Razer, Corsair, SteelSeries, HyperX, Redragon, ASUS, MSI…). A Kheta Tool a háttérben, ablak nélkül futtatja. Ha egy eszközöd itt sem jelenik meg, annak a vezérlését még senki nem fejtette vissza. Ha az OpenRGB-t magad futtatod (SDK szerver bekapcsolva), a kézi kapcsolattal is csatlakozhatsz.': 'OpenRGB is a free, open-source program (openrgb.org, GPL-2.0) that knows the lighting of over 500 devices (Logitech, Razer, Corsair, SteelSeries, HyperX, Redragon, ASUS, MSI…). Kheta Tool runs it in the background, without a window. If your device does not appear here either, nobody has reverse-engineered its control yet. If you run OpenRGB yourself (SDK server on), you can also connect with the manual connection.',
    'Az OpenRGB telepítve van, de nem fut.': 'OpenRGB is installed but not running.',
    'Az OpenRGB nincs telepítve. Futtasd újra a telepítőt (Kheta Tool Setup).': 'OpenRGB is not installed. Run the installer again (Kheta Tool Setup).',
    'Az OpenRGB most nem fut, mert ezen a gépen nem talált hozzá való eszközt. Új eszköz csatlakoztatásakor magától újra keres, a gombbal bármikor te is elindíthatod.': 'OpenRGB is not running now, because it found no device for it on this computer. When a new device is connected it searches again by itself, and you can start it any time with the button.',
    'A részletes szenzorok nincsenek telepítve': 'The detailed sensors are not installed',
    'A részletes szenzorok nem indultak el (a Windows-jóváhagyás elmaradt?).': 'The detailed sensors did not start (was the Windows approval missed?).',
    '● Fut (beépített mérő)': '● Running (built-in reader)',
    'A CPU, az alaplap, a memória és a lemezek szenzorait a Kheta Tool beépített mérője olvassa (a háttérben, ablak nélkül).': 'The sensors of the CPU, motherboard, memory and disks are read by the built-in reader of Kheta Tool (in the background, without a window).',
    'A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a lemezek hőmérsékletéhez és a ventilátorokhoz be kell kapcsolni a részletes szenzorokat (Windows-jóváhagyást kérhet).': 'The graphics card temperature is always shown. For the CPU, motherboard, memory and disk temperatures and for the fans turn on the detailed sensors (Windows may ask for approval).',
    'A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a lemezek hőmérsékletéhez és a ventilátorokhoz futtasd újra a telepítőt (Kheta Tool Setup).': 'The graphics card temperature is always shown. For the CPU, motherboard, memory and disk temperatures and for the fans run the installer again (Kheta Tool Setup).',
    'Az OpenRGB nem fut.': 'OpenRGB is not running.',
    'Az OpenRGB nem indult el.': 'OpenRGB did not start.',
    'Az OpenRGB nincs bekapcsolva. Bekapcsolva a Kheta Tool több mint 500 márkás eszköz világítását is felismeri és állítja – azoknál az eszközöknél is teljes támogatást adhat, amelyek most „Alap” szintűek.': 'OpenRGB is not turned on. When on, Kheta Tool also recognises and controls the lighting of over 500 branded devices – it can give full support even to devices that are now "Basic".',
    'Az OpenRGB nincs telepítve. Arch: sudo pacman -S openrgb. Debian / Ubuntu / Mint: a https://openrgb.org oldalról a hozzád való .deb csomag (sudo apt install ./fájl.deb). Telepítés után jelentkezz ki és be (udev-szabályok), majd nyomd meg újra ezt a gombot.': 'OpenRGB is not installed. Arch: sudo pacman -S openrgb. Debian / Ubuntu / Mint: the .deb package for your system from https://openrgb.org (sudo apt install ./file.deb). After installing, sign out and back in (udev rules), then press this button again.',
    'Az OpenRGB nincs telepítve: futtasd újra a telepítőt.': 'OpenRGB is not installed: run the installer again.',
    'Az RGB eszközök mentett színei és módjai törlődnek.': 'The saved colours and modes of the RGB devices are deleted.',
    'Az X11 nem fogadta el a billentyű-ismétlést (xset).': 'X11 did not accept the key repeat (xset).',
    'Az ablakban futó játékok is a modern, gyorsabb módot használják.': 'Games running in a window also use the modern, faster mode.',
    'Az asztali környezet nem fogadta el a beállítást.': 'The desktop environment did not accept the setting.',
    'Az egér': 'The mouse',
    'Az egér nem fogadta a parancsot.': 'The mouse did not accept the command.',
    'Az egér nem mentette el az aktív szintet, visszaállítottam.': 'The mouse did not save the active level, so I restored it.',
    'Az egér nem mentette el jól a DPI-t, visszaállítottam az előzőt.': 'The mouse did not save the DPI correctly, so I restored the previous one.',
    'Az egér világítása és beállításai az alapértékekre állnak.': 'The mouse lighting and settings return to the defaults.',
    'Az előzmények törölve.': 'The history was deleted.',
    'Az eredeti gomb funkciója ne működjön (átállítás)': 'The original function of the button should not work (remap)',
    'Az eredeti tartalom visszaállítva.': 'The original content was restored.',
    'Az eredmény a vágólapra másolva.': 'The result was copied to the clipboard.',
    'Az erős némítás kikapcsolja a mikrofont a rendszerben, így a Discord és a játékok biztosan nem hallanak. A jelszint méréséhez az oldal megnyitja a mikrofont (nem rögzít semmit), ezért közben a rendszer használatban lévőnek jelzi.': 'Hard mute turns the microphone off in the system, so Discord and games certainly cannot hear it. To measure the level the page opens the microphone (it records nothing), so the system shows it as in use meanwhile.',
    'Az eszköz a rendszer beállításaival (érzékenység, gépelés) kezelhető, a Kheta Tool nem küld rá parancsot.': 'The device can be managed with the system settings (sensitivity, typing); Kheta Tool sends it no commands.',
    'Az xrandr elutasította.': 'xrandr rejected it.',
    'Az érték nem lehet több soros.': 'The value cannot be multi-line.',
    'Az értékek az első mérés után jelennek meg (nyisd meg a Rendszer oldalt, vagy várj egy kicsit)': 'The values appear after the first measurement (open the System page, or wait a moment)',
    'Az összes programprofil törlődik.': 'Every program profile is deleted.',
    'Azok a programok, amelyeknek most nyitott hálózati kapcsolata van, adatforgalom szerint rendezve. Becsült érték: a Windows programonként csak a teljes (hálózati és lemez-) forgalmat adja meg.': 'Programs that have an open network connection right now, sorted by data rate. Estimated value: Windows reports only the total (network and disk) traffic per program.',
    'Azonnal érvényesül.': 'Takes effect at once.',
    'Azonosítás': 'Identify',
    'Azonosító': 'ID',
    'Bal alul': 'Bottom left',
    'Bal felül': 'Top left',
    'Bal és jobb gomb csere': 'Swap left and right button',
    'Balra melegebb (narancsos), jobbra hidegebb (kékesebb).': 'Left is warmer (orange), right is cooler (bluish).',
    'Basszus': 'Bass',
    'Be van kapcsolva a Bluetooth?': 'Is Bluetooth turned on?',
    'Bekapcsolva': 'On',
    'Bekapcsolva óta': 'Uptime',
    'Bekapcsolás a Kheta Toollal együtt': 'Start together with Kheta Tool',
    'Belső panel': 'Internal panel',
    'Bemenet': 'Input',
    'Bemenet váltása': 'Switch input',
    'Beolvasás és módosítás a Kheta Toolban…': 'Read in and edit in Kheta Tool…',
    'Beolvasás…': 'Read in…',
    'Beszéd': 'Speech',
    'Bezárás': 'Close',
    'Beállítva.': 'Set.',
    'Beállítás': 'Set',
    'Beállítások': 'Settings',
    'Beállítások betöltése indításkor': 'Load settings at start',
    'Billentyűkombináció': 'Key combination',
    'Billentyűnkénti / LED-enkénti színezés': 'Per-key / per-LED colouring',
    'Billentyűzet': 'Keyboard',
    'Billentyűzet (kicsi)': 'Keyboard (small)',
    'Billentyűzet beállítva.': 'Keyboard set.',
    'Bluetooth-keresés…': 'Bluetooth scan…',
    'Bluetooth-os szalagok keresése': 'Scan for Bluetooth strips',
    'Bármely billentyűhöz, a középső és az oldalsó egérgombokhoz rendelhetsz billentyűkombinációt, szöveget, felvett sorozatot, médiavezérlést, program indítását, vagy letilthatod a gombot. Módosítóval (Ctrl/Shift/Alt) együtt külön makró adható. Ha a makrók be vannak kapcsolva, az ablak bezárásakor a Kheta Tool a tálcán (az óra mellett) fut tovább.': 'To any key, the middle and the side mouse buttons you can assign a key combination, text, a recorded sequence, a media control, launching a program, or you can disable the button. With a modifier (Ctrl/Shift/Alt) a separate macro can be set. When macros are on, closing the window keeps Kheta Tool running in the tray (next to the clock).',
    'Bármelyik értéket a mellette lévő kis képernyő gombbal teheted ki vagy veheted le – a mérőórákon, a fogyasztásmérőben, a hőmérsékleteknél, a ventilátoroknál és a kártyákon is. A kijelző az egérrel bárhová húzható, a helyét megjegyzi, és a játék felett marad ablakos vagy keret nélküli (borderless) teljes képernyős módban. Kizárólagos teljes képernyős (exclusive fullscreen) módban a Windows nem enged más ablakot a játék fölé – ott állítsd a játékot keret nélkülire.': 'You can put any value on or take it off with the small screen button next to it – on the gauges, in the power meter, at the temperatures, the fans and the cards too. The display can be dragged anywhere with the mouse, remembers its place, and stays above the game in windowed or borderless fullscreen mode. In exclusive fullscreen Windows lets no other window over the game – set the game to borderless there.',
    'C: MEGHAJTÓ': 'DRIVE C:',
    'C:\\Program Files\\Gyártó\\program.exe   vagy   https://gyarto.hu/letoltes': 'C:\\\\Program Files\\\\Manufacturer\\\\program.exe   or   https://manufacturer.com/download',
    'CPU HŐMÉRSÉKLET': 'CPU TEMPERATURE',
    'CPU hő': 'CPU temp',
    'CPU órajel': 'CPU clock',
    'CPU – legmelegebb mag': 'CPU – hottest core',
    'CPU – átlag': 'CPU – average',
    'CPU-fogyasztás engedélyezése (jelszót kér)': 'Allow CPU power reading (asks for a password)',
    'Csak .exe programot, parancsikont (.lnk / .url) vagy https:// linket adhatsz meg.': 'You can only enter an .exe program, a shortcut (.lnk / .url) or an https:// link.',
    'Csak a 2. monitor': 'Only monitor 2',
    'Csak a DPI és az aktív szint blokk írható.': 'Only the DPI and the active-level block can be written.',
    'Csak a kiválasztott kimeneten': 'Only on the selected output',
    'Csak a szöveg nagysága, a többit nem változtatja (Windows: Kisegítő lehetőségek).': 'Only the size of the text, nothing else changes (Windows: Accessibility).',
    'Csak az 1. monitor': 'Only monitor 1',
    'Csak futtatható programot, .desktop indítót, AppImage-et vagy https:// linket adhatsz meg.': 'You can only enter an executable program, a .desktop launcher, an AppImage or an https:// link.',
    'Csak rendszerbeállítások (minden eszközzel biztonságos)': 'System settings only (safe with every device)',
    'Csatlakozik a gép a hálózathoz?': 'Is the computer connected to the network?',
    'Csatlakozás': 'Connect',
    'Csatlakozó': 'Connector',
    'Csatolók': 'Drivers',
    'Csillagok': 'Stars',
    'Csomagvesztés': 'Packet loss',
    'Csomagvesztés (%)': 'Packet loss (%)',
    'Csomagvesztés van: gyenge Wi-Fi-jel, rossz kábel vagy túlterhelt vonal okozhatja. Mérj kábelen, és próbáld újra.': 'There is packet loss: a weak Wi-Fi signal, a bad cable or an overloaded line can cause it. Test over a cable and try again.',
    'Csúcs (mérés óta)': 'Peak (since measuring began)',
    'Címkék': 'Labels',
    'DNS-keresés': 'DNS lookup',
    'DNS-kiszolgálók': 'DNS servers',
    'DPI beolvasva az egérből.': 'DPI read from the mouse.',
    'DPI beolvasása': 'Read DPI',
    'DPI elmentve az egérbe.': 'DPI saved to the mouse.',
    'DPI mentése az egérbe': 'Save DPI to the mouse',
    'DPI szintek': 'DPI levels',
    'Dupla kattintás ideje': 'Double-click time',
    'EQ bekapcsolva': 'EQ on',
    'EQ összekapcsolva.': 'EQ linked up.',
    'EQ: kikapcsolva': 'EQ: off',
    'EVision / Sonix billentyűzet-protokoll (világítás; pl. Trust GXT 864, Redragon, Glorious, Ajazz)': 'EVision / Sonix keyboard protocol (lighting; e.g. Trust GXT 864, Redragon, Glorious, Ajazz)',
    'Eddig': 'Until',
    'Effekt': 'Effect',
    'Egy kattintás: megméri a letöltést, a feltöltést és a pinget, és elmondja, mire elég a kapcsolatod. A mérés a Cloudflare nyilvános mérőszervereit használja, fiók nem kell.': "One click: it measures download, upload and ping, and tells you what your connection is good for. The test uses Cloudflare's public test servers, no account needed.",
    'Egy mentett vagy beépített kombó kerül az eszközökre (billentyűzet, egér, RGB, szalagok).': 'A saved or built-in combo is sent to the devices (keyboard, mouse, RGB, strips).',
    'Egy monitor van csatlakoztatva.': 'One monitor is connected.',
    'Egy programhoz kötött beállítások: indulásakor érvényesülnek, kilépésekor minden visszaáll': 'Settings tied to a program: they apply when it starts, everything is restored when it quits',
    'Egy sorban': 'In one row',
    'Egy szín vagy kombó minden eszközre egyszerre': 'One colour or combo for every device at once',
    'Egyik sem': 'None',
    'Egyszínű reakció': 'Single-colour reactive',
    'Egységes szín': 'Uniform colour',
    'Egyéb': 'Other',
    'Egyéb HID eszköz': 'Other HID device',
    'Egyéni szín': 'Custom colour',
    'Egyéni szín választása': 'Choose a custom colour',
    'Egér': 'Mouse',
    'Egér csatlakoztatva, világítás visszaállítva.': 'Mouse connected, lighting restored.',
    'Egér oldalgomb (előre)': 'Mouse side button (forward)',
    'Egér oldalgomb (hátra)': 'Mouse side button (back)',
    'Egér világítás beállítva.': 'Mouse lighting set.',
    'Egérpad': 'Mouse pad',
    'Egészséges': 'Healthy',
    'Eldobod a nem mentett módosításokat?': 'Discard the unsaved changes?',
    'Elhasznált adat': 'Data used',
    'Elrendezés': 'Layout',
    'Eltávolítás': 'Remove',
    'Elveszett kérések': 'Lost requests',
    'Előbb tallózd be a programot (vagy a mappáját) – weboldalt nem lehet beolvasni.': 'First browse to the program (or its folder) – a website cannot be read in.',
    'Előzmények': 'History',
    'Előzmények mentése': 'Save history',
    'Előzmények törlése': 'Delete history',
    'Előző szám': 'Previous track',
    'Energiaállapot': 'Power state',
    'Ennél a típusnál csak állandó szín állítható.': 'Only a steady colour can be set for this type.',
    'Ennél régebbi napi fájlokat törli (csak azokat).': 'Deletes daily files older than this (only those).',
    'Equalizer APO nincs telepítve': 'Equalizer APO is not installed',
    'Eredeti visszaállítása': 'Restore the original',
    'Eredmény másolása': 'Copy result',
    'Eredmények': 'Results',
    'Erős némítás': 'Hard mute',
    'Eszköz': 'Device',
    'Eszköz hozzáadása kézzel': 'Add a device manually',
    'Eszközök': 'Devices',
    'Eszközök kiválasztása (Equalizer APO)': 'Choose devices (Equalizer APO)',
    'Esőcseppek': 'Raindrops',
    'Ettől': 'From',
    'Extázis': 'Ecstasy',
    'Ez a fájl nem létezik.': 'This file does not exist.',
    'Ez a fájltípus csak olvasható itt – megnyithatod az alapértelmezett szerkesztőben.': 'This file type is read-only here – you can open it in the default editor.',
    'Ez a fájltípus nem módosítható itt.': 'This file type cannot be edited here.',
    'Ez a monitor': 'This monitor',
    'Ez a monitor (vagy a kábel / a videókártya) nem támogatja a HDR-t': 'This monitor (or the cable / graphics card) does not support HDR',
    'Ez a monitor nem engedi a kábelen át (DDC/CI) a beállítást. Kapcsold be a monitor saját menüjében a „DDC/CI” opciót, vagy használd a monitor gombjait.': 'This monitor does not allow setting through the cable (DDC/CI). Turn on the "DDC/CI" option in the monitor\'s own menu, or use the monitor\'s buttons.',
    'Ez a mód saját színeket használ, a választott szín nem hat rá.': 'This mode uses its own colours, the chosen colour has no effect.',
    'Ez a processzor nem ad energiaszámlálót (RAPL).': 'This processor provides no energy counter (RAPL).',
    'Ez az asztali környezet nem GNOME-kompatibilis (GSettings): állítsd a rendszerbeállításokban (KDE: Rendszerbeállítások → Egér / Billentyűzet).': 'This desktop environment is not GNOME-compatible (GSettings): set it in the system settings (KDE: System Settings → Mouse / Keyboard).',
    'Ez az effekt saját színeket használ.': 'This effect uses its own colours.',
    'Ez az eszköz nem kompatibilis ezzel a vezérlővel (hiányzik a vezérlő csatornája), ezért biztonsági okból nem rendelem hozzá. Válaszd a „Csak rendszerbeállítások” lehetőséget.': 'This device is not compatible with this controller (its control channel is missing), so for safety I do not assign it. Choose "System settings only".',
    'Ezt a monitor vagy a videókártya nem támogatja ebben a kombinációban.': 'The monitor or graphics card does not support this in this combination.',
    'Ezt állítsd': 'Set this',
    'FIGYELEM: az összes makró törlődik.': 'WARNING: all macros are deleted.',
    'Fejhallgató': 'Headset',
    'Fejhallgató fénye': 'Headset light',
    'Fejhallgató-tartó': 'Headset stand',
    'Fekvő': 'Landscape',
    'Fekvő, fordított': 'Landscape, flipped',
    'Felbontás': 'Resolution',
    'Felbontás és Hz': 'Resolution and Hz',
    'Felhasználói': 'Custom',
    'Felhőmentés, nagy fájlok küldése': 'Cloud backup, sending large files',
    'Felismert billentyűzetek és egerek': 'Detected keyboards and mice',
    'Felismert perifériák és a támogatásuk': 'Detected peripherals and their support',
    'Felismerés bekapcsolása (RGB eszközök)': 'Turn on detection (RGB devices)',
    'Felismerés…': 'Detecting…',
    'Feltöltés': 'Upload',
    'Feltöltés (Mbit/s)': 'Upload (Mbit/s)',
    'Feltöltés mérése…': 'Measuring upload…',
    'Felvett billentyűsorozat': 'Recorded key sequence',
    'Mobilnetnél vagy korlátos csomagnál válaszd a „Kímélő” mérést. Közben ne töltsön semmi más a gépen.': 'On mobile data or a limited plan choose the “Gentle” test. Nothing else should download on this PC meanwhile.',
    'Figyelmeztetés': 'Warning',
    'Fizikai méret': 'Physical size',
    'Foglalat': 'Socket',
    'Foglalatok': 'Sockets',
    'Fogyasztás': 'Power draw',
    'Fogyasztás a konnektorból (0 = nincs határ)': 'Power draw from the wall (0 = no limit)',
    'Fogyasztás: alkatrészek összesen': 'Power: components in total',
    'Fogyasztás: egész gép (konnektorból)': 'Power: whole computer (from the wall)',
    'Fogyasztás: energia és költség a mérés óta': 'Power: energy and cost since measuring began',
    'Fogyasztásmérő': 'Power meter',
    'Folyamatban…': 'In progress…',
    'Folyamatosan fájlba írja a kiválasztott értékeket (fogyasztás, terhelés, hőmérsékletek, ventilátorok…), soronként egy mintát. A kritikus értéket külön kiemeli a fájlban („!!! KRITIKUS”), és üzenetet is küld. Naponta új fájl készül; a régieket törli.': 'Continuously writes the selected values (power, load, temperatures, fans…) to a file, one sample per line. A critical value is highlighted in the file ("!!! CRITICAL") and a message is sent. A new file is made every day; old ones are deleted.',
    'Fordított irány': 'Reverse direction',
    'Forgalom': 'Traffic',
    'Forgás (ellentétes)': 'Spin (counter-clockwise)',
    'Forgás (óramutató)': 'Spin (clockwise)',
    'Frissítés letöltése…': 'Downloading update…',
    'Frissítés most': 'Update now',
    'Frissítés': 'Refresh',
    'Frissítési frekvencia': 'Refresh rate',
    'Fut (LibreHardwareMonitor)': 'Running (LibreHardwareMonitor)',
    'Futó folyamatok': 'Running processes',
    'Fájl megnyitása': 'Open file',
    'Fény színe a képen': 'Light colour in the picture',
    'Fényerő': 'Brightness',
    'Fényerő (szoftveres)': 'Brightness (software)',
    'Fényerő minden monitoron': 'Brightness on every monitor',
    'Fényerő és kép': 'Brightness and picture',
    'Fényerő-kiegyenlítés': 'Brightness balance',
    'Fölötte': 'Above',
    'Fő monitor': 'Main monitor',
    'GPU HŐMÉRSÉKLET': 'GPU TEMPERATURE',
    'GPU hő': 'GPU temp',
    'GPU ventilátor': 'GPU fan',
    'GPU órajel': 'GPU clock',
    'Genesis Thor 303 (fehér)': 'Genesis Thor 303 (white)',
    'Genesis Thor 303 protokoll (világítás, 19 effekt)': 'Genesis Thor 303 protocol (lighting, 19 effects)',
    'Gomb felvétele…': 'Record a button…',
    'Gomb letiltása': 'Disable the button',
    'Gombkiosztás és makrók – bármilyen billentyűzethez és egérhez': 'Button mapping and macros – for any keyboard and mouse',
    'Gombnevek: ctrl, shift, alt, win, enter, esc, tab, space, f1–f24, nyilak (up/down/left/right), betűk és számok. Pl. a Discord némítás gyorsgombjához.': 'Key names: ctrl, shift, alt, win, enter, esc, tab, space, f1–f24, arrows (up/down/left/right), letters and digits. E.g. for the Discord mute hotkey.',
    'Kímélő (legfeljebb 15 MB)': 'Gentle (at most 15 MB)',
    'Gyors ötletek': 'Quick ideas',
    'Gyorsbillentyűk': 'Hotkeys',
    'Gyorsbillentyűk bekapcsolva': 'Hotkeys on',
    'Gyorsítótár': 'Cache',
    'Gyári RGB-programot (Armoury Crate, MSI Center, RGB Fusion, iCUE, NZXT CAM…) nem találtam': 'I found no factory RGB program (Armoury Crate, MSI Center, RGB Fusion, iCUE, NZXT CAM…)',
    'Gyári program beolvasása': 'Read in the factory program',
    'Gyári program elmentve.': 'Factory program saved.',
    'Gyári program kiválasztása': 'Choose the factory program',
    'Gyári program megnyitva.': 'Factory program opened.',
    'Gyári program törölve.': 'Factory program removed.',
    'Gyári program vagy letöltési oldal megadása': 'Enter the factory program or download page',
    'Gyári program ►': 'Factory program ►',
    'Gyári program…': 'Factory program…',
    'Gyártás éve': 'Year of manufacture',
    'Gyártó (kód)': 'Manufacturer (code)',
    'GÉPHÁZ RGB (ALAPLAP, VENTILÁTOROK, MEMÓRIA, VIDEÓKÁRTYA)': 'CASE RGB (MOTHERBOARD, FANS, MEMORY, GRAPHICS CARD)',
    'Gép': 'Machine',
    'Gép működik': 'Uptime',
    'Gép neve': 'Computer name',
    'Gépház': 'Case',
    'Görgetés (sor)': 'Scroll (lines)',
    'HANGSZÍNSZABÁLYZÓ (EQ)': 'EQUALIZER (EQ)',
    'HD videó (YouTube, Netflix)': 'HD video (YouTube, Netflix)',
    'HDR bekapcsolva ennyire fényes a hagyományos kép.': 'With HDR on, this is how bright the traditional picture is.',
    'HDR és színek': 'HDR and colours',
    'Ha a Kheta Tool ezt az eszközt nem tudja teljesen vezérelni, itt megadhatod a gyártó saját programját vagy a letöltési oldalát. Utána egy gombbal megnyithatod innen. A Kheta Tool csak azt nyitja meg, amit itt megadsz; magától semmit nem tölt le és nem futtat.': "If Kheta Tool cannot fully control this device, you can enter the manufacturer's own program or download page here. Then you can open it from here with one button. Kheta Tool opens only what you enter here; it never downloads or runs anything on its own.",
    'Ha a keresés nem találja (pl. másik hálózatrészen van), add meg a címét: WiFi-nél az IP-címét (a routerben vagy az appban látod), Bluetooth-nál a címét (pl. BE:58:00:12:34:56).': 'If the search does not find it (e.g. it is on another network segment), enter its address: for WiFi its IP address (see it in the router or the app), for Bluetooth its address (e.g. BE:58:00:12:34:56).',
    'Ha a kép túl sárgás vagy kékes, itt finomíthatod. Középen (50) a gyári.': 'If the picture is too yellowish or bluish you can fine-tune it here. In the middle (50) is the factory setting.',
    'Ha két monitor ugyanazon az értéken más fényes, itt korrigálhatod. A korrekció minden olyan fényerő-állításnál érvényesül, amit a Kheta Tool az összes monitoron egyszerre végez (az alábbi csúszka, a programprofilok). A gyorsbillentyűk mindegyik monitoron a saját szintjéhez képest lépnek.': 'If two monitors look different at the same value, you can correct it here. The correction applies to every brightness change Kheta Tool makes on all monitors at once (the slider below, the program profiles). The hotkeys step each monitor from its own level.',
    'Hagyományos (SDR) tartalom fényereje': 'Brightness of traditional (SDR) content',
    'Hang': 'Sound',
    'Hangbeállítások megnyitása': 'Open sound settings',
    'Hangerő': 'Volume',
    'Hangerő fel': 'Volume up',
    'Hangerő le': 'Volume down',
    'Hangeszközök': 'Sound devices',
    'Hangszínszabályzó (EQ)': 'Equalizer (EQ)',
    'Hangszóró': 'Speaker',
    'Használt': 'Used',
    'Helyed (a szolgáltató szerint)': 'Your location (according to the provider)',
    'Helyi IP-cím': 'Local IP address',
    'Hibás': 'Faulty',
    'Hogyan működik?': 'How does it work?',
    'Hozzáadás': 'Add',
    'Hozzáadás ezzel': 'Add with',
    'Hozzárendelés…': 'Assign…',
    'Hullám 2': 'Wave 2',
    'Hullám 3': 'Wave 3',
    'Hullám 4': 'Wave 4',
    'Hullám 5': 'Wave 5',
    'Hullám balról jobbra': 'Wave left to right',
    'Hullámzás': 'Ripple',
    'Hálózat': 'Network',
    'Hálózat felmérése…': 'Surveying the network…',
    'Hálózat típusa': 'Network type',
    'Hálózat és kijelzők': 'Network and displays',
    'Hálózathasználat programonként': 'Network use by program',
    'Hálózati forgalom': 'Network traffic',

    'Hó': 'Snow',
    'Hőmérsékletek': 'Temperatures',
    'Hűtő': 'Cooler',
    'IP-cím vagy Bluetooth-cím': 'IP address or Bluetooth address',
    'Idő': 'Time',
    'Igen, elérhető': 'Yes, reachable',
    'Indirect (kábeles)': 'Indirect (wired)',
    'Indirect (vezetéknélküli)': 'Indirect (wireless)',
    'Indítsd újra a hangszervert (vagy jelentkezz ki és be), hogy az EQ betöltődjön.': 'Restart the sound server (or sign out and back in) so the EQ loads.',
    'Indítás': 'Start',
    'Az OpenRGB nem indult el: a Windows engedélykérésére nem jött igen.': 'OpenRGB did not start: the Windows prompt was not accepted.',
    'Indítás bejelentkezéskor': 'Start at sign-in',
    'Indítás…': 'Starting…',
    'Indítás… (Windows-jóváhagyás)': 'Starting… (Windows approval)',
    'Indító gomb': 'Trigger button',
    'Instant chipes egér protokoll (világítás + DPI, pl. ISY IGM-4000/4500)': 'Instant-chip mouse protocol (lighting + DPI, e.g. ISY IGM-4000/4500)',
    'Internetsebesség mérése': 'Internet speed test',
    'Internetsebesség, ping és a hálózatod minden adata': 'Internet speed, ping and everything about your network',
    'Internetszolgáltató': 'Internet provider',
    'Ismeretlen eszköz': 'Unknown device',
    'Ismeretlen protokoll – add hozzá kézzel egy protokollal.': 'Unknown protocol – add it manually with a protocol.',
    'Ismétlési késleltetés': 'Repeat delay',
    'Ismétlési sebesség': 'Repeat speed',
    'Jelentés másolása a vágólapra': 'Copy report to the clipboard',
    'Jelszint': 'Level',
    'Jitter (ingadozás)': 'Jitter (variation)',
    'Jobb alul': 'Bottom right',
    'Jobb felül': 'Top right',
    'Játék (lépések)': 'Gaming (steps)',
    'Jó kapcsolat': 'Good connection',
    'Kapcsolati sebesség': 'Link speed',
    'Kapcsolódva': 'Connected',
    'Kapcsolódás': 'Connect',
    'Kattints a gombokra/LED-ekre az ecset színével festéshez, majd nyomd meg az Alkalmaz gombot': 'Click the keys/LEDs to paint them with the brush colour, then press Apply',
    'Kattints az alkalmazáshoz': 'Click to apply',
    'Kattints egy monitorra a kiválasztásához. A számok a monitorok sorszámai (az „Azonosítás” gomb mutatja a képernyőn).': 'Click a monitor to select it. The numbers are the monitors\' serial numbers (the "Identify" button shows them on screen).',
    'Keresés': 'Scan',
    'Keresés az értékek között…': 'Search among the values…',
    'Keresés…': 'Search…',
    'Keresés… (6 mp)': 'Scanning… (6 s)',
    'Keresés… (8 mp)': 'Scanning… (8 s)',
    'Kheta Tool saját vezérlő: világítás, effektek': "Kheta Tool's own controller: lighting, effects",
    'Kheta Tool – a háttérben fut (makrók / képernyő-kijelző / adatnapló)': 'Kheta Tool – running in the background (macros / on-screen display / data log)',
    'Kheta Tool – kritikus érték': 'Kheta Tool – critical value',
    'Kheta Tool – képernyő-kijelző': 'Kheta Tool – on-screen display',
    'Kheta Tool – rendszerjelentés': 'Kheta Tool – system report',
    'Ki/be gyorsbillentyű': 'On/off hotkey',
    'Kiber': 'Cyber',
    'Kicsi': 'Small',
    'Kijelző': 'Display',
    'Kikapcsolva': 'Off',
    'Kikapcsolva a Windows nem használja, de a kábel marad. Legalább egy monitornak be kell maradnia.': 'When off, Windows does not use it but the cable stays. At least one monitor must stay on.',
    'Kilépés': 'Quit',
    'Kimenet': 'Output',
    'Kimenetek megnyitása': 'Open outputs',
    'Kiterjesztés (két külön képernyő)': 'Extend (two separate screens)',
    'Kiváló kapcsolat': 'Excellent connection',
    'Kombó törlése': 'Delete combo',
    'Kombók': 'Combos',
    'Kontraszt': 'Contrast',
    'Kritikus határok (ennél nagyobb értéknél kiemeli)': 'Critical limits (values above are highlighted)',
    'Kék': 'Blue',
    'Kép': 'Picture',
    'Képernyő-kijelző (játék közben)': 'On-screen display (while gaming)',
    'Képernyő-kijelző bekapcsolva': 'On-screen display on',
    'Képátló': 'Screen size',
    'Kész színösszeállítások: kattintásra a billentyűzet, az egér, a fejhallgató, a gépház és a LED-szalagok is átváltanak (amelyiknél be van jelölve: „A kombók és a Szinkron is állítsák”). A jelenlegi beállítást elmentheted saját kombóként.': 'Ready-made colour schemes: with one click the keyboard, mouse, headset, case and LED strips all switch (those that have "Combos and Sync also control it" ticked). You can save the current setup as your own combo.',
    'A mérés kész': 'Test finished',
    'erős jel': 'strong signal',
    'közepes jel': 'medium signal',
    'gyenge jel': 'weak signal',
    'tévé': 'TV',
    'billentyűzet, egér vagy kontroller': 'keyboard, mouse or controller',
    'Apple-eszköz': 'Apple device',
    'Windows-gép': 'Windows PC',
    'Samsung-eszköz': 'Samsung device',
    'LG-eszköz': 'LG device',
    'Google-eszköz': 'Google device',
    '▲  Elrejtés': '▲  Hide',
    'Egyik közeli eszköz sem tűnik szalagnak. Kapcsold be a szalagot, vidd közelebb a géphez, és keress újra.': 'None of the nearby devices looks like a strip. Turn the strip on, move it closer to the PC and search again.',
    'Színtisztítás': 'Colour purity',
    'Ha az egéren a narancs sárgának, a zöld türkiznek vagy a lila fehérnek látszik, húzd feljebb, amíg jó nem lesz. 0 = nincs javítás.': 'If orange looks yellow, green looks turquoise or violet looks white on the mouse, move it up until it is right. 0 = no correction.',
    'Feljebb': 'Move up',
    'Lejjebb': 'Move down',
    'Levétel a kijelzőről': 'Remove from the display',
    'Kész.': 'Ready.',
    'Kész. Jelentkezz ki és be újra (vagy indítsd újra a gépet), hogy a változás érvényesüljön.': 'Done. Sign out and back in (or restart the computer) for the change to take effect.',
    'Készen áll a mérésre.': 'Ready to measure.',
    'Később': 'Later',
    'Kézi hozzáadás': 'Add manually',
    'Kézi kapcsolat (cím:port)': 'Manual connection (address:port)',
    'Kígyó': 'Snake',
    'Körbefutás': 'Chase',
    'Következő szám': 'Next track',
    'Közepes': 'Medium',
    'Közepes kapcsolat': 'Average connection',
    'Középső egérgomb': 'Middle mouse button',
    'Középső gomb → Lejátszás/szünet': 'Middle button → Play/pause',
    'LED-szalagok': 'LED strips',
    'Lapozó': 'Page file',
    'Lapozófájl': 'Page file',
    'Lejátszás / szünet': 'Play / pause',
    'Lemez olvasás / írás': 'Disk read / write',
    'Lemezforgalom': 'Disk traffic',
    'Letöltés': 'Download',
    'Letöltés (Mbit/s)': 'Download (Mbit/s)',
    'Letöltés mérése…': 'Measuring download…',
    'Leállítás': 'Stop',
    'Lopakodó': 'Stealth',
    'Lélegzés': 'Breathing',
    'Lélegzés (többszínű)': 'Breathing (multicolour)',
    'MAC-cím': 'MAC address',
    'MB/s (ennyi a fájlletöltés sebessége)': 'MB/s (the speed of a file download)',
    'MEMÓRIA': 'MEMORY',
    'Magok / szálak': 'Cores / threads',
    'Makró': 'Macro',
    'Makró / gombkiosztás': 'Macro / button mapping',
    'Makró mentve.': 'Macro saved.',
    'Makró törölve.': 'Macro deleted.',
    'Makró-hozzáférés engedélyezése (jelszót kér)': 'Allow macro access (asks for a password)',
    'Makrók': 'Macros',
    'Makrók bekapcsolva': 'Macros on',
    'Mappa megnyitása': 'Open the folder',
    'Mappa módosítása…': 'Change the folder…',
    'Mappát adtál meg – programot nem lehet indítani.': 'You entered a folder – a program cannot be started.',
    'Mbit/s (az internetszolgáltatók így adják meg)': 'Mbit/s (how internet providers state it)',
    'Megjelenített értékek (sorrendben)': 'Values shown (in order)',
    'Megjelenítés a képernyőn (játék közben is)': 'Show on screen (also while gaming)',
    'Megnyitás': 'Open',
    'Megtartom': 'Keep',
    'Megállítás…': 'Stopping…',
    'Megőrzés': 'Keep',
    'Melyik csatlakozóról jöjjön a kép. Csak a monitor által felajánlott bemenetek jelennek meg. A jelet a monitor nem árulja el a gépnek, ezért csak akkor válts, ha tudod, hogy a másik bemeneten van jel.': 'Which connector the picture should come from. Only the inputs the monitor offers are shown. The monitor does not tell the computer which has a signal, so switch only if you know the other input has one.',
    'Memória': 'Memory',
    'Memória használat': 'Memory usage',
    'Memória használata': 'Memory usage',
    'Mennyi idő után és milyen gyorsan ismétlődik egy lenyomva tartott billentyű. Minden billentyűzetre érvényes.': 'How long a held key waits and how fast it repeats. Applies to every keyboard.',
    'Mennyire világít a kép.': 'How bright the picture is.',
    'Mentés': 'Save',
    'Mentés CSV-fájlba': 'Save to CSV file',
    'Mi kerüljön a naplóba': 'What goes into the log',
    'Mikrofon': 'Microphone',
    'Mikrofon némítása': 'Mute microphone',
    'Minden Bluetooth': 'Every Bluetooth',
    'Minden WiFi-eszköz': 'Every WiFi device',
    'Minden a gépedről: hőmérsékletek, terhelés, alkatrészek': 'Everything about your computer: temperatures, load, components',
    'Minden fájl (*)': 'All files (*)',
    'Minden közeli eszköz (szűrés nélkül)': 'Every nearby device (no filter)',
    'Minden márka világítása az OpenRGB-n keresztül': "Every brand's lighting through OpenRGB",
    'Minden mért érték': 'Every measured value',
    'Mintavétel': 'Sampling',
    'Minél nagyobb a felbontás, annál élesebb a kép, de annál kisebb a szöveg. A legnagyobb a monitor saját (natív) felbontása.': "The higher the resolution, the sharper the picture but the smaller the text. The largest is the monitor's own (native) resolution.",
    'Minél több Hz, annál simább a mozgás (játékhoz és görgetéshez a legnagyobb a legjobb). Nagyobb Hz több áramot fogyaszthat.': 'The more Hz, the smoother the motion (for games and scrolling the highest is best). Higher Hz may use more power.',
    'Mire elég a kapcsolatod?': 'What is your connection good for?',
    'Mit jelent?': 'What does it mean?',
    'Monitor fényereje': 'Monitor brightness',
    'Monitor kontrasztja': 'Monitor contrast',
    'Monitorok': 'Monitors',
    'Most egy program sem használja a hálózatot': 'No program is using the network right now',
    'Most nincs aktív profil': 'No profile is active now',
    'Mozi': 'Movie',
    'Mutató pontosítása (gyorsítás)': 'Enhance pointer precision (acceleration)',
    'Mutató sebessége': 'Pointer speed',
    'Másik felbontás…': 'Another resolution…',
    'Másolás (ugyanaz a kép)': 'Duplicate (the same picture)',
    'Mátrix': 'Matrix',
    'Médiavezérlés': 'Media control',
    'Még nincs eredmény: indíts egy mérést.': 'No result yet: start a test.',
    'Még nincs kiválasztott érték': 'No value is selected yet',
    'Még nincs mai napló: kapcsold be a naplózást, és várj egy mintavételt.': 'There is no log for today yet: turn logging on and wait for one sample.',
    'Még nincs makró. Kattints az „Új makró” gombra, vagy válassz egy ötletet lent.': 'There is no macro yet. Click "New macro", or choose an idea below.',
    'Még nincs mentett eredeti állapot ehhez a monitorhoz.': 'There is no saved original state for this monitor yet.',
    'Még nincs mentett mérés.': 'There is no saved test yet.',
    'Még nincs profil. Kattints az „Új profil” gombra.': 'No profile yet. Click "New profile".',
    'Mégse': 'Cancel',
    'Méret (nagyítás)': 'Size (scaling)',
    'Mértékegység': 'Unit',
    'Mérés': 'Test',
    'Mérőszerver': 'Test server',
    'Mód': 'Mode',
    'Módosítások mentése': 'Save changes',
    'Művelet': 'Action',
    'Nagy': 'Large',
    'Nagyon nagy': 'Very large',
    'Napló mappája': 'Log folder',
    'Mai napló megnyitása': "Open today's log",
    'Ecset': 'Brush',
    'Naplózás bekapcsolva': 'Logging on',
    'Natív': 'Native',
    'Nem elérhető': 'Not reachable',
    'iLink lámpa': 'iLink lamp',
    'Hideg fehér': 'Cold white',
    'Fehér': 'White',
    'Meleg fehér': 'Warm white',
    'Ha a lámpa színre állítva elalszik, csak fehéren tud világítani: válassz fehéret.': 'If the lamp goes dark when set to a colour, it can only glow white: choose a white.',
    'A lámpa nem elérhető Bluetooth-on. Zárd be a telefonos appot (egyszerre csak egy eszköz csatlakozhat hozzá), áramtalanítsd a lámpát 10 másodpercre, vidd közelebb a géphez, és próbáld újra.': 'The lamp cannot be reached over Bluetooth. Close the phone app (only one device can be connected at a time), unplug the lamp for 10 seconds, bring it closer to the PC and try again.',
    'Nem ismerem fel a vezérlését (szolgáltatások: ': 'I do not recognise its control (services: ',
    'Nem ismerem fel a vezérlését – válassz protokollt a „Hozzáadás ezzel” listában.': 'I do not recognise its control – choose a protocol in the "Add with" list.',
    'Nem lassul be teli vonalon sem': 'Does not slow down even on a full line',
    'Nem mentett módosítás': 'Unsaved change',
    'Nem sikerült összekapcsolni az Equalizer APO-val.': 'Could not link up with Equalizer APO.',
    'Nem sikerült.': 'Failed.',
    'Nem találom a hangeszközt.': 'I cannot find the sound device.',
    'Nem találom a mikrofont.': 'I cannot find the microphone.',
    'Nem találom a támogatott billentyűzetet.': 'I cannot find a supported keyboard.',
    'Nem találom a támogatott egeret.': 'I cannot find a supported mouse.',
    'Nem találtam billentyűzetet vagy egeret': 'I found no keyboard or mouse',
    'Nem találtam csatlakoztatott monitort.': 'I found no connected monitor.',
    'Nem változik': 'No change',
    'Neon lila': 'Neon purple',
    'Nincs': 'None',
    'Nincs a listán – azonosító megadása…': 'Not in the list – enter an ID…',
    'Nincs csatlakoztatva': 'Not connected',
    'Nincs elérhető eszköz': 'No device available',
    'Nincs hangeszköz': 'No sound device',
    'Nincs internetkapcsolat (a mérőszerver nem érhető el).': 'No internet connection (the test server cannot be reached).',
    'Nincs jogod a /dev/input/event* olvasásához: jelentkezz ki és be újra, vagy add magad az input csoporthoz (sudo usermod -aG input $USER).': 'You have no permission to read /dev/input/event*: sign out and back in, or add yourself to the input group (sudo usermod -aG input $USER).',
    'Nincs jogod a /dev/uinput használatához. A Kheta Tool csomag udev-szabályt telepít hozzá: jelentkezz ki és be újra, vagy add magad az input csoporthoz (sudo usermod -aG input $USER).': 'You have no permission to use /dev/uinput. The Kheta Tool package installs a udev rule for it: sign out and back in, or add yourself to the input group (sudo usermod -aG input $USER).',
    'Nincs jogosultság a fájl írásához. Indítsd a Kheta Toolt rendszergazdaként, vagy módosítsd a program saját felületén.': "No permission to write the file. Start Kheta Tool as administrator, or change it in the program's own interface.",
    'Nincs mentés ehhez a fájlhoz.': 'There is no backup for this file.',
    'Nincs olvasható hőmérséklet-szenzor.': 'No readable temperature sensor.',
    'Nincs tipp: a kapcsolatod rendben van.': 'No tips: your connection is fine.',
    'Nincs támogatott világítású eszköz csatlakoztatva.': 'No device with supported lighting is connected.',
    'Nincs változtatás megadva.': 'No change specified.',
    'Normál': 'Normal',
    'Normál (legfeljebb 40 MB)': 'Normal (at most 40 MB)',
    'Nullázás': 'Reset',
    'Nyelv': 'Language',
    'Nyelv / Language': 'Language',
    'Nyilvános IP-cím': 'Public IP address',
    'Nyomd meg a Felvétel gombot, gépeld be a sorozatot (az időzítést is rögzíti), majd Stop.': 'Press Record, type the sequence (the timing is recorded too), then Stop.',
    'Nyomd meg a gombot (billentyű, középső vagy oldalsó egérgomb)…': 'Press the button (key, middle or side mouse button)…',
    'Néhány gyorsbillentyű foglalt (másik program használja), válassz másik módosítót.': 'Some hotkeys are taken (another program uses them), choose a different modifier.',
    'Némítás': 'Mute',
    'Név': 'Name',
    'Név (pl. Asztal alatti szalag)': 'Name (e.g. Under-desk strip)',
    'Név a rendszerben': 'Name in the system',
    'Névtelen': 'Unnamed',
    'Névtelen Bluetooth-eszköz': 'Unnamed Bluetooth device',
    'Oldalgomb (előre) → Másolás': 'Side button (forward) → Copy',
    'Oldalgomb (hátra) → Beillesztés': 'Side button (back) → Paste',
    'Online játék': 'Online gaming',
    'OpenRGB bekapcsolása': 'Turn on OpenRGB',
    'OpenRGB eszközök beolvasva.': 'OpenRGB devices read in.',
    'OpenRGB indítása rendszergazdaként': 'Start OpenRGB as administrator',
    'OpenRGB kapcsolat': 'OpenRGB connection',
    'OpenRGB nincs telepítve': 'OpenRGB is not installed',
    'OpenRGB nincs telepítve (futtasd újra a telepítőt)': 'OpenRGB is not installed (run the installer again)',
    'OpenRGB rendszergazdaként fut – a gépház eszközei beolvasva.': 'OpenRGB runs as administrator – the case devices were read in.',
    'OpenRGB telepítési útmutató': 'OpenRGB setup guide',
    'Optimalizálás ablakos játékokhoz': 'Optimisations for windowed games',
    'PawnIO driver oldalának megnyitása': 'Open the PawnIO driver page',
    'Perifériavezérlő': 'Peripheral controller',
    'Ping (késés)': 'Ping (latency)',
    'Ping mérése…': 'Measuring ping…',
    'Ping terhelés alatt (A–F)': 'Ping under load (A–F)',
    'Piros': 'Red',
    'Processzor': 'Processor',
    'Processzor (CPU)': 'Processor (CPU)',
    'Processzor hőmérséklet': 'CPU temperature',
    'Processzor hőmérséklete': 'CPU temperature',
    'Processzor terhelés': 'CPU load',
    'Processzor terhelése': 'CPU load',
    'Processzor órajel': 'CPU clock',
    'Profil törlése': 'Delete profile',
    'Program': 'Program',
    'Program / weboldal megnyitása': 'Open a program / website',
    'Program kiválasztása': 'Choose a program',
    'Program megnyitása': 'Open program',
    'Programok (*.exe *.lnk *.bat);;Minden fájl (*)': 'Programs (*.exe *.lnk *.bat);;All files (*)',
    'Programok (*.exe *.lnk *.url);;Minden fájl (*)': 'Programs (*.exe *.lnk *.url);;All files (*)',
    'Programok (*.exe);;Minden fájl (*)': 'Programs (*.exe);;All files (*)',
    'Programok és indítók (*.desktop *.AppImage *.appimage);;Minden fájl (*)': 'Programs and launchers (*.desktop *.AppImage *.appimage);;All files (*)',
    'Programprofil': 'Program profile',
    'Programprofilok': 'Program profiles',
    'RGB eszköz': 'RGB device',
    'RGB eszközök': 'RGB devices',
    'RGB eszközök (OpenRGB – minden márka)': 'RGB devices (OpenRGB – every brand)',
    'RGB eszközök oldal': 'RGB devices page',
    'Reakció': 'Reactive',
    'Rendszer': 'System',
    'Rendszergazdaként fut': 'Running as administrator',
    'Rendszerjelentés a vágólapra másolva.': 'System report copied to the clipboard.',
    'Router (átjáró)': 'Router (gateway)',
    'Router elérése': 'Reaching the router',
    'Rádió típusa': 'Radio type',
    'Rádiótípus': 'Radio type',
    'Részletes szenzorok bekapcsolva.': 'Detailed sensors turned on.',
    'Részletes szenzorok bekapcsolása': 'Turn on detailed sensors',
    'SEBESSÉG': 'SPEED',
    'Saját kombó': 'My combo',
    'Sebesség': 'Speed',
    'Sorozatszám': 'Serial number',
    'Streamelés (Twitch, YouTube Live)': 'Streaming (Twitch, YouTube Live)',
    'Szerkesztés': 'Edit',
    'Szinkron': 'Sync',
    'Szivárvány': 'Rainbow',
    'Szivárvány hullám': 'Rainbow wave',
    'Szín': 'Colour',
    'Szín kiválasztása': 'Choose a colour',
    'Szín-egyensúly (piros, zöld, kék)': 'Colour balance (red, green, blue)',
    'Színciklus': 'Colour cycle',
    'Színes értékek': 'Coloured values',
    'Színhőmérséklet': 'Colour temperature',
    'Színmélység': 'Colour depth',
    'Színmód (a monitor saját előbeállítása)': "Colour mode (the monitor's own preset)",
    'Színprofil': 'Colour profile',
    'Színprofil beállítva.': 'Colour profile set.',
    'Színváltó': 'Colour changer',
    'Szöveg beírása': 'Type text',
    'Szöveg mérete': 'Text size',
    'Szöveg és játékok': 'Text and games',
    'Szűrő bekapcsolva': 'Filter on',
    'Sáv': 'Band',
    'Sík': 'Flat',
    'Sötét': 'Dark',
    'Tallózás…': 'Browse…',
    'Letöltöd most? A program közben nem indul újra, az új verzió a következő indításkor nyílik meg.': 'Download it now? The program does not restart, the new version opens at the next start.',
    'Telepítve': 'Installed',
    'Telepítési útmutató': 'Setup guide',
    'Teli vonalon nagyon megugrik a késés (bufferbloat): ilyenkor a letöltés közben a játék és a videóhívás is akadozik. Ha a routered tudja, kapcsold be az SQM / Smart Queue / QoS funkciót.': 'Latency jumps a lot on a full line (bufferbloat): then games and video calls stutter while downloading. If your router can, turn on SQM / Smart Queue / QoS.',
    'Teljes (OpenRGB)': 'Full (OpenRGB)',
    'Teljes támogatás': 'Full support',
    'Tornádó': 'Tornado',
    'További hőmérsékletek': 'More temperatures',
    'További ventilátorok, feszültségek': 'More fans, voltages',
    'Tájolás': 'Orientation',
    'Tápegység hatásfoka': 'Power supply efficiency',
    'Tárolók': 'Storage',
    'Távoli nézet (böngészőből)': 'Remote view (from a browser)',
    'Távoli nézet bekapcsolva': 'Remote view on',
    'Téma': 'Theme',
    'Típus': 'Type',
    'Több ': 'More ',
    'Több eszköz egyszerre (család)': 'Several devices at once (family)',
    'Több monitor': 'Multi monitor',
    'Többi hőmérséklet (alaplap, lemez, ...)': 'Other temperatures (motherboard, disk, ...)',
    'Többszínű': 'Multicolour',
    'Törlés': 'Delete',
    'Törlöd ezt a profilt?': 'Delete this profile?',
    'Tűz': 'Fire',
    'VID:PID, pl. 30FA:1040 (Eszközkezelő → Hardverazonosítók)': 'VID:PID, e.g. 30FA:1040 (Device Manager → Hardware IDs)',
    'VIDEÓKÁRTYA': 'GRAPHICS CARD',
    'Vedd fel az indító gombot.': 'Record the trigger button.',
    'Vegyél fel egy sorozatot.': 'Record a sequence.',
    'Ventilátor': 'Fan',
    'Ventilátor – processzor': 'Fan – CPU',
    'Ventilátor – videókártya': 'Fan – graphics card',
    'Ventilátor – vízpumpa': 'Fan – water pump',
    'Ventilátorok és feszültségek': 'Fans and voltages',
    'Ventilátorok, feszültségek': 'Fans, voltages',
    'Ventilátorok, szivattyú': 'Fans, pump',
    'Verzió': 'Version',
    'Vezetékes (Ethernet)': 'Wired (Ethernet)',
    'Vezérelt eszköz átállítva.': 'Controlled device changed.',
    'Vezérlő': 'Controller',
    'Videóhívás (Teams, Meet, Zoom)': 'Video calls (Teams, Meet, Zoom)',
    'Videókártya': 'Graphics card',
    'Videókártya (GPU)': 'Graphics card (GPU)',
    'Videókártya (GPU) – hotspot': 'Graphics card (GPU) – hotspot',
    'Videókártya (GPU) – memória': 'Graphics card (GPU) – memory',
    'Videókártya fogyasztás': 'Graphics card power',
    'Videókártya hőmérséklet': 'Graphics card temperature',
    'Videókártya hőmérséklete': 'Graphics card temperature',
    'Videókártya terhelés': 'Graphics card load',
    'Videókártya ventilátor': 'Graphics card fan',
    'Videókártya órajel': 'Graphics card clock',
    'Videómemória': 'Video memory',
    'Videómemória használat': 'Video memory usage',
    'Villódzás': 'Flicker',
    'Világos': 'Light',
    'Világítás': 'Lighting',
    'Világítás alkalmazása': 'Apply lighting',
    'Világítási mód': 'Lighting mode',
    'Virágzás': 'Bloom',
    'Visszaállítja az oldal beállításait az eredetire': "Resets this page's settings to the defaults",
    'Visszaállítod a fájl eredeti tartalmát (a Kheta Tool első módosítása előtti állapotot)?': "Restore the file's original content (the state before Kheta Tool's first change)?",
    'Visszaállítom': 'Restoring',
    'Visszaállítva az előző állapot.': 'The previous state was restored.',
    'Visszaállítás': 'Restore',
    'Változó frissítési frekvencia': 'Variable refresh rate',
    'Weboldal-nevek feloldása': 'Website name lookup',
    'Weboldalak, közösségi média': 'Websites, social media',
    'Wi-Fi jelerőssége': 'Wi-Fi signal strength',
    'Wi-Fi neve': 'Wi-Fi name',
    'Wi-Fi sáv / szabvány': 'Wi-Fi band / standard',
    'Wi-Fin mérsz: kábellel (Ethernet) általában gyorsabb és stabilabb. Wi-Fin menj közelebb a routerhez.': 'You are testing over Wi-Fi: a cable (Ethernet) is usually faster and more stable. On Wi-Fi move closer to the router.',
    'WiFi-s szalagok keresése': 'Scan for WiFi strips',
    'WiFi-s és Bluetooth-os szalagok, lámpák – telefonos app nélkül': 'WiFi and Bluetooth strips and lamps – no phone app needed',
    'Zene': 'Music',
    'Zöld': 'Green',
    '[csak olvasható] ': '[read-only] ',
    'a beírandó szöveg': 'the text to type',
    'a gyártó saját vezérlése nem ismert, de a rendszer beállításai (mutató sebesség, görgetés, gépelés, hang) állíthatók.': "the manufacturer's own control is unknown, but the system settings (pointer speed, scrolling, typing, sound) can be set.",
    'a mindennapi használathoz, streameléshez és játékhoz is megfelel.': 'fine for everyday use, streaming and gaming too.',
    'a rendszer beállításai működnek; a világítás gyártói vezérlését ': "the system settings work; the manufacturer's lighting control ",
    'a részletes szenzorok kellenek hozzá': 'needs the detailed sensors',
    'a világítás (színek, effektek) és – egérnél – a DPI is állítható.': 'the lighting (colours, effects) and – on a mouse – the DPI can be set.',
    'akkumulátorról': 'on battery',
    'aktív': 'active',
    'az OpenRGB még nem vizsgálta': 'OpenRGB has not examined it yet',
    'becsült': 'estimated',
    'becsült · ': 'estimated · ',
    'billentyűnként színezhető': 'can be coloured per key',
    'billentyűzet': 'keyboard',
    'billentyűzetet': 'a keyboard',
    'bites': 'bit',
    'bármilyen feladathoz bőven elég.': 'more than enough for any task.',
    'böngészéshez és HD videóhoz elég, a nagy feladatoknál lassú lehet.': 'enough for browsing and HD video; large tasks may be slow.',
    'dB értékek, Hz-ben. A változás azonnal hallható. A torzítás ellen a Kheta Tool automatikusan csökkenti az alapszintet, ha valamit felhúzol.': 'dB values, frequencies in Hz. The change is audible at once. To prevent distortion, Kheta Tool automatically lowers the base level if you raise something.',
    'egeret': 'a mouse',
    'egyéb': 'other',
    'egér': 'mouse',
    'ennyi adat ment el a méréssel': 'this much data was used by the test',
    'felvétel…': 'recording…',
    'foglalt': 'used',
    'forog': 'spinning',
    'fő': 'main',
    'gyártói fényrendszer': 'manufacturer lighting system',
    'gépház': 'case',
    'ha egy eszközt nem ismer fel automatikusan (pl. átnevezett típus), itt hozzárendelheted egy vezérlőhöz.': 'if a device is not recognised automatically (e.g. a renamed model), you can assign it to a controller here.',
    'hideg': 'cool',
    'hüvelyk': 'inches',
    'hő': 'temp',
    'igaz/hamis érték kell (true / false)': 'a true/false value is needed (true / false)',
    'korábbi mérések (balról jobbra: régebbi → újabb) – kék: letöltés, szürke: feltöltés': 'earlier tests (left to right: older → newer) – blue: download, grey: upload',
    'kézzel hozzáadva': 'added manually',
    'legalább ': 'at least ',
    'legalább 3 Mbit/s kell': 'at least 3 Mbit/s needed',
    'legmelegebb mag': 'hottest core',
    'meleg': 'warm',
    'modul': 'modules',
    'másodperc': 'seconds',
    'nincs (asztali gép)': 'none (desktop computer)',
    'nincs felvétel': 'no recording',
    'némítva': 'muted',
    'pl. /usr/bin/steam vagy https://…': 'e.g. /usr/bin/steam or https://…',
    'pl. C:\\\\Games\\\\game.exe vagy https://…': 'e.g. C:\\\\Games\\\\game.exe or https://…',
    'pl. Discord némítás': 'e.g. Discord mute',
    'pl. Játék': 'e.g. Game',
    'pl. ctrl+shift+m  vagy  alt+f4  vagy  f13': 'e.g. ctrl+shift+m  or  alt+f4  or  f13',
    'processzor': 'processor',
    'saját': 'custom',
    'szabad': 'free',
    'szenzor': 'sensor',
    'telepítve': 'installed',
    'terhelés': 'load',
    'töltőn': 'charging',
    'videókártya': 'graphics card',
    'Állandó': 'Steady',
    'Állandó szín': 'Steady colour',
    'Állapot': 'Status',
    'Állítsd arra a színre, amilyennel a fejhallgatód világít (csak a képhez)': 'Set it to the colour your headset glows (for the picture only)',
    'Álló': 'Portrait',
    'Álló, fordított': 'Portrait, flipped',
    'Áram ára': 'Electricity price',
    'ÉLŐ ELŐNÉZET · AZ ASZTALOD': 'LIVE PREVIEW · YOUR DESK',
    'Éjszakai szűrő': 'Night filter',
    'Éjszakai szűrő és színhőmérséklet': 'Night filter and colour temperature',
    'Éjszakai szűrő: bekapcsolva': 'Night filter: on',
    'Éjszakai szűrő: kikapcsolva': 'Night filter: off',
    'Élesség': 'Sharpness',
    'Élénkebb fények és színek HDR-es tartalomnál (filmek, játékok).': 'Livelier lights and colours in HDR content (films, games).',
    'Élő előnézet': 'Live preview',
    'Élő előnézet · az asztalod': 'Live preview · your desk',
    'Érték': 'Value',
    'Érvénytelen azonosító. Formátum: VID:PID, pl. 30FA:1040.': 'Invalid ID. Format: VID:PID, e.g. 30FA:1040.',
    'Érzékenység': 'Sensitivity',
    'Óceán': 'Ocean',
    'Órajel': 'Clock',
    'Órajel (GPU / memória)': 'Clock (GPU / memory)',
    'Összekapcsolás': 'Link up',
    'Összesen': 'Total',
    'Új verzió jelzése': 'Announce new version',
    'Új verzió érhető el': 'A new version is available',
    'Újra elindíthatod.': 'You can start it again.',
    'Újraszkennelés kész.': 'Rescan finished.',
    'érdemes megnézni a lenti tippeket, vagy felhívni a szolgáltatót.': 'worth checking the tips below, or calling your provider.',
    '— (részletes szenzorokkal)': '— (with detailed sensors)',
    '■  Megállítás': '■  Stop',
    '▲  Részletek elrejtése': '▲  Hide details',
    '▶  Mérés indítása': '▶  Start test',
    '▶  Új mérés': '▶  New test',
    '○ Nincs aktív makró': '○ No active macro',
    '○ Nincs csatlakoztatva': '○ Not connected',
    '● Aktív': '● Active',
    '● Alap támogatás': '● Basic support',
    '● Felvétel': '● Recording',
    '● Teljes támogatás': '● Full support',
    '● Teljes támogatás (OpenRGB)': '● Full support (OpenRGB)',
    '⟳  Alkatrészek újraolvasása': '⟳  Reread components',
    '⟳  Frissítés': '⟳  Refresh',
    '⟳  Hálózati adatok frissítése': '⟳  Refresh network data',
    '⟳  Újrafelismerés': '⟳  Detect again',
    '⟳  Újraolvasás': '⟳  Reread',
    '⟳  Újraszkennelés': '⟳  Rescan',
    '+  Eszköz hozzáadása kézzel': '+  Add a device manually',
    '+  Jelenlegi mentése kombóként': '+  Save current as combo',
    '+  Új makró': '+  New macro',
    '+  Új profil': '+  New profile',
}
EN_FMT = [
    ('A Hue-híd hibát jelzett: {}', 'The Hue bridge reported an error: {}'),
    ('A lámpa hibát jelzett ({}).', 'The lamp reported an error ({}).'),
    ('A(z) „{}” saját beállításai a lenti kártyán vannak. A világítását az OpenRGB vezérelheti, ha ismeri.', 'The own settings of "{}" are on the card below. OpenRGB can control its lighting if it knows it.'),
    ('Akkumulátor: {} · tölt', 'Battery: {} · charging'),
    ('Akkumulátor: {}', 'Battery: {}'),
    ('{}: beolvasva.', '{}: read.'),
    ('{}: beállítva.', '{}: set.'),
    ('„{}” csatlakoztatva.', '"{}" connected.'),
    ('{}: fényerő', '{}: brightness'),
    ('{}: effekt', '{}: effect'),
    ('{}: sebesség', '{}: speed'),
    ('{}: szín', '{}: colour'),
    ('{} · Lekérdezés', '{} · Polling rate'),
    ('„{}” beállítva: a lámpa teljes fényerőt jelez. Ha a szín így is halvány, a lámpa színes LED-jei ennyit tudnak.', '"{}" set: the lamp reports full brightness. If the colour is still faint, this is all its colour LEDs can do.'),
    ('Már a router is lassan válaszol ({} ms): a gép és a router közötti szakasz lassít {}', 'Even the router responds slowly ({} ms): the stretch between the computer and the router slows things down {}'),
    ('Nem találtam {}-eszközt. {}', 'I did not find a {} device. {}'),
    ('{}  ·  Nem írható: {}', '{}  ·  Not writable: {}'),
    ('{} nap {} óra {} perc', '{} d {} h {} min'),
    ("  <span style='color:#4c9ffe'>LED-szalag: {}</span>", "  <span style='color:#4c9ffe'>LED strip: {}</span>"),
    ('<b>Felismert RGB-program:</b> {} ({})', '<b>RGB program found:</b> {} ({})'),
    ('OpenRGB-vel vezérelhető eszközök: {}. A saját oldalukon állíthatók: {}', 'Devices controlled through OpenRGB: {}. Set on their own pages: {}'),
    ('A(z) {}. monitor helye', 'Position of monitor {}'),
    ('{} most · alap {}', '{} now · base {}'),
    ('Ismeretlen effekt: {}', 'Unknown effect: {}'),
    ('KRITIKUS: {}', 'CRITICAL: {}'),
    ('„{}” alkalmazva.', '"{}" applied.'),
    ('A hálózati kártyád {} Mbit/s-ot tudna, de csak {} jön át: ennyit ad az előfizetésed, vagy gyenge a kábel / router. Próbálj másik kábelt, és mérj közvetlenül a routerhez dugva.', 'Your network card could do {} Mbit/s, but only {} gets through: that is what your plan gives, or the cable / router is weak. Try another cable, and test plugged straight into the router.'),
    ('letöltés ≥ 5, feltöltés ≥ 4 Mbit/s, kis késés · feltöltés {}, ping {} ms', 'download ≥ 5, upload ≥ 4 Mbit/s, low latency · upload {}, ping {} ms'),
    ('ping < 40 ms, jitter < 15 ms, nincs csomagvesztés · nálad {} ms / {} ms', 'ping < 40 ms, jitter < 15 ms, no packet loss · yours {} ms / {} ms'),
    ('{} Mbit/s feltöltés ajánlott · nálad {}', '{} Mbit/s upload recommended · yours {}'),
    ('{} Mbit/s feltöltés kell · nálad {}', '{} Mbit/s upload needed · yours {}'),
    ('{} Mbit/s ajánlott · nálad {}', '{} Mbit/s recommended · yours {}'),
    ('{} Mbit/s kell · nálad {}', '{} Mbit/s needed · yours {}'),
    ('▼  Értékek kiválasztása ({} kijelölve)', '▼  Choose the values ({} selected)'),
    ('„{}”: nem találtam módosítható beállítás-fájlt (JSON, INI, conf, YAML, XML). A program valószínűleg zárt formátumban tárolja a beállításait – ezt csak a saját felületén lehet állítani; a „Program megnyitása” gombbal indíthatod innen.', '"{}": I found no editable config file (JSON, INI, conf, YAML, XML). The program probably stores its settings in a closed format – these can be changed only in its own interface; you can start it from here with the "Open program" button.'),
    ('A(z) „{}” ({}) világítását a Kheta Tool nem ismeri, ezért ehhez csak a a rendszer beállításai érhetők el (lent). Ha az eszközöd egy támogatott típus átnevezett változata, az Eszközök oldalon kézzel hozzárendelheted.', 'Kheta Tool does not know the lighting of "{}" ({}), so only the system settings are available for it (below). If your device is a renamed version of a supported type, you can assign it by hand on the Devices page.'),
    ('Némításkor letiltja a mikrofont a(z) {} rendszerben. Olyan fejhallgatókhoz kell, amelyek figyelmen kívül hagyják a rendszer némítását. Az ismert ilyen típusoknál magától bekapcsol.', 'When muted it disables the microphone in {}. Needed for headsets that ignore the system mute. It turns on by itself for the known types.'),
    ('A(z) „{}” világítását az OpenRGB vezérli: lent állíthatod (effektek, színek és ha az eszköz tudja, billentyűnkénti / LED-enkénti színezés), alatta a rendszer beállításai.', 'The lighting of "{}" is controlled by OpenRGB: you can set it below (effects, colours and, if the device can, per-key / per-LED colouring), the system settings are underneath.'),
    ('Nem találtam {}-os szalagot. Be van kapcsolva, és ugyanazon a hálózaton / közelben van? Ha a típusát nem ismeri a Kheta Tool, add hozzá kézzel.', 'I did not find a {} strip. Is it on, and on the same network / nearby? If Kheta Tool does not know its type, add it manually.'),
    ('Mellette még {} másik Bluetooth-eszköz van a közelben – azokat lent, a „Minden közeli eszköz” kártyán látod, és kézzel is hozzáadhatod.', 'There are also {} other Bluetooth devices nearby – you can see them below on the "Every nearby device" card and add them manually.'),
    ('„{}”: {} beállítás-fájl, ebből {} módosítható itt. Kattints egy értékre és írd át, aztán „Módosítások mentése”.', '"{}": {} config files, {} of them editable here. Click a value and rewrite it, then "Save changes".'),
    ('Speedtest ({}): letöltés {}, feltöltés {}, ping {} ms, jitter {} ms, csomagvesztés {}% ({}, {})', 'Speedtest ({}): download {}, upload {}, ping {} ms, jitter {} ms, packet loss {}% ({}, {})'),
    ('A(z) {} billentyűt már egy másik program használja – válassz másikat a Rendszer → Képernyő-kijelző részben.', 'The {} key is already used by another program – choose another in System → On-screen display.'),
    ('{} bit csatornánként. Ezt a videókártya vezérlője állítja (NVIDIA / AMD / Intel), a Windows csak kijelzi.', "{} bits per channel. The graphics card's controller (NVIDIA / AMD / Intel) sets this, Windows only displays it."),
    ("Mérés óta ({}): <b>{}</b> · <b>{}</b> <span style='color:#85858b'>· most óránként {}</span>", "Since measuring began ({}): <b>{}</b> · <b>{}</b> <span style='color:#85858b'>· now {} per hour</span>"),
    ('Nem sikerült csatlakozni ({}). Ha a telefonos app épp csatlakozik hozzá, azt zárd be.', 'Could not connect ({}). If the phone app is connected to it right now, close it.'),
    ('{} minden fényzónája (alsó csík, görgő, logó) egyszerre kapja meg a színt.', '{} gets the colour on every light zone (bottom strip, wheel, logo) at once.'),
    ('Nem találtam {}. Csatlakoztasd, és a Kheta Tool automatikusan felismeri.', 'I did not find {}. Connect it and Kheta Tool recognises it automatically.'),
    ('▼  További szenzorok mutatása ({}): CPU-magok, alaplap, lemezek…', '▼  More sensors ({}): CPU cores, motherboard, disks…'),
    ('Átváltod a monitort erre: {}?\nHa nincs rajta jel, a kép eltűnik.', 'Switch the monitor to {}?\\nIf there is no signal on it, the picture disappears.'),
    ('A kiválasztott eszköz lesz a(z) {} alapértelmezett hangeszköze.', 'The selected device becomes the default sound device of {}.'),
    ('Új verzió érhető el: v{}. Nyisd meg a programot a frissítéshez.', 'Kheta Tool v{} is available. Open the program to update.'),
    ('Visszaállítod a(z) „{}” oldal beállításait az eredetire?\n\n{}{}', 'Reset this "{}" page\'s settings to the defaults?\\n\\n{}{}'),
    ('A DPI-től függetlenül, minden egérre érvényes {}-beállítások.', 'The {} settings that apply to every mouse, independent of the DPI.'),
    ('{} eszköz felismerve, ebből {} teljes világítás-támogatással.', '{} devices recognised, {} of them with full lighting support.'),
    ('{}  <<< RENDBEN: {} {} (kritikus volt {} mp-ig, csúcs {} {})', '{}  <<< OK: {} {} (was critical for {} s, peak {} {})'),
    ('{} Mbit/s (a kártya / a Wi-Fi sebessége, nem az internet)', '{} Mbit/s (the speed of the card / Wi-Fi, not the internet)'),
    ('A(z) {}. sor már nem olvasható – olvasd be újra a fájlt.', 'Line {} can no longer be read – read the file in again.'),
    ('korábbi mérések – kék: letöltés, szürke: feltöltés ({})', 'earlier tests – blue: download, grey: upload ({})'),
    ('{} új szalag található – kattints a „Csatlakozás”-ra.', '{} new strips found – click "Connect".'),
    ('<b>PawnIO driver</b> (alaplap / memória fényéhez): {}', '<b>PawnIO driver</b> (for the motherboard / memory lighting): {}'),
    ('▼  Álló ventilátorok és feszültségek mutatása ({})', '▼  Show stopped fans and voltages ({})'),
    ('OpenRGB-vel vezérelhető eszközök: {}', 'Devices controlled through OpenRGB: {}'),
    ('A Kheta Tool frissült: v{}', 'Kheta Tool was updated: v{}'),
    ('v{} kész, a következő indításkor nyílik meg', 'v{} is ready, it opens at the next start'),
    ('<b>I²C busz</b> (alaplap / memória fényéhez): {}', '<b>I²C bus</b> (for the motherboard / memory lighting): {}'),
    ('{} módosítás elmentve (az eredeti mentése: {}).', '{} changes saved (backup of the original: {}).'),
    ('A(z) {}. DPI szint ki van kapcsolva az egérben.', 'DPI level {} is turned off in the mouse.'),
    ('„{}” csatlakoztatva – fehéren kell világítania.', '"{}" connected – it should glow white.'),
    ('„{}” csatlakoztatva – lilán kell világítania.', '"{}" connected – it should glow purple.'),
    ('Nem érvényes JSON ({}) – nem módosítható itt.', 'Not valid JSON ({}) – it cannot be edited here.'),
    ('{} (P0 = teljes teljesítmény, P8 = pihen)', '{} (P0 = full performance, P8 = resting)'),
    ('50+ Mbit/s feltöltés ajánlott · nálad {}', '50+ Mbit/s upload recommended · you have {}'),
    ('Több {} van csatlakoztatva. Ezt állítod:', 'More than one {} is connected. You are setting:'),
    ('A monitorok beolvasása nem sikerült: {}', 'Reading the monitors failed: {}'),
    ('Elérhető a Kheta Tool v{} (most: v{}).', 'Kheta Tool v{} is available (now: v{}).'),
    ('„{}” alkalmazva ({} további eszközön).', '"{}" applied (on {} more devices).'),
    ('{} Megtartod? Visszaáll {} mp múlva.', '{} Keep it? It reverts in {} s.'),
    ('világítás az OpenRGB-n át ({} LED{})', 'lighting through OpenRGB ({} LEDs{})'),
    ('10 Mbit/s feltöltés kell · nálad {}', '10 Mbit/s upload needed · you have {}'),
    ('Ismeretlen gomb a kombinációban: {}', 'Unknown key in the combination: {}'),
    ('A Windows elutasította (kód: {}).', 'Windows rejected it (code: {}).'),
    ('{} kézi hozzárendelése törölve.', 'The manual assignment of {} was removed.'),
    ('150+ Mbit/s ajánlott · nálad {}', '150+ Mbit/s recommended · you have {}'),
    ('Mentett világítás betöltve: {}.', 'Saved lighting loaded: {}.'),
    ('„{}” vezérlésének felismerése…', 'Detecting the control of "{}"…'),
    ('Csak az első {} érték látszik.', 'Only the first {} values are shown.'),
    ('Élő előnézet · így világít: {}', 'Live preview · lighting now: {}'),
    ('Nem sikerült az EQ-t írni: {}', 'Could not write the EQ: {}'),
    ('A frissítés nem sikerült: {}', 'The update failed: {}'),
    ('A beolvasás nem sikerült: {}', 'Reading in failed: {}'),
    ('{}  Egyéb USB eszközök ({})', '{}  Other USB devices ({})'),
    (' – gyártói fényrendszer: {}', ' – manufacturer lighting system: {}'),
    ('A program nem indult el: {}', 'The program did not start: {}'),
    ('Nem sikerült elindítani: {}', 'Could not start: {}'),
    ('Új verzió: v{} – frissítés', 'New version: v{} – update'),
    ('„{}” világítása beállítva.', 'The lighting of "{}" was set.'),
    ('30 Mbit/s kell · nálad {}', '30 Mbit/s needed · you have {}'),
    ('8 Mbit/s kell · nálad {}', '8 Mbit/s needed · you have {}'),
    ('Világítás · {} (OpenRGB)', 'Lighting · {} (OpenRGB)'),
    ('Ping mérése… {}/{} minta', 'Measuring ping… {}/{} samples'),
    ('A mérés nem sikerült: {}', 'The test failed: {}'),
    ('Nem sikerült menteni: {}', 'Could not save: {}'),
    ('Érvénytelen DPI kód: {}', 'Invalid DPI code: {}'),
    ('{} {}-eszköz található', '{} {} devices found'),
    ('+{} ms, ha tele a vonal', '+{} ms when the line is full'),
    ('{}. monitor korrekciója', 'Monitor {} correction'),
    ('Fejhallgató fénye · {}', 'Headset light · {}'),
    ('Videókártya (GPU) – {}', 'Graphics card (GPU) – {}'),
    ('{} mérés elmentve: {}', '{} tests saved: {}'),
    ('Cím a böngészőben: {}', 'Address in the browser: {}'),
    ('olvasás {} · írás {}', 'read {} · write {}'),
    ('{}-beállítás mentve.', '{} setting saved.'),
    ('„{}” kombó elmentve.', 'Combo "{}" saved.'),
    ('Sorozat ({} leütés)', 'Sequence ({} keystrokes)'),
    ('{} {} (határ {} {})', '{} {} (limit {} {})'),
    ('{} · {} kapcsolat', '{} · {} connection(s)'),
    ('Gyári program – {}', 'Factory program – {}'),
    ('becsült · {} modul', 'estimated · {} modules'),
    ('becsült · {} forog', 'estimated · {} spinning'),
    ('Ventilátor – {} {}', 'Fan – {} {}'),
    ('A méret {}% lett.', 'The size became {}%.'),
    ('Élő előnézet · {}', 'Live preview · {}'),
    ('{} leütés felvéve', '{} keystrokes recorded'),
    ('ÉLŐ ELŐNÉZET · {}', 'LIVE PREVIEW · {}'),
    ('Nem olvasható: {}', 'Cannot be read: {}'),
    ('Érzékenység ({})', 'Sensitivity ({})'),
    ('Csatlakozás: {}…', 'Connecting: {}…'),
    ('{}-keresés kész.', '{} scan finished.'),
    ('{} / {} használt', '{} / {} used'),
    ('{} mag / {} szál', '{} cores / {} threads'),
    ('Nem sikerült: {}', 'Failed: {}'),
    ('„{}” hozzáadva.', '"{}" added.'),
    ('„{}” beállítva.', '"{}" set.'),
    ('Feszültség – {}', 'Voltage – {}'),
    ('Hibás érték: {}', 'Wrong value: {}'),
    ('Kombináció: {}', 'Combination: {}'),
    ('Szöveg: „{}{}”', 'Text: "{}{}"'),
    ('{} óra {} perc', '{} h {} min'),
    ('másodperc · {}', 'seconds · {}'),
    ('Fogyasztás: {}', 'Power: {}'),
    ('{} (korlát {})', '{} (limit {})'),
    ('legjobb: {} ms', 'best: {} ms'),
    ('Most aktív: {}', 'Active now: {}'),
    ('Kontraszt: {}%', 'Contrast: {}%'),
    ('Megnyitás: {}', 'Open: {}'),
    ('Letöltés… {}%', 'Downloading… {}%'),
    ('letöltés · {}', 'download · {}'),
    ('USB eszköz {}', 'USB device {}'),
    ('{} hozzáadva.', '{} added.'),
    ('„{}” nem szám', '"{}" is not a number'),
    ('CPU – {}. mag', 'CPU – core {}'),
    ('Világítás: {}', 'Lighting: {}'),
    ('Gépelés ({})', 'Typing ({})'),
    ('Fényerő: {}%', 'Brightness: {}%'),
    ('Hangerő: {}%', 'Volume: {}%'),
    ('{} MEGHAJTÓ', 'DRIVE {}'),
    ('{} meghajtó', 'Drive {}'),
    ('{} (fő)', '{} (main)'),
    ('Szöveg: {}%', 'Text: {}%'),
    ('Fájl: {}{}', 'File: {}{}'),
    ('{} hüvelyk', '{} inches'),
    ('Profil: {}', 'Profile: {}'),
    ('{} ó {} p', '{} h {} min'),
    ('Eszköz {}', 'Device {}'),
    ('{}. szint', 'Level {}'),
    ('Saját {}', 'Own {}'),
    ('Hiba: {}', 'Error: {}'),
    ('{} perc', '{} min'),
    ('▼  Valószínűleg nem szalag ({})', '▼  Probably not a strip ({})'),
    ('A(z) {}', 'The {}'),
    ('EQ: {}', 'EQ: {}'),
]


_tr_cache = {}
_tr_rules = None
_tr_long = None
_tr_audit = os.environ.get("KHETA_TR_AUDIT")
_HU_LETTERS = _re.compile(r"[áéíóöőúüűÁÉÍÓÖŐÚÜŰ]")


def _fmt_rules():
    global _tr_rules
    if _tr_rules is None:
        _tr_rules = [(_re.compile("(.*?)".join(_re.escape(p) for p in hu.split("{}")), _re.S), en.split("{}"))
                     for hu, en in EN_FMT]
    return _tr_rules


def _long_rx():
    global _tr_long
    if _tr_long is None:
        keys = sorted((k for k in EN_TEXT if len(k.strip()) >= 8 or " " in k.strip()), key=len, reverse=True)
        _tr_long = _re.compile("|".join(_re.escape(k) for k in keys))
    return _tr_long


_tr_up = None
_tr_words = None


def _word_rx():
    global _tr_words
    if _tr_words is None:
        keys = sorted((k.strip() for k in EN_TEXT if len(k.strip()) >= 2), key=len, reverse=True)
        _tr_words = _re.compile(r"(?<!\w)(?:" + "|".join(_re.escape(k) for k in dict.fromkeys(keys)) + r")(?!\w)")
    return _tr_words


def _tr_calc(s):
    global _tr_up
    v = EN_TEXT.get(s)
    if v is not None:
        return v
    if len(s) > 2 and s.isupper():                    # card titles are upper-cased by the code
        if _tr_up is None:
            _tr_up = {k.upper(): w.upper() for k, w in EN_TEXT.items()}
        v = _tr_up.get(s)
        if v is not None:
            return v
        for alt in (s.capitalize(), s.lower()):
            if alt.isupper():                         # "C:\\", "M.2": it would ask the same again for ever
                continue
            r = _tr_calc(alt)
            if r != alt:
                return r.upper()
    core = s.strip()
    if core and core != s:
        r = _tr_calc(core)
        if r != core:
            return s[:len(s) - len(s.lstrip())] + r + s[len(s.rstrip()):]
        return s
    for rx, parts in _fmt_rules():
        m = rx.fullmatch(s)
        if m:
            out = [parts[0]]
            for g, p in zip(m.groups(), parts[1:]):
                out.append(tr(g)); out.append(p)
            return "".join(out)
    if "\n" in s:
        r = "\n".join(tr(x) for x in s.split("\n"))
        if r != s:
            return r
    r = _long_rx().sub(lambda m: EN_TEXT[m.group(0)], s)
    return _word_rx().sub(lambda m: EN_TEXT.get(m.group(0)) or EN_TEXT.get(m.group(0) + " ") or m.group(0), r)


def tr(s):
    """The English text for a Hungarian one (unknown texts come back unchanged)."""
    if LANG != "en" or not s or not isinstance(s, str):
        return s
    r = _tr_cache.get(s)
    if r is None:
        r = _tr_calc(s)
        if "," in r:                                  # decimal commas -> points
            r = _re.sub(r"(?<=\d),(?=\d)", ".", r)
        if "," in r:                                  # decimal commas -> points
            r = _re.sub(r"(?<=\d),(?=\d)", ".", r)
        if "," in r:                                  # decimal commas -> points
            r = _re.sub(r"(?<=\d),(?=\d)", ".", r)
        if len(_tr_cache) > 6000:
            _tr_cache.clear()
        _tr_cache[s] = r
        if _tr_audit and r == s and _re.search(r"[A-Za-zÁ-ű]{3}", s):
            try:
                with open(_tr_audit, "a", encoding="utf-8") as f:
                    f.write(repr(s) + "\n")
            except OSError:
                pass
    return r


LIGHT_MAP = {
    # surfaces, lines, text, state colours
    "#141415": "#f6f6f7", "#0f0f10": "#fdfdfd", "#19191b": "#ffffff", "#232325": "#f1f1f3", "#1e1e20": "#f6f6f7",
    "#1c1c1e": "#ededef", "#262628": "#e4e4e7", "#29292b": "#e4e4e7", "#2a2a2c": "#dedee1", "#323235": "#d9d9dd",
    "#3f3f43": "#d0d0d5", "#343437": "#d0d0d5", "#55555a": "#a3a3a9", "#38383b": "#c8c8cc", "#5c5c61": "#a0a0a6",
    "#16283d": "#dcebfb", "#ededed": "#171717", "#d4d4d8": "#333336", "#c4c4c8": "#5c5c61", "#a1a1a6": "#525256",
    "#85858b": "#6a6a70", "#4c9ffe": "#1868c7", "#4cc38a": "#0f8a55", "#e5b454": "#946200", "#f2777a": "#c62f36",
    "#ff4d6d": "#c62f36", "#3ddc84": "#16974f",
    # the drawn devices of the previews
    "#0b0b0f": "#f2f2f4", "#0e0e12": "#f2f2f4", "#0d0d11": "#f2f2f4", "#111015": "#f0f0f2", "#121117": "#f0f0f2",
    "#0f0e14": "#e6e6ea", "#121118": "#dcdce1", "#15141d": "#ffffff", "#17161c": "#ffffff", "#1b1a21": "#fafafc", "#1d1c24": "#fafafc", "#1a1822": "#f4f4f6",
    "#25242d": "#d9d9db", "#24232b": "#d9d9db", "#2a2933": "#d2d2d4", "#2b2a33": "#d2d2d4", "#2c2b35": "#d2d2d4",
    "#2d2c36": "#d2d2d4", "#33313d": "#c8c8ca", "#3a3946": "#c8c8ca", "#3b3a47": "#c8c8ca",
}
LIGHT_INK = "#171717"   # what "#ffffff" text becomes on the light surfaces (painted colours keep their white)


def _light(h, ink=True):
    k = h.lower()
    if k == "#ffffff":
        return LIGHT_INK if ink else h
    v = LIGHT_MAP.get(k)
    if v:
        return v
    c = _QColorBase.fromRgb(int(k[1:3], 16), int(k[3:5], 16), int(k[5:7], 16))
    lo, sa = c.lightnessF(), c.hslSaturationF()
    if lo < 0.3 and sa < 0.75:
        return _QColorBase.fromHslF(max(0, c.hslHueF()), sa, min(0.97, 1 - lo * 0.6), 1.0).name()
    if lo > 0.8 and sa < 0.25:
        return _QColorBase.fromHslF(max(0, c.hslHueF()), sa, max(0.12, 1 - lo), 1.0).name()
    return h


_HEX = _re.compile(r"#[0-9a-fA-F]{6}\b")
_RICH = _re.compile(r"(color\s*:\s*)(#[0-9a-fA-F]{6})\b")


def theme_css(css):
    """Style sheets are written for the dark theme; in the light theme their colours are swapped for the light palette."""
    if css and "@tick@" in css:
        for k, f in css_images().items():
            css = css.replace(f"@{k}@", f)
    if THEME != "light" or not css:
        return css
    return _HEX.sub(lambda m: _light(m.group(0)), css)


def no_dot(s):
    """A single short sentence is shown without its full stop."""
    s = tr(s)
    return s[:-1] if s.endswith(".") and not s.endswith("..") and ". " not in s and "\n" not in s else s


def theme_hex(h):
    """A chrome colour (text, icon) of the current theme."""
    return _light(h) if THEME == "light" and isinstance(h, str) and len(h) == 7 and h[0] == "#" else h


_QColorBase = _qg.QColor


def _QC(*a):
    """QColor(...) - but a literal chrome colour of the dark palette comes out as its light-theme twin."""
    if THEME == "light" and len(a) == 1 and isinstance(a[0], str) and len(a[0]) == 7 and a[0][0] == "#":
        h = LIGHT_MAP.get(a[0].lower())
        if h:
            a = (h,)
    return _QColorBase(*a)


def _installer_language():
    if not IS_WIN:
        return None
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Kheta Tool") as k:
            return str(winreg.QueryValueEx(k, "Language")[0]).lower()
    except OSError:
        return None


def _system_language():
    try:
        if IS_WIN:
            import ctypes
            return "hu" if (ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF) == 0x0E else "en"
    except (OSError, AttributeError):
        pass
    loc = (os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or "").lower()
    return "hu" if loc.startswith("hu") else "en"


def resolve_language(cfg):
    """The language to use: what the user picked in the program; a different choice in the installer wins once;
    first start: the system language."""
    inst = _installer_language()
    if inst and cfg.get("language_installed") != inst:
        cfg["language_installed"] = inst
        cfg["language"] = "hu" if inst.startswith("hu") else "en"
    if cfg.get("language") not in ("hu", "en"):
        cfg["language"] = _system_language()
    return cfg["language"]


def _ui(s):
    """Everything that is put on the screen: translated, and in the light theme with the colours of rich text swapped."""
    s = tr(s)
    if THEME == "light" and "color" in s and "#" in s:
        s = _RICH.sub(lambda m: m.group(1) + _light(m.group(2)), s)
    return s


_hooks_on = False


def install_hooks():
    """Wraps the Qt setters that take display text (once per process)."""
    global _hooks_on
    if _hooks_on:
        return
    _hooks_on = True
    from PySide6 import QtCore as C, QtGui as G, QtWidgets as W

    def conv(a, k):
        return ([_ui(x) if isinstance(x, str) else x for x in a],
                {n: (_ui(v) if isinstance(v, str) else v) for n, v in k.items()})

    def wrap(cls, name, static=False, first_only=False, lists=False):
        orig = getattr(cls, name, None)
        if orig is None or getattr(orig, "_kheta", False):
            return

        def conv1(a, k):
            if lists:
                return [[_ui(x) for x in a[0]]] + list(a[1:]), k
            if first_only:
                a = list(a)
                for i, x in enumerate(a):
                    if isinstance(x, str):
                        a[i] = _ui(x)
                        break
                return a, k
            return conv(a, k)
        if static:
            def f(*a, **k):
                a, k = conv1(a, k); return orig(*a, **k)
            f._kheta = True
            setattr(cls, name, staticmethod(f))
        else:
            def f(self, *a, **k):
                a, k = conv1(a, k); return orig(self, *a, **k)
            f._kheta = True
            setattr(cls, name, f)

    for cls, names in ((W.QLabel, ("setText",)), (W.QAbstractButton, ("setText", "setToolTip")), (W.QGroupBox, ("setTitle",)),
                       (W.QWidget, ("setWindowTitle", "setToolTip", "setStatusTip")), (W.QLineEdit, ("setPlaceholderText",)),
                       (W.QMenu, ("setTitle",)), (G.QAction, ("setText", "setToolTip")), (W.QTabBar, ("setTabText",)),
                       (W.QSystemTrayIcon, ("setToolTip", "showMessage")), (W.QProgressBar, ("setFormat",)),
                       (W.QMessageBox, ("setText", "setInformativeText", "setDetailedText")), (W.QInputDialog, ("setLabelText",)),
                       (W.QPlainTextEdit, ("setPlainText", "appendPlainText", "setPlaceholderText")),
                       (W.QTextEdit, ("setHtml", "setPlainText", "setText", "append", "setPlaceholderText")),
                       (G.QPainter, ("drawText",)), (W.QTreeWidgetItem, ("setText",)), (W.QTableWidgetItem, ("setText",)),
                       (W.QListWidgetItem, ("setText",)), (W.QComboBox, ("setItemText", "setPlaceholderText"))):
        for n in names:
            wrap(cls, n)
    wrap(W.QComboBox, "addItem", first_only=True); wrap(W.QComboBox, "insertItem", first_only=True)
    wrap(W.QComboBox, "addItems", lists=True)
    wrap(W.QMenu, "addAction", first_only=True); wrap(W.QMenu, "addMenu", first_only=True)
    wrap(W.QMessageBox, "addButton", first_only=True)
    for n in ("question", "information", "warning", "critical", "about"):
        wrap(W.QMessageBox, n, static=True)
    for n in ("getText", "getInt", "getItem", "getDouble", "getMultiLineText"):
        wrap(W.QInputDialog, n, static=True)
    for n in ("getOpenFileName", "getSaveFileName", "getExistingDirectory", "getOpenFileNames"):
        wrap(W.QFileDialog, n, static=True)
    wrap(W.QToolTip, "showText", static=True)


_dialogs_on = False


def install_dialogs():
    """Yes / No questions with buttons in the program's language (Qt's own are English)."""
    global _dialogs_on
    if _dialogs_on:
        return
    _dialogs_on = True
    from PySide6.QtWidgets import QMessageBox

    def question(parent, title, text, buttons=QMessageBox.Yes | QMessageBox.No, default=QMessageBox.NoButton):
        box = QMessageBox(parent)
        box.setIcon(QMessageBox.Question); box.setWindowTitle(_ui(title)); box.setText(_ui(text))
        box.setStandardButtons(buttons)
        if default != QMessageBox.NoButton:
            box.setDefaultButton(default)
        for b, hu, en in ((QMessageBox.Yes, "Igen", "Yes"), (QMessageBox.No, "Nem", "No"),
                          (QMessageBox.Cancel, "Mégse", "Cancel"), (QMessageBox.Ok, "OK", "OK")):
            btn = box.button(b)
            if btn is not None:
                btn.setText(hu if LANG == "hu" else en)
        box.exec()
        return box.standardButton(box.clickedButton()) if box.clickedButton() is not None else QMessageBox.Cancel
    QMessageBox.question = staticmethod(question)


def translate_widget(w):
    from PySide6.QtWidgets import QAbstractButton, QComboBox, QGroupBox, QLabel, QLineEdit
    try:
        if isinstance(w, QLabel):
            t = w.text()
            if t:
                n = _ui(t)
                if n != t:
                    w.setText(n)
        elif isinstance(w, QAbstractButton):
            t = w.text()
            if t:
                n = _ui(t)
                if n != t:
                    w.setText(n)
        elif isinstance(w, QGroupBox):
            n = _ui(w.title())
            if n != w.title():
                w.setTitle(n)
        elif isinstance(w, QComboBox):
            for i in range(w.count()):
                t = w.itemText(i); n = _ui(t)
                if n != t:
                    w.setItemText(i, n)
        elif isinstance(w, QLineEdit):
            t = w.placeholderText()
            if t and _ui(t) != t:
                w.setPlaceholderText(t)
        t = w.toolTip()
        if t and _ui(t) != t:
            w.setToolTip(t)
    except RuntimeError:
        pass


def translate_tree(root):
    from PySide6.QtWidgets import QWidget
    translate_widget(root)
    for w in root.findChildren(QWidget):
        translate_widget(w)


def install_filter(app):
    """Widgets created later (dialogs, rebuilt lists) are translated / re-coloured when they are polished."""
    from PySide6.QtCore import QEvent, QObject
    from PySide6.QtWidgets import QWidget

    class _LookFilter(QObject):
        def eventFilter(self, obj, ev):
            if ev.type() == QEvent.Polish and isinstance(obj, QWidget):
                translate_widget(obj)
            return False
    app._kheta_lang = _LookFilter(app)
    app.installEventFilter(app._kheta_lang)


def set_look(language=None, theme=None):
    """Switches language and/or theme of the running process (the window is rebuilt afterwards)."""
    global LANG, THEME
    if language in ("hu", "en"):
        LANG = language
        _tr_cache.clear()
    if theme in ("dark", "light"):
        THEME = theme
    if LANG == "en" or THEME == "light":
        install_hooks()
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance()
        if app is not None and not hasattr(app, "_kheta_lang"):
            install_filter(app)


_cfg0 = settings_load()
_look0 = (_cfg0.get("language"), _cfg0.get("language_installed"), _cfg0.get("theme"))
LANG = resolve_language(_cfg0)
THEME = _cfg0.get("theme") if _cfg0.get("theme") in ("dark", "light") else "dark"
if (_cfg0.get("language"), _cfg0.get("language_installed"), _cfg0.get("theme")) != _look0:
    try:
        settings_save(_cfg0)
    except OSError:
        pass
del _cfg0, _look0




# ==============================================================================
# devices/keyboard.py
# ==============================================================================
# Genesis Thor 303 (USB 331A:5019 / 331A:500D) lighting control.
#
# Protocol recovered from the official Genesis Thor 303 software (Config.exe v1.1):
#   * Commands: 8-byte feature report, report ID 0x0A, vendor collection usage page 0xFF00 / usage 0x02.
#   * Apply effect sequence:  0A 0F  ->  0A 0A mode brightness speed color   (verified: 0..4, 0 = off / slowest)
#                             ->  (Steady: 0A 0B 00 04 R G B)  ->  0A 03 01
#   * Per-key colour:         0A 0C 00 key R G B   (key = row * 23 + column)
import time

import hid

# The device list. hid.enumerate() asks every interface of every device for its name, maker and serial number, each time.
# The Thor 303 can stop for seconds (or until it is plugged in again) when it gets many of these questions, so on Windows the
# list comes from what Windows already knows; nothing is sent to a device, except one question for the name of an unknown one.
HID_NAMES = {(0x331A, 0x5019): ("GENESIS", "THOR 303"), (0x331A, 0x500D): ("GENESIS", "")}      # never asked
hid_list = hid.enumerate
if IS_WIN:
    import ctypes
    import ctypes.wintypes

    class _HidGuid(ctypes.Structure):
        _fields_ = [("a", ctypes.c_uint32), ("b", ctypes.c_uint16), ("c", ctypes.c_uint16), ("d", ctypes.c_ubyte * 8)]

    class _HidAttr(ctypes.Structure):
        _fields_ = [("size", ctypes.c_uint32), ("vid", ctypes.c_uint16), ("pid", ctypes.c_uint16), ("version", ctypes.c_uint16)]

    class _HidCaps(ctypes.Structure):
        _fields_ = [("usage", ctypes.c_uint16), ("page", ctypes.c_uint16), ("rest", ctypes.c_uint16 * 30)]

    _hid_dll, _hid_cm = ctypes.WinDLL("hid"), ctypes.WinDLL("cfgmgr32")
    _hid_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
    _hid_k32.CreateFileW.restype = ctypes.c_void_p
    _hid_k32.CreateFileW.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p]
    _hid_k32.CloseHandle.argtypes = [ctypes.c_void_p]
    for _f in ("HidD_GetAttributes", "HidD_GetPreparsedData", "HidP_GetCaps"):
        getattr(_hid_dll, _f).argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    _hid_dll.HidD_FreePreparsedData.argtypes = [ctypes.c_void_p]
    for _f in ("HidD_GetManufacturerString", "HidD_GetProductString"):
        getattr(_hid_dll, _f).argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint32]
    _hid_known, _hid_names = {}, dict(HID_NAMES)          # interface path -> its data; (vid, pid) -> (maker, name)

    def _hid_paths():
        g, n = _HidGuid(), ctypes.c_uint32()
        _hid_dll.HidD_GetHidGuid(ctypes.byref(g))
        for _try in range(4):                              # the list may grow between the two calls
            if _hid_cm.CM_Get_Device_Interface_List_SizeW(ctypes.byref(n), ctypes.byref(g), None, 0):
                break
            b = ctypes.create_unicode_buffer(n.value + 1)
            r = _hid_cm.CM_Get_Device_Interface_ListW(ctypes.byref(g), None, b, n, 0)
            if r == 0:
                return [x for x in b[:].split("\0") if x]
            if r != 26:                                    # CR_BUFFER_SMALL
                break
        raise OSError("CM_Get_Device_Interface_List")

    def _hid_read(path):
        """One interface, from the copy Windows keeps of its descriptors. None: it cannot be opened now."""
        f = _hid_k32.CreateFileW(path, 0, 3, None, 3, 0, None)
        if f in (None, ctypes.c_void_p(-1).value):
            return None
        try:
            a, c, q = _HidAttr(ctypes.sizeof(_HidAttr)), _HidCaps(), ctypes.c_void_p()
            if not _hid_dll.HidD_GetAttributes(f, ctypes.byref(a)):
                return None
            if _hid_dll.HidD_GetPreparsedData(f, ctypes.byref(q)):
                _hid_dll.HidP_GetCaps(q, ctypes.byref(c)); _hid_dll.HidD_FreePreparsedData(q)
            key = (a.vid, a.pid)
            if key not in _hid_names:
                got = []
                for fn in (_hid_dll.HidD_GetManufacturerString, _hid_dll.HidD_GetProductString):
                    b = ctypes.create_unicode_buffer(127)
                    got.append(b.value if fn(f, b, 252) else "")
                if any(got):
                    _hid_names[key] = tuple(got)
            maker, name = _hid_names.get(key, ("", ""))
            return {"path": path.encode("utf-8"), "vendor_id": a.vid, "product_id": a.pid, "usage_page": c.page, "usage": c.usage,
                    "feature_len": c.rest[2], "manufacturer_string": maker, "product_string": name}
        finally:
            _hid_k32.CloseHandle(f)

    def hid_list(vid=0, pid=0):
        """Like hid.enumerate(vid, pid), without a word to the devices."""
        try:
            paths = _hid_paths()
        except (OSError, AttributeError):
            return hid.enumerate(vid, pid)
        out = []
        for p in paths:
            d = _hid_known.get(p) or _hid_read(p)
            if d:
                _hid_known[p] = d
                if (not vid or d["vendor_id"] == vid) and (not pid or d["product_id"] == pid):
                    out.append(dict(d))
        for p in set(_hid_known) - set(paths):
            _hid_known.pop(p, None)
        return out

keyboard_VID = 0x331A
PIDS = (0x5019, 0x500D)
REPORT_CMD = 0x0A

# Effect list in the order of the official software (mode byte = index).
EFFECTS = [
    "Prismo", "Lélegzés", "Hullám balról jobbra", "Virágzás", "Szivárvány",
    "Hullám 2", "Forgás (óramutató)", "Hullám 3", "Reakció", "Forgás (ellentétes)",
    "Kígyó", "Hullám 4", "Tornádó", "Neon", "Csillagok",
    "Egyszínű reakció", "Állandó szín", "Esőcseppek", "Hullám 5",
]
STEADY = 16
# Effects where the official software passes the palette colour (others always get 7 = multicolour).
PALETTE_EFFECTS = {1, 2, 7, 10, 11, 12, 13, 14, 15, 16, 17}
PALETTE = ["#ff0000", "#00ff00", "#0000ff", "#ffff00", "#ff00ff", "#00ffff", "#ffffff"]
MULTICOLOR = 7
LEVEL_MAX = 4  # brightness / speed steps 0..4


def nearest_palette(hex_color):
    """Index of the built-in palette colour closest to an arbitrary colour (for effects without RGB)."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))

    def dist(p):
        pr, pg, pb = (int(p[1:][i:i + 2], 16) for i in (0, 2, 4))
        return (pr - r) ** 2 + (pg - g) ** 2 + (pb - b) ** 2
    return min(range(len(PALETTE)), key=lambda i: dist(PALETTE[i]))


class KeyboardError(RuntimeError):
    pass


keyboard_IDS = {(keyboard_VID, p) for p in PIDS}
keyboard_PROBE = (0xFF00, 0x02)  # vendor command collection this protocol needs
keyboard_TARGET = None  # (vid, pid) chosen by the scanner (also manually added compatible keyboards); None = built-in ids


keyboard_DRIVER = None  # driver id of keyboard_TARGET ("evision" = the EVision/Sonix family protocol); None = the built-in one


def keyboard_find():
    if keyboard_DRIVER == "evision" and keyboard_TARGET:
        for d in hid_list(*keyboard_TARGET):
            if d["usage_page"] == evision_PAGE:
                return d
        return None
    for vid, pid in ([keyboard_TARGET] if keyboard_TARGET else sorted(keyboard_IDS)):
        for d in hid_list(vid, pid):
            if (d["usage_page"], d["usage"]) == keyboard_PROBE:
                return d
    return None


def keyboard_is_connected():
    return keyboard_find() is not None


def _send(h, *payload):
    buf = bytes([REPORT_CMD, *payload])
    buf = buf + bytes(8 - len(buf))
    if h.send_feature_report(buf) < 0:
        raise KeyboardError("A billentyűzet nem fogadta a parancsot.")


# --- EVision / Sonix keyboard family (Trust GXT 864, Redragon, Glorious, Ajazz, Tecware ... one shared protocol) -------
# Protocol: 64-byte HID output reports on the vendor page 0xFF1C: report id 0x04, command at byte 3, 16-bit sum of
# bytes 3..63 at bytes 1..2. A lighting change is  begin (0x01) - set parameter 0 (mode, brightness, speed, direction,
# random-colour flag, R, G, B) - end (0x02). The same sequence the official EVision programs send (they use
# HidD_SetOutputReport); the layout is the one documented by the OpenRGB project (GPL-2.0, github.com/CalcProgrammer1/OpenRGB).
evision_PAGE = 0xFF1C
evision_IDS = {(0x0C45, p) for p in (0x5004, 0x5104, 0x5204, 0x652F, 0x7672, 0x7698, 0x8513, 0x8520)} | \
              {(0x320F, p) for p in (0x5000, 0x502A, 0x505B, 0x5064, 0x5078, 0x5084)}
# index of EFFECTS (the names in the effect list) -> EVision mode byte
EVISION_MODE = {0: 0x04, 1: 0x05, 2: 0x01, 3: 0x0B, 4: 0x12, 5: 0x02, 6: 0x03, 7: 0x0C, 8: 0x07, 9: 0x03, 10: 0x10,
                11: 0x0D, 12: 0x0D, 13: 0x0E, 14: 0x0A, 15: 0x09, 16: 0x06, 17: 0x0F, 18: 0x08}


def evision_packet(command, parameter=None, data=b"", offset=0):
    buf = bytearray(64)
    buf[0], buf[3] = 0x04, command
    if command in (0x01, 0x02):
        buf[1] = command                      # begin / end packets are fixed, no checksum
        return bytes(buf)
    if command == 0x06:
        buf[4], buf[5] = len(data), parameter
    else:
        buf[4], buf[5], buf[6] = len(data), offset & 0xFF, offset >> 8
    buf[8:8 + len(data)] = data
    total = sum(buf[3:]) & 0xFFFF
    buf[1], buf[2] = total & 0xFF, total >> 8
    return bytes(buf)


def evision_send(h, packet):
    if h.write(packet) < 0:
        raise KeyboardError("A billentyűzet nem fogadta a parancsot.")
    h.read(64, 300)                            # the keyboard answers every packet; wait for it so they stay in step


def evision_apply(info, effect, brightness, speed, color_index, rgb):
    mode = EVISION_MODE.get(effect, 0x06)
    # colour: palette effects use the chosen colour, the others the keyboard's own multicolour (random flag)
    if effect == STEADY:
        r, g, b = (round(c * brightness / LEVEL_MAX) for c in rgb)
        random_flag = 0
    elif effect in PALETTE_EFFECTS and color_index != MULTICOLOR:
        h6 = PALETTE[color_index].lstrip("#")
        r, g, b = (int(h6[i:i + 2], 16) for i in (0, 2, 4))
        random_flag = 0
    else:
        r = g = b = 255
        random_flag = 1
    direction = 1 if effect in (9,) else 0
    level = (LEVEL_MAX if brightness else 0) if effect == STEADY else brightness      # steady: brightness is in the colour
    h = hid.device()
    h.open_path(info["path"])
    try:
        try:
            evision_send(h, evision_packet(0x01))
            evision_send(h, evision_packet(0x06, 0, bytes([mode, level, max(0, 4 - speed), direction, random_flag, r, g, b])))
        finally:
            evision_send(h, evision_packet(0x02))          # also after an error: the change is always closed
    finally:
        h.close()


_keyboard_lock = __import__("threading").Lock()
_keyboard_free = 0.0       # the next lighting change may start at this time (monotonic)
KEYBOARD_GAP = 0.5         # rest between two lighting changes: every one of them is a write into the keyboard's own memory


def _keyboard_record():
    return DIR / "keyboard_last.json"


def apply_effect(effect, brightness=LEVEL_MAX, speed=2, color_index=MULTICOLOR, rgb=(255, 255, 255), if_changed=False):
    """Sets the lighting. One change at a time, with a rest between them, and always closed with the end command.
    `if_changed`: nothing is sent when the keyboard already got exactly this; it keeps its lighting by itself.
    Returns whether anything was sent."""
    global _keyboard_free
    info = keyboard_find()
    if not info:
        raise KeyboardError("Nem találom a támogatott billentyűzetet.")
    if not 0 <= effect < len(EFFECTS):
        raise KeyboardError(f"Ismeretlen effekt: {effect}")
    want = [info["vendor_id"], info["product_id"], effect, brightness, speed, color_index, list(rgb)]
    record = _keyboard_record()
    with _keyboard_lock:
        if if_changed:
            try:
                if json.loads(record.read_text(encoding="utf-8")) == want:
                    return False
            except (OSError, ValueError):
                pass
        time.sleep(max(0.0, _keyboard_free - time.monotonic()))
        try:
            record.unlink(missing_ok=True)         # a change that is cut off half-way is sent again at the next start
        except OSError:
            pass
        try:
            _keyboard_write(info, effect, brightness, speed, color_index, rgb)
        finally:
            _keyboard_free = time.monotonic() + KEYBOARD_GAP
        try:
            DIR.mkdir(parents=True, exist_ok=True); record.write_text(json.dumps(want), encoding="utf-8")
        except OSError:
            pass
    return True


def _keyboard_write(info, effect, brightness, speed, color_index, rgb):
    if keyboard_DRIVER == "evision":
        evision_apply(info, effect, max(0, min(LEVEL_MAX, int(brightness))), max(0, min(LEVEL_MAX, int(speed))), color_index, rgb)
        return
    brightness = max(0, min(LEVEL_MAX, int(brightness)))
    speed = max(0, min(LEVEL_MAX, int(speed)))
    color = color_index if effect in PALETTE_EFFECTS else MULTICOLOR
    h = hid.device()
    h.open_path(info["path"])
    closed = False
    try:
        _send(h, 0x0F)
        time.sleep(0.2)
        _send(h, 0x0A, effect, brightness, speed, color)
        time.sleep(0.2)
        if effect == STEADY:
            # The keyboard ignores the brightness byte in Steady mode (verified on hardware),
            # so brightness is applied by scaling the colour itself.
            scale = brightness / LEVEL_MAX
            r, g, b = (round(c * scale) for c in rgb)
            _send(h, 0x0B, 0x00, 0x04, r, g, b)
            time.sleep(0.2)
        _send(h, 0x03, 0x01); closed = True
        time.sleep(0.02)
    finally:
        try:
            if not closed:
                time.sleep(0.2); _send(h, 0x03, 0x01)      # never leave the keyboard waiting in the middle of a change
        except (KeyboardError, OSError, ValueError):
            pass
        h.close()


# ==============================================================================
# combos.py
# ==============================================================================
# Unified lighting: one colour/effect for keyboard + mouse, and ready-made combos.

# unified effect -> (keyboard effect index, mouse mode id)
UNIFIED = {
    "steady": ("Állandó", STEADY, "static"),
    "breathing": ("Lélegzés", 1, "breathing"),
    "rainbow": ("Szivárvány", 4, "rainbow"),
    "off": ("Kikapcsolva", STEADY, "off"),
}


def unified(effect, color, brightness_pct=100, speed_pct=50):
    """Build keyboard + mouse configs from one colour/effect. brightness/speed are 0-100 %."""
    _, kb_effect, mouse_mode = UNIFIED[effect]
    kb_bri = 0 if effect == "off" else max(1, round(brightness_pct / 100 * LEVEL_MAX))
    return {
        "keyboard": {"effect": kb_effect, "brightness": kb_bri, "speed": round(speed_pct / 100 * LEVEL_MAX),
                     "color_index": nearest_palette(color), "rgb": color},
        "mouse": {"mode": mouse_mode, "speed": round(speed_pct / 100 * 5), "brightness": round(brightness_pct / 100 * 7),
                  "direction": 0, "color": color},
    }


def _combos_k(effect, rgb="#ffffff", color_index=None, brightness=4, speed=2):
    return {"effect": effect, "brightness": brightness, "speed": speed,
            "color_index": nearest_palette(rgb) if color_index is None else color_index, "rgb": rgb}


def _m(mode, color="#ffffff", speed=2, brightness=7, direction=0):
    return {"mode": mode, "speed": speed, "brightness": brightness, "direction": direction, "color": color}


combos_PRESETS = [
    {"name": "Neon lila", "keyboard": _combos_k(STEADY, "#7c5cff"), "mouse": _m("static", "#7c5cff")},
    {"name": "Kiber", "keyboard": _combos_k(STEADY, "#00e5ff"), "mouse": _m("breathing", "#ff00cc", speed=3)},
    {"name": "Tűz", "keyboard": _combos_k(STEADY, "#ff3c00"), "mouse": _m("breathing", "#ff7a00", speed=3)},
    {"name": "Óceán", "keyboard": _combos_k(2, "#0000ff", speed=1), "mouse": _m("breathing", "#0050ff", speed=1)},
    {"name": "Mátrix", "keyboard": _combos_k(STEADY, "#00ff44"), "mouse": _m("static", "#00ff44")},
    {"name": "Szivárvány", "keyboard": _combos_k(4, "#ffffff", color_index=MULTICOLOR, speed=3), "mouse": _m("rainbow", speed=3)},
    {"name": "Hó", "keyboard": _combos_k(STEADY, "#ffffff", brightness=3), "mouse": _m("static", "#ffffff", brightness=5)},
    {"name": "Lopakodó", "keyboard": _combos_k(STEADY, "#000000", brightness=0), "mouse": _m("off")},
]


def preview_colors(combo):
    """Two colours (keyboard, mouse) to draw a combo card; 'multi' for rainbow-like effects."""
    k, m = combo["keyboard"], combo["mouse"]
    if k["brightness"] == 0:
        kc = "#202028"
    elif k["effect"] == STEADY:
        kc = k["rgb"]
    elif k["effect"] in PALETTE_EFFECTS and k["color_index"] < len(PALETTE):
        kc = PALETTE[k["color_index"]]
    else:
        kc = "multi"
    if m["mode"] == "off":
        mc = "#202028"
    elif m["mode"] in ("static", "breathing"):
        mc = m["color"]
    else:
        mc = "multi"
    return kc, mc


# ==============================================================================
# icons.py
# ==============================================================================
# Vector-drawn logo and menu icons (no image files needed).
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtCore import QSize as _QSizeI
from PySide6.QtGui import QColor, QIcon, QImage as _QImageI, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

LOGO_BLUE = "#2f7de1"


def _hexagon(cx, cy, r):
    import math
    return QPolygonF([QPointF(cx + r * math.cos(math.radians(60 * i - 90)),
                              cy + r * math.sin(math.radians(60 * i - 90))) for i in range(6)])


def logo_pixmap(size=256):
    """The mark: a flat blue hexagon with a white K."""
    pm = QPixmap(size, size); pm.fill(Qt.transparent)
    s = size / 256.0
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    blue = _QColorBase(LOGO_BLUE)
    pen = QPen(blue, 28 * s); pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen); p.setBrush(blue)
    p.drawPolygon(_hexagon(128 * s, 128 * s, 106 * s))
    path = QPainterPath()
    path.moveTo(96 * s, 78 * s); path.lineTo(96 * s, 178 * s)
    path.moveTo(164 * s, 78 * s); path.lineTo(110 * s, 128 * s); path.lineTo(164 * s, 178 * s)
    kp = QPen(_QColorBase("#ffffff"), 24 * s); kp.setCapStyle(Qt.RoundCap); kp.setJoinStyle(Qt.RoundJoin)
    p.setPen(kp); p.setBrush(Qt.NoBrush); p.drawPath(path)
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


def nav_icon(kind, color="#a1a1a6", size=40, active=None):
    """Line icons of one set: one stroke, one colour (`active`: the colour while the button is checked)."""
    if active:
        ic = nav_icon(kind, color, size)
        ic.addPixmap(nav_icon(kind, active, size).pixmap(size, size), QIcon.Normal, QIcon.On)
        return ic
    pm, p = _canvas(size)
    s = size / 24.0
    pen = QPen(_QC(color), 1.75 * s); pen.setCapStyle(Qt.RoundCap); pen.setJoinStyle(Qt.RoundJoin)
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
    elif kind == "scan":  # magnifier over a list: device scanner
        for y, x2 in ((5, 20), (10, 9), (15, 8)):
            p.drawLine(QPointF(3.5 * s, y * s), QPointF(x2 * s, y * s))
        p.drawEllipse(QPointF(15 * s, 14 * s), 4.2 * s, 4.2 * s); p.drawLine(QPointF(18.2 * s, 17.2 * s), QPointF(21 * s, 20 * s))
    elif kind == "sync":  # two linked rings
        p.drawEllipse(QPointF(8.8 * s, 12 * s), 5.8 * s, 5.8 * s); p.drawEllipse(QPointF(15.2 * s, 12 * s), 5.8 * s, 5.8 * s)
    elif kind == "rgb":  # light bulb
        path = QPainterPath(); path.moveTo(9 * s, 17 * s); path.cubicTo(9 * s, 14 * s, 5.5 * s, 13.5 * s, 5.5 * s, 9.2 * s)
        path.cubicTo(5.5 * s, 0.8 * s, 18.5 * s, 0.8 * s, 18.5 * s, 9.2 * s); path.cubicTo(18.5 * s, 13.5 * s, 15 * s, 14 * s, 15 * s, 17 * s)
        path.closeSubpath(); p.drawPath(path); p.drawLine(QPointF(10 * s, 20.5 * s), QPointF(14 * s, 20.5 * s))
    elif kind == "strip":  # LED strip: a band with three lamps
        p.drawRoundedRect(QRectF(2.5 * s, 8 * s, 19 * s, 8 * s), 2 * s, 2 * s)
        for x in (7, 12, 17):
            p.drawLine(QPointF(x * s, 11.4 * s), QPointF(x * s, 12.6 * s))
    elif kind == "system":  # chip
        p.drawRoundedRect(QRectF(6 * s, 6 * s, 12 * s, 12 * s), 2 * s, 2 * s); p.drawRect(QRectF(10 * s, 10 * s, 4 * s, 4 * s))
        for k in (9.5, 14.5):
            p.drawLine(QPointF(k * s, 2.5 * s), QPointF(k * s, 6 * s)); p.drawLine(QPointF(k * s, 18 * s), QPointF(k * s, 21.5 * s))
            p.drawLine(QPointF(2.5 * s, k * s), QPointF(6 * s, k * s)); p.drawLine(QPointF(18 * s, k * s), QPointF(21.5 * s, k * s))
    elif kind == "speed":  # speedometer: arc with a needle
        p.drawArc(QRectF(3 * s, 4.5 * s, 18 * s, 18 * s), -25 * 16, 230 * 16)
        p.drawLine(QPointF(12 * s, 13.5 * s), QPointF(15.5 * s, 9.5 * s))
    elif kind == "monitor":  # screen on a stand
        p.drawRoundedRect(QRectF(3 * s, 4 * s, 18 * s, 12.5 * s), 2 * s, 2 * s)
        p.drawLine(QPointF(12 * s, 16.5 * s), QPointF(12 * s, 20 * s)); p.drawLine(QPointF(8 * s, 20 * s), QPointF(16 * s, 20 * s))
    elif kind == "macro":  # key with a play arrow
        p.drawRoundedRect(QRectF(2.5 * s, 4 * s, 19 * s, 16 * s), 3 * s, 3 * s)
        path = QPainterPath(); path.moveTo(10 * s, 8.8 * s); path.lineTo(15.2 * s, 12 * s); path.lineTo(10 * s, 15.2 * s)
        path.closeSubpath(); p.drawPath(path)
    elif kind == "profiles":  # window with a bolt: settings that follow a program
        p.drawRoundedRect(QRectF(2.5 * s, 4 * s, 19 * s, 16 * s), 3 * s, 3 * s); p.drawLine(QPointF(2.5 * s, 8.5 * s), QPointF(21.5 * s, 8.5 * s))
        path = QPainterPath(); path.moveTo(12.6 * s, 11 * s); path.lineTo(10.4 * s, 14.4 * s); path.lineTo(13.6 * s, 14.4 * s); path.lineTo(11.4 * s, 17.5 * s)
        p.drawPath(path)
    elif kind in ("reset", "refresh"):  # open circle with an arrow head (reset: counter-clockwise)
        if kind == "reset":
            p.translate(size, 0); p.scale(-1, 1)
        p.drawArc(QRectF(4 * s, 4 * s, 16 * s, 16 * s), 30 * 16, 300 * 16)
        p.drawPolyline(QPolygonF([QPointF(19.5 * s, 3.5 * s), QPointF(19.5 * s, 8 * s), QPointF(15 * s, 8 * s)]))
    elif kind == "play":
        p.setBrush(_QC(color)); p.drawPolygon(QPolygonF([QPointF(8 * s, 5.5 * s), QPointF(18 * s, 12 * s), QPointF(8 * s, 18.5 * s)]))
    elif kind in ("down", "up", "right", "check", "close", "plus", "to_up", "to_down"):
        for line in {"down": ((6, 9.5, 12, 15.5, 18, 9.5),), "up": ((6, 14.5, 12, 8.5, 18, 14.5),), "right": ((9.5, 6, 15.5, 12, 9.5, 18),),
                     "check": ((5, 12.5, 10, 17.5, 19, 7),), "close": ((6.5, 6.5, 17.5, 17.5), (17.5, 6.5, 6.5, 17.5)),
                     "plus": ((12, 5, 12, 19), (5, 12, 19, 12)), "to_up": ((12, 19, 12, 5), (6.5, 10.5, 12, 5, 17.5, 10.5)),
                     "to_down": ((12, 5, 12, 19), (6.5, 13.5, 12, 19, 17.5, 13.5))}[kind]:
            p.drawPolyline(QPolygonF([QPointF(x * s, y * s) for x, y in zip(line[::2], line[1::2])]))
    elif kind == "dot":
        p.setPen(Qt.NoPen); p.setBrush(_QC(color)); p.drawEllipse(QPointF(12 * s, 12 * s), 4 * s, 4 * s)
    elif kind == "stop":
        p.setBrush(_QC(color)); p.drawRect(QRectF(7 * s, 7 * s, 10 * s, 10 * s))
    elif kind == "gear":  # two sliders: settings
        for y, x in ((8, 15), (16, 9)):
            p.drawLine(QPointF(3.5 * s, y * s), QPointF(20.5 * s, y * s)); p.setBrush(_QC("#19191b"))
            p.drawEllipse(QPointF(x * s, y * s), 2.6 * s, 2.6 * s); p.setBrush(Qt.NoBrush)
    p.end()
    return QIcon(pm)


GLYPHS = {"↺": "reset", "⟳": "refresh", "▶": "play", "■": "stop", "⚙": "gear", "▼": "down", "▲": "up", "►": "right",
          "+": "plus", "↑": "to_up", "↓": "to_down", "×": "close"}
GLYPHS_END = {"▾": "down", "►": "right"}


def glyph_text(btn, text):
    """Caption of a button whose text starts (or ends) with a symbol: the symbol becomes an icon of the icon set."""
    t = tr(text)
    kind, tail = GLYPHS.get(t[:1]), False
    if not kind and t[-1:] in GLYPHS_END:                    # the icon stands after the text
        btn.setLayoutDirection(Qt.RightToLeft)
        kind, t, tail = GLYPHS_END[t[-1]], t[:-1].strip(), True
    if not kind:
        btn.setText(text); return
    btn.setText(t + "\u00a0" if tail else "\u00a0" + t[1:].strip() if t[1:].strip() else ""); btn.setIcon(nav_icon(kind, "#141415" if btn.objectName() == "primary" else "#ededed", 36))
    btn.setIconSize(_QSizeI(16, 16))


def css_images():
    """Tick and arrows of the style sheet, drawn into the settings folder (style sheets only take files)."""
    d = config_dir() / "ui"
    out = {}
    try:
        d.mkdir(parents=True, exist_ok=True)
        for name, col, pts in (("tick", "#141415", ((3.6, 8.4), (6.6, 11.4), (12.4, 4.8))), ("down", "#a1a1a6", ((3.5, 6), (8, 10.5), (12.5, 6))),
                               ("up", "#a1a1a6", ((3.5, 10), (8, 5.5), (12.5, 10)))):
            f = d / f"{name}-{THEME}.png"
            out[name] = str(f).replace("\\", "/")
            px = 14 if name == "tick" else 12
            for k, suffix in ((1, ""), (2, "@2x")):
                g = f.with_name(f"{name}-{THEME}{suffix}.png")
                im = _QImageI(px * k, px * k, _QImageI.Format_ARGB32_Premultiplied); im.fill(Qt.transparent)
                p = QPainter(im); p.setRenderHint(QPainter.Antialiasing); z = px * k / 16
                pen = QPen(_QC(col), 1.9 * z); pen.setCapStyle(Qt.RoundCap); pen.setJoinStyle(Qt.RoundJoin); p.setPen(pen)
                p.drawPolyline(QPolygonF([QPointF(x * z, y * z) for x, y in pts])); p.end()
                im.save(str(g))
    except OSError:
        pass
    return out


# ==============================================================================
# devices/mouse.py
# ==============================================================================
# ISY IGM-4000 (Instant chip, USB 30FA:1040) lighting and DPI control.
#
# Protocol after open-isy4500-customizer (MIT, Copyright (c) 2026 Buho Corps Systems),
# which documents the same chip (ISY IGM 4500, 30FA:1040):
#   * 8-byte feature reports, report ID 0x07, vendor collection usage page 0xFF01.
#   * Lighting lives in RAM (lost on unplug); DPI is stored in the mouse's config memory.
import time

import hid

mouse_VID = 0x30FA
PID = 0x1040
RID = 0x07
LEVELS = 6
SPEED_MAX = 5
BRIGHTNESS_MAX = 7
DPI_BLOCK = 0x10
STATE_BLOCK = 0x18
DPI_CODES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
DPI_VALUES = [c * 200 for c in DPI_CODES]

# id, name, value, uses colour, speed, brightness, direction
MODES = [
    ("static", "Állandó", 0x0A, True, False, True, False),
    ("breathing", "Lélegzés", 0x08, True, True, False, False),
    ("breathing-multi", "Lélegzés (többszínű)", 0x09, False, True, False, False),
    ("rainbow", "Szivárvány hullám", 0x07, False, True, False, True),
    ("spectrum", "Színciklus", 0x06, False, True, False, False),
    ("fill", "Feltöltés", 0x03, False, True, True, True),
    ("loop", "Körbefutás", 0x04, False, True, True, True),
    ("enraptured", "Extázis", 0xBB, False, True, False, False),
    ("flicker", "Villódzás", 0xB8, False, True, False, False),
    ("ripple", "Hullámzás", 0xBA, False, True, False, True),
    ("startrek", "Star Trek", 0xB9, False, False, False, False),
    ("off", "Kikapcsolva", 0x0A, False, False, False, False),
]
MODE_IDS = [m[0] for m in MODES]


class MouseError(RuntimeError):
    pass


mouse_IDS = {(mouse_VID, PID)}
mouse_PROBE = (0xFF01, None)  # vendor collection (any usage) carrying feature report 0x07
mouse_TARGET = None  # (vid, pid) chosen by the scanner (also manually added compatible mice); None = built-in ids


def mouse_find():
    for vid, pid in ([mouse_TARGET] if mouse_TARGET else sorted(mouse_IDS)):
        for d in hid_list(vid, pid):
            if d["usage_page"] == mouse_PROBE[0]:
                return d
    return None


def mouse_is_connected():
    return mouse_find() is not None


class _Conn:
    def __enter__(self):
        info = mouse_find()
        if not info:
            raise MouseError("Nem találom a támogatott egeret.")
        self.h = hid.device()
        self.h.open_path(info["path"])
        return self

    def __exit__(self, *exc):
        self.h.close()

    def send(self, pkt):
        pkt = list(pkt) + [0] * (8 - len(pkt))
        if self.h.send_feature_report(bytes(pkt)) < 0:
            raise MouseError("Az egér nem fogadta a parancsot.")

    def get(self):
        return self.h.get_feature_report(RID, 8)

    # --- config memory -------------------------------------------------
    def read_block(self, addr, n=8):
        out = []
        for i in range(n):
            self.send([RID, 0x18, 0x05, i, addr & 0xFF, addr >> 8, 0, n - 1])
            time.sleep(0.002)
            out.append(self.get()[1])
        self.send([RID, 0x18, 0, 0, 0, 0, 0, 0])
        time.sleep(0.002)
        return out

    def write_block(self, addr, data):
        if addr not in (DPI_BLOCK, STATE_BLOCK):
            raise MouseError("Csak a DPI és az aktív szint blokk írható.")
        n = len(data)
        for i, b in enumerate(data):
            self.send([RID, 0x18, 0x03, i, addr & 0xFF, addr >> 8, b, n - 1])
        time.sleep(0.004)
        self.send([RID, 0x18, 0x09, 0, addr & 0xFF, addr >> 8, 0, n - 1])
        time.sleep(0.002)
        self.send([RID, 0x18, 0, 0, addr & 0xFF, addr >> 8, 0, 0])
        time.sleep(0.002)

    def reload(self):
        self.send([RID, 0x18, 0x10, 0, 0, 0, 0, 0])
        time.sleep(0.005)
        self.send([RID, 0x18, 0, 0, 0, 0, 0, 0])
        time.sleep(0.05)


# --- lighting ----------------------------------------------------------
# LED zone mask: 0x0B lights only the bottom strip on the IGM-4000; 0x0F adds the wheel and the ISY logo
# (verified on hardware).
LED_MASK = 0x0F


def _mode_packet(value, speed, brightness, direction):
    return [RID, 0x13, 0xFF, ((value << 4) & 0xFF) | (speed & 0xF), ((direction & 1) << 4) | LED_MASK,
            0xF - (brightness & 0xF), value & 0xF0, 0x00]


# Some mice of this kind (seen on the white one) show the weak part of a mixed colour almost at full strength: orange looks
# yellow, green turquoise, violet white. 0 = send the colour as it is, 1-10 = the weak parts are lowered more and more.
PURE_MAX = 10
mouse_pure = {"level": 0}


def _channel(v):
    """0-255 -> the 4 bits the mouse knows."""
    p = mouse_pure["level"]
    return round(15 * (v / 255) ** (1 + 0.3 * p)) if p else v >> 4


def _color_packet(level, hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (0xF - _channel(int(h[i:i + 2], 16)) for i in (0, 2, 4))
    return [RID, 0x14, ((level * 2) << 4) | g, (r << 4) | b, 0, 0, 0, 0]


def _lighting_packets(mode_id, speed, brightness, direction, colors):
    m = MODES[MODE_IDS.index(mode_id)]
    _, _, value, use_color, use_speed, use_bri, use_dir = m
    if mode_id == "off":
        return [_mode_packet(value, 0, 0, 0)] + [_color_packet(i, "#000000") for i in range(LEVELS)]
    pkts = [_mode_packet(value,
                         max(0, min(SPEED_MAX, speed)) if use_speed else 0,
                         max(0, min(BRIGHTNESS_MAX, brightness)) if use_bri else 0,
                         max(0, min(1, direction)) if use_dir else 0)]
    if use_color:
        pkts += [_color_packet(i, colors[i]) for i in range(LEVELS)]
    return pkts


def apply_lighting(mode_id="static", speed=2, brightness=BRIGHTNESS_MAX, direction=0, color="#22e3ff"):
    """One colour for the whole mouse: it is written to every DPI level so it never changes with DPI."""
    colors = [color] * LEVELS
    with _Conn() as c:
        for p in _lighting_packets(mode_id, speed, brightness, direction, colors):
            c.send(p)


# --- DPI ---------------------------------------------------------------
def _decode_dpi(block):
    lo = [block[5] >> 4, block[5] & 15, block[6] >> 4, block[6] & 15, block[7] >> 4, block[7] & 15]
    return [l | (((block[3] >> i) & 1) << 4) for i, l in enumerate(lo)]


def _encode_dpi(block, codes):
    for c in codes:
        if c not in DPI_CODES:
            raise MouseError(f"Érvénytelen DPI kód: {c}")
    b = list(block)
    bits = 0
    for i, c in enumerate(codes):
        bits |= ((c >> 4) & 1) << i
    b[3] = (block[3] & 0xC0) | bits
    b[5] = ((codes[0] & 15) << 4) | (codes[1] & 15)
    b[6] = ((codes[2] & 15) << 4) | (codes[3] & 15)
    b[7] = ((codes[4] & 15) << 4) | (codes[5] & 15)
    return b


def read_dpi():
    """Returns (dpi values per level, active level 0-5, enabled-level mask)."""
    with _Conn() as c:
        dpi = c.read_block(DPI_BLOCK)
        state = c.read_block(STATE_BLOCK)
    return [code * 200 for code in _decode_dpi(dpi)], state[0] & 7, state[1] & 0x3F


def write_dpi(values, active=None):
    """Store DPI values (and optionally the active level) with read-back verification."""
    codes = [max(DPI_CODES, key=lambda c: -abs(c * 200 - v)) for v in values]
    with _Conn() as c:
        before = c.read_block(DPI_BLOCK)
        after = _encode_dpi(before, codes)
        if after != before:
            c.write_block(DPI_BLOCK, after)
            check = c.read_block(DPI_BLOCK)
            if check != after:
                c.write_block(DPI_BLOCK, before)
                raise MouseError("Az egér nem mentette el jól a DPI-t, visszaállítottam az előzőt.")
        if active is not None:
            sb = c.read_block(STATE_BLOCK)
            if not (sb[1] >> active) & 1:
                raise MouseError(f"A(z) {active + 1}. DPI szint ki van kapcsolva az egérben.")
            sa = list(sb)
            sa[0] = (sb[0] & 0xF8) | active
            if sa != sb:
                c.write_block(STATE_BLOCK, sa)
                if c.read_block(STATE_BLOCK) != sa:
                    c.write_block(STATE_BLOCK, sb)
                    raise MouseError("Az egér nem mentette el az aktív szintet, visszaállítottam.")
        c.reload()  # reload clears RAM lighting: caller must re-apply lighting
    return [code * 200 for code in codes]


# ==============================================================================
# preview.py
# ==============================================================================
# Animated live previews of the devices: they simulate the lighting the device shows for a given config.
#
# The painters (paint_keyboard / paint_mouse / paint_headset / paint_desk) draw into any rect, so the same code
# renders the big page previews, the desk scene and the small combo tiles. One shared clock drives every visible
# preview; hidden ones do not repaint, so the animations cost nothing when they are off-screen.
import math
import random
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import (QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap, QRadialGradient)
from PySide6.QtWidgets import QWidget


DARK = _QC(0, 0, 0)


# --------------------------------------------------------------------------- clock
class _Clock(QObject):
    tick = Signal(float)

    def __init__(self):
        super().__init__()
        self.t0 = time.perf_counter()
        self.timer = QTimer(self); self.timer.setInterval(50); self.timer.timeout.connect(self._tick)     # 20 pictures a second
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

    CARD_BG = _QC("#19191b")  # #card background in app.STYLE

    def showEvent(self, e):
        super().showEvent(e)
        # inside a card: paint the card colour ourselves and tell Qt the widget is opaque, so a frame repaints only
        # this widget and not the window, page and card beneath it (that cost ~10 % CPU at 30 frames a second)
        w, self._bg = self.parentWidget(), None
        while w is not None and not self._bg:
            if w.objectName() == "card":
                self._bg = _QC("#19191b")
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
        key = self.static_key()
        if key is not None and key == getattr(self, "_last_key", None):
            return                       # the picture does not depend on time (steady colour / off): nothing to repaint
        self._last_key = key
        self.t = t
        self.update()

    def static_key(self):
        """A hashable summary of everything the picture shows when it does NOT change over time, else None."""
        return None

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
    if e == STEADY:
        return _QC(cfg["rgb"])
    if e in PALETTE_EFFECTS and cfg["color_index"] < len(PALETTE):
        return _QC(PALETTE[cfg["color_index"]])
    return None


def kb_key_color(cfg, i, x, y, t):
    """Colour of key i at normalised position (x, y) at time t for the keyboard config."""
    bri = cfg["brightness"] / LEVEL_MAX
    if bri <= 0:
        return DARK
    e, sp = cfg["effect"], 0.25 + cfg["speed"] * 0.35
    base = kb_base(cfg)

    def col(h, v=1.0):  # palette colour or rainbow hue
        return scaled(base, v * bri) if base is not None else hue(h, v * bri)
    if e == STEADY:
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
        cap, topc = _QC("#1b1a21"), _QC("#25242d")
        for (x, y, kw, kh) in KB_KEYS:
            r = QRectF(ox + pad + x * s + gap, oy + pad + y * s + gap, kw * s - 2 * gap, kh * s - 2 * gap)
            q.setBrush(cap); q.drawRoundedRect(r, s * 0.13, s * 0.13)
            q.setBrush(topc); q.drawRoundedRect(r.adjusted(s * 0.08, s * 0.05, -s * 0.08, -s * 0.16), s * 0.1, s * 0.1)
        q.end()
        _caps_cache[key] = pm
    return pm


def _pale(c):
    """White light on the light theme: only a darker ground makes it visible."""
    return THEME == "light" and min(c.red(), c.green(), c.blue()) > 150 and max(c.red(), c.green(), c.blue()) - min(c.red(), c.green(), c.blue()) < 40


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
        for edge in (body.adjusted(-s * 0.5, -s * 0.35, s * 0.5, s * 0.35), body.adjusted(-s * 0.25, -s * 0.18, s * 0.25, s * 0.18)):
            a = QColor(avg); a.setAlpha(40)
            p.setPen(Qt.NoPen); p.setBrush(a); p.drawRoundedRect(edge, s * 0.9, s * 0.9)
    bg = QLinearGradient(body.topLeft(), body.bottomLeft())
    if _pale(avg):
        bg.setColorAt(0, QColor("#b4b4bb")); bg.setColorAt(1, QColor("#a4a4ac"))
    else:
        bg.setColorAt(0, _QC("#24232b")); bg.setColorAt(1, _QC("#111015"))
    p.setPen(QPen(_QC("#33313d"), max(1.0, s * 0.06))); p.setBrush(bg)
    p.drawRoundedRect(body, s * 0.45, s * 0.45)
    pad = s * 0.6
    gap = s * 0.09
    if not detail:  # small thumbnails: plain tinted keys, no antialiasing (5x cheaper)
        p.setRenderHint(QPainter.Antialiasing, False)
        cap = _QC("#1b1a21")
        for (x, y, kw, kh), c in zip(KB_KEYS, colors):
            k = QColor((cap.red() + c.red() * 2) // 3, (cap.green() + c.green() * 2) // 3, (cap.blue() + c.blue() * 2) // 3) \
                if c.red() + c.green() + c.blue() > 12 else cap          # no light: the plain keycap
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
        p.setBrush(_QC("#3a3946")); p.drawEllipse(QPointF(ox + w - pad - s * (2.6 - k * 0.9), oy + pad * 0.5), s * 0.07,
                                                      s * 0.07)


# --------------------------------------------------------------------------- mouse
def mouse_zone_color(cfg, s, t):
    """Colour of the mouse light at position s (0..1 along the strip; wheel=0.0)."""
    mode = cfg["mode"]
    if mode == "off":
        return DARK
    base = _QC(cfg["color"])
    bri = 0.25 + 0.75 * cfg["brightness"] / BRIGHTNESS_MAX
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
        return _QC("#ff1a1a") if (t * 2 + s) % 1 < 0.5 else _QC("#1a3cff")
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
    if uniform and _pale(cols[0]):
        p.setPen(QPen(QColor("#a4a4ac"), pen_w + max(3.0, w * 0.05))); p.setBrush(Qt.NoBrush); p.drawPath(path)
    passes = ((w * 0.30, 28), (w * 0.17, 45), (w * 0.08, 90)) if detail else ((w * 0.2, 45),)
    for width, alpha in passes + ((pen_w, 255),):
        if uniform:
            c = QColor(cols[0]) if cols[0].red() + cols[0].green() + cols[0].blue() >= 10 else None
            if c is None and alpha < 255:
                continue
            c = c or _QC("#2a2933"); c.setAlpha(alpha)
            p.setPen(QPen(c, width, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)); p.setBrush(Qt.NoBrush); p.drawPath(path)
            continue
        for i, c in enumerate(cols):
            lit = c.red() + c.green() + c.blue() >= 10
            if not lit and alpha < 255:
                continue
            c = QColor(c) if lit else _QC("#2a2933"); c.setAlpha(alpha)
            p.setPen(QPen(c, width, Qt.SolidLine, Qt.FlatCap if alpha < 255 else Qt.RoundCap))
            p.drawLine(pts[i], pts[i + 1])
    inner = _mouse_path(r.adjusted(w * 0.05, h * 0.03, -w * 0.05, -h * 0.03))
    body = QLinearGradient(r.topLeft(), r.bottomRight())
    body.setColorAt(0, _QC("#2b2a33")); body.setColorAt(1, _QC("#121117"))
    p.setPen(Qt.NoPen); p.setBrush(body); p.drawPath(inner)
    # button split and side buttons
    p.setPen(QPen(_QC("#0b0b0f"), max(1.0, w * 0.015)))
    p.drawLine(QPointF(r.center().x(), r.top() + h * 0.04), QPointF(r.center().x(), r.top() + h * 0.36))
    p.drawLine(QPointF(r.left() + w * 0.08, r.top() + h * 0.38), QPointF(r.right() - w * 0.08, r.top() + h * 0.38))
    # scroll wheel
    wc = mouse_zone_color(cfg, 0.0, t)
    wheel = QRectF(r.center().x() - w * 0.07, r.top() + h * 0.1, w * 0.14, h * 0.18)
    if wc.red() + wc.green() + wc.blue() >= 10:
        g = QRadialGradient(wheel.center(), w * 0.2)
        a = QColor(wc); a.setAlpha(150); g.setColorAt(0, a); a.setAlpha(0); g.setColorAt(1, a)
        p.setPen(Qt.NoPen); p.setBrush(g); p.drawEllipse(wheel.center(), w * 0.2, w * 0.2)
    p.setPen(QPen(wc if wc.red() + wc.green() + wc.blue() >= 10 else _QC("#2a2933"), max(1.0, w * 0.02)))
    p.setBrush(_QC("#0e0e12")); p.drawRoundedRect(wheel, w * 0.06, w * 0.06)
    if detail:
        p.setPen(QPen(_QC("#2c2b35"), 1))
        for k in range(1, 6):
            yy = wheel.top() + wheel.height() * k / 6 + (t * 6) % (wheel.height() / 6) * 0
            p.drawLine(QPointF(wheel.left() + 3, yy), QPointF(wheel.right() - 3, yy))
    # DPI button
    p.setPen(Qt.NoPen); p.setBrush(_QC("#0d0d11"))
    p.drawRoundedRect(QRectF(r.center().x() - w * 0.05, r.top() + h * 0.31, w * 0.1, h * 0.04), 2, 2)


# --------------------------------------------------------------------------- headset
def headset_light(color, t):
    if color == "multi":
        return hue(t * 0.08)
    return _QC(color)


def paint_headset(p, rect, t, light="multi", mic=0.0, spk=0.0, mic_muted=False, detail=True):
    """Headset with lit ear cups; mic and speaker levels animate the sound waves."""
    s = min(rect.width() / 1.15, rect.height() / 1.1)
    cx, cy = rect.center().x(), rect.center().y() + s * 0.05
    lc = headset_light(light, t)
    band = QPainterPath()
    band.moveTo(cx - s * 0.36, cy + s * 0.02)
    band.cubicTo(cx - s * 0.40, cy - s * 0.52, cx + s * 0.40, cy - s * 0.52, cx + s * 0.36, cy + s * 0.02)
    p.setBrush(Qt.NoBrush)
    p.setPen(QPen(_QC("#2a2933"), s * 0.075, Qt.SolidLine, Qt.RoundCap)); p.drawPath(band)
    p.setPen(QPen(_QC("#3a3946"), s * 0.02, Qt.SolidLine, Qt.RoundCap)); p.drawPath(band)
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
        body.setColorAt(0, _QC("#2d2c36")); body.setColorAt(1, _QC("#121117"))
        p.setBrush(body); p.setPen(QPen(_QC("#3b3a47"), 1)); p.drawRoundedRect(cup, s * 0.1, s * 0.1)
        ring = cup.adjusted(s * 0.035, s * 0.05, -s * 0.035, -s * 0.05)
        p.setPen(QPen(lc, s * 0.022)); p.setBrush(Qt.NoBrush); p.drawRoundedRect(ring, s * 0.07, s * 0.07)
        p.setPen(Qt.NoPen); p.setBrush(_QC("#17161c")); p.drawRoundedRect(ring.adjusted(s * 0.03, s * 0.03, -s * 0.03, -s * 0.03),
                                                                           s * 0.05, s * 0.05)
    # microphone boom on the left cup
    boom = QPainterPath()
    bx, by = cx - s * 0.40, cy + s * 0.22
    tip = QPointF(cx - s * 0.12, cy + s * 0.46)
    boom.moveTo(bx, by); boom.quadTo(cx - s * 0.38, cy + s * 0.46, tip.x(), tip.y())
    p.setPen(QPen(_QC("#2a2933"), s * 0.03, Qt.SolidLine, Qt.RoundCap)); p.setBrush(Qt.NoBrush); p.drawPath(boom)
    mc = _QC("#ff4d6d") if mic_muted else _QC("#3ddc84")
    p.setPen(Qt.NoPen); p.setBrush(_QC("#1d1c24")); p.drawEllipse(tip, s * 0.035, s * 0.035)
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
    g.setColorAt(0, _QC("#1a1822")); g.setColorAt(1, _QC("#0f0e14"))
    p.setPen(Qt.NoPen); p.setBrush(g); p.drawRoundedRect(desk, 10, 10)
    if detail:  # desk mat
        mat = desk.adjusted(desk.width() * 0.04, desk.height() * 0.12, -desk.width() * 0.04, -desk.height() * 0.12)
        p.setBrush(_QC("#121118")); p.drawRoundedRect(mat, 8, 8)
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

    def static_key(self):
        c = self.cfg_fn()
        if c["effect"] == STEADY or c["brightness"] <= 0:
            return (c["effect"], c["brightness"], c.get("rgb"), self.size().width(), self.size().height())
        return None

    def draw(self, p, r, t):
        paint_keyboard(p, r.adjusted(10, 8, -10, -8), self.cfg_fn(), t)


class MouseView(Animated):
    def __init__(self, cfg_fn):
        super().__init__(); self.cfg_fn = cfg_fn; self.setMinimumSize(150, 230)

    def static_key(self):
        c = self.cfg_fn()
        if c["mode"] in ("off", "static"):
            return (c["mode"], c.get("color"), c.get("brightness"), self.size().width(), self.size().height())
        return None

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


# ==============================================================================
# responsive.py
# ==============================================================================
# Responsive layout: every page fits any window width, down to a phone-sized window.
#
# How it works (no per-page code needed):
#   * Every horizontal row (QHBoxLayout) may flip to a vertical stack when its children no longer fit side by side,
#     and flips back when there is room again. Rows are measured against the width the page really has (the scroll
#     area's viewport), nested rows and cards included, so a page never needs a horizontal scroll bar.
#   * Long labels word-wrap (set once, when a label is first shown).
#   * Margins shrink on narrow windows (compact mode).
# Same code on Windows and Linux.
from PySide6.QtCore import QCoreApplication, QEvent, QObject, QTimer, Qt
from PySide6.QtCore import QPoint
from PySide6.QtWidgets import (QAbstractSlider, QAbstractSpinBox, QApplication, QBoxLayout, QCheckBox, QComboBox, QFrame, QGridLayout, QLabel, QLayout,
                               QPushButton, QRadioButton, QScrollArea, QScrollBar, QWidget)

NARROW = 620      # px of page width: below this the margins shrink
CARD_MIN = 270    # px: cards narrower than this are put under each other


def _is_row(lay):
    if not isinstance(lay, QBoxLayout):
        return False
    d = getattr(lay, "_kheta_dir", None)        # the original direction (a layout is only ever flipped between the two)
    if d is None:
        d = lay._kheta_dir = lay.direction()
    return d == QBoxLayout.LeftToRight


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
    if lay.objectName() == "fixed":
        return lay.minimumSize().width()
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
    got = getattr(lay, "_kheta_grid", None)     # (original column count, [(item, row, col, rowspan, colspan)], count)
    if got is None or got[2] != lay.count():   # first look, or the page rebuilt the grid
        lay.__dict__.pop('_kheta_cols', None)
        entries = []
        for i in range(lay.count()):
            r, c, rs, cs = lay.getItemPosition(i)
            entries.append((lay.itemAt(i), r, c, rs, cs))
        blocks = [e for e in entries if not (e[0].widget() is not None and isinstance(e[0].widget(), QLabel))]
        ok = lay.columnCount() >= 2 and len(blocks) * 2 > len(entries) and len(entries) >= 2
        got = (lay.columnCount(), entries if ok else None, lay.count(), lay.columnCount())
        lay._kheta_grid = got
    return got[1] and (got[0], got[1])


def _is_card(it):
    return it.widget() is not None and it.widget().objectName() == "card"


def _grid_flow(lay, avail):
    info = _grid_info(lay)
    if not info:
        return False
    cols, entries = info
    colw = max((max(_min_w(e[0]), CARD_MIN if _is_card(e[0]) else 0) for e in entries), default=0)
    sp = lay.horizontalSpacing() if lay.horizontalSpacing() >= 0 else 6
    fit = max(1, min(cols, int((avail + sp) // (colw + sp)))) if colw else cols
    if getattr(lay, "_kheta_cols", cols) == fit:
        return True
    for _ in range(lay.count()):
        lay.takeAt(0)
    if fit == cols:
        for it, r, c, rs, cs in entries:
            lay.addItem(it, r, c, rs, cs, it.alignment())
    else:
        pos = 0
        for it, r, c, rs, cs in sorted(entries, key=lambda e: (e[1], e[2])):
            span = min(cs, fit)
            if pos % fit + span > fit:
                pos += fit - pos % fit
            lay.addItem(it, pos // fit, pos % fit, 1, span, it.alignment())
            pos += span
    st = getattr(lay, "_kheta_stretch", None)
    if st is None:
        st = lay._kheta_stretch = [lay.columnStretch(c) for c in range(cols)]
    for c, v in enumerate(st):                    # columns that are not used now must not keep their share of the width
        lay.setColumnStretch(c, v if c < fit else 0)
    lay._kheta_cols = fit
    return True


def _responsive_apply(lay, avail, narrow):
    """Decide the direction of `lay` and its descendants for `avail` pixels of width."""
    if lay.objectName() == "fixed":            # a palette: always one row
        return
    m = lay.contentsMargins()
    avail -= m.left() + m.right()
    items = [lay.itemAt(i) for i in range(lay.count())]
    if isinstance(lay, QBoxLayout) and _is_row(lay):
        mins = [_min_w(it) for it in items]
        shown = [it for it in items if (it.widget() is None or not it.widget().isHidden())
                 and (it.widget() is not None or it.layout() is not None)]
        need = sum(_min_w(it) for it in shown) + lay.spacing() * max(0, len(shown) - 1)
        cards = sum(map(_is_card, shown))
        if cards > 1 and avail < cards * CARD_MIN:
            need = avail + 1                    # two squeezed cards side by side read worse than one above the other
        # a row of one thing or only spacers never needs to flip
        if lay.direction() == QBoxLayout.LeftToRight:
            lay._kheta_hmin = lay.minimumSize().width()      # the real width of the row laid out horizontally
        hmin = getattr(lay, "_kheta_hmin", 0)                # (remembered, so a flipped row does not flip back and forth)
        keep = lay.objectName() == "keep"                    # never flips: the first item gets all the room left
        horizontal = keep or (need <= avail and hmin <= avail + m.left() + m.right()) or len(shown) < 2
        want = QBoxLayout.LeftToRight if horizontal else QBoxLayout.TopToBottom
        if lay.direction() != want:
            lay.setDirection(want)
        share = (avail - need) / max(1, len(shown)) if horizontal else 0
        for it, mn in zip(items, mins):
            sub = (mn + share) if horizontal else avail
            if keep and it is items[0]:
                sub = avail - (need - mn)
            _full_width(it.widget(), not horizontal)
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


def _full_width(w, on):
    """A card with a largest width (beside another one) fills the row when the two are stacked."""
    if w is None or w.objectName() != "card":
        return
    base = w.property("kheta_maxw")
    if base is None:
        base = w.maximumWidth(); w.setProperty("kheta_maxw", base)
    if base < 16777215 and w.maximumWidth() != (16777215 if on else base):
        w.setMaximumWidth(16777215 if on else base)


def _child(it, avail, narrow):
    w = it.widget()
    if w is not None:
        _squeeze(w, narrow)
        lay = w.layout()
        if lay is not None and not isinstance(w, QScrollArea):
            _margins(w, lay, narrow)
            _responsive_apply(lay, avail - 2 * (w.objectName() == "card"), narrow)      # the card's border
        return
    lay = it.layout()
    if lay is not None:
        _responsive_apply(lay, avail, narrow)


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


def _wrap_text(fm, text, room):
    """`text` broken into lines of at most `room` pixels (at spaces; a single longer word stays whole)."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word) if cur else word
        if cur and fm.horizontalAdvance(trial) > room:
            lines.append(cur); cur = word
        else:
            cur = trial
    lines.append(cur)
    return "\n".join(lines)


def _wrap_buttons(page, width):
    """Check boxes, radio buttons and buttons cannot wrap their text by themselves, so a long caption would make the page
    wider than the window. Their text is broken into lines to the room that is left (and joined again when there is more)."""
    for lb in page.findChildren(QLabel):                     # pages of a tab stack that were never shown are not polished yet
        if not lb.wordWrap() and lb.minimumWidth() != lb.maximumWidth() and lb.objectName() not in ("pill", "brand", "brandSub") \
                and (lb.pixmap() is None or lb.pixmap().isNull()):
            lb.setWordWrap(True)
    for cb in page.findChildren(QComboBox):                  # a drop-down is as wide as its longest entry, up to 340 px (less on a narrow page)
        if cb.isHidden() or cb.isEditable() or not cb.count():
            continue
        fm = cb.fontMetrics()
        want = min((340 if width >= 900 else 260) if width >= NARROW else max(140, width - 170), max(fm.horizontalAdvance(cb.itemText(i)) for i in range(cb.count())) + 56)
        if cb.minimumWidth() != want:
            cb.setMinimumWidth(want)
    for c in page.findChildren(QCheckBox) + page.findChildren(QRadioButton) + page.findChildren(QPushButton):
        if c.objectName() == "nav" or not c.text() or c.isHidden():
            continue
        full = c.property("kheta_full")
        if full is None or c.text() != c.property("kheta_shown"):
            full = c.text().replace("\n", " "); c.setProperty("kheta_full", full)     # the page set a new caption
        fm = c.fontMetrics()
        # a button's row flips when it is short of room, so it can always have the whole width of its card
        box = c.parentWidget() if isinstance(c, QPushButton) else c
        x = box.mapTo(page, QPoint(0, 0)).x()
        if box is not c and box.layout() is not None:
            x += box.layout().contentsMargins().left()
        extra = 34 if isinstance(c, (QCheckBox, QRadioButton)) else 36
        room = max(90, width - x - 18 - extra)
        want = full if fm.horizontalAdvance(full) <= room else _wrap_text(fm, full, room)
        if want != c.text():
            c.setText(want)
        c.setProperty("kheta_shown", want)
        if c.objectName() in ("primary", "ghost") and c.maximumWidth() > 1000:      # never clipped: its row flips instead
            need = min(c.sizeHint().width(), room + extra)
            if c.minimumWidth() != need:
                c.setMinimumWidth(need)


def reflow(page, width):
    """Lay `page` out for a viewport `width`."""
    narrow = width < NARROW
    lay = page.layout()
    if lay is None:
        return
    _wrap_buttons(page, width)
    lay.setContentsMargins(*((12, 16, 12, 12) if narrow else (32, 24, 32, 20)))
    _responsive_apply(lay, width, narrow)
    page.updateGeometry()


_EV_POLISH, _EV_FIN, _EV_FOUT, _EV_WHEEL, _EV_KEY = (QEvent.Polish, QEvent.FocusIn, QEvent.FocusOut, QEvent.Wheel,
                                                     QEvent.KeyPress)
_EV_RESIZE, _EV_SHOW, _EV_LAYOUT = QEvent.Resize, QEvent.Show, QEvent.LayoutRequest


class _Wrap(QObject):
    """Application-wide: wraps long labels when they are first shown, keeps the wheel from changing values, Ctrl + wheel /
    keys zoom the text. The only application-wide filter: it sees EVERY event, so anything else leaves at once."""
    zoom = None

    def eventFilter(self, obj, ev):
        t = ev.type()
        if t is _EV_POLISH:
            if isinstance(obj, QLabel):
                if obj.pixmap() is None or obj.pixmap().isNull():
                    if obj.minimumWidth() != obj.maximumWidth() and obj.objectName() not in ("pill", "brand", "brandSub"):
                        obj.setWordWrap(True)
            elif isinstance(obj, QPushButton):
                if obj.objectName() != "nav" and obj.minimumWidth() == 0 and obj.maximumWidth() > 1000:
                    obj.setMinimumWidth(min(obj.sizeHint().width(), 200))   # long captions may be clipped, never overflow
            elif isinstance(obj, QComboBox):
                obj.setSizeAdjustPolicy(QComboBox.AdjustToMinimumContentsLengthWithIcon)
                obj.setMinimumContentsLength(8)
            return False
        if t is _EV_WHEEL or t is _EV_KEY:
            if ev.modifiers() & Qt.ControlModifier:
                return self.zoom is not None and self.zoom.handle(t, ev)
            if t is _EV_WHEEL and isinstance(obj, (QAbstractSlider, QAbstractSpinBox, QComboBox)) \
                    and not isinstance(obj, QScrollBar):
                # the wheel never changes a slider / box by accident: it scrolls the page instead (values: drag, click or arrow keys)
                sa = obj.parentWidget()
                while sa is not None and not isinstance(sa, QScrollArea):
                    sa = sa.parentWidget()
                if sa is None:
                    return False
                bar = sa.verticalScrollBar()
                bar.setValue(bar.value() - round(ev.angleDelta().y() / 120 * bar.singleStep() * 3))
                return True
            return False
        if (t is _EV_FIN or t is _EV_FOUT) and isinstance(obj, (QPushButton, QComboBox)):
            on = t is _EV_FIN and ev.reason() in (Qt.TabFocusReason, Qt.BacktabFocusReason)
            if bool(obj.property("kbd")) != on:
                obj.setProperty("kbd", on); obj.style().unpolish(obj); obj.style().polish(obj)
        return False


class Responsive(QObject):
    """Watches one scroll area + page and re-flows the page when the viewport width changes or content changes."""

    def __init__(self, scroll, page):
        super().__init__(scroll)
        self.scroll, self.page = scroll, page
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(40)
        self._timer.timeout.connect(self.run)
        self._busy, self.stale = False, True
        scroll.viewport().installEventFilter(self)
        page.installEventFilter(self)

    def eventFilter(self, obj, ev):
        if not self._busy:
            t = ev.type()
            if t is _EV_LAYOUT or t is _EV_RESIZE or t is _EV_SHOW:
                if self.page.isVisible():
                    self._timer.start()
                else:
                    self.stale = True            # a page nobody sees is laid out when it is opened
        return False

    def run(self):
        self._busy, self.stale = True, False
        try:
            reflow(self.page, self.scroll.viewport().width())
            # the re-flow itself queues a layout request; deliver it now (ignored while busy) so it does not
            # trigger the next re-flow, which would loop forever at 20 runs a second
            QCoreApplication.sendPostedEvents(self.page, QEvent.LayoutRequest)
            QCoreApplication.sendPostedEvents(self.scroll.viewport(), QEvent.LayoutRequest)
        finally:
            self._busy = False


def responsive_install(app):
    app._kheta_wrap = _Wrap(app)
    app.installEventFilter(app._kheta_wrap)


def attach(scroll, page):
    scroll._kheta_responsive = Responsive(scroll, page)      # laid out when the page is opened (MainWindow._go)


# ==============================================================================
# app.py
# ==============================================================================
import copy
import json
import sys
import traceback

from PySide6.QtCore import QObject, QPointF, QRectF, QRunnable, QSize, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QConicalGradient, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QColorDialog, QComboBox, QFrame, QGridLayout,
                               QDialog, QHBoxLayout, QInputDialog, QLabel, QLineEdit, QMainWindow, QMenu, QPushButton,
                               QScrollArea, QSlider, QStackedWidget, QVBoxLayout, QWidget, QMessageBox)


ACCENT = "#4c9ffe"          # the blue of the logo: selection, sliders and the one number that matters
PRESET_COLORS = ["#ff0000", "#ff7a00", "#ffd400", "#00ff66", "#00e5ff", "#0050ff", "#8b5cff", "#ff00cc", "#ffffff"]


def headset_mod():
    """pycaw/comtypes are imported lazily: they are the slowest imports and only needed for audio."""
    return _ns_headset


FONT = UI_FONT_STACK
STYLE = f"""
* {{ font-family: {FONT}; color: #ededed; }}
QMainWindow, #root {{ background: #141415; }}
#sidebar {{ background: #0f0f10; border-right: 1px solid #262628; }}
#brand {{ font-size: 16px; font-weight: 600; }}
#brandSub {{ color: #85858b; font-size: 12px; }}
QPushButton#nav {{ text-align: left; padding: 8px 12px; border: none; border-radius: 8px;
    background: transparent; font-size: 14px; color: #a1a1a6; }}
QPushButton#nav:hover {{ background: #1c1c1e; color: #ededed; }}
QPushButton#nav:checked {{ background: #232325; color: #ededed; }}
#pageTitle {{ font-size: 28px; font-weight: 600; }}
#pageSub {{ color: #a1a1a6; font-size: 13px; }}
#pill {{ font-size: 12px; }}
#card {{ background: #19191b; border: 1px solid #29292b; border-radius: 12px; }}
#tile {{ background: #1e1e20; border: 1px solid #29292b; border-radius: 8px; }}
#cardTitle {{ font-size: 14px; font-weight: 600; color: #ededed; }}
#hint {{ color: #85858b; font-size: 12px; }}
QPushButton#chip {{ background: #232325; border: 1px solid #323235; border-radius: 8px; padding: 8px 12px;
    min-height: 18px; font-size: 13px; color: #ededed; }}
QPushButton#chip:hover {{ border-color: #55555a; }}
QPushButton#chip:checked {{ background: #16283d; border-color: {ACCENT}; }}
QPushButton#primary {{ background: #ededed; border: 1px solid #ededed; border-radius: 8px; padding: 8px 20px;
    font-size: 13px; font-weight: 600; color: #141415; }}
QPushButton#primary:hover {{ background: #d4d4d8; border-color: #d4d4d8; }}
QPushButton#primary:pressed {{ background: #c4c4c8; border-color: #c4c4c8; }}
QPushButton#primary:disabled {{ background: #232325; border-color: #323235; color: #85858b; }}
QPushButton#ghost {{ background: transparent; border: 1px solid #343437; border-radius: 8px; padding: 8px 16px;
    font-size: 13px; color: #ededed; }}
QPushButton#ghost:hover {{ background: #232325; border-color: #55555a; }}
QPushButton#ghost:pressed {{ background: #1c1c1e; }}
QPushButton#ghost:disabled {{ color: #85858b; border-color: #29292b; }}
QPushButton[kbd="true"], QComboBox[kbd="true"], QPushButton#nav[kbd="true"] {{ border: 1px solid {ACCENT}; }}
QCheckBox::indicator:focus {{ border-color: {ACCENT}; }}
QSlider::groove:horizontal {{ height: 4px; background: #2a2a2c; border-radius: 2px; }}
QSlider::sub-page:horizontal {{ background: {ACCENT}; border-radius: 2px; }}
QSlider::sub-page:horizontal:disabled, QSlider::add-page:vertical:disabled {{ background: #55555a; }}
QSlider::handle:horizontal {{ width: 14px; height: 14px; margin: -6px 0; border-radius: 8px; background: white;
    border: 1px solid #55555a; }}
QSlider::groove:vertical {{ width: 4px; background: #2a2a2c; border-radius: 2px; }}
QSlider::add-page:vertical {{ background: {ACCENT}; border-radius: 2px; }}
QSlider::sub-page:vertical {{ background: #2a2a2c; border-radius: 2px; }}
QSlider::handle:vertical {{ width: 14px; height: 14px; margin: 0 -6px; border-radius: 8px; background: white;
    border: 1px solid #55555a; }}
QComboBox {{ background: #232325; border: 1px solid #323235; border-radius: 8px; padding: 6px 12px; }}
QComboBox:hover {{ border-color: #55555a; }}
QComboBox::drop-down {{ border: none; width: 28px; }}
QComboBox::down-arrow {{ image: url("@down@"); width: 12px; height: 12px; }}
QComboBox QAbstractItemView {{ background: #232325; selection-background-color: #3f3f43; selection-color: #ededed;
    border: 1px solid #323235; }}
QAbstractSpinBox {{ background: #232325; border: 1px solid #323235; border-radius: 8px; padding: 4px 24px 4px 8px; }}
QAbstractSpinBox:hover {{ border-color: #55555a; }}
QAbstractSpinBox:focus {{ border-color: {ACCENT}; }}
QAbstractSpinBox::up-button {{ subcontrol-origin: border; subcontrol-position: top right; width: 24px; border: none; }}
QAbstractSpinBox::down-button {{ subcontrol-origin: border; subcontrol-position: bottom right; width: 24px; border: none; }}
QAbstractSpinBox::up-arrow {{ image: url("@up@"); width: 10px; height: 10px; }}
QAbstractSpinBox::down-arrow {{ image: url("@down@"); width: 10px; height: 10px; }}
QCheckBox {{ spacing: 8px; }}
QCheckBox::indicator {{ width: 16px; height: 16px; border-radius: 4px; border: 1px solid #55555a; background: #232325; }}
QCheckBox::indicator:checked {{ background: {ACCENT}; border-color: {ACCENT}; image: url("@tick@"); }}
QTableWidget {{ background: #19191b; border: 1px solid #29292b; border-radius: 8px; gridline-color: #29292b;
    selection-background-color: #3f3f43; selection-color: #ededed; }}
QHeaderView {{ background: transparent; }}
QHeaderView::section {{ background: #1e1e20; color: #a1a1a6; border: none; border-bottom: 1px solid #29292b; padding: 6px 4px; }}
QMenu {{ background: #232325; border: 1px solid #323235; padding: 4px; }}
QMenu::item {{ padding: 6px 20px; border-radius: 4px; }}
QMenu::item:selected {{ background: #3f3f43; }}
QToolTip {{ background: #232325; color: #ededed; border: 1px solid #323235; }}
#statusBar {{ background: #0f0f10; border-top: 1px solid #262628; }}
QDialog {{ background: #19191b; }}
QLineEdit {{ background: #232325; border: 1px solid #323235; border-radius: 8px; padding: 6px 12px; }}
QLineEdit:disabled {{ color: #5c5c61; }}
QLineEdit:focus {{ border-color: {ACCENT}; }}
#row {{ background: #1e1e20; border: 1px solid #29292b; border-radius: 8px; }}
QScrollArea, QScrollArea > QWidget > QWidget {{ background: #141415; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 4px 2px; }}
QScrollBar::handle:vertical {{ background: #38383b; border-radius: 3px; min-height: 40px; }}
QScrollBar::handle:vertical:hover {{ background: #55555a; }}
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page {{ height: 0; background: none; }}
"""


# --------------------------------------------------------------------------- helpers
class _Signals(QObject):
    """Kept alive until its answer has arrived in the window's thread. Without this the finished job took it along, and an
    answer meant for a plain function or lambda was lost (one failed reading then stopped the measuring for good)."""
    done = Signal(object)
    failed = Signal(str)
    alive = set()

    def over(self, *_a):
        self.alive.discard(self)


class Job(QRunnable):
    def __init__(self, fn, *args, **kw):
        super().__init__()
        self.fn, self.args, self.kw = fn, args, kw
        self.signals = _Signals()

    def run(self):
        s = self.signals
        try:
            s.alive.add(s); s.done.connect(s.over); s.failed.connect(s.over)  # connected last: it is told after everybody else
        except RuntimeError:        # the program is closing: nobody waits for the answer any more
            s.alive.discard(s)
            return
        try:
            res = self.fn(*self.args, **self.kw)
        except Exception as e:  # noqa: BLE001 - surface every device error in the UI
            traceback.print_exc()
            try:
                self.signals.failed.emit("Az eszköz nem válaszol: ellenőrizd, hogy be van-e kapcsolva, és ugyanazon a hálózaton van-e."
                                         if isinstance(e, TimeoutError) else str(e) or type(e).__name__)
            except RuntimeError:  # window already closed
                pass
            return
        try:
            self.signals.done.emit(res)
        except RuntimeError:  # window already closed while the job was running
            pass


def card(title=None):
    f = QFrame(); f.setObjectName("card")
    lay = QVBoxLayout(f); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
    if title:
        t = QLabel(title); t.setObjectName("cardTitle"); lay.addWidget(t)
    return f, lay


def labeled_slider(text, lo, hi, value, suffix="", label=96):
    row = QHBoxLayout(); row.setContentsMargins(0, 0, 0, 0)
    lab = QLabel(text); lab.setFixedWidth(label)
    s = QSlider(Qt.Horizontal); s.setRange(lo, hi); s.setValue(value)
    val = QLabel(f"{value}{suffix}"); val.setFixedWidth(44); val.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
    s.valueChanged.connect(lambda v: val.setText(f"{v}{suffix}"))
    row.addWidget(lab); row.addWidget(s, 1); row.addWidget(val)
    return row, s


def chip_grid(names, columns, checked):
    grid = QGridLayout(); grid.setSpacing(8)
    group = QButtonGroup(); group.setExclusive(True)
    for i, name in enumerate(names):
        b = QPushButton(name); b.setObjectName("chip"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
        group.addButton(b, i); grid.addWidget(b, i // columns, i % columns)
    group.button(checked).setChecked(True)
    return grid, group


def paint_color(p, rect, color):
    if color == "multi":
        g = QConicalGradient(rect.center(), 0)
        for i, c in enumerate(["#ff0000", "#ffff00", "#00ff00", "#00ffff", "#0000ff", "#ff00ff", "#ff0000"]):
            g.setColorAt(i / 6, _QC(c))
        p.setBrush(g)
    else:
        p.setBrush(_QC(color))
    p.drawEllipse(rect)


def palette_row(size, fn, colors=None):
    """The ready-made colours in one row that never breaks up in a narrow window."""
    row = QHBoxLayout(); row.setObjectName("fixed"); row.setSpacing(8)
    for col in colors or PRESET_COLORS:
        s = Swatch(col, size, pickable=False); s.clicked.connect(lambda _=False, c=col: fn(c)); row.addWidget(s)
    return row


class Swatch(QPushButton):
    """Round colour button; click opens a colour picker unless fixed."""
    changed = Signal(str)

    def __init__(self, color, size=30, pickable=True, checkable=False):
        super().__init__()
        self.color = color
        self.setFixedSize(size, size)
        self.setCheckable(checkable)
        self.setCursor(Qt.PointingHandCursor)
        if pickable:
            self.clicked.connect(self._pick)
            self.setToolTip("Egyéni szín választása")

    def _pick(self):
        c = QColorDialog.getColor(_QC(self.color), self, "Szín kiválasztása")
        if c.isValid():
            self.set_color(c.name())
            self.changed.emit(self.color)

    def set_color(self, color):
        self.color = color
        self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(3, 3, -3, -3)
        p.setPen(QPen(_QC("#3f3f43"), 1))
        paint_color(p, r, self.color)
        if self.isChecked() or self.underMouse():
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(_QC("white") if self.isChecked() else _QC("#85858b"), 2))
            p.drawEllipse(QRectF(self.rect()).adjusted(1, 1, -1, -1))


class LevelMeter(QWidget):
    """Horizontal microphone level bar with a short peak-decay."""

    def __init__(self):
        super().__init__()
        self.level = 0.0
        self.setFixedHeight(12)
        self.setAttribute(Qt.WA_OpaquePaintEvent)  # paints its card background itself: no repaint of the page beneath

    def set_level(self, v):
        v = max(0.0, min(1.0, v ** 0.5))  # perceptual scale
        new = v if v > self.level else self.level * 0.85
        if abs(new - self.level) > 0.004 or (new <= 0.01 < self.level):
            self.level = new; self.update()
        else:
            self.level = new

    def paintEvent(self, _):
        p = QPainter(self); p.fillRect(self.rect(), _QC("#19191b")); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(0, 2, 0, -2)
        p.setPen(Qt.NoPen); p.setBrush(_QC("#2a2a2c")); p.drawRoundedRect(r, 4, 4)
        if self.level > 0.01:
            p.setBrush(_QC(ACCENT if self.level < 0.8 else "#e5b454" if self.level < 0.95 else "#f2777a")); p.drawRoundedRect(QRectF(r.left(), r.top(), r.width() * self.level, r.height()), 4, 4)


class ComboCard(QPushButton):
    """Clickable combo tile with a small animated desk (keyboard, mouse, headset) in the combo's lighting."""
    hovered = Signal(object)

    def __init__(self, combo, light_fn, custom=False):
        super().__init__()
        self.combo, self.custom, self.light_fn = combo, custom, light_fn
        self.t = 0.0; self._on = False
        self.setFixedHeight(128); self.setMinimumWidth(170)
        self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("Kattints az alkalmazáshoz" + (" · jobb klikk: törlés" if custom else ""))

    def showEvent(self, e):
        super().showEvent(e)
        if not self._on:
            self._on = True; clock().add(); clock().tick.connect(self._tick)

    def hideEvent(self, e):
        super().hideEvent(e)
        if self._on:
            self._on = False; clock().tick.disconnect(self._tick); clock().remove()

    def _tick(self, t):
        self._n = getattr(self, "_n", 0) + 1
        win = self.window()
        # the tile under the mouse animates at 10 fps, the others at 4 fps, all at 2 fps while another program is in front
        if self._n % ((2 if self.underMouse() else 5) if win.isActiveWindow() else 10) == 0 and not win.isMinimized():
            self.t = t; self.update()

    def enterEvent(self, e):
        super().enterEvent(e); self.hovered.emit(self.combo)

    def leaveEvent(self, e):
        super().leaveEvent(e); self.hovered.emit(None)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        hover = self.underMouse()
        p.setPen(QPen(_QC("#55555a" if hover else "#29292b"), 1))
        p.setBrush(_QC("#232325" if hover else "#1e1e20"))
        p.drawRoundedRect(r, 8, 8)
        p.save()
        clip = QPainterPath(); clip.addRoundedRect(r.adjusted(1, 1, -1, -1), 7, 7); p.setClipPath(clip)
        paint_desk(p, QRectF(r.left() + 8, r.top() + 6, r.width() - 16, r.height() - 38),
                           self.combo["keyboard"], self.combo["mouse"], self.t, self.light_fn(), detail=False)
        p.restore()
        p.setPen(_QC("#ededed")); f = QFont(UI_FONT, 10); f.setWeight(QFont.DemiBold); p.setFont(f)
        p.drawText(QRectF(r.left() + 12, r.bottom() - 30, r.width() - 20, 24), Qt.AlignLeft | Qt.AlignVCenter,
                   self.combo["name"])
        if self.custom:
            p.setPen(_QC("#85858b")); f.setWeight(QFont.Normal); f.setPointSize(9); p.setFont(f)
            p.drawText(QRectF(r.right() - 60, r.bottom() - 30, 50, 24), Qt.AlignRight | Qt.AlignVCenter, "saját")


def preview_card(widget, title="Élő előnézet"):
    c, l = card(title)
    l.addWidget(widget, 1)
    return c


def set_card_title(c, text):
    t = c.findChild(QLabel, "cardTitle")
    if t:
        t.setText(text)


def audio_short(name):
    """'Hangszórók (Trust GXT Headset)' -> 'Trust GXT Headset' (the device name Windows scanned)."""
    if name and name.endswith(")") and "(" in name:
        return name[name.rfind("(") + 1:-1]
    return name


class Page(QWidget):
    def __init__(self, win, icon, title, sub):
        super().__init__()
        self.win = win
        self.outer = QVBoxLayout(self); self.outer.setContentsMargins(36, 28, 36, 20); self.outer.setSpacing(16)
        head = QHBoxLayout(); head.setSpacing(16)
        ic = QLabel(); ic.setPixmap(nav_icon(icon, "#a1a1a6", 32).pixmap(32, 32)); head.addWidget(ic)
        tbox = QVBoxLayout(); tbox.setSpacing(0)
        t = QLabel(title); t.setObjectName("pageTitle")
        self.sub = QLabel(sub); self.sub.setObjectName("pageSub")
        tbox.addWidget(t); tbox.addWidget(self.sub); head.addLayout(tbox, 1)
        self.pill = QLabel("…"); self.pill.setObjectName("pill"); head.addWidget(self.pill, 0, Qt.AlignVCenter)
        self.head, self.page_title, self.reset_btn = head, title, None
        self.outer.addLayout(head)

    def enable_reset(self, keys, note, custom=None):
        """Add the 'Alaphelyzet' button: restores this page's settings (config keys `keys`, reset to the program's
        defaults; or `custom()` when the page restores something else, e.g. the monitor's original values)."""
        b = QPushButton(); b.setObjectName("ghost"); glyph_text(b, "↺  Alaphelyzet"); b.setCursor(Qt.PointingHandCursor)
        b.setToolTip("Visszaállítja az oldal beállításait az eredetire")
        b.setMinimumWidth(b.fontMetrics().horizontalAdvance(b.text()) + 44)
        b.clicked.connect(lambda: self._ask_reset(keys, note, custom))
        self.head.addWidget(b, 0, Qt.AlignVCenter); self.reset_btn = b

    def _ask_reset(self, keys, note, custom):
        tail = ""
        r = QMessageBox.question(self, "Alaphelyzet", f"Visszaállítod a(z) „{self.page_title}” oldal beállításait az eredetire?\n\n{note}{tail}",
                                 QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if r != QMessageBox.Yes:
            return
        if custom:
            custom(); return
        for k in keys:
            if k in settings_DEFAULTS:
                self.win.cfg[k] = json.loads(json.dumps(settings_DEFAULTS[k]))
            else:
                self.win.cfg.pop(k, None)
        settings_save(self.win.cfg)
        self.win.reload_ui()

    PILLS = {"full": ("● Teljes támogatás", "color:#4cc38a;"),
             "openrgb": ("● Teljes támogatás (OpenRGB)", "color:#4cc38a;"),
             "extended": ("● Bővített támogatás", "color:#4cc38a;"),
             "basic": ("● Alap támogatás", "color:#e5b454;"),
             "empty": ("○ Nincs vezérelhető eszköz", "color:#85858b;"),
             None: ("○ Nincs csatlakoztatva", "color:#85858b;")}

    def set_present(self, state):
        if state is True:
            state = "full"
        text, style = self.PILLS[state or None]
        self.pill.setText(text); self.pill.setStyleSheet(style)

    def run(self, fn, *a, **kw):
        self.win.run(fn, *a, **kw)


def box(*widgets):
    """Plain container stacking widgets/layouts vertically (used to show/hide a group of cards)."""
    w = QWidget(); lay = QVBoxLayout(w); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(16)
    for x in widgets:
        (lay.addLayout if isinstance(x, QHBoxLayout) else lay.addWidget)(x)
    return w, lay


def gear_slot(outer):
    """Place of the cards of the devices with extended support; takes no room while it is empty."""
    w = QWidget(); lay = QVBoxLayout(w); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(16); w.hide(); outer.addWidget(w)
    return w


def unsupported_card(win, what):
    c, l = card("Világítás")
    lab = QLabel(); lab.setObjectName("hint"); lab.setWordWrap(True); l.addWidget(lab)
    b = QPushButton("Eszköz hozzáadása kézzel"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
    b.clicked.connect(lambda: win.go_devices())
    r = QHBoxLayout(); r.addWidget(b); r.addStretch(1); l.addLayout(r)
    c.label = lab
    c.what = what
    return c


def openrgb_running():
    return last_running


def set_unsupported_text(c, dev, rgb=False, gear=None):
    if dev is None:
        c.label.setText(f"Nem találtam {c.what}. Csatlakoztasd, és a Kheta Tool automatikusan felismeri.")
    elif rgb:
        c.label.setText(f"A(z) „{dev.title}” világítását az OpenRGB vezérli: lent állíthatod (effektek, színek és ha az "
                        "eszköz tudja, billentyűnkénti / LED-enkénti színezés), alatta a rendszer beállításai.")
    elif gear:
        c.label.setText(f"A(z) „{dev.title}” saját beállításai a lenti kártyán vannak. A világítását az OpenRGB vezérelheti, ha ismeri.")
    else:
        c.label.setText(f"A(z) „{dev.title}” ({dev.key}) világítását a Kheta Tool nem ismeri, ezért ehhez csak a "
                        "a rendszer beállításai érhetők el (lent). Ha az eszközöd egy támogatott típus átnevezett "
                        "változata, az Eszközök oldalon kézzel hozzárendelheted.")


class WinCard(QFrame):
    """Card with Windows input settings (work with every keyboard/mouse). Values are re-read when shown and
    written (debounced) when changed, so they always match what Windows uses."""
    TITLE = ""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setObjectName("card")
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(20, 16, 20, 20); self.lay.setSpacing(12)
        t = QLabel(self.TITLE); t.setObjectName("cardTitle"); self.lay.addWidget(t)
        self._loading = False
        self._pending = {}
        self.note = QLabel(""); self.note.setObjectName("hint"); self.note.setWordWrap(True); self.note.hide()
        self.lay.addWidget(self.note)  # why a setting is unavailable (Linux desktops differ)
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(250)
        self._timer.timeout.connect(self._flush)

    def _later(self, fn, value):
        if not self._loading:
            self._pending[fn] = value; self._timer.start()

    def _flush(self):
        items, self._pending = self._pending, {}
        try:
            for fn, value in items.items():
                getattr(_ns_winsys, fn)(value)
            self.win.status(f"{OS_NAME}-beállítás mentve.")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)

    def showEvent(self, e):
        super().showEvent(e)
        self._loading = True
        try:
            self.load()
            self.note.hide()
        except Exception as e:  # noqa: BLE001
            if type(e).__name__ == "WinSysError":
                self.note.setText(str(e)); self.note.show()
            else:
                traceback.print_exc()
        finally:
            self._loading = False


class TypingCard(WinCard):
    TITLE = f"Gépelés ({OS_NAME})"
    DELAYS = ["250 ms", "500 ms", "750 ms", "1 s"]

    def __init__(self, win):
        super().__init__(win)
        r, self.delay = labeled_slider("Ismétlési késleltetés", 0, 3, 1, label=136); self.lay.addLayout(r)
        r, self.rate = labeled_slider("Ismétlési sebesség", 0, 31, 31, label=136); self.lay.addLayout(r)
        h = QLabel("Mennyi idő után és milyen gyorsan ismétlődik egy lenyomva tartott billentyű. "
                   "Minden billentyűzetre érvényes."); h.setObjectName("hint"); h.setWordWrap(True); self.lay.addWidget(h)
        self.delay.valueChanged.connect(lambda v: self._later("set_keyboard_delay", v))
        self.rate.valueChanged.connect(lambda v: self._later("set_keyboard_rate", v))

    def load(self):
        s = winsys_keyboard_settings()
        self.delay.setValue(s["delay"]); self.rate.setValue(s["rate"])


class PointerCard(WinCard):
    TITLE = f"Érzékenység ({OS_NAME})"

    def __init__(self, win):
        super().__init__(win)
        r, self.speed = labeled_slider("Mutató sebessége", 1, 20, 10, label=136); self.lay.addLayout(r)
        r, self.wheel = labeled_slider("Görgetés (sor)", 1, 20, 3, label=136)
        if IS_WIN:  # no such desktop setting on Linux
            self.lay.addLayout(r)
        else:
            self.wheel.hide()
        r, self.dbl = labeled_slider("Dupla kattintás ideje", 200, 900, 500, " ms", 136); self.lay.addLayout(r)
        row = QHBoxLayout()
        self.precision = QCheckBox("Mutató pontosítása (gyorsítás)"); row.addWidget(self.precision)
        self.swap = QCheckBox("Bal és jobb gomb csere"); row.addWidget(self.swap); row.addStretch(1)
        self.lay.addLayout(row)
        h = QLabel(f"A DPI-től függetlenül, minden egérre érvényes {OS_NAME}-beállítások."); h.setObjectName("hint")
        self.lay.addWidget(h)
        self.speed.valueChanged.connect(lambda v: self._later("set_mouse_speed", v))
        self.wheel.valueChanged.connect(lambda v: self._later("set_wheel_lines", v))
        self.dbl.valueChanged.connect(lambda v: self._later("set_double_click", v))
        self.precision.toggled.connect(lambda v: self._later("set_precision", v))
        self.swap.toggled.connect(lambda v: self._later("set_swap_buttons", v))

    def load(self):
        s = winsys_mouse_settings()
        self.speed.setValue(s["speed"]); self.dbl.setValue(s["double_click"])
        if s["wheel"] is not None:
            self.wheel.setValue(min(20, s["wheel"]))
        self.precision.setChecked(s["precision"]); self.swap.setChecked(s["swap"])


# --------------------------------------------------------------------------- keyboard
class KeyboardPage(Page):
    def __init__(self, win):
        super().__init__(win, "keyboard", "Billentyűzet", "Keresés…")
        c1, l1 = card("Effekt")
        grid, self.effects = chip_grid(EFFECTS, 4, 0)
        self.effects.setParent(self)
        self.effects.idToggled.connect(lambda *_: self._sync())
        l1.addLayout(grid)

        c2, l2 = card("Beállítások")
        r, self.brightness = labeled_slider("Fényerő", 0, LEVEL_MAX, 4); l2.addLayout(r)
        r, self.speed = labeled_slider("Sebesség", 0, LEVEL_MAX, 2); l2.addLayout(r)

        c3, l3 = card("Szín")
        pal = QHBoxLayout(); pal.setSpacing(8); pal.setContentsMargins(0, 0, 0, 0); pal.setObjectName("fixed")
        self.palette = QButtonGroup(self)
        for i, col in enumerate(PALETTE + ["multi"]):
            s = Swatch(col, 34, pickable=False, checkable=True)
            s.setToolTip("Többszínű" if col == "multi" else col)
            self.palette.addButton(s, i); pal.addWidget(s)
        pal.addStretch(1)
        self.pal_box = QWidget(); self.pal_box.setLayout(pal)
        self.custom_row = QWidget(); cr = QHBoxLayout(self.custom_row); cr.setContentsMargins(0, 0, 0, 0)
        cr.addWidget(QLabel("Egyéni szín")); self.rgb = Swatch("#8b5cff", 38); cr.addWidget(self.rgb); cr.addStretch(1)
        self.color_hint = QLabel(); self.color_hint.setObjectName("hint")
        l3.addWidget(self.pal_box); l3.addWidget(self.custom_row); l3.addWidget(self.color_hint)
        l2.addStretch(1); l3.addStretch(1)          # the two titles stay on one line

        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(c2, 1); row.addWidget(c3, 1)
        self.view = KeyboardView(self.config); self.view.setMinimumHeight(200)
        btns = QHBoxLayout(); btns.addStretch(1)
        b = QPushButton("Alkalmazás"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply); btns.addWidget(b)
        self.pcard = preview_card(self.view, "Élő előnézet")
        self.light_box, _ = box(self.pcard, c1, row, btns)
        self.unsupported = unsupported_card(win, "billentyűzetet")
        self.typing = TypingCard(win)
        self.outer.addWidget(self.light_box); self.outer.addWidget(self.unsupported)
        self.gear_slot = gear_slot(self.outer); self.outer.addWidget(self.typing)
        self.outer.addStretch(1)
        self.load(win.cfg["keyboard"])
        self.set_device(None, searching=True)

    def set_device(self, dev, searching=False):
        """Show full lighting control for a supported keyboard, otherwise only the Windows settings."""
        ok = bool(dev and dev.driver)
        self.light_box.setVisible(ok)
        self.unsupported.setVisible(not ok and not searching)
        set_unsupported_text(self.unsupported, dev, self.win.has_rgb(dev), self.win.gear_for(dev))
        self.sub.setText("Keresés…" if searching else
                         f"{dev.title}{' · ' + dev.maker if dev.maker else ''} · {dev.key}" if dev else "Nincs csatlakoztatva")
        ctrl = None if ok else self.win.rgb_ctrl_for(dev)
        if getattr(self, "orgb", None):
            self.orgb.set_controller(ctrl)
        self.set_present(None if not dev else "full" if ok else "openrgb" if ctrl else "extended" if self.win.gear_for(dev) else "basic")
        if dev:
            set_card_title(self.pcard, f"Élő előnézet · így világít: {dev.title}")

    def load(self, c):
        self.effects.button(c["effect"]).setChecked(True)
        self.brightness.setValue(c["brightness"]); self.speed.setValue(c["speed"])
        self.palette.button(c["color_index"]).setChecked(True)
        self.rgb.set_color(c["rgb"])
        self._sync()

    def _sync(self):
        e = self.effects.checkedId()
        steady = e == STEADY
        self.custom_row.setVisible(steady)
        self.pal_box.setVisible(not steady and e in PALETTE_EFFECTS)
        self.color_hint.setText("" if steady or e in PALETTE_EFFECTS else "Ez az effekt saját színeket használ.")

    def config(self):
        return {"effect": self.effects.checkedId(), "brightness": self.brightness.value(), "speed": self.speed.value(),
                "color_index": self.palette.checkedId(), "rgb": self.rgb.color}

    def apply(self):
        c = self.config()
        self.win.cfg["keyboard"] = c; settings_save(self.win.cfg)
        self.run(apply_keyboard, c, ok="Billentyűzet beállítva.", coalesce="kb")


def apply_keyboard(c, if_changed=False):
    rgb = _QC(c["rgb"])
    return apply_effect(c["effect"], c["brightness"], c["speed"], c["color_index"], (rgb.red(), rgb.green(), rgb.blue()), if_changed)


def apply_mouse(c):
    apply_lighting(c["mode"], c["speed"], c["brightness"], c["direction"], c["color"])


# --------------------------------------------------------------------------- mouse
class MousePage(Page):
    def __init__(self, win):
        super().__init__(win, "mouse", "Egér", "Keresés…")
        self._loading = False
        c1, l1 = card("Világítási mód")
        grid, self.modes = chip_grid([m[1] for m in MODES], 4, 0)
        self.modes.setParent(self)
        self.modes.idToggled.connect(lambda *_: self._sync())
        l1.addLayout(grid)
        r, self.speed = labeled_slider("Sebesség", 0, SPEED_MAX, 2); self.speed_w = QWidget(); self.speed_w.setLayout(r)
        r, self.bri = labeled_slider("Fényerő", 0, BRIGHTNESS_MAX, 7); self.bri_w = QWidget(); self.bri_w.setLayout(r)
        self.dir = QCheckBox("Fordított irány")
        for w in (self.speed_w, self.bri_w, self.dir):
            l1.addWidget(w)
        l1.addStretch(1)

        cc, lc = card("Szín")
        crow = QHBoxLayout(); crow.setSpacing(12)
        self.color = Swatch("#8b5cff", 46)
        crow.addWidget(self.color)
        sep = QFrame(); sep.setFixedWidth(1); sep.setStyleSheet("background:#323235;"); crow.addWidget(sep)
        crow.addLayout(palette_row(30, self._set_color))
        crow.addStretch(1)
        lc.addLayout(crow)
        self.color_hint = QLabel(); self.color_hint.setObjectName("hint"); lc.addWidget(self.color_hint)
        self.color.changed.connect(lambda _: self._preview())
        r, self.pure = labeled_slider("Színtisztítás", 0, PURE_MAX, 0); lc.addLayout(r)
        ph = QLabel("Ha az egéren a narancs sárgának, a zöld türkiznek vagy a lila fehérnek látszik, húzd feljebb, amíg jó nem lesz. "
                    "0 = nincs javítás.")
        ph.setObjectName("hint"); ph.setWordWrap(True); lc.addWidget(ph)

        c2, l2 = card("DPI szintek")
        hint = QLabel("A kijelölt szint az aktív. A DPI gombbal az egéren ezek között lépkedsz.")
        hint.setObjectName("hint"); l2.addWidget(hint)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(12)
        self.level_dpi = []
        self.active = QButtonGroup(self)
        for i in range(LEVELS):
            col = QVBoxLayout(); col.setSpacing(8)
            lab = QLabel(f"{i + 1}. szint"); lab.setObjectName("hint")
            cb = QComboBox(); cb.addItems([str(v) for v in DPI_VALUES]); cb.setCurrentText("1600")
            rb = QCheckBox("aktív"); rb.setObjectName("hint")
            self.active.addButton(rb, i)
            for w in (lab, cb, rb):
                col.addWidget(w)
            self.level_dpi.append(cb)
            g.addLayout(col, 0, i)
        self.active.button(0).setChecked(True)
        l2.addLayout(g)

        # live preview: lighting changes are sent automatically (debounced); they live in the mouse's RAM
        self._debounce = QTimer(self); self._debounce.setSingleShot(True); self._debounce.setInterval(150)
        self._debounce.timeout.connect(self.apply)
        self.modes.idToggled.connect(lambda _i, on: on and self._preview())
        for s in (self.speed, self.bri):
            s.valueChanged.connect(lambda *_: self._preview())
        self.dir.toggled.connect(lambda *_: self._preview())
        self.pure.valueChanged.connect(self._set_pure)

        self.view = MouseView(self.config); self.view.setFixedWidth(190)
        top = QHBoxLayout(); top.setSpacing(16)
        self.pcard = preview_card(self.view, "Élő előnézet")
        top.addWidget(self.pcard); top.addWidget(c1, 1)
        btns = QHBoxLayout()
        for text, fn in (("DPI beolvasása", self.read), ("DPI mentése az egérbe", self.save_dpi)):
            b = QPushButton(text); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor); b.clicked.connect(fn)
            btns.addWidget(b)
        btns.addStretch(1)
        b = QPushButton("Világítás alkalmazása"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply); btns.addWidget(b)
        self.light_box, _ = box(top, cc, c2, btns)
        self.unsupported = unsupported_card(win, "egeret")
        self.pointer = PointerCard(win)
        self.outer.addWidget(self.light_box); self.outer.addWidget(self.unsupported)
        self.gear_slot = gear_slot(self.outer); self.outer.addWidget(self.pointer)
        self.outer.addStretch(1)
        self.load(win.cfg["mouse"])
        self.dev = None
        self.set_device(None, searching=True)

    def set_device(self, dev, searching=False):
        ok = bool(dev and dev.driver)
        self.dev = dev
        self.light_box.setVisible(ok)
        self.unsupported.setVisible(not ok and not searching)
        set_unsupported_text(self.unsupported, dev, self.win.has_rgb(dev), self.win.gear_for(dev))
        self.sub.setText("Keresés…" if searching else
                         f"{dev.title}{' · ' + dev.maker if dev.maker else ''} · {dev.key}" if dev else "Nincs csatlakoztatva")
        ctrl = None if ok else self.win.rgb_ctrl_for(dev)
        if getattr(self, "orgb", None):
            self.orgb.set_controller(ctrl)
        self.set_present(None if not dev else "full" if ok else "openrgb" if ctrl else "extended" if self.win.gear_for(dev) else "basic")
        if dev:
            set_card_title(self.pcard, f"Élő előnézet · {dev.title}")
            self._sync()

    def load(self, c):
        self._loading = True
        try:
            self.modes.button(MODE_IDS.index(c["mode"])).setChecked(True)
            self.speed.setValue(c["speed"]); self.bri.setValue(c["brightness"])
            self.dir.setChecked(bool(c["direction"])); self.color.set_color(c["color"])
            v = self.win.cfg.get("mouse_pure", 0)
            self.pure.setValue(v if isinstance(v, int) else 0); mouse_pure["level"] = self.pure.value()
            self._sync()
        finally:
            self._loading = False

    def _sync(self):
        m = MODES[self.modes.checkedId()]
        self.speed_w.setVisible(m[4]); self.bri_w.setVisible(m[5]); self.dir.setVisible(m[6])
        self.color.setEnabled(m[3])
        self.color_hint.setText("Az egér minden fényzónája (alsó csík, görgő, logó) egyszerre kapja meg a színt." if m[3]
                                else "Ez a mód saját színeket használ, a választott szín nem hat rá.")

    def _set_color(self, c):
        self.color.set_color(c)
        self._preview()

    def _set_pure(self, v):
        mouse_pure["level"] = v
        if not self._loading:
            self.win.cfg["mouse_pure"] = v              # belongs to the mouse, not to a colour or a combo
            self._preview()

    def _preview(self):
        if not self._loading:
            self._debounce.start()

    def config(self):
        return {"mode": MODE_IDS[self.modes.checkedId()], "speed": self.speed.value(), "brightness": self.bri.value(),
                "direction": int(self.dir.isChecked()), "color": self.color.color}

    def apply(self):
        c = self.config(); self.win.cfg["mouse"] = c; settings_save(self.win.cfg)
        self.run(apply_mouse, c, ok="Egér világítás beállítva.", coalesce="mouse")

    def read(self):
        def show(res):
            values, active, _mask = res
            for cb, v in zip(self.level_dpi, values):
                cb.setCurrentText(str(v))
            self.active.button(active).setChecked(True)
        self.run(read_dpi, ok="DPI beolvasva az egérből.", done=show)

    def save_dpi(self):
        values = [int(cb.currentText()) for cb in self.level_dpi]
        c = self.config()

        def job():
            saved = write_dpi(values, self.active.checkedId())
            apply_mouse(c)  # reload clears RAM lighting -> send it again
            return saved
        self.run(job, ok="DPI elmentve az egérbe.")


# --------------------------------------------------------------------------- headset
class HeadsetPage(Page):
    def __init__(self, win):
        super().__init__(win, "headset", "Fejhallgató", "Keresés…")
        self._loading = False
        c1, l1 = card("Hang")
        r, self.spk = labeled_slider("Hangerő", 0, 100, 50, "%"); l1.addLayout(r)
        self.spk_mute = QCheckBox("Némítás"); l1.addWidget(self.spk_mute)
        c2, l2 = card("Mikrofon")
        mr = QHBoxLayout(); ml = QLabel("Jelszint"); ml.setFixedWidth(96); mr.addWidget(ml)
        self.meter = LevelMeter(); mr.addWidget(self.meter, 1); l2.addLayout(mr)
        r, self.mic_vol = labeled_slider("Érzékenység", 0, 100, 100, "%"); l2.addLayout(r)
        mm = QHBoxLayout()
        self.mic_mute = QCheckBox("Mikrofon némítása"); mm.addWidget(self.mic_mute)
        self.hard = QCheckBox("Erős némítás"); mm.addWidget(self.hard); mm.addStretch(1)
        self.hard.setToolTip(f"Némításkor letiltja a mikrofont a(z) {OS_NAME} rendszerben. Olyan fejhallgatókhoz kell, "
                             f"amelyek figyelmen kívül hagyják a rendszer némítását. Az ismert ilyen típusoknál magától "
                             f"bekapcsol.")
        l2.addLayout(mm)
        mh = QLabel("Az erős némítás kikapcsolja a mikrofont a rendszerben, így a Discord és a játékok biztosan nem "
                    "hallanak. A jelszint méréséhez az oldal megnyitja a mikrofont (nem rögzít semmit), ezért közben a "
                    "rendszer használatban lévőnek jelzi.")
        mh.setObjectName("hint"); mh.setWordWrap(True); l2.addWidget(mh)

        # live picture of the headset: light colour, sound waves from the ear cups and the microphone
        self._mic_lvl = self._spk_lvl = 0.0
        self.view = HeadsetView(self._view_state)
        pc, pl = card("Élő előnézet")
        self.pcard = pc
        pl.addWidget(self.view, 1)
        lr = QHBoxLayout(); ll = QLabel("Fény színe a képen"); ll.setObjectName("hint"); lr.addWidget(ll); lr.addStretch(1)
        self.light = Swatch(win.cfg["headset"]["light"], 26)
        self.light.setToolTip("Állítsd arra a színre, amilyennel a fejhallgatód világít (csak a képhez)")
        self.light.changed.connect(self._light_changed); lr.addWidget(self.light)
        multi = Swatch("multi", 26, pickable=False); multi.setToolTip("Színváltó")
        multi.clicked.connect(lambda: (self.light.set_color("multi"), self._light_changed("multi"))); lr.addWidget(multi)
        pl.addLayout(lr); pc.setMaximumWidth(300); pc.setMinimumWidth(1)
        right = QVBoxLayout(); right.setSpacing(16); right.addWidget(c1); right.addWidget(c2)
        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(pc); row.addLayout(right, 1)
        self.outer.addLayout(row); self.gear_slot = gear_slot(self.outer)

        c3, l3 = card("Hangeszközök")
        g = QGridLayout(); g.setHorizontalSpacing(16); g.setVerticalSpacing(12)
        self.out_sel, self.in_sel = QComboBox(), QComboBox()
        for i, (label, cb, kind) in enumerate((("Kimenet", self.out_sel, "out"), ("Bemenet", self.in_sel, "in"))):
            lab = QLabel(label); lab.setFixedWidth(96); g.addWidget(lab, i, 0); g.addWidget(cb, i, 1)
            cb.activated.connect(lambda _i, cb=cb, kind=kind: self._pick_device(cb, kind))
        g.setColumnStretch(1, 1); l3.addLayout(g)
        h = QLabel(f"A kiválasztott eszköz lesz a(z) {OS_NAME} alapértelmezett hangeszköze."); h.setObjectName("hint")
        l3.addWidget(h)
        self.light_slot = QVBoxLayout(); self.outer.addLayout(self.light_slot)  # filled once the RGB page exists
        self.outer.addWidget(c3)
        self.eq = EqCard(win); self.outer.addWidget(self.eq); self.outer.addStretch(1)
        self.spk.valueChanged.connect(lambda v: self._set("set_volume", "speaker", v))
        self.mic_vol.valueChanged.connect(lambda v: self._set("set_volume", "mic", v))
        self.spk_mute.toggled.connect(lambda v: self._mute("speaker", v))
        self.mic_mute.toggled.connect(lambda v: self._mute("mic", v))
        self.hard.toggled.connect(self._hard_changed)
        # keep the page in sync with changes made elsewhere (Windows mixer, headset buttons)
        self.sync = QTimer(self); self.sync.setInterval(1500); self.sync.timeout.connect(lambda: self.refresh(quiet=True))
        self.meter_timer = QTimer(self); self.meter_timer.setInterval(50); self.meter_timer.timeout.connect(self._meter)
        self.monitor = None

    def show_light(self, color):
        """Real headset light changed: show the same colour on the picture."""
        if color:
            self.light.set_color(color); self._light_changed(color)

    def _view_state(self):
        return {"light": self.light.color, "mic": self._mic_lvl, "spk": self._spk_lvl,
                "mic_muted": self.mic_mute.isChecked()}

    def _light_changed(self, c):
        self.win.cfg["headset"]["light"] = c; settings_save(self.win.cfg)

    def _meter(self):
        """The page keeps the microphone open itself, so the level shows even when no program uses it."""
        if not self.window().isActiveWindow():  # another program in front: 5 updates a second are enough
            self._meter_skip = (getattr(self, "_meter_skip", 0) + 1) % 4
            if self._meter_skip:
                return
        hs = headset_mod()
        try:
            if self.mic_mute.isChecked():
                if self.monitor:
                    self.monitor.stop()
                mic = 0.0
            else:
                if self.monitor is None:
                    self.monitor = hs.MicMonitor()
                if self.monitor.capture is None and not self.monitor.start():
                    mic = 0.0
                else:
                    mic = self.monitor.level()
            spk = hs.speaker_peak()
        except Exception:  # noqa: BLE001 - device unplugged etc.
            mic = spk = 0.0
            if self.monitor:
                self.monitor.stop()
        self.meter.set_level(mic)
        self._mic_lvl = max(mic, self._mic_lvl * 0.8)
        self._spk_lvl = max(spk, self._spk_lvl * 0.85)

    def _fill_devices(self):
        hs = headset_mod()
        for cb, kind in ((self.out_sel, "out"), (self.in_sel, "in")):
            if cb.view().isVisible():
                continue
            try:
                items, default = hs.list_devices(kind)
            except Exception:  # noqa: BLE001
                continue
            if [cb.itemData(i) for i in range(cb.count())] == [i for i, _ in items] and cb.currentData() == default:
                continue
            cb.blockSignals(True); cb.clear()
            for dev_id, name in items:
                cb.addItem(name, dev_id)
            if not items:
                cb.addItem("Nincs elérhető eszköz", None)
            idx = cb.findData(default)
            cb.setCurrentIndex(max(0, idx)); cb.blockSignals(False)

    def _save_audio(self):
        ids = headset_mod().current_ids()
        a = self.win.cfg["audio"]
        a["out"], a["in"] = ids["out"], ids["in"]
        settings_save(self.win.cfg)

    def _hard_changed(self, on):
        if self._loading:
            return
        self.win.cfg["audio"]["hard_mute"] = on
        hs = headset_mod(); ids = hs.current_ids()
        hs.configure(ids["out"], ids["in"], on); self._save_audio()

    def _pick_device(self, cb, kind):
        dev = cb.currentData()
        if not dev:
            return
        if kind == "in" and self.monitor:
            self.monitor.stop()
        try:
            headset_mod().set_default(kind, dev)
            self._save_audio()
            self.win.status(f"{'Kimenet' if kind == 'out' else 'Bemenet'}: {cb.currentText()}")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)
        self.refresh(quiet=True)

    def _set(self, fn, kind, value):
        if self._loading:
            return
        try:
            getattr(headset_mod(), fn)(kind, value)
        except Exception as e:  # noqa: BLE001
            self.win.status(str(e), error=True)

    def _mute(self, kind, on):
        if self._loading:
            return
        what = "Fejhallgató" if kind == "speaker" else "Mikrofon"
        if kind == "mic" and self.monitor:
            self.monitor.stop()
        try:
            headset_mod().set_mute(kind, on)
            if kind == "mic":
                self._save_audio()  # a hard-muted microphone must be found again after a restart
            self.win.status(f"{what} {'némítva' if on else 'bekapcsolva'}.")
        except Exception as e:  # noqa: BLE001
            self.win.status(f"Hiba: {e}", error=True)
            self.refresh(quiet=True)

    def refresh(self, quiet=False):
        """quiet = the 1.5 s background sync: volume and mute every time; the device lists and names (slow: every
        Windows audio device is read) only every 8th time - plugging something in triggers a full scan anyway."""
        self._ticks = getattr(self, "_ticks", 0) + 1
        if quiet and not self.window().isActiveWindow() and self._ticks % 4:
            return  # another program (a game) is in front: every 6 s is enough
        heavy = not quiet or self._ticks % 8 == 1
        if heavy:
            self._fill_devices()
        try:
            st = headset_mod().get_state()
        except Exception as e:  # noqa: BLE001
            if not quiet:
                self.win.status(str(e), error=True)
            return
        if heavy:
            self.set_names()
        if self.spk.isSliderDown() or self.mic_vol.isSliderDown():
            return
        self._loading = True
        try:
            if "speaker" in st:
                self.spk.setValue(st["speaker"]["volume"]); self.spk_mute.setChecked(st["speaker"]["mute"])
            if "mic" in st:
                m = st["mic"]
                self.mic_mute.setChecked(m["mute"]); self.hard.setChecked(m["hard"])
                self.mic_vol.setEnabled(m["volume"] is not None)
                if m["volume"] is not None:
                    self.mic_vol.setValue(m["volume"])
        finally:
            self._loading = False

    def set_names(self):
        try:
            n = headset_mod().names()
        except Exception:  # noqa: BLE001
            n = {"out": None, "in": None}
        parts = [x for x in (n["out"], n["in"]) if x]
        self.sub.setText(" · ".join(parts) if parts else "Nincs hangeszköz")
        self.set_present("full" if parts else None)
        short = audio_short(n["out"] or n["in"])
        set_card_title(self.pcard, f"Élő előnézet · {short}" if short else "Élő előnézet")

    def showEvent(self, e):
        super().showEvent(e)
        self.refresh(); self.sync.start(); self.meter_timer.start()

    def hideEvent(self, e):
        super().hideEvent(e)
        self.sync.stop(); self.meter_timer.stop()
        if self.monitor:
            self.monitor.stop()  # release the microphone as soon as the page is not visible


# --------------------------------------------------------------------------- sync / combos
class SyncPage(Page):
    def __init__(self, win):
        super().__init__(win, "sync", "Szinkron", "Egy szín vagy kombó minden eszközre egyszerre")
        self.pill.hide()
        u = win.cfg["unified"]
        keys = list(UNIFIED)

        c1, l1 = card("Egységes szín")
        top = QHBoxLayout(); top.setSpacing(12)
        self.color = Swatch(u["color"], 52); top.addWidget(self.color)
        sep = QFrame(); sep.setFixedWidth(1); sep.setStyleSheet("background:#323235;"); top.addWidget(sep)
        top.addLayout(palette_row(30, self.color.set_color))
        top.addStretch(1)
        l1.addLayout(top)
        grid, self.effect = chip_grid([UNIFIED[k][0] for k in keys], 4, keys.index(u["effect"]))
        self.effect.setParent(self)
        self._keys = keys
        l1.addLayout(grid)
        r, self.bri = labeled_slider("Fényerő", 0, 100, u["brightness"], "%"); l1.addLayout(r)
        r, self.speed = labeled_slider("Sebesség", 0, 100, u["speed"], "%"); l1.addLayout(r)
        note = QLabel("A szín minden támogatott világítású eszközre kerül (billentyűzet, egér). A billentyűzet a "
                      "Lélegzés effektnél a hozzá legközelebbi beépített színt használja.")
        note.setObjectName("hint"); note.setWordWrap(True); l1.addWidget(note)
        b = QPushButton("Alkalmazás mindenre"); b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(self.apply_unified)
        br = QHBoxLayout(); br.addStretch(1); br.addWidget(b); l1.addLayout(br)

        c2, self.l2 = card("Kombók")
        h = QLabel("Kész színösszeállítások: kattintásra a billentyűzet, az egér, a fejhallgató, a gépház és a "
                   "LED-szalagok is átváltanak (amelyiknél be van jelölve: „A kombók és a Szinkron is állítsák”). "
                   "A jelenlegi beállítást elmentheted saját kombóként.")
        h.setObjectName("hint"); h.setWordWrap(True); self.l2.addWidget(h)
        self.grid = QGridLayout(); self.grid.setSpacing(12); self.l2.addLayout(self.grid)
        sb = QPushButton(); sb.setObjectName("ghost"); glyph_text(sb, "+  Jelenlegi mentése kombóként"); sb.setCursor(Qt.PointingHandCursor)
        sb.clicked.connect(self.save_combo)
        sr = QHBoxLayout(); sr.addWidget(sb); sr.addStretch(1); self.l2.addLayout(sr)

        self._hover = None
        self.desk = DeskView(self._desk_cfg); self.desk.setMinimumHeight(230)
        self.desk_card = preview_card(self.desk, "Élő előnézet · az asztalod")
        self.outer.addWidget(self.desk_card); self.outer.addWidget(c1); self.outer.addWidget(c2); self.outer.addStretch(1)
        self.build_combos()

    def _light(self):
        return self.win.cfg["headset"]["light"]

    def _desk_cfg(self):
        c = self._hover or self.win.cfg
        return c["keyboard"], c["mouse"], self._light()

    def _hovered(self, combo):
        self._hover = combo
        t = self.desk_card.findChild(QLabel)
        if t:
            t.setText(f"Élő előnézet · {combo['name']}" if combo else "Élő előnézet · az asztalod")

    def build_combos(self):
        while self.grid.count():
            w = self.grid.takeAt(0).widget()
            if w:
                w.deleteLater()
        items = [(c, False) for c in combos_PRESETS] + [(c, True) for c in self.win.cfg.get("combos", [])]
        for i, (c, custom) in enumerate(items):
            t = ComboCard(c, self._light, custom)
            t.hovered.connect(self._hovered)
            t.clicked.connect(lambda _=False, c=c: self.win.apply_combo(c))
            if custom:
                t.setContextMenuPolicy(Qt.CustomContextMenu)
                t.customContextMenuRequested.connect(lambda pos, c=c, t=t: self._combo_menu(c, t, pos))
            self.grid.addWidget(t, i // 4, i % 4)

    def _combo_menu(self, combo, tile, pos):
        m = QMenu(self)
        act = m.addAction("Kombó törlése")
        if m.exec(tile.mapToGlobal(pos)) == act:
            self.win.cfg["combos"].remove(combo); settings_save(self.win.cfg); self.build_combos()

    def save_combo(self):
        name, ok = QInputDialog.getText(self, "Saját kombó", "A kombó neve:",
                                        text=f"Saját {len(self.win.cfg.get('combos', [])) + 1}")
        if ok and name.strip():
            self.win.cfg.setdefault("combos", []).append({"name": name.strip()[:24],
                                                           "keyboard": copy.deepcopy(self.win.cfg["keyboard"]),
                                                           "mouse": copy.deepcopy(self.win.cfg["mouse"])})
            settings_save(self.win.cfg); self.build_combos()
            self.win.status(f"„{name.strip()}” kombó elmentve.")

    def apply_unified(self):
        u = {"effect": self._keys[self.effect.checkedId()], "color": self.color.color,
             "brightness": self.bri.value(), "speed": self.speed.value()}
        self.win.cfg["unified"] = u
        c = unified(u["effect"], u["color"], u["brightness"], u["speed"])
        c["name"] = "Egységes szín"
        self.win.apply_combo(c)


# --------------------------------------------------------------------------- devices (scanner)
KIND_HU = {"keyboard": "Billentyűzet", "mouse": "Egér", "other": "Egyéb"}


class ManualDialog(QDialog):
    """Add a keyboard/mouse by hand: pick a detected device (or type VID:PID) and the driver to use.
    A lighting driver is accepted only if the device has the HID collection that driver talks to."""

    def __init__(self, parent, devices, preselect=None):
        super().__init__(parent)
        self.scan = _ns_scan
        self.setWindowTitle("Eszköz hozzáadása kézzel")
        self.setMinimumWidth(520)
        lay = QVBoxLayout(self); lay.setContentsMargins(24, 20, 24, 20); lay.setSpacing(12)
        t = QLabel("Eszköz hozzáadása kézzel"); t.setObjectName("pageTitle"); t.setStyleSheet("font-size:20px;")
        lay.addWidget(t)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(12)
        self.dev = QComboBox()
        self.devices = devices
        for d in devices:
            self.dev.addItem(f"{d.title}  ({d.key})", d.key)
        self.dev.addItem("Nincs a listán – azonosító megadása…", "")
        self.vidpid = QLineEdit(); self.vidpid.setPlaceholderText("VID:PID, pl. 30FA:1040 (Eszközkezelő → Hardverazonosítók)")
        self.kind = QComboBox(); self.kind.addItem("Billentyűzet", "keyboard"); self.kind.addItem("Egér", "mouse")
        self.driver = QComboBox()
        for i, (lab, w) in enumerate((("Eszköz", self.dev), ("Azonosító", self.vidpid), ("Típus", self.kind),
                                       ("Vezérlő", self.driver))):
            l = QLabel(lab); l.setFixedWidth(80); g.addWidget(l, i, 0); g.addWidget(w, i, 1)
        lay.addLayout(g)
        self.info = QLabel(); self.info.setObjectName("hint"); self.info.setWordWrap(True); lay.addWidget(self.info)
        self.err = QLabel(); self.err.setWordWrap(True); self.err.setStyleSheet("color:#f2777a;"); lay.addWidget(self.err)
        bb = QHBoxLayout(); bb.addStretch(1)
        cancel = QPushButton("Mégse"); cancel.setObjectName("ghost"); cancel.clicked.connect(self.reject)
        ok = QPushButton("Hozzáadás"); ok.setObjectName("primary"); ok.clicked.connect(self._accept)
        bb.addWidget(cancel); bb.addWidget(ok); lay.addLayout(bb)
        self.dev.currentIndexChanged.connect(self._dev_changed)
        self.kind.currentIndexChanged.connect(self._fill_drivers)
        self.driver.currentIndexChanged.connect(self._info)
        if preselect:
            self.dev.setCurrentIndex(max(0, self.dev.findData(preselect)))
        self._dev_changed()
        self.result_binding = None

    def _dev_changed(self):
        key = self.dev.currentData()
        self.vidpid.setEnabled(not key)
        d = next((x for x in self.devices if x.key == key), None)
        if d and d.kind in ("keyboard", "mouse"):
            self.kind.setCurrentIndex(0 if d.kind == "keyboard" else 1)
        self._fill_drivers()

    def _fill_drivers(self):
        kind = self.kind.currentData()
        self.driver.blockSignals(True); self.driver.clear()
        for drv_id, drv in self.scan.DRIVERS.items():
            if drv["kind"] == kind:
                self.driver.addItem(drv["name"], drv_id)
        self.driver.addItem("Csak rendszerbeállítások (minden eszközzel biztonságos)", "")
        self.driver.blockSignals(False)
        self._info()

    def _info(self):
        if self.driver.currentData():
            self.info.setText("A világítás-vezérlőt csak akkor rendelem hozzá, ha az eszköz ugyanazt a vezérlő "
                              "csatornát tartalmazza, amit ez a protokoll használ. Akkor válaszd, ha az eszközöd egy "
                              "támogatott típus átnevezett változata (ugyanaz a gyártó/chip).")
        else:
            self.info.setText("Az eszköz a rendszer beállításaival (érzékenység, gépelés) kezelhető, a Kheta Tool "
                              "nem küld rá parancsot.")
        self.err.clear()

    def _accept(self):
        key = self.dev.currentData() or self.vidpid.text()
        try:
            vid, pid = self.scan.parse_key(key)
        except ValueError:
            self.err.setText("Érvénytelen azonosító. Formátum: VID:PID, pl. 30FA:1040."); return
        key = self.scan.key_of(vid, pid)
        drv = self.driver.currentData()
        connected = any(d.key == key for d in self.devices)
        if drv and connected and not self.scan.compatible(vid, pid, drv):
            self.err.setText("Ez az eszköz nem kompatibilis ezzel a vezérlővel (hiányzik a vezérlő csatornája), "
                             "ezért biztonsági okból nem rendelem hozzá. Válaszd a „Csak rendszerbeállítások” "
                             "lehetőséget."); return
        self.result_binding = (key, {"driver": drv or None, "kind": self.kind.currentData()})
        self.accept()


class DevicesPage(Page):
    def __init__(self, win):
        super().__init__(win, "scan", "Eszközök", "Felismert perifériák és a támogatásuk")
        self.pill.hide()
        self.devices, self.pick = [], {}
        c, l = card("Felismert billentyűzetek és egerek")
        self.list_lay = QVBoxLayout(); self.list_lay.setSpacing(8); l.addLayout(self.list_lay)
        self.other_btn = QPushButton(); self.other_btn.setObjectName("ghost"); self.other_btn.setCheckable(True)
        self.other_btn.setCursor(Qt.PointingHandCursor); self.other_btn.toggled.connect(lambda *_: self._render())
        self.other_lay = QVBoxLayout(); self.other_lay.setSpacing(8)
        r = QHBoxLayout(); r.addWidget(self.other_btn); r.addStretch(1); l.addLayout(r); l.addLayout(self.other_lay)
        btns = QHBoxLayout()
        b = QPushButton(); b.setObjectName("ghost"); glyph_text(b, "⟳  Újraszkennelés"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: win.rescan(manual=True)); btns.addWidget(b)
        btns.addStretch(1)
        b = QPushButton(); b.setObjectName("primary"); glyph_text(b, "+  Eszköz hozzáadása kézzel"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: self.add_manual()); btns.addWidget(b)
        l.addLayout(btns)

        c2, l2 = card("Hang")
        self.audio = QLabel("Keresés…"); self.audio.setWordWrap(True); l2.addWidget(self.audio); l2.addStretch(1)
        c3, l3 = card("Mit jelent?")
        for color, title, text in (
                ("#4cc38a", "Teljes támogatás", "a világítás (színek, effektek) és – egérnél – a DPI is állítható."),
                ("#4cc38a", "Bővített támogatás", "az eszköz saját beállításai (akkumulátor, DPI, lekérdezés, saját hang, szín – amit "
                                                  "tud) az Egér, Billentyűzet, Fejhallgató vagy LED-szalagok oldalon."),
                ("#e5b454", "Alap támogatás", "a gyártó saját vezérlése nem ismert, de a rendszer beállításai "
                                              "(mutató sebesség, görgetés, gépelés, hang) állíthatók."),
                ("#a1a1a6", "Kézi hozzáadás", "ha egy eszközt nem ismer fel automatikusan (pl. átnevezett típus), "
                                              "itt hozzárendelheted egy vezérlőhöz.")):
            lab = QLabel(f"<span style='color:{color}; font-weight:600'>●&nbsp; {title}:</span> {text}")
            lab.setWordWrap(True); lab.setObjectName("hint"); l3.addWidget(lab)
        row = QHBoxLayout(); row.setSpacing(16); row.addWidget(c2, 1); row.addWidget(c3, 2)
        c4, l4 = card("RGB eszközök (OpenRGB – minden márka)")
        self.rgb_lay = QVBoxLayout(); self.rgb_lay.setSpacing(8); l4.addLayout(self.rgb_lay)
        b = QPushButton("RGB eszközök oldal"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
        b.clicked.connect(lambda: win.go_page(win.rgb)); r4 = QHBoxLayout(); r4.addWidget(b); r4.addStretch(1); l4.addLayout(r4)
        self.outer.addWidget(c); self.outer.addWidget(c4); self.outer.addLayout(row); self.outer.addStretch(1)
        self.show_rgb([], False)

    def show_devices(self, devices, pick, audio_names):
        self.devices, self.pick = devices, pick
        parts = [f"<b>Kimenet:</b> {audio_names.get('out') or '—'}", f"<b>Bemenet:</b> {audio_names.get('in') or '—'}"]
        self.audio.setText("<br>".join(parts) + "<br><span style='color:#85858b'>A Fejhallgató oldalon bármely "
                                                 "hangeszközt kiválaszthatod.</span>")
        self._render()

    def _clear(self, lay):
        while lay.count():
            w = lay.takeAt(0).widget()
            if w:
                w.deleteLater()

    def _render(self):
        self._clear(self.list_lay); self._clear(self.other_lay)
        main = [d for d in self.devices if d.kind in ("keyboard", "mouse") or self.win.gear_for(d)]
        other = [d for d in self.devices if d not in main]
        for d in main:
            self.list_lay.addWidget(self._row(d))
        if not main:
            lab = QLabel("Nem találtam billentyűzetet vagy egeret"); lab.setObjectName("hint"); self.list_lay.addWidget(lab)
        glyph_text(self.other_btn, f"{'▼' if self.other_btn.isChecked() else '►'}  Egyéb USB eszközök ({len(other)})")
        self.other_btn.setVisible(bool(other))
        if self.other_btn.isChecked():
            for d in other:
                self.other_lay.addWidget(self._row(d))

    def _row(self, d):
        f = QFrame(); f.setObjectName("row")
        h = QHBoxLayout(f); h.setContentsMargins(16, 12, 16, 12); h.setSpacing(12)
        ic = QLabel(); ic.setPixmap(nav_icon(d.kind if d.kind != "other" else "headset" if (g := self.win.gear_for(d)) and "headset" in g.kinds else "strip" if g else "scan", "#a1a1a6", 24).pixmap(24, 24))
        h.addWidget(ic)
        t = QVBoxLayout(); t.setSpacing(1)
        active = self.pick.get(d.kind) is d
        name = QLabel(d.title + (" · vezérelve" if active else "")); name.setStyleSheet("font-weight:600;")
        gear = None if d.driver else self.win.gear_for(d)
        kind = "Fejhallgató" if gear and "headset" in gear.kinds else "Lámpa" if gear and "lamp" in gear.kinds else KIND_HU[d.kind]
        sub = QLabel(" · ".join(x for x in (kind, d.maker, d.key, "kézzel hozzáadva" if d.manual else "") if x))
        sub.setObjectName("hint")
        t.addWidget(name); t.addWidget(sub); h.addLayout(t, 1)
        ctrl = None if d.driver else self.win.rgb_ctrl_for(d)
        if d.kind != "other" or ctrl or gear:
            level = "full" if d.driver else "openrgb" if ctrl else "extended" if gear else "basic"
            chip = QLabel({"full": "Teljes támogatás", "openrgb": "Teljes (OpenRGB)", "extended": "Bővített támogatás", "basic": "Alap támogatás"}[level])
            chip.setObjectName("pill"); chip.setStyleSheet(Page.PILLS[level][1]); h.addWidget(chip)
            why = QLabel({"full": "Kheta Tool saját vezérlő: világítás, effektek" + (", DPI" if d.kind == "mouse" else ""),
                          "openrgb": f"világítás az OpenRGB-n át ({len(ctrl.leds)} LED"
                                     f"{', billentyűnként' if ctrl and ctrl.keymap else ''})" if ctrl else "",
                          "extended": "az eszköz saját beállításai a saját oldalán (DPI, akkumulátor… – amit az eszköz tud)",
                          "basic": "a rendszer beállításai működnek; a világítás gyártói vezérlését "
                                   + ("az OpenRGB sem ismeri" if self.win.rgb_shown or openrgb_running() else
                                      "az OpenRGB még nem vizsgálta")}[level])
            why.setObjectName("hint"); t.addWidget(why)
        if d.manual:
            b = QPushButton("Eltávolítás"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, k=d.key: self.remove_binding(k)); h.addWidget(b)
        elif not d.driver and not (gear and d.kind == "other"):
            b = QPushButton("Hozzárendelés…"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, k=d.key: self.add_manual(k)); h.addWidget(b)
        # vendor software launcher: for everything not fully controlled by Kheta Tool / OpenRGB
        va = get(self.win.cfg, d.key)
        if va:
            b = QPushButton(); b.setObjectName("primary"); glyph_text(b, "Gyári program ►"); b.setCursor(Qt.PointingHandCursor)
            b.setToolTip(va["target"]); b.clicked.connect(lambda _=False, t=va["target"]: self._open_vendor(t)); h.addWidget(b)
        if va or not d.driver:
            b = QPushButton(); b.setObjectName("ghost"); glyph_text(b, "⚙" if va else "Gyári program…"); b.setCursor(Qt.PointingHandCursor)
            b.setToolTip("Gyári program vagy letöltési oldal megadása")
            b.clicked.connect(lambda _=False, d=d: self._edit_vendor(d)); h.addWidget(b)
        if d.kind in ("keyboard", "mouse") and not active:
            b = QPushButton("Ezt állítsd"); b.setObjectName("ghost"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _=False, d=d: self.win.choose_device(d.kind, d.key)); h.addWidget(b)
        return f

    def _edit_vendor(self, d):
        if VendorDialog(self, self.win.cfg, d.key, d.title).exec():
            self._render(); self.win.status("Gyári program elmentve." if get(self.win.cfg, d.key) else "Gyári program törölve.")

    def _open_vendor(self, target):
        err = open_target(target)
        self.win.status(err or "Gyári program megnyitva.", error=bool(err))

    def show_rgb(self, ctrls, running):
        self._clear(self.rgb_lay)
        if not running:
            inst = openrgb_installed()
            lab = QLabel(OPENRGB_IDLE if inst and self.win.openrgb_known_empty() else
                         "Az OpenRGB nincs bekapcsolva. Bekapcsolva a Kheta Tool több mint 500 márkás eszköz világítását "
                         "is felismeri és állítja – azoknál az eszközöknél is teljes támogatást adhat, amelyek most "
                         "„Alap” szintűek.")
            lab.setWordWrap(True); self.rgb_lay.addWidget(lab)
            b = QPushButton("OpenRGB bekapcsolása" if inst else
                            "OpenRGB nincs telepítve (futtasd újra a telepítőt)" if IS_WIN else "OpenRGB telepítési útmutató")
            b.setObjectName("primary"); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda: (self.win.go_page(self.win.rgb), self.win.rgb._action()))
            w = QWidget(); r = QHBoxLayout(w); r.setContentsMargins(0, 0, 0, 0); r.addWidget(b); r.addStretch(1)
            self.rgb_lay.addWidget(w)
        elif not ctrls:
            self.rgb_lay.addWidget(QLabel("Az OpenRGB fut, de nem talált általa vezérelhető további eszközt"))
        for c in ctrls:
            name = QLabel(f"●&nbsp; <b>{self.win.rgb.title_of(c)}</b> <span style='color:#85858b'>· "
                          f"{len(c.leds)} LED{' · billentyűnként színezhető' if c.keymap else ''}</span>")
            self.rgb_lay.addWidget(name)

    def add_manual(self, key=None):
        dlg = ManualDialog(self, self.devices, key)
        if dlg.exec() == QDialog.Accepted and dlg.result_binding:
            k, b = dlg.result_binding
            self.win.cfg.setdefault("bindings", {})[k] = b; settings_save(self.win.cfg)
            self.win.status(f"{k} hozzáadva."); self.win.rescan(manual=True)

    def remove_binding(self, key):
        self.win.cfg.get("bindings", {}).pop(key, None); settings_save(self.win.cfg)
        self.win.status(f"{key} kézi hozzárendelése törölve."); self.win.rescan(manual=True)


# --------------------------------------------------------------------------- window
from PySide6.QtCore import QLocale
from PySide6.QtWidgets import QSizePolicy, QSpacerItem


class NavButton(QPushButton):
    """Menu button. Devices with a light carry a small LED dot in the colour they are set to in Kheta Tool."""
    led = None

    def set_led(self, color):
        if color != self.led:
            self.led = color; self.update()

    def paintEvent(self, e):
        super().paintEvent(e)
        if self.led:
            p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
            small = self.width() < 80
            p.setPen(QPen(_QC("#55555a"), 1))
            paint_color(p, QRectF(self.width() - (11 if small else 20), 4 if small else self.height() / 2 - 4, 8, 8), self.led)
            p.end()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.cfg = settings_load()
        self._jobs = set()
        self._latest = {}
        self.pool = QThreadPool.globalInstance(); self.pool.setMaxThreadCount(1)
        self.gears, self._gear_sig, self.gear_cards = [], [], []
        self.setWindowTitle("Kheta Tool")
        self.setWindowIcon(logo_icon())
        self.resize(1180, 940); self.setMinimumSize(420, 420)
        # memory: handed back while the window is hidden or minimised, never while it is in use (that made it stutter)
        self._trim = QTimer(self); self._trim.setInterval(60000); self._trim.timeout.connect(self._trim_now)
        self._trim.start()

        root = QWidget(); root.setObjectName("root"); self.setCentralWidget(root)
        lay = QHBoxLayout(root); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(0)

        side = QFrame(); side.setObjectName("sidebar"); side.setFixedWidth(240)
        self.side, self._sl = side, None
        sl = QVBoxLayout(side); sl.setContentsMargins(16, 20, 16, 16); sl.setSpacing(8); self._sl = sl
        brand_row = QHBoxLayout(); brand_row.setSpacing(12)
        logo = QLabel(); logo.setPixmap(logo_pixmap(36)); brand_row.addWidget(logo)
        bt = QVBoxLayout(); bt.setSpacing(0)
        b1 = QLabel("Kheta Tool"); b1.setObjectName("brand"); b2 = QLabel("Perifériavezérlő"); b2.setObjectName("brandSub")
        bt.addWidget(b1); bt.addWidget(b2); brand_row.addLayout(bt); brand_row.addStretch(1)
        self._brand_txt = [b1, b2]
        sl.addLayout(brand_row); sl.addSpacing(12)

        self.stack = QStackedWidget()
        self.devices, self.pick, self.rgb_shown = [], {}, []
        self.kb, self.ms, self.hs, self.sy = KeyboardPage(self), MousePage(self), HeadsetPage(self), SyncPage(self)
        self.dv = DevicesPage(self)
        self.rgb, self.mc = RgbPage(self), MacroPage(self)
        self.strips = StripPage(self)
        self.sysp = SystemPage(self)
        self.speed = SpeedPage(self)
        self.prof = ProfilePage(self)
        self.speed.outer.insertWidget(self.speed.outer.count() - 1, NetAppsCard(self))
        self.sysp.outer.addWidget(WebCard(self))
        self.monitor = MonitorPage(self)
        self.case = CaseCard(self); self.rgb.outer.insertWidget(2, self.case)
        for page in (self.kb, self.ms):
            page.orgb = OrgbLight(self); page.orgb.hide()
            page.outer.insertWidget(page.outer.indexOf(page.unsupported) + 1, page.orgb)
        self.hs_light = HeadsetLight(self, self.hs); self.hs.light_slot.addWidget(self.hs_light)
        self.choosers = {"keyboard": DeviceChooser(self, "keyboard"), "mouse": DeviceChooser(self, "mouse")}
        self.kb.outer.insertWidget(1, self.choosers["keyboard"]); self.ms.outer.insertWidget(1, self.choosers["mouse"])
        self.nav = QButtonGroup(self)
        self.nav_btns = []
        pages = ((self.monitor, "monitor", "Monitor"), (self.kb, "keyboard", "Billentyűzet"), (self.ms, "mouse", "Egér"),
                 (self.hs, "headset", "Fejhallgató"), (self.sy, "sync", "Szinkron"), (self.prof, "profiles", "Programprofilok"),      # peripherals + the combos
                 (self.dv, "scan", "Eszközök"),                                               # devices, alone
                 (self.rgb, "rgb", "RGB eszközök"), (self.strips, "strip", "LED-szalagok"),   # other lights
                 (self.mc, "macro", "Makrók"),
                 (self.sysp, "system", "Rendszer"), (self.speed, "speed", "Speedtest"))
        resets = {self.monitor: None,
                  self.kb: (("keyboard",), "A billentyűzet világítása (effekt, szín, fényerő, sebesség) az alapértékekre áll."),
                  self.ms: (("mouse", "mouse_pure"), "Az egér világítása és beállításai az alapértékekre állnak."),
                  self.hs: (("headset", "audio", "eq"), "A fejhallgató világítása, a kiválasztott hangeszközök és az equalizer az alapértékekre állnak."),
                  self.sy: (("unified", "combos"), "A közös (szinkron) világítás és a mentett kombók törlődnek."),
                  self.dv: (("bindings", "chosen", "scanned_once", "vendor_apps"), "A kézzel hozzáadott eszközök, a választott eszközök és a gyártói programok hivatkozásai törlődnek."),
                  self.rgb: (("openrgb",), "Az RGB eszközök mentett színei és módjai törlődnek."),
                  self.strips: (("strips",), "A felvett LED-szalagok listája és színei törlődnek."),
                  self.mc: (("macros", "macros_on"), "FIGYELEM: az összes makró törlődik."),
                  self.sysp: (("overlay", "power", "sensors_auto", "sensors_off", "datalog"),
                              "A képernyő-kijelző, az áramfogyasztás-számoló és az adatnapló beállításai az alapértékekre állnak (a már elmentett naplófájlok megmaradnak)."),
                  self.speed: (("speedtest",), "A Speedtest beállításai és a mérési előzmények törlődnek.")}
        for pg, rv in resets.items():
            if rv:
                pg.enable_reset(*rv)
        # the menu scrolls when the window is too low for it; its buttons are never squeezed (that cut the labels)
        box = QWidget(); nl = QVBoxLayout(box); nl.setContentsMargins(0, 0, 0, 0); nl.setSpacing(2)
        self._nav_gaps, self._nav_box = [], box
        self.page_index = {}
        self.page_keys = [icon for _p, icon, _n in pages]
        for i, (page, icon, name) in enumerate(pages):
            self.page_index[page] = i
            sc = QScrollArea(); sc.setWidgetResizable(True); sc.setFrameShape(QFrame.NoFrame)
            sc.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
            sc._kheta_page = page                # put in place when it is opened, or by the warm-up after the start
            self.stack.addWidget(sc)
            b = NavButton(f"  {name}"); b.setObjectName("nav"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
            b.setIcon(nav_icon(icon, active="#ededed")); b.setIconSize(QSize(18, 18))
            b._label = f"  {name}"; b.setToolTip(name)
            self.nav.addButton(b, i); nl.addWidget(b); self.nav_btns.append(b)
            if i in (0, 5, 6, 8, 9):                # lines: after the peripherals, after Devices, after the lights, after Macros
                line = QFrame(); line.setFixedHeight(1); line.setStyleSheet("background:#2a2a2c;")
                for w_ in (None, line, None):
                    if w_ is None:
                        gap = QSpacerItem(0, 6, QSizePolicy.Minimum, QSizePolicy.Fixed)
                        nl.addItem(gap); self._nav_gaps.append(gap)
                    else:
                        nl.addWidget(w_)
        self.nav.idClicked.connect(self._go)
        self.nav.button(0).setChecked(True); self._put(0)
        nl.addStretch(1)
        self.nav_area = QScrollArea(); self.nav_area.setFrameShape(QFrame.NoFrame); self.nav_area.setWidgetResizable(True)
        self.nav_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.nav_area.setStyleSheet("QScrollArea, QScrollArea > QWidget > QWidget { background: transparent; }")
        self.nav_area.setWidget(box)
        sl.addWidget(self.nav_area, 1)
        self.auto = QCheckBox("Beállítások betöltése indításkor"); self.auto.setChecked(bool(self.cfg.get("apply_on_start", True)))
        self.auto.setObjectName("hint")
        self.auto.toggled.connect(self._auto_changed)
        sl.addWidget(self.auto)
        self.upd = QCheckBox("Automatikus frissítés" if IS_WIN else "Új verzió jelzése")
        self.upd.setChecked(bool(self.cfg.get("auto_update", True)))
        self.upd.setObjectName("hint"); self.upd.toggled.connect(self._upd_changed); sl.addWidget(self.upd)
        if IS_LINUX:  # on Windows the installer offers this; on Linux it is one switch here
            self.login = QCheckBox("Indítás bejelentkezéskor"); self.login.setObjectName("hint")
            self.login.setChecked(autostart_enabled()); self.login.toggled.connect(set_autostart)
            sl.addWidget(self.login)
        look = QHBoxLayout(); look.setSpacing(8)
        self.lang_cb = QComboBox(); self.lang_cb.addItem("Magyar", "hu"); self.lang_cb.addItem("English", "en")
        self.lang_cb.setCurrentIndex(max(0, self.lang_cb.findData(LANG))); self.lang_cb.setToolTip("Nyelv / Language")
        self.theme_cb = QComboBox(); self.theme_cb.addItem("Sötét", "dark"); self.theme_cb.addItem("Világos", "light")
        self.theme_cb.setCurrentIndex(max(0, self.theme_cb.findData(THEME))); self.theme_cb.setToolTip("Téma")
        for cb in (self.lang_cb, self.theme_cb):
            cb.setMinimumWidth(0); cb.currentIndexChanged.connect(self._look_changed); look.addWidget(cb, 1)
        sl.addSpacing(4); sl.addLayout(look)

        main = QVBoxLayout(); main.setContentsMargins(0, 0, 0, 0); main.setSpacing(0)
        main.addWidget(self.stack, 1)
        bar = QFrame(); bar.setObjectName("statusBar"); bl = QHBoxLayout(bar); bl.setContentsMargins(36, 8, 36, 8)
        self.status_lbl = QLabel(""); self._status_t = QTimer(self); self._status_t.setSingleShot(True); self._status_t.timeout.connect(self.status_lbl.clear); bl.addWidget(self.status_lbl, 1)
        self.upd_btn = QPushButton(); self.upd_btn.setObjectName("primary"); self.upd_btn.setCursor(Qt.PointingHandCursor)
        self.upd_btn.setStyleSheet("padding: 4px 14px; font-size: 12px;"); self.upd_btn.hide()
        self.upd_btn.clicked.connect(lambda: self.install_update(self._update_info)); bl.addWidget(self.upd_btn)
        ver = QLabel(f"v{__version__}"); ver.setObjectName("hint"); bl.addWidget(ver)
        main.addWidget(bar)
        lay.addWidget(side); lay.addLayout(main, 1)

        # Devices are scanned on a background thread: at start, whenever Windows reports a device change
        # (WM_DEVICECHANGE, no polling) and, as a safety net, every 30 s.
        self.poll_pool = QThreadPool(self); self.poll_pool.setMaxThreadCount(1)
        self._scanning = False
        self._first_scan = True
        self._rescan_timer = QTimer(self); self._rescan_timer.setSingleShot(True); self._rescan_timer.setInterval(700)
        self._rescan_timer.timeout.connect(self.rescan)
        self._idle_scans = 0
        self.timer = QTimer(self); self.timer.timeout.connect(self._safety_rescan); self.timer.start(30000)
        self._later(0, self.rescan)
        self.led_timer = QTimer(self); self.led_timer.setInterval(1000); self.led_timer.timeout.connect(self._update_leds)
        self.led_timer.start(); self._update_leds()
        self.tray = None
        self.pmgr = ProfileManager(self)
        if LANG == "en" or THEME == "light":
            translate_tree(self)
            for pg in self.page_index:            # pages that are not in the window yet
                translate_tree(pg)
        self._restore_state()
        self._saved_dump = json.dumps(self.cfg, sort_keys=True, ensure_ascii=False)
        self.autosave = QTimer(self); self.autosave.timeout.connect(self.save_state); self.autosave.start(45000)
        self.sync_macros()
        # updates: first check shortly after start, then every 10 minutes (one small request to GitHub). A new version is
        # downloaded in the background; the running program is never restarted, the next start opens the new version
        self._update_info = None
        self.upd_timer = QTimer(self); self.upd_timer.timeout.connect(lambda: self.check_update(auto=True))
        self.upd_timer.start(10 * 60 * 1000)
        self._later(4000, lambda: self.check_update(auto=True))
        self._later(2600, lambda: self.sysp.last or self.sysp.tick())     # the System page is filled before it is opened
        self._later(3400, self._warm_start)

    # ------------------------------------------------------------------ 2.1 features
    def _update_leds(self):
        """The LED dots of the menu: the colour saved for every light that is there right now."""
        if not self.isVisible() and self.nav_btns[0].led is None and getattr(self, "_leds_done", False):
            return
        self._leds_done = True
        devs = self.cfg["openrgb"].get("devices", {})

        def rgb_color(ctrl):
            return (devs.get(self.rgb.key_of(ctrl)) or {}).get("color") if ctrl else None
        kc, mc = preview_colors({"keyboard": {**settings_DEFAULTS["keyboard"], **self.cfg.get("keyboard", {})},
                                 "mouse": {**settings_DEFAULTS["mouse"], **self.cfg.get("mouse", {})}})
        led = {self.kb: kc if self.supported("keyboard") else rgb_color(self.rgb_ctrl_for(self.pick.get("keyboard"))),
               self.ms: mc if self.supported("mouse") else rgb_color(self.rgb_ctrl_for(self.pick.get("mouse"))),
               self.hs: rgb_color(next((c for c in self.rgb_shown if c.type == "headset"), None)),
               self.rgb: next((x for x in map(rgb_color, self.rgb_shown) if x), None),
               self.strips: next((x.get("color") for x in self.cfg.get("strips", []) if x.get("on", True)), None)}
        for page, color in led.items():
            self.nav_btns[self.page_index[page]].set_led(None if color == "#202028" else color)    # #202028: switched off

    def go_page(self, page):
        i = self.page_index[page]
        self.nav.button(i).setChecked(True); self._go(i)

    def choose_device(self, kind, key):
        self.cfg.setdefault("chosen", {})[kind] = key; settings_save(self.cfg)
        self.status("Vezérelt eszköz átállítva."); self.rescan(manual=True)

    def has_rgb(self, dev):
        return self.rgb_ctrl_for(dev) is not None

    def rgb_ctrl_for(self, dev):
        """The OpenRGB controller of this USB device (None when OpenRGB does not control it)."""
        if not dev:
            return None
        return next((c for c in getattr(self, "rgb_shown", []) if c.vidpid == (dev.vid, dev.pid)), None)

    def rgb_changed(self, shown):
        self.rgb_shown = shown
        self.dv.show_rgb(shown, last_running)
        self.dv._render()
        # the scan decides: a headset whose light can be controlled gets its colour controls on the Headset page
        hs = next((c for c in shown if c.type == "headset"), None)
        self.hs_light.set_controller(hs)
        self.kb.set_device(self.pick.get("keyboard")); self.ms.set_device(self.pick.get("mouse"))

    # OpenRGB runs only while there is something for it: when a search finds nothing, it is closed and the parts of this
    # PC are remembered; it starts by itself again as soon as a part shows up that was not there at that search.
    _audio_out = None
    _orgb_asleep = _orgb_keep = False

    def openrgb_parts(self):
        out = openrgb_hardware() | {f"{d.key} {d.driver or '-'}" for d in self.devices}
        return out | ({f"audio {self._audio_out}"} if self._audio_out else set())

    def openrgb_known_empty(self):
        """True when an earlier search on exactly these parts (or more) found nothing to control."""
        known = self.cfg["openrgb"].get("nothing_for")
        return bool(known) and IS_WIN and self.openrgb_parts() <= set(known)

    def openrgb_found(self, controllers, usable):
        """Result of a device search on the OpenRGB page."""
        o = self.cfg["openrgb"]
        if usable:
            if o.pop("nothing_for", None) is not None:
                settings_save(self.cfg)
            self._orgb_empty = 0
            return
        if not IS_WIN or openrgb_HOST not in ("127.0.0.1", "localhost") or not last_running or not _client \
                or self._orgb_keep:
            return
        self._orgb_empty = getattr(self, "_orgb_empty", 0) + 1
        if self._orgb_empty < 3:                    # its own detection may still be running: asked again twice
            self._later(15000, lambda: last_running and self.rgb.refresh(quiet=True))
            return
        self._orgb_empty = 0
        o["nothing_for"] = sorted(self.openrgb_parts() | set(o.get("nothing_for") or []))[-200:]
        settings_save(self.cfg)

        def done(closed):
            if not closed:              # started by hand as administrator, or somebody else's: it stays
                return
            self._orgb_asleep, self._orgb_keep = True, False
            self.rgb.controllers = []; self.rgb._update_state(); self.rgb_changed([])
            b = getattr(self.case, "admin_btn", None)     # made by the case scan
            if b is not None:
                b.setText("Indítás"); b.setEnabled(True)
        self._orgb_keep = True          # one attempt only
        j = Job(openrgb_shut); j.setAutoDelete(False); self._orgb_job = j
        j.signals.done.connect(done)
        self.poll_pool.start(j)

    def start_openrgb(self, only_if_running=False):
        """Connects to OpenRGB (starting it if enabled). Runs on the scan thread, never blocks the window."""
        self._orgb_asleep = self._orgb_keep = False

        def job():
            if only_if_running:
                return openrgb_running_()
            if not openrgb_running_() and exists(OPENRGB):
                return start_admin()  # installed by the setup: admin rights (motherboard / RAM too), no prompt
            return start()

        def done(ok):
            self.rgb._update_state()
            if ok:
                self._later(1500, lambda: self.rgb.refresh(quiet=True))
                if self.cfg.get("apply_on_start", True):
                    self._later(3500, self.rgb.apply_saved)
        j = Job(job); j.setAutoDelete(False); self._orgb_job = j
        j.signals.done.connect(done)
        j.signals.failed.connect(lambda m: self.status(f"OpenRGB: {m}", error=True))
        self.poll_pool.start(j)

    def sync_macros(self):
        on = self.cfg.get("macros_on", True)
        macros_engine.set_macros(self.cfg.get("macros", []) if on else [])
        macros_on = on and any(m.get("enabled") for m in self.cfg.get("macros", []))
        overlay_on = bool((self.cfg.get("overlay") or {}).get("enabled"))
        log_on = bool((self.cfg.get("datalog") or {}).get("enabled"))
        active = macros_on or overlay_on or log_on
        if active and not self.tray:
            from PySide6.QtWidgets import QSystemTrayIcon
            self.tray = QSystemTrayIcon(logo_icon(), self)
            self.tray.setToolTip("Kheta Tool – a háttérben fut (makrók / képernyő-kijelző / adatnapló)")
            menu = QMenu(); menu.addAction("Megnyitás", self._restore)
            lock = menu.addAction("Képernyő-kijelző zárolva"); lock.setCheckable(True)
            lock.triggered.connect(lambda on: self.sysp._ov_menu_set("locked", bool(on)))
            menu.aboutToShow.connect(lambda a=lock: a.setChecked(bool((self.cfg.get("overlay") or {}).get("locked"))))
            menu.addAction("Kilépés", self._quit)
            self.tray.setContextMenu(menu); self._tray_menu = menu
            self.tray.activated.connect(lambda r: self._restore() if r == QSystemTrayIcon.Trigger else None)
        if self.tray:
            self.tray.setVisible(active)

    def _restore(self):
        self.setWindowState(self.windowState() & ~Qt.WindowMinimized)
        self.show(); self.raise_(); self.activateWindow()

    def _restore_state(self):
        """Size, position, maximised state and the open page come back exactly as they were left."""
        w = self.cfg.get("window") or {}
        try:
            key = w.get("page")
            if key in self.page_keys:
                i = self.page_keys.index(key)
                self.nav.button(i).setChecked(True); self._go(i)
            ww, hh = max(420, int(w.get("w", 0))), max(420, int(w.get("h", 0)))
            if w.get("w") and w.get("h"):
                from PySide6.QtCore import QRect
                from PySide6.QtGui import QGuiApplication
                rect = QRect(int(w.get("x", 0)), int(w.get("y", 0)), ww, hh)
                screens = [s.availableGeometry() for s in QGuiApplication.screens()]
                if any(r.intersected(rect).width() >= 120 and r.intersected(rect).height() >= 80 for r in screens):
                    self.setGeometry(rect)                    # still on a connected screen
                elif screens:
                    self.resize(min(ww, screens[0].width()), min(hh, screens[0].height()))
            self._want_max = bool(w.get("max"))
        except (TypeError, ValueError):
            self._want_max = False

    def save_state(self):
        """Writes every setting to disk (window layout and open page included) if anything changed since the last write.
        Runs when the program quits, when the session ends, and every 45 s as a safety net."""
        try:
            g = self.normalGeometry()
            if g.isValid() and g.width() > 0:
                self.cfg["window"] = {"x": g.x(), "y": g.y(), "w": g.width(), "h": g.height(),
                                      "max": bool(self.windowState() & Qt.WindowMaximized),
                                      "page": self.page_keys[self.stack.currentIndex()]}
            if not self._first_scan:                       # chosen sound devices (kept after the scan has configured them)
                ids = headset_mod().current_ids()
                a = self.cfg.setdefault("audio", {})
                a["out"], a["in"] = ids["out"], ids["in"]
            dump = json.dumps(self.cfg, sort_keys=True, ensure_ascii=False)
            if dump != self._saved_dump:
                settings_save(self.cfg); self._saved_dump = dump
        except Exception:  # noqa: BLE001 - saving must never take the program down
            try:
                settings_save(self.cfg)
            except Exception:  # noqa: BLE001
                pass

    _really_quit = False

    def _quit(self):
        self._really_quit = True; self.close()

    def _later(self, ms, fn):
        """Single-shot timer owned by this window: it disappears with the window (so a replaced window never fires)."""
        t = QTimer(self); t.setSingleShot(True); t.timeout.connect(fn); t.timeout.connect(t.deleteLater); t.start(ms)

    def reload_ui(self):
        """Rebuild every page from the saved settings inside the running program (used after a reset): a fresh main
        window replaces this one on the same spot and page. No restart, the process keeps running."""
        app = QApplication.instance()
        self.save_state()
        for i in range(self.stack.count()):
            self._put(i)
        geo, cur, shown = self.geometry(), self.stack.currentIndex(), self.isVisible()
        app.setQuitOnLastWindowClosed(False)
        self._really_quit = True
        macros_engine.stop(); stop()
        for web in self.findChildren(WebCard):
            web.stop()
        if getattr(self, "sysp", None) is not None:
            self.sysp.shutdown()
        if self.tray:
            self.tray.hide(); self.tray.deleteLater()
        new = MainWindow()
        app._kheta_win = new                      # keeps the new window alive
        new.setGeometry(geo); new._go(cur); new.nav.button(cur).setChecked(True)
        if shown:
            new.show()
        for t in self.findChildren(QTimer):
            t.stop()
        self.hide(); self.deleteLater()
        app.setQuitOnLastWindowClosed(True)

    def closeEvent(self, e):
        self.save_state()
        if self.tray and self.tray.isVisible() and not getattr(self, "_really_quit", False):
            e.ignore(); self.hide()
            if not getattr(self, "_tray_told", False):
                self._tray_told = True
                self.tray.showMessage("Kheta Tool", "A makrók, a képernyő-kijelző vagy az adatnapló miatt a tálcán fut tovább. "
                                                    "Kilépés: jobb klikk az ikonon.")
            return
        macros_engine.stop(); stop()
        if getattr(self, "sysp", None) is not None:
            self.sysp.shutdown()
        QApplication.quit()
        super().closeEvent(e)

    def _upd_changed(self, v):
        self.cfg["auto_update"] = v; settings_save(self.cfg)
        if v:
            self.check_update(auto=True)

    def _can_auto(self, info):
        """Without questions only when it is safe: checksum known, no admin prompt needed, not failed in the last day."""
        import time as _t
        tried = self.cfg.get("update_try") or {}
        again = tried.get("version") == info["version"] and _t.time() - int(tried.get("time", 0)) < 24 * 3600
        return bool(self.cfg.get("auto_update", True) and can_install() and info.get("sha256") and not again and app_writable())

    def _after_update(self):
        """The first start of the new version says so."""
        done = self.cfg.pop("update_restart", None)
        if not done:
            return False
        settings_save(self.cfg)
        if done.get("version") == __version__:
            self._later(1500, lambda: self.status(f"A Kheta Tool frissült: v{__version__}"))
        return bool(done.get("hidden"))

    def _show_ready(self, version):
        self.upd_btn.setEnabled(False); self.upd_btn.setText(f"v{version} kész, a következő indításkor nyílik meg"); self.upd_btn.show()

    def check_update(self, auto):
        if getattr(self, "_upd_busy", False):
            return

        def job():
            return updater_check()

        def done(info):
            import time as _t
            self.cfg["last_update_check"] = int(_t.time()); settings_save(self.cfg)
            if not info:
                return
            self._update_info = info
            ready = self.cfg.get("update_ready") or {}
            if ready.get("version") == info["version"] and os.path.exists(ready.get("path", "")):
                self._show_ready(info["version"]); return
            self.upd_btn.setEnabled(True); self.upd_btn.setText(f"Új verzió: v{info['version']} – frissítés"); self.upd_btn.show()
            if auto and self._can_auto(info):
                self.install_update(info)
            else:
                self.offer_update(info)
        job = Job(job); job.setAutoDelete(False); self._upd_job = job
        job.signals.done.connect(done)
        job.signals.failed.connect(lambda _m: None)  # offline: try again later, silently
        self.poll_pool.start(job)

    def offer_update(self, info):
        """Tells the user about a new version (tray message + one question per version and day); the button stays visible."""
        import time as _t
        now = int(_t.time())
        last = self.cfg.get("update_offer") or {}
        if last.get("version") == info["version"] and now - int(last.get("time", 0)) < 24 * 3600:
            return
        self.cfg["update_offer"] = {"version": info["version"], "time": now}; settings_save(self.cfg)
        if self.tray and self.tray.isVisible() and not self.isVisible():
            self.tray.showMessage("Kheta Tool", f"Új verzió érhető el: v{info['version']}. Nyisd meg a programot a frissítéshez.")
            return
        if not self.isVisible():
            return
        box = QMessageBox(self); box.setWindowTitle("Új verzió érhető el")
        box.setText(f"Elérhető a Kheta Tool v{info['version']} (most: v{__version__}).")
        box.setInformativeText("Letöltöd most? A program közben nem indul újra, az új verzió a következő indításkor nyílik meg." if can_install() else "A letöltési oldalon vagy a csomagkezelővel frissíthetsz.")
        yes = box.addButton("Frissítés most" if can_install() else "Megnyitás", QMessageBox.AcceptRole)
        box.addButton("Később", QMessageBox.RejectRole)
        box.exec()
        if box.clickedButton() is yes:
            self.install_update(info)

    def install_update(self, info):
        if not info or getattr(self, "_upd_busy", False):
            return
        if not can_install():
            import webbrowser
            webbrowser.open(PAGE); return
        self._upd_busy = True
        self.upd_btn.setEnabled(False); self.upd_btn.setText("Frissítés letöltése…")

        def job():
            return updater_download(info)

        def done(path):
            self._upd_busy = False
            self.cfg["update_ready"] = {"version": info["version"], "path": path, "sha256": info.get("sha256")}
            settings_save(self.cfg)
            self._show_ready(info["version"])

        def failed(msg):
            self._upd_busy = False
            self.upd_btn.setEnabled(True); self.upd_btn.setText(f"Új verzió: v{info['version']} – frissítés")
            self.status(f"A frissítés nem sikerült: {msg}", error=True)
        job = Job(job); job.setAutoDelete(False); self._upd_dl = job
        job.signals.done.connect(done); job.signals.failed.connect(failed)
        self.poll_pool.start(job)

    COMPACT_W = 820   # window width below which the side bar shows only icons

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._compact(e.size().width() < self.COMPACT_W)
        self._tight_menu(e.size().height() < 960)

    def _tight_menu(self, on):
        """Low window: smaller buttons and gaps, so the whole menu still fits without scrolling where possible."""
        if getattr(self, "_is_tight", False) == on or not hasattr(self, "_nav_gaps"):
            return
        self._is_tight = on
        for b in self.nav_btns:
            b.setStyleSheet("padding-top: 6px; padding-bottom: 6px;" if on else "")
        for gap in self._nav_gaps:
            gap.changeSize(0, 2 if on else 6, QSizePolicy.Minimum, QSizePolicy.Fixed)
        self._nav_box.layout().setSpacing(2)
        self._nav_box.layout().invalidate()

    def _trim_now(self):
        if self.isVisible() and not self.isMinimized():
            return
        import gc
        gc.collect(); trim_memory()

    def hideEvent(self, e):
        super().hideEvent(e)
        self._later(2000, self._trim_now)

    def _compact(self, on):
        if getattr(self, "_is_compact", None) == on or not hasattr(self, "nav_btns"):
            return
        self._is_compact = on
        self.side.setFixedWidth(60 if on else 240)
        m = (8, 16, 8, 12) if on else (16, 20, 16, 16)
        self._sl.setContentsMargins(*m)
        for b in self._brand_txt:
            b.setVisible(not on)
        for cb in (self.auto, self.upd, getattr(self, "login", None), self.lang_cb, self.theme_cb):
            if cb is not None:
                cb.setVisible(not on)
        for b in self.nav_btns:
            b.setText("" if on else b._label)
        self.nav_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff if on else Qt.ScrollBarAsNeeded)

    def toast_text(self, text, ms=1600):
        if getattr(self, "_toast", None) is None:
            self._toast = Toast()
        self._toast.show_text(tr(text), ms)

    def nativeEvent(self, event_type, message):
        if event_type == b"windows_generic_MSG":
            import ctypes.wintypes
            msg = ctypes.wintypes.MSG.from_address(int(message))
            if msg.message == 0x0219:  # WM_DEVICECHANGE: something was plugged in or out
                self._rescan_timer.start()
            elif msg.message == 0x0312:  # WM_HOTKEY: the on-screen display's on/off key
                if msg.wParam == HOTKEY_ID and hasattr(self, "sysp"):
                    self.sysp.toggle_overlay()
                elif msg.wParam in MON_HK and hasattr(self, "monitor"):
                    self.monitor.on_hotkey(int(msg.wParam))
        return super().nativeEvent(event_type, message)

    def _put(self, i):
        """Puts page i into its scroll area (once). Doing this for all pages at once made the start slow."""
        sc = self.stack.widget(i)
        page = getattr(sc, "_kheta_page", None)
        if page is not None:
            sc._kheta_page = None
            sc.setWidget(page); attach(sc, page)

    def _warm_start(self):
        self._warm_i, self._warm_q = 0, []
        self._warm = QTimer(self); self._warm.setInterval(25); self._warm.timeout.connect(self._warm_step); self._warm.start()

    def _warm_step(self):
        """After the start, in slices of a few milliseconds: the other pages get their place and style, so the first
        click on them is as fast as the later ones."""
        from shiboken6 import isValid
        if QApplication.mouseButtons() != Qt.NoButton:
            return                                # the user is doing something: later
        end = time.perf_counter() + 0.006
        while self._warm_q:
            w = self._warm_q.pop()
            if isValid(w):
                w.ensurePolished()
            if time.perf_counter() > end:
                return
        if self._warm_i < self.stack.count():
            i = self._warm_i; self._warm_i += 1
            self._put(i)
            self._warm_q = self.stack.widget(i).findChildren(QWidget)
            return
        self._warm.stop(); self._warm.deleteLater()
        import gc
        gc.collect(); trim_memory()               # what only the start needed goes back, once

    def _go(self, i):
        self._put(i)
        self.stack.setCurrentIndex(i)
        rs = getattr(self.stack.widget(i), "_kheta_responsive", None)
        if rs is not None and rs.stale:          # laid out before the first frame, so nothing jumps
            rs._timer.stop(); rs.run()
        if i == self.page_index.get(self.ms) and not getattr(self, "_dpi_loaded", False) and self.supported("mouse"):
            self._dpi_loaded = True
            self.ms.read()

    def go_devices(self):
        self.go_page(self.dv)

    def _look_changed(self, _i=None):
        lang, theme = self.lang_cb.currentData(), self.theme_cb.currentData()
        if lang == LANG and theme == THEME:
            return
        self.cfg["language"], self.cfg["theme"] = lang, theme
        self.save_state()
        set_look(lang, theme)
        QApplication.instance()._kheta_zoom.apply()          # the style sheet is rebuilt in the new look
        self.reload_ui()

    def _auto_changed(self, v):
        self.cfg["apply_on_start"] = v; settings_save(self.cfg)

    def gear_for(self, dev):
        """The extended support of a scanned device, or None."""
        return next((g for g in self.gears if g.key == dev.key), None) if dev else None

    def show_gears(self, gears):
        """Cards of the connected devices with extended support; a card already shown keeps what was read."""
        sig = [(g.key, sorted(map(str, (getattr(g, a, None) for a in ("path", "paths", "long", "short"))))) for g in gears]
        if sig == self._gear_sig:
            return
        old = {repr(s): g for s, g in zip(self._gear_sig, self.gears)}
        self._gear_sig, self.gears, self.gear_cards = sig, [old.get(repr(s), g) for s, g in zip(sig, gears)], []
        for page, kind in ((self.kb, "keyboard"), (self.ms, "mouse"), (self.hs, "headset"), (self.strips, "lamp")):
            _clear(page.gear_slot.layout())
            for g in self.gears:
                if kind in g.kinds:
                    c = GearCard(self, g); self.gear_cards.append(c); page.gear_slot.layout().addWidget(c)
            page.gear_slot.setVisible(any(kind in g.kinds for g in self.gears))

    def gear_changed(self, gear):
        for c in self.gear_cards:
            if c.gear is gear:
                c.render()

    def supported(self, kind):
        d = self.pick.get(kind)
        return bool(d and d.driver)

    def _safety_rescan(self):
        """The 30 s safety-net scan; while the window sits in the tray it runs only every 2 minutes (a plugged-in
        device still triggers an immediate scan through the Windows device-change message)."""
        self._idle_scans = 0 if self.isVisible() else self._idle_scans + 1
        if self.isVisible() or self._idle_scans % 4 == 0:
            self.rescan()

    def rescan(self, manual=False):
        if self._scanning:
            self._rescan_timer.start(); return
        self._scanning = True
        bindings = copy.deepcopy(self.cfg.get("bindings", {}))
        prefer = dict(self.cfg.get("chosen", {}))
        audio = dict(self.cfg["audio"]) if self._first_scan else None

        def job():
            devs = scan(bindings)
            pick = choose(devs, prefer)
            hs = headset_mod()
            if audio is not None and IS_WIN:
                for kind in ("out", "in"):
                    try:
                        hs.list_devices(kind)       # reads the device names once, so the Headset page opens at once
                    except Exception:  # noqa: BLE001
                        pass
            if audio is not None:
                hs.configure(audio.get("out"), audio.get("in"), audio.get("hard_mute"))
            try:
                names = hs.names()
            except Exception:  # noqa: BLE001
                names = {}
            try:
                gears = gear_find()                         # only looks at the list, asks nothing from the devices
            except Exception:  # noqa: BLE001 - an odd device must not stop the scan
                traceback.print_exc()
                gears = []
            return devs, pick, names, gears
        job = Job(job); job.setAutoDelete(False); self._scan_job = job
        job.signals.done.connect(lambda res: self._scanned(res, manual))
        job.signals.failed.connect(lambda msg: (setattr(self, "_scanning", False), self.status(f"Hiba: {msg}", error=True)))
        self.poll_pool.start(job)

    def _scanned(self, res, manual):
        self._scanning = False
        devs, pick, names, gears = res
        self.show_gears(gears)
        old = {k: (d.key if d else None, bool(d and d.driver)) for k, d in self.pick.items()}
        self.devices, self.pick = devs, pick
        self.kb.set_device(pick.get("keyboard")); self.ms.set_device(pick.get("mouse"))
        for kind, ch in self.choosers.items():
            ch.set_devices(devs, pick.get(kind))
        self.hs.set_names()
        self.dv.show_devices(devs, pick, names)
        self._audio_out = names.get("out")
        first, self._first_scan = self._first_scan, False
        if not first and self._orgb_asleep and not self.openrgb_known_empty():
            self.start_openrgb()                    # a new part: OpenRGB looks at it
        if first:
            # every route on: OpenRGB starts by itself when it is downloaded and a device has no own driver
            need = any(not d.driver for d in devs if d.kind in ("keyboard", "mouse")) or bool(names.get("out"))
            auto = self.cfg.get("auto_routes", True) and need and openrgb_installed()
            want = bool(self.cfg["openrgb"].get("enabled") or auto)
            asleep = want and self.openrgb_known_empty()
            self.start_openrgb(only_if_running=asleep or not want)
            self._orgb_asleep = asleep
            if asleep:
                self.dv.show_rgb([], False)
            n_full = sum(1 for k in ("keyboard", "mouse") if self.supported(k))
            n_all = sum(1 for k in ("keyboard", "mouse") if pick.get(k)) + (1 if names.get("out") or names.get("in") else 0)
            self.status(f"{n_all} eszköz felismerve, ebből {n_full} teljes világítás-támogatással.")
            if not self.cfg.get("scanned_once"):
                self.cfg["scanned_once"] = True; settings_save(self.cfg)
                self.go_devices()  # first start: show what was found
            self._go(self.stack.currentIndex())   # the page restored from last time may need the device (mouse DPI levels)
            if self.cfg.get("apply_on_start", True):
                self.apply_saved()
                self.strips.apply_saved()
            return
        if manual:
            self.status("Újraszkennelés kész.")
        # a newly plugged-in supported mouse has lost its RAM lighting: send the saved lighting again
        if self.cfg.get("apply_on_start", True) and self.supported("mouse"):
            new = (pick["mouse"].key, True)
            if old.get("mouse") != new:
                self.run(apply_mouse, self.cfg["mouse"], ok="Egér csatlakoztatva, világítás visszaállítva.", coalesce="mouse")

    def apply_combo(self, c):
        self.cfg["keyboard"] = copy.deepcopy(c["keyboard"]); self.cfg["mouse"] = copy.deepcopy(c["mouse"])
        settings_save(self.cfg)
        self.kb.load(self.cfg["keyboard"]); self.ms.load(self.cfg["mouse"])
        k, m = self.cfg["keyboard"], self.cfg["mouse"]
        extra = apply_combo_everywhere(self, c)  # OpenRGB devices (headset, case, ...) and LED strips
        if not (self.supported("mouse") or self.supported("keyboard")):
            if extra:
                self.status(f"„{c['name']}” alkalmazva ({extra} további eszközön).")
            else:
                self.status("Nincs támogatott világítású eszköz csatlakoztatva.", error=True)
            return
        # mouse first: it is instant, the keyboard needs ~0.6 s
        if self.supported("mouse"):
            self.run(apply_mouse, m, coalesce="mouse", ok=None if self.supported("keyboard") else f"„{c['name']}” alkalmazva.")
        if self.supported("keyboard"):
            self.run(apply_keyboard, k, ok=f"„{c['name']}” alkalmazva.", coalesce="kb")

    def apply_saved(self):
        k, m = self.cfg["keyboard"], self.cfg["mouse"]
        do_m, do_k = self.supported("mouse"), self.supported("keyboard")

        def job():
            msgs = []
            if do_m:
                apply_mouse(m); msgs.append("egér")
            if do_k:
                apply_keyboard(k, if_changed=True); msgs.append("billentyűzet")
            return msgs
        if do_m or do_k:
            self.run(job, done=lambda msgs: self.status(f"Mentett világítás betöltve: {', '.join(msgs)}."))

    def status(self, text, error=False):
        if self._really_quit:              # closed or replaced: a late job must not touch it
            return
        self.status_lbl.setText(no_dot(text))
        self.status_lbl.setStyleSheet("color: #f2777a;" if error else "color: #a1a1a6;")
        self._status_t.stop()
        if not error and not text.endswith("…"):               # a finished step does not stay there for ever
            self._status_t.start(8000)

    def run(self, fn, *a, ok=None, done=None, fail=None, coalesce=None, **kw):
        """Run a device job on the worker thread. Jobs with the same `coalesce` key replace each other
        while waiting, so fast slider/colour changes send only the newest state. fail(): called after an error."""
        if coalesce:
            inner = fn
            token = object()
            self._latest[coalesce] = token

            def fn(*args, **kwargs):  # noqa: F811 - wraps the original
                if self._latest.get(coalesce) is not token:
                    return None  # a newer request superseded this one
                return inner(*args, **kwargs)
        job = Job(fn, *a, **kw)
        self.status_lbl.setText("Folyamatban…"); self.status_lbl.setStyleSheet("color: #a1a1a6;")

        def finished(res):
            if self._really_quit:
                return
            try:
                if done:
                    done(res)
            except Exception:  # noqa: BLE001 - a page that cannot show the result must not leave "in progress" behind
                traceback.print_exc()
            if ok:
                self.status(ok)
            elif len(self._jobs) <= 1 and self.status_lbl.text() == tr("Folyamatban…"):
                self.status_lbl.setText("")  # a silent job finished: do not leave "in progress" on screen
        self._jobs.add(job)
        job.setAutoDelete(False)
        job.signals.done.connect(finished)
        job.signals.failed.connect(lambda msg: self._really_quit or ((fail or bool)(), self.status(f"Hiba: {msg}", error=True)))
        job.signals.done.connect(lambda *_: self._jobs.discard(job))
        job.signals.failed.connect(lambda *_: self._jobs.discard(job))
        self.pool.start(job)


from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QToolTip
import re


class TextZoom(QObject):
    """Ctrl + mouse wheel (or Ctrl +, Ctrl -, Ctrl 0) zooms only the TEXT of the program, 10-500 % in 10 % steps,
    default 100 %. Windows and layouts keep their size. Saved as settings["text_zoom"]."""
    MIN, MAX, STEP = 10, 500, 10
    _px = re.compile(r"font-size:\s*(\d+(?:\.\d+)?)px")

    def __init__(self, app, percent=100):
        super().__init__(app)
        self.app, self.percent = app, int(percent)
        self.base_pt = app.font().pointSizeF() if app.font().pointSizeF() > 0 else 9.0
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(70); self._timer.timeout.connect(self.apply)
        self._save_timer = QTimer(self); self._save_timer.setSingleShot(True); self._save_timer.setInterval(600); self._save_timer.timeout.connect(self.save)
        orig = QWidget.setStyleSheet
        me = self

        def setStyleSheet(w, sheet):                      # every inline "font-size:Npx" follows the zoom
            if "font-size" in sheet or (THEME == "light" and "#" in sheet):
                w._ks_sheet = sheet
                sheet = me.scale_css(sheet)
            elif hasattr(w, "_ks_sheet"):
                del w._ks_sheet
            orig(w, sheet)
        QWidget.setStyleSheet = setStyleSheet
        self._orig = orig
        app._kheta_wrap.zoom = self        # gets its events from the one application-wide filter

    def scale_css(self, css):
        css = theme_css(css)
        k = self.percent / 100.0
        return self._px.sub(lambda m: "font-size:%dpx" % max(1, round(float(m.group(1)) * k)), css)

    def apply(self):
        app = self.app
        app.setStyleSheet(self.scale_css(STYLE))
        f = app.font(); f.setPointSizeF(max(1.0, self.base_pt * self.percent / 100.0)); app.setFont(f)
        for w in app.allWidgets():
            sh = getattr(w, "_ks_sheet", None)
            if sh is not None:
                self._orig(w, self.scale_css(sh))

    def set_percent(self, v, show=True):
        v = max(self.MIN, min(self.MAX, int(round(v / self.STEP)) * self.STEP))
        if v == self.percent:
            return
        self.percent = v
        self._timer.start(); self._save_timer.start()
        if show:
            QToolTip.showText(QCursor.pos(), f"Szöveg: {v}%")

    def save(self):
        d = settings_load(); d["text_zoom"] = self.percent; settings_save(d)
        for w in self.app.topLevelWidgets():
            if isinstance(w, MainWindow):
                w.cfg["text_zoom"] = self.percent

    def handle(self, t, ev):
        """Ctrl + wheel / plus / minus / 0 (called by the application-wide filter only while Ctrl is held)."""
        if t == QEvent.Wheel:
            d = ev.angleDelta().y()
            if d:
                self.set_percent(self.percent + (self.STEP if d > 0 else -self.STEP))
            return True
        if t == QEvent.KeyPress:
            k = ev.key()
            if k in (Qt.Key_Plus, Qt.Key_Equal):
                self.set_percent(self.percent + self.STEP); return True
            if k in (Qt.Key_Minus, Qt.Key_Underscore):
                self.set_percent(self.percent - self.STEP); return True
            if k == Qt.Key_0:
                self.set_percent(100); return True
        return False


class OneInstance(QObject):
    """One running program per settings folder: two would overwrite each other's settings and run every macro twice.
    A second start only asks the first one to come forward."""

    def __init__(self):
        super().__init__()
        from PySide6.QtCore import QLockFile
        self.dir = config_dir() / "run"; self.ask = self.dir / "show"
        try:
            self.dir.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass
        self.lock = QLockFile(str(self.dir / "lock")); self.lock.setStaleLockTime(0)     # stale only when its process is gone
        self.watch = None

    def first(self, show=True):
        """True: this process may run. False: another one runs and was asked to show itself."""
        from PySide6.QtCore import QLockFile
        if self.lock.tryLock(0) or self.lock.error() != QLockFile.LockFailedError:   # (a folder without write access never blocks the start)
            self.ask.unlink(missing_ok=True) if self.ask.exists() else None
            return True
        if not show:
            return False
        try:
            if IS_WIN:
                import ctypes
                ctypes.windll.user32.AllowSetForegroundWindow(-1)      # the running one may take the foreground
            self.ask.touch()
        except OSError:
            return True
        end = time.monotonic() + 5
        while time.monotonic() < end:
            if self.lock.tryLock(50):                                  # it was just closing
                return True
            if not self.ask.exists():
                return False
        return True                                                    # it hangs: better a second window than none

    def listen(self, fn):
        from PySide6.QtCore import QFileSystemWatcher
        self.watch = QFileSystemWatcher([str(self.dir)], self)
        self.watch.directoryChanged.connect(lambda _p: self._asked(fn))
        self._asked(fn)

    def _asked(self, fn):
        if self.ask.exists():
            try:
                self.ask.unlink()
            except OSError:
                pass
            fn()


def main():
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Kheta.Tool")  # own taskbar icon
    sys.setswitchinterval(0.001)     # background work hands the interpreter back to the window sooner (5 ms by default)
    app = QApplication(sys.argv)
    app.setApplicationName("Kheta Tool")
    app._kheta_one = one = OneInstance()
    if not one.first(show="--minimized" not in sys.argv):
        return
    if install_ready("--minimized" in sys.argv):
        return
    set_look()
    install_dialogs()
    responsive_install(app)
    if IS_LINUX:
        app.setDesktopFileName("kheta-tool")  # matches kheta-tool.desktop: icon and name in the task bar (Wayland too)
    app.setWindowIcon(logo_icon())
    app._kheta_zoom = TextZoom(app, int((settings_load().get("text_zoom") or 100)))
    app._kheta_zoom.apply()
    w = MainWindow()
    app._kheta_win = w

    def save_everything(*_a):
        try:
            app._kheta_win.save_state()
        except Exception:  # noqa: BLE001
            pass
    app.aboutToQuit.connect(save_everything)
    try:
        app.commitDataRequest.connect(save_everything)   # Windows sign-out / shutdown: write before the session ends
    except (AttributeError, RuntimeError):
        pass
    hidden = w._after_update()
    if "--minimized" in sys.argv or hidden:  # started with Windows: restore the lighting quietly on the taskbar
        w.showMinimized()
    elif getattr(w, "_want_max", False):
        w.showMaximized()
    else:
        w.show()

    one.listen(lambda: app._kheta_win._restore())
    sys.exit(app.exec())


# ==============================================================================
# datalog.py
# ==============================================================================
# Continuous data log: the values of the System page (load, temperatures, power, fans, ...) written to a plain
# text file, one line per sample, with critical values called out. Same code on Windows and Linux.
#
# File: <folder>/kheta-YYYY-MM-DD.txt  (a new file every day; files older than `keep_days` are deleted; a file that
# grows past 40 MB is continued in kheta-YYYY-MM-DD-2.txt ...). Default folder: the program's data folder
# (Windows %LOCALAPPDATA%\Kheta Tool\logs, Linux ~/.local/share/kheta-tool/logs).
#
# Line format:
#   2026-12-14 17:02:03  CPU 23% | CPU hő 65 °C | GPU 13 % | Gép 122 W
#   2026-12-14 17:02:05  !!! KRITIKUS  CPU hő 96 °C (határ 90 °C) | CPU 99% | ...
#   2026-12-14 17:02:05  >>> KRITIKUS KEZDET: CPU hő 96 °C (határ 90 °C)
#   2026-12-14 17:02:19  <<< RENDBEN: CPU hő 71 °C (kritikus volt 14 mp-ig, csúcs 97 °C)
# Temperatures are critical at once; loads (CPU, memory) when they stay above the limit for 3 samples in a row, so a
# short spike does not raise an alarm.
import glob
import os
import re
import time


datalog_DEFAULTS = {
    "enabled": False,
    "interval": 5,            # seconds between lines
    "dir": "",                # empty = the default folder
    "items": ["cpu", "cpu_temp", "gpu", "gpu_temp", "ram", "pw_wall", "pw_dc", "pw_energy"],
    "all": False,             # log every measured value instead of the chosen ones
    "keep_days": 14,
    "limits": {"cpu_temp": 90, "gpu_temp": 85, "temp": 90, "cpu": 98, "ram": 95, "pw_wall": 0},   # 0 = no limit
}
datalog_INTERVALS = {1: "1 mp", 2: "2 mp", 5: "5 mp", 10: "10 mp", 30: "30 mp", 60: "1 perc", 300: "5 perc"}
LIMIT_NAMES = {"cpu_temp": ("Processzor hőmérséklete", "°C"), "gpu_temp": ("Videókártya hőmérséklete", "°C"),
               "temp": ("Többi hőmérséklet (alaplap, lemez, ...)", "°C"), "cpu": ("Processzor terhelése", "%"),
               "ram": ("Memória használata", "%"), "pw_wall": ("Fogyasztás a konnektorból (0 = nincs határ)", "W")}
SUSTAINED = 3
datalog_MAX_BYTES = 40 * 1024 * 1024
_datalog_NUM = re.compile(r"-?\d+(?:[.,]\d+)?")


def cfg_of(cfg):
    o = dict(datalog_DEFAULTS); o.update(cfg.get("datalog") or {})
    o["limits"] = {**datalog_DEFAULTS["limits"], **(o.get("limits") or {})}
    if o.get("keep_days") == 30:        # the old default (2.6.0) -> 14 days
        o["keep_days"] = 14
    return o


def default_dir():
    return os.path.join(data_dir(), "logs")


def number(text):
    m = _datalog_NUM.search(re.sub(r"<[^>]+>", "", text or ""))
    return float(m.group(0).replace(",", ".")) if m else None


def limit_for(mid, limits):
    """(key, limit) of the critical limit that applies to a value id, or None."""
    if mid in ("cpu_temp", "gpu_temp", "cpu", "ram", "pw_wall"):
        key = mid
    elif mid.startswith("t:"):
        key = "temp"
    else:
        return None
    lim = limits.get(key) or 0
    return (key, lim) if lim > 0 else None


class DataLog:
    def __init__(self, cfg):
        self.cfg = cfg                 # the live dict (cfg_of(...)), replaced by configure()
        self.path = None
        self._last = 0.0
        self._streak = {}              # id -> consecutive samples above the limit
        self._crit = {}                # id -> (start time, peak value) while critical
        self.error = None
        self.levels = {}               # id -> the number a limit is compared with, when the text shows another unit (memory: GB, limit in %)
        self.lines = 0
        self._pruned = None

    def configure(self, cfg):
        self.cfg = cfg
        self._last = 0.0

    # -- file handling
    def folder(self):
        return self.cfg.get("dir") or default_dir()

    def _file(self, now):
        base = os.path.join(self.folder(), time.strftime("kheta-%Y-%m-%d", time.localtime(now)))
        n = 1
        while True:
            p = base + ("" if n == 1 else f"-{n}") + ".txt"
            if not os.path.exists(p) or os.path.getsize(p) < datalog_MAX_BYTES:
                return p
            n += 1

    def _prune(self, now):
        """Deletes only the daily files whose date (in the file name) is more than `keep_days` days old."""
        keep = int(self.cfg.get("keep_days") or 0)
        if keep <= 0:
            return
        limit = time.strftime("%Y-%m-%d", time.localtime(now - keep * 86400))
        for p in glob.glob(os.path.join(self.folder(), "kheta-*.txt")):
            m = re.match(r"kheta-(\d{4}-\d{2}-\d{2})(?:-\d+)?\.txt$", os.path.basename(p))
            if m and m.group(1) < limit:
                try:
                    os.remove(p)
                except OSError:
                    pass

    def _write(self, now, lines, header):
        path = self._file(now)
        new = not os.path.exists(path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            if new:
                f.write(header)
            f.write("\n".join(lines) + "\n")
        self.path = path
        day = time.strftime("%Y-%m-%d", time.localtime(now))
        if day != self._pruned:            # once a day (and at the first write after start-up)
            self._pruned = day
            self._prune(now)

    def _header(self, names, now):
        lim = ", ".join(f"{tr(LIMIT_NAMES[k][0])} ≥ {v} {LIMIT_NAMES[k][1]}" for k, v in self.cfg["limits"].items() if v)
        if LANG == "en":
            return (f"# Kheta Tool {__version__} data log – {OS_NAME} – {time.strftime('%Y-%m-%d', time.localtime(now))}\n"
                    f"# Sampling: every {self.cfg.get('interval', 5)} s. Critical limits: {lim or 'none'}.\n"
                    f"# line starting with '!!!' = critical value; '>>>' / '<<<' = start / end of the critical state.\n"
                    f"# Values: {', '.join(tr(n) for n in names)}\n")
        return (f"# Kheta Tool {__version__} adatnapló – {OS_NAME} – {time.strftime('%Y-%m-%d', time.localtime(now))}\n"
                f"# Mintavétel: {self.cfg.get('interval', 5)} mp. Kritikus határok: {lim or 'nincs'}.\n"
                f"# '!!!' kezdetű sor = kritikus érték; '>>>' / '<<<' = a kritikus állapot kezdete / vége.\n"
                f"# Értékek: {', '.join(names)}\n")

    # -- sampling
    def due(self, now=None):
        return self.cfg.get("enabled") and not 0 <= (now or time.time()) - self._last < max(1, int(self.cfg.get("interval", 5))) - 0.2

    def sample(self, metrics, names, now=None):
        """metrics: {id: (short, text, colour)}; names: {id: long name}. Writes one line when it is time.
        Returns the list of critical items that just started: [(id, text)] (for a notification), or None."""
        now = now or time.time()
        if not self.due(now):
            return None
        self._last = now
        want = list(metrics) if self.cfg.get("all") else [m for m in self.cfg.get("items", []) if m in metrics]
        limits = self.cfg["limits"]
        # the limits also watch values that are not in the line (a hot sensor must never be missed)
        watch = set(want) | {m for m in metrics if limit_for(m, limits)}
        started, events, bad = [], [], {}
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now))
        en = LANG == "en"
        for mid in sorted(watch):
            lf = limit_for(mid, limits)
            v = self.levels.get(mid, number(metrics[mid][1])) if mid in metrics else None
            if not lf or v is None:
                self._streak.pop(mid, None)
                continue
            key, lim = lf
            over = v >= lim
            self._streak[mid] = self._streak.get(mid, 0) + 1 if over else 0
            need = SUSTAINED if key in ("cpu", "ram") else 1
            unit = LIMIT_NAMES[key][1]
            label = tr(names.get(mid) or metrics[mid][0])
            if over and self._streak[mid] >= need:
                bad[mid] = f"{label} {metrics[mid][1]} ({'limit' if en else 'határ'} {lim} {unit})"
                if mid not in self._crit:
                    self._crit[mid] = [now, v]
                    started.append((mid, bad[mid]))
                    events.append(f"{ts}  >>> {'CRITICAL START' if en else 'KRITIKUS KEZDET'}: {bad[mid]}")
                self._crit[mid][1] = max(self._crit[mid][1], v)
            elif mid in self._crit and not over:
                t0, peak = self._crit.pop(mid)
                how = (f"critical for {int(now - t0)} s, peak" if en else f"kritikus volt {int(now - t0)} mp-ig, csúcs")
                events.append(f"{ts}  <<< {'OK' if en else 'RENDBEN'}: {label} {metrics[mid][1]} ({how} {peak:g} {unit})")
        parts = [f"{tr(metrics[m][0])} {_datalog_plain(metrics[m][1])}" for m in want if m in metrics]
        if bad:
            line = f"{ts}  !!! {'CRITICAL' if en else 'KRITIKUS'}  " + "; ".join(bad.values()) + (" | " + " | ".join(parts) if parts else "")
        else:
            line = f"{ts}  " + " | ".join(parts)
        try:
            self._write(now, events + [line], self._header([metrics[m][0] for m in want if m in metrics], now))
            self.lines += 1
            self.error = None
        except OSError as e:
            self.error = e.strerror or str(e)
        return started


def _datalog_plain(t):
    return re.sub(r"<[^>]+>", "", t or "").replace("\n", " ")


# ==============================================================================
# display  (devices/display_win.py on Windows, devices/display_linux.py on Linux)
# ==============================================================================
if IS_WIN:
    # Windows display settings through the official Win32 APIs (ctypes, no extra packages):
    #   modes / orientation / position     EnumDisplaySettingsEx, ChangeDisplaySettingsEx
    #   topology (extend, clone, ...)      SetDisplayConfig
    #   names, HDR, bit depth, SDR level   QueryDisplayConfig + DisplayConfigGet/SetDeviceInfo
    #   scaling (100-500 %)                DisplayConfig DPI-scale info (the call Windows Settings itself uses)
    #   brightness, contrast, RGB, ...     DDC/CI through dxva2 (monitors that allow it) or WMI for laptop panels
    #   night filter, gamma                SetDeviceGammaRamp
    #   text size, ClearType, VRR, auto HDR   per-user registry values + SystemParametersInfo
    # Every function returns plain dicts / values and never raises for a missing feature (None / False instead).
    import ctypes
    import math
    import os
    import re
    import subprocess
    import winreg
    from ctypes import wintypes as W

    display_user32, display_gdi32 = ctypes.windll.user32, ctypes.windll.gdi32
    display_dxva2 = ctypes.windll.dxva2
    display_NO_WINDOW = 0x08000000
    display_IS_SUPPORTED = True
    display_FEATURES = {"mode", "orient", "scale", "hdr", "sdr", "ddc", "filter", "topology", "primary", "place", "enable", "text",
                "cleartype", "gpu", "profile", "identify"}


    class display_DEVMODE(ctypes.Structure):
        _fields_ = [("dmDeviceName", ctypes.c_wchar * 32), ("dmSpecVersion", W.WORD), ("dmDriverVersion", W.WORD),
                    ("dmSize", W.WORD), ("dmDriverExtra", W.WORD), ("dmFields", W.DWORD),
                    ("dmPositionX", ctypes.c_long), ("dmPositionY", ctypes.c_long), ("dmDisplayOrientation", W.DWORD),
                    ("dmDisplayFixedOutput", W.DWORD), ("dmColor", ctypes.c_short), ("dmDuplex", ctypes.c_short),
                    ("dmYResolution", ctypes.c_short), ("dmTTOption", ctypes.c_short), ("dmCollate", ctypes.c_short),
                    ("dmFormName", ctypes.c_wchar * 32), ("dmLogPixels", W.WORD), ("dmBitsPerPel", W.DWORD),
                    ("dmPelsWidth", W.DWORD), ("dmPelsHeight", W.DWORD), ("dmDisplayFlags", W.DWORD),
                    ("dmDisplayFrequency", W.DWORD), ("dmICMMethod", W.DWORD), ("dmICMIntent", W.DWORD),
                    ("dmMediaType", W.DWORD), ("dmDitherType", W.DWORD), ("dmReserved1", W.DWORD),
                    ("dmReserved2", W.DWORD), ("dmPanningWidth", W.DWORD), ("dmPanningHeight", W.DWORD)]


    class display_DISPLAY_DEVICE(ctypes.Structure):
        _fields_ = [("cb", W.DWORD), ("DeviceName", ctypes.c_wchar * 32), ("DeviceString", ctypes.c_wchar * 128),
                    ("StateFlags", W.DWORD), ("DeviceID", ctypes.c_wchar * 128), ("DeviceKey", ctypes.c_wchar * 128)]


    class display_LUID(ctypes.Structure):
        _fields_ = [("Low", W.DWORD), ("High", ctypes.c_long)]


    class display_HDR(ctypes.Structure):
        _fields_ = [("type", W.DWORD), ("size", W.DWORD), ("adapter", display_LUID), ("id", W.UINT)]


    class display_SRC_NAME(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("name", ctypes.c_wchar * 32)]


    class display_TGT_NAME(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("flags", W.UINT), ("tech", W.DWORD), ("mfg", W.WORD), ("prod", W.WORD),
                    ("conn", W.UINT), ("friendly", ctypes.c_wchar * 64), ("path", ctypes.c_wchar * 128)]


    class display_ADV_COLOR(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("value", W.UINT), ("encoding", W.DWORD), ("bits", W.UINT)]


    class display_SET_ADV(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("value", W.UINT)]


    class display_SDR_WHITE(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("level", W.ULONG), ("final", ctypes.c_ubyte)]


    class display_DPI_GET(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("min", ctypes.c_int), ("cur", ctypes.c_int), ("max", ctypes.c_int)]


    class display_DPI_SET(ctypes.Structure):
        _fields_ = [("h", display_HDR), ("rel", ctypes.c_int)]


    class display_RECT(ctypes.Structure):
        _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]


    class display_MONITORINFOEX(ctypes.Structure):
        _fields_ = [("cb", W.DWORD), ("rc", display_RECT), ("work", display_RECT), ("flags", W.DWORD), ("dev", ctypes.c_wchar * 32)]


    class display_PHYS(ctypes.Structure):
        _pack_ = 1
        _fields_ = [("h", W.HANDLE), ("desc", ctypes.c_wchar * 128)]


    class display_PATH(ctypes.Structure):          # DISPLAYCONFIG_PATH_INFO (72 bytes)
        _fields_ = [("sAdapter", display_LUID), ("sId", W.UINT), ("sModeIdx", W.UINT), ("sFlags", W.UINT),
                    ("tAdapter", display_LUID), ("tId", W.UINT), ("tModeIdx", W.UINT), ("tTech", W.UINT), ("tRot", W.UINT),
                    ("tScaling", W.UINT), ("tRateN", W.UINT), ("tRateD", W.UINT), ("tOrder", W.UINT),
                    ("tAvail", W.BOOL), ("tFlags", W.UINT), ("flags", W.UINT)]


    display_MODE_T = ctypes.c_ubyte * 64
    display_DM_POSITION, display_DM_ORIENT, display_DM_BITS, display_DM_W, display_DM_H, display_DM_FREQ = 0x20, 0x80, 0x40000, 0x80000, 0x100000, 0x400000
    display_CDS_UPDATEREGISTRY, display_CDS_NORESET, display_CDS_SET_PRIMARY, display_CDS_TEST = 1, 0x10000000, 0x10, 2
    display_DISP_CHANGE_OK = 0
    display_ORIENT_NAMES = {0: "Fekvő", 1: "Álló", 2: "Fekvő, fordított", 3: "Álló, fordított"}
    display_DPI_LIST = (100, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500)
    display_TOPO = {"extend": 0x4, "clone": 0x2, "internal": 0x1, "external": 0x8}

    display_user32.EnumDisplaySettingsExW.argtypes = [W.LPCWSTR, W.DWORD, ctypes.POINTER(display_DEVMODE), W.DWORD]
    display_user32.ChangeDisplaySettingsExW.argtypes = [W.LPCWSTR, ctypes.POINTER(display_DEVMODE), W.HWND, W.DWORD, W.LPVOID]
    display_user32.EnumDisplayDevicesW.argtypes = [W.LPCWSTR, W.DWORD, ctypes.POINTER(display_DISPLAY_DEVICE), W.DWORD]
    display_user32.GetMonitorInfoW.argtypes = [W.HMONITOR, ctypes.POINTER(display_MONITORINFOEX)]


    display_P = ctypes.POINTER
    display_dxva2.GetNumberOfPhysicalMonitorsFromHMONITOR.argtypes = [W.HMONITOR, display_P(W.DWORD)]
    display_dxva2.GetPhysicalMonitorsFromHMONITOR.argtypes = [W.HMONITOR, W.DWORD, display_P(display_PHYS)]
    display_dxva2.DestroyPhysicalMonitors.argtypes = [W.DWORD, display_P(display_PHYS)]
    display_dxva2.GetVCPFeatureAndVCPFeatureReply.argtypes = [W.HANDLE, ctypes.c_ubyte, display_P(W.DWORD), display_P(W.DWORD), display_P(W.DWORD)]
    display_dxva2.SetVCPFeature.argtypes = [W.HANDLE, ctypes.c_ubyte, W.DWORD]
    display_user32.EnumDisplayMonitors.argtypes = [W.HDC, display_P(display_RECT), ctypes.c_void_p, W.LPARAM]
    display_gdi32.CreateDCW.argtypes = [W.LPCWSTR, W.LPCWSTR, W.LPCWSTR, ctypes.c_void_p]
    display_gdi32.CreateDCW.restype = ctypes.c_void_p
    display_gdi32.SetDeviceGammaRamp.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    display_gdi32.DeleteDC.argtypes = [ctypes.c_void_p]


    def _display_dm(dev, idx=-1):
        m = display_DEVMODE(); m.dmSize = ctypes.sizeof(display_DEVMODE)
        ok = display_user32.EnumDisplaySettingsExW(dev, idx, ctypes.byref(m), 0)
        return m if ok else None


    # ------------------------------------------------------------------ DisplayConfig plumbing
    def _display_paths():
        np_, nm = W.UINT(), W.UINT()
        if ctypes.windll.user32.GetDisplayConfigBufferSizes(2, ctypes.byref(np_), ctypes.byref(nm)) != 0:
            return []
        paths, modes = (display_PATH * np_.value)(), (display_MODE_T * max(1, nm.value))()
        if ctypes.windll.user32.QueryDisplayConfig(2, ctypes.byref(np_), paths, ctypes.byref(nm), modes, None) != 0:
            return []
        return list(paths)[:np_.value]


    def _display_info(struct, typ, adapter, ident):
        struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ, ctypes.sizeof(struct), adapter, ident
        return ctypes.windll.user32.DisplayConfigGetDeviceInfo(ctypes.byref(struct)) == 0


    def _display_set_info(struct, typ, adapter, ident):
        struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ, ctypes.sizeof(struct), adapter, ident
        return ctypes.windll.user32.DisplayConfigSetDeviceInfo(ctypes.byref(struct)) == 0


    def _display_gdi_for_path(p):
        s = display_SRC_NAME()
        return s.name if _display_info(s, 1, p.sAdapter, p.sId) else ""


    def _display_path_for(dev):
        for p in _display_paths():
            if _display_gdi_for_path(p).lower() == dev.lower():
                return p
        return None


    def _display_edid(device_path):
        """Raw EDID bytes for a monitorDevicePath like \\\\?\\DISPLAY#DELA0A5#5&1234&0&UID4352#{guid}."""
        try:
            parts = device_path.split("#")
            key = rf"SYSTEM\CurrentControlSet\Enum\DISPLAY\{parts[1]}\{parts[2]}\Device Parameters"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key) as k:
                return bytes(winreg.QueryValueEx(k, "EDID")[0])
        except OSError:
            return b""


    def _display_parse_edid(e):
        out = {}
        if len(e) >= 128:
            m = (e[8] << 8) | e[9]
            out["maker_id"] = "".join(chr(((m >> s) & 31) + 64) for s in (10, 5, 0))
            out["week"], out["year"] = e[16], 1990 + e[17]
            out["w_cm"], out["h_cm"] = e[21], e[22]
            if e[21] and e[22]:
                out["inch"] = round(math.hypot(e[21], e[22]) / 2.54, 1)
            for i in range(54, 126, 18):
                blk = e[i:i + 18]
                if blk[:3] == b"\0\0\0" and blk[3] in (0xFC, 0xFF):
                    txt = blk[5:].split(b"\n")[0].decode("latin-1").strip()
                    out["model" if blk[3] == 0xFC else "serial"] = txt
        return out


    _display_MAKERS = {"DEL": "Dell", "DLL": "Dell", "GSM": "LG", "LGD": "LG (laptop)", "SAM": "Samsung", "SEC": "Samsung", "AUS": "ASUS",
               "ACI": "ASUS", "ACR": "Acer", "BNQ": "BenQ", "MSI": "MSI", "GBT": "Gigabyte", "AOC": "AOC", "PHL": "Philips",
               "HWP": "HP", "HPN": "HP", "LEN": "Lenovo", "VSC": "ViewSonic", "IVM": "Iiyama", "NEC": "NEC", "EIZ": "EIZO",
               "SNY": "Sony", "PAN": "Panasonic", "TOS": "Toshiba", "MEI": "Panasonic", "APP": "Apple", "HSD": "Hannspree",
               "CMN": "Innolux (laptop)", "BOE": "BOE (laptop)", "AUO": "AUO (laptop)",
               "SHP": "Sharp", "XMI": "Xiaomi", "HKC": "HKC", "KOS": "KDS", "MAX": "Maxdata", "FUS": "Fujitsu"}
    _display_TECH = {0: "VGA", 1: "S-Video", 2: "Composite", 3: "Component", 4: "DVI", 5: "HDMI", 6: "LVDS", 8: "D-Sub", 9: "SDI",
             10: "DisplayPort", 11: "DisplayPort", 12: "UDI", 13: "UDI", 14: "SDTV dongle", 15: "Miracast",
             16: "Indirect (vezetéknélküli)", 17: "Indirect (kábeles)", 0x80000000: "Belső panel"}


    # ------------------------------------------------------------------ reading
    def display_monitors():
        """All attached monitors with everything we can read. Slow-ish (tens of ms), call from a worker thread."""
        out, i = [], 0
        while True:
            d = display_DISPLAY_DEVICE(); d.cb = ctypes.sizeof(d)
            if not display_user32.EnumDisplayDevicesW(None, i, ctypes.byref(d), 0):
                break
            i += 1
            if not (d.StateFlags & 1):          # not attached to the desktop
                continue
            out.append(_display_one(d))
        return out


    def _display_one(d):
        dev = d.DeviceName
        m = _display_dm(dev)
        cur = {"w": m.dmPelsWidth, "h": m.dmPelsHeight, "hz": m.dmDisplayFrequency, "bits": m.dmBitsPerPel,
               "orient": m.dmDisplayOrientation} if m else {}
        pos = (m.dmPositionX, m.dmPositionY) if m else (0, 0)
        modes, seen, k = [], set(), 0
        while True:
            mm = _display_dm(dev, k)
            if not mm:
                break
            k += 1
            key = (mm.dmPelsWidth, mm.dmPelsHeight, mm.dmDisplayFrequency)
            if key not in seen and mm.dmBitsPerPel >= 32:
                seen.add(key); modes.append(key)
        info = {"dev": dev, "primary": bool(d.StateFlags & 4), "x": pos[0], "y": pos[1], "cur": cur,
                "modes": sorted(modes, reverse=True), "name": "", "maker": "", "model": "", "inch": None, "serial": "",
                "year": None, "tech": "", "hdr": None, "bits_color": None, "scale": None, "sdr": None}
        p = _display_path_for(dev)
        if p:
            t = display_TGT_NAME()
            if _display_info(t, 2, p.tAdapter, p.tId):
                info["name"] = t.friendly or ""
                info["tech"] = _display_TECH.get(t.tech & 0xFFFFFFFF, "")
                e = _display_parse_edid(_display_edid(t.path)); info["edid"] = e
                info["model"] = e.get("model", ""); info["inch"] = e.get("inch"); info["serial"] = e.get("serial", "")
                info["maker"] = e.get("maker_id", ""); info["year"] = e.get("year"); info["size_cm"] = (e.get("w_cm"), e.get("h_cm"))
                info["path"] = t.path
            a = display_ADV_COLOR()
            if _display_info(a, 9, p.tAdapter, p.tId):
                info["hdr"] = {"supported": bool(a.value & 1), "enabled": bool(a.value & 2),
                               "forced_off": bool(a.value & 8)}
                info["bits_color"] = a.bits or None
            s = display_SDR_WHITE()
            if info["hdr"] and info["hdr"]["enabled"] and _display_info(s, 11, p.tAdapter, p.tId):
                info["sdr"] = s.level
            g = display_DPI_GET()
            if _display_info_raw(g, 0xFFFFFFFD, p.sAdapter, p.sId):
                rec = abs(g.min)
                info["scale"] = {"list": [x for x in display_DPI_LIST[rec + g.min:rec + g.max + 1]] if rec + g.max < len(display_DPI_LIST) else [],
                                 "cur": display_DPI_LIST[rec + g.cur] if 0 <= rec + g.cur < len(display_DPI_LIST) else None,
                                 "recommended": display_DPI_LIST[rec] if rec < len(display_DPI_LIST) else None}
        if not info["name"]:
            dd = display_DISPLAY_DEVICE(); dd.cb = ctypes.sizeof(dd)
            if display_user32.EnumDisplayDevicesW(dev, 0, ctypes.byref(dd), 0):
                info["name"] = dd.DeviceString
        nm = (info["model"] or info["name"] or "").strip()
        if nm.lower() in ("", "generic pnp monitor", "generic monitor", "default monitor", "pnp monitor"):
            nm = "Monitor"
        brand = _display_MAKERS.get(info["maker"], "")
        if brand and not nm.lower().startswith(brand.lower()):
            nm = f"{brand} {nm}"
        info["label"] = nm
        return info


    def _display_info_raw(struct, typ, adapter, ident):
        struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ & 0xFFFFFFFF, ctypes.sizeof(struct), adapter, ident
        return ctypes.windll.user32.DisplayConfigGetDeviceInfo(ctypes.byref(struct)) == 0


    def display_topology():
        """'extend' | 'clone' | 'single' by comparing positions of the attached monitors."""
        ms = []
        i = 0
        while True:
            d = display_DISPLAY_DEVICE(); d.cb = ctypes.sizeof(d)
            if not display_user32.EnumDisplayDevicesW(None, i, ctypes.byref(d), 0):
                break
            i += 1
            if d.StateFlags & 1:
                m = _display_dm(d.DeviceName)
                if m:
                    ms.append((m.dmPositionX, m.dmPositionY))
        if len(ms) <= 1:
            return "single"
        return "clone" if len(set(ms)) == 1 else "extend"


    # ------------------------------------------------------------------ mode changes
    def _display_apply(dev, m, flags):
        r = display_user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, flags, None)
        return r == display_DISP_CHANGE_OK, r


    def display_set_mode(dev, w=None, h=None, hz=None, orient=None):
        """Change resolution / refresh rate / orientation. Returns (ok, message)."""
        m = _display_dm(dev)
        if not m:
            return False, "A monitor nem olvasható."
        cw, ch = m.dmPelsWidth, m.dmPelsHeight
        if orient is not None and (orient % 2) != (m.dmDisplayOrientation % 2):
            cw, ch = ch, cw                       # a quarter turn swaps width and height
            if w is None and h is None:
                w, h = cw, ch
        if orient is not None:
            m.dmDisplayOrientation = orient; m.dmFields |= display_DM_ORIENT
        if w and h:
            m.dmPelsWidth, m.dmPelsHeight = w, h; m.dmFields |= display_DM_W | display_DM_H
        if hz:
            m.dmDisplayFrequency = hz; m.dmFields |= display_DM_FREQ
        ok, r = _display_apply(dev, m, display_CDS_TEST)
        if not ok:
            return False, "Ezt a monitor vagy a videókártya nem támogatja ebben a kombinációban."
        ok, r = _display_apply(dev, m, display_CDS_UPDATEREGISTRY)
        return ok, "" if ok else f"A Windows elutasította (kód: {r})."


    def display_set_enabled(dev, on, x=0, y=0):
        """Switch a single monitor off (detach) or on again."""
        m = _display_dm(dev, -1 if not on else -2) if on else _display_dm(dev)
        if not on:
            m = display_DEVMODE(); m.dmSize = ctypes.sizeof(display_DEVMODE)
            m.dmFields = display_DM_POSITION | display_DM_W | display_DM_H; m.dmPelsWidth = m.dmPelsHeight = 0
        else:
            m = _display_dm(dev, -2) or _display_dm(dev)
            if not m:
                return False
            m.dmPositionX, m.dmPositionY = x, y; m.dmFields |= display_DM_POSITION
        r1 = display_user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, display_CDS_UPDATEREGISTRY | display_CDS_NORESET, None)
        r2 = display_user32.ChangeDisplaySettingsExW(None, None, None, 0, None)
        return r1 == 0 and r2 == 0


    def display_set_topology(kind):
        f = display_TOPO.get(kind)
        if not f:
            return False
        return ctypes.windll.user32.SetDisplayConfig(0, None, 0, None, f | 0x80) == 0


    def display_set_primary(dev):
        """Make `dev` the main monitor: it moves to (0,0), every other monitor shifts by the same amount."""
        ms = display_monitors()
        me = next((x for x in ms if x["dev"] == dev), None)
        if not me:
            return False
        dx, dy = me["x"], me["y"]
        for x in ms:
            mm = _display_dm(x["dev"])
            if not mm:
                continue
            mm.dmPositionX, mm.dmPositionY = x["x"] - dx, x["y"] - dy; mm.dmFields |= display_DM_POSITION
            fl = display_CDS_UPDATEREGISTRY | display_CDS_NORESET | (display_CDS_SET_PRIMARY if x["dev"] == dev else 0)
            display_user32.ChangeDisplaySettingsExW(x["dev"], ctypes.byref(mm), None, fl, None)
        return display_user32.ChangeDisplaySettingsExW(None, None, None, 0, None) == 0


    def display_place(dev, side, ref):
        """Put monitor `dev` to the left / right / above / below monitor `ref` (dict from monitors())."""
        m = _display_dm(dev); r = ref["cur"]
        if not m or not r:
            return False
        w, h = m.dmPelsWidth, m.dmPelsHeight
        x, y = {"right": (ref["x"] + r["w"], ref["y"]), "left": (ref["x"] - w, ref["y"]),
                "above": (ref["x"], ref["y"] - h), "below": (ref["x"], ref["y"] + r["h"])}[side]
        m.dmPositionX, m.dmPositionY = x, y; m.dmFields |= display_DM_POSITION
        display_user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, display_CDS_UPDATEREGISTRY | display_CDS_NORESET, None)
        return display_user32.ChangeDisplaySettingsExW(None, None, None, 0, None) == 0


    # ------------------------------------------------------------------ HDR, scaling
    def display_set_hdr(dev, on):
        p = _display_path_for(dev)
        if not p:
            return False
        s = display_SET_ADV(); s.value = 1 if on else 0
        return _display_set_info(s, 10, p.tAdapter, p.tId)


    def display_set_sdr_level(dev, nits):
        p = _display_path_for(dev)
        if not p:
            return False
        s = display_SDR_WHITE(); s.level = int(max(80, min(480, nits)) * 1000 / 80); s.final = 1
        return _display_set_info(s, 0xFFFFFFEE, p.tAdapter, p.tId)


    def display_set_scale(dev, percent):
        p = _display_path_for(dev)
        if not p:
            return False
        g = display_DPI_GET()
        if not _display_info_raw(g, 0xFFFFFFFD, p.sAdapter, p.sId) or percent not in display_DPI_LIST:
            return False
        rec = abs(g.min)
        s = display_DPI_SET(); s.rel = display_DPI_LIST.index(percent) - rec
        return _display_set_info(s, 0xFFFFFFFC, p.sAdapter, p.sId)


    # ------------------------------------------------------------------ DDC/CI (monitor's own menu) and laptop panels
    class _display_Phys:
        """Physical monitor handle for one GDI device name (closed on exit)."""
        def __init__(self, dev):
            self.dev, self.hs = dev, []

        def __enter__(self):
            found = []
            CB = ctypes.WINFUNCTYPE(W.BOOL, W.HMONITOR, W.HDC, ctypes.POINTER(display_RECT), W.LPARAM)

            def cb(hm, _dc, _r, _l):
                mi = display_MONITORINFOEX(); mi.cb = ctypes.sizeof(mi)
                if display_user32.GetMonitorInfoW(hm, ctypes.byref(mi)) and mi.dev.lower() == self.dev.lower():
                    found.append(hm)
                return True
            display_user32.EnumDisplayMonitors(None, None, CB(cb), 0)
            for hm in found:
                n = W.DWORD()
                if display_dxva2.GetNumberOfPhysicalMonitorsFromHMONITOR(hm, ctypes.byref(n)) and n.value:
                    arr = (display_PHYS * n.value)()
                    if display_dxva2.GetPhysicalMonitorsFromHMONITOR(hm, n.value, arr):
                        self.hs = list(arr)
            return self

        def __exit__(self, *a):
            if self.hs:
                arr = (display_PHYS * len(self.hs))(*self.hs)
                display_dxva2.DestroyPhysicalMonitors(len(self.hs), arr)

        @property
        def h(self):
            return self.hs[0].h if self.hs else None

        def vcp(self, code):
            """(current, maximum) for a VCP code or None."""
            if not self.hs:
                return None
            cur, mx, typ = W.DWORD(), W.DWORD(), W.DWORD()
            if display_dxva2.GetVCPFeatureAndVCPFeatureReply(self.h, code, ctypes.byref(typ), ctypes.byref(cur),
                                                     ctypes.byref(mx)):
                return cur.value, mx.value
            return None

        def set_vcp(self, code, v):
            return bool(self.hs) and bool(display_dxva2.SetVCPFeature(self.h, code, W.DWORD(int(v))))


    display_VCP = {"brightness": 0x10, "contrast": 0x12, "red": 0x16, "green": 0x18, "blue": 0x1A, "sharpness": 0x87,
           "volume": 0x62, "input": 0x60, "preset": 0x14}


    def _display_wmi_ps(script):
        try:
            r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], capture_output=True,
                               text=True, errors="replace", timeout=15, creationflags=display_NO_WINDOW)
            return r.stdout.strip()
        except (OSError, subprocess.SubprocessError):
            return ""


    def _display_input_list(p):
        """Inputs the monitor itself lists in its DDC/CI capabilities string, e.g. 60(01 0F 11) -> (1, 15, 17); () if unknown."""
        try:
            n = W.DWORD()
            display_dxva2.GetCapabilitiesStringLength.argtypes = [W.HANDLE, display_P(W.DWORD)]
            display_dxva2.CapabilitiesRequestAndCapabilitiesReply.argtypes = [W.HANDLE, ctypes.c_char_p, W.DWORD]
            if not p.hs or not display_dxva2.GetCapabilitiesStringLength(p.hs[0].h, ctypes.byref(n)) or n.value < 4:
                return ()
            buf = ctypes.create_string_buffer(n.value + 1)
            if not display_dxva2.CapabilitiesRequestAndCapabilitiesReply(p.hs[0].h, buf, n.value):
                return ()
            m = re.search(r"\b60\(([0-9A-Fa-f ]+)\)", buf.value.decode("latin-1"))
            return tuple(int(x, 16) for x in m.group(1).split()) if m else ()
        except (OSError, ValueError):
            return ()


    _display_inputs = {}             # what a monitor lists never changes, but asking takes 1.5 s


    def _display_inputs_of(dev, p):
        d = display_DISPLAY_DEVICE(); d.cb = ctypes.sizeof(d)
        key = (dev, d.DeviceID) if display_user32.EnumDisplayDevicesW(dev, 0, ctypes.byref(d), 0) else None
        if key in _display_inputs:
            return _display_inputs[key]
        got = _display_input_list(p)
        if key and got:                                     # no answer: asked again next time
            _display_inputs[key] = got
        return got


    def display_controls(dev, only=None):
        """What the monitor itself lets us change: {name: (current, max)}; 'laptop' key when it is the built-in panel.
        `only` = names to ask for: every one takes 60 ms."""
        out = {}
        with _display_Phys(dev) as p:
            for k, code in display_VCP.items():
                v = p.vcp(code) if only is None or k in only else None
                if v and v[1] > 0:
                    out[k] = v
            if "input" in out:
                out["inputs"] = (_display_inputs_of(dev, p),)
        if "brightness" not in out and (only is None or "brightness" in only):
            v = _display_wmi_ps("(Get-CimInstance -Namespace root/wmi -ClassName WmiMonitorBrightness | Select -First 1)"
                        ".CurrentBrightness")
            if v.isdigit():
                out["brightness"] = (int(v), 100); out["laptop"] = (1, 1)
        return out


    def display_set_control(dev, name, value, laptop=False):
        if laptop and name == "brightness":
            _display_wmi_ps(f"(Get-CimInstance -Namespace root/wmi -ClassName WmiMonitorBrightnessMethods | Select -First 1)"
                    f" | Invoke-CimMethod -MethodName WmiSetBrightness -Arguments @{{Timeout=1;Brightness={int(value)}}}")
            return True
        with _display_Phys(dev) as p:
            return p.set_vcp(display_VCP[name], value)


    # ------------------------------------------------------------------ night filter / colour temperature (gamma ramp)
    def _display_kelvin_rgb(k):
        if k >= 6500:
            return (1.0, 1.0, 1.0)
        t = k / 100.0
        r = 255 if t <= 66 else max(0, min(255, 329.698727446 * ((t - 60) ** -0.1332047592)))
        g = (99.4708025861 * math.log(t) - 161.1195681661) if t <= 66 else 288.1221695283 * ((t - 60) ** -0.0755148492)
        b = 255 if t >= 66 else (0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307)
        return tuple(max(0.0, min(255.0, c)) / 255.0 for c in (r, g, b))


    def display_filter_min():
        """(kelvin, dim %) the sliders may go down to: Windows refuses a picture that is darker than half in any colour,
        unless its limit was lifted (GdiIcmGammaRange, f.lux offers that)."""
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\ICM") as k:
                if int(winreg.QueryValueEx(k, "GdiIcmGammaRange")[0]) >= 256:
                    return 1900, 30
        except (OSError, ValueError, TypeError):
            pass
        return 3300, 50


    def display_set_color_filter(dev, kelvin=6500, gamma=1.0, dim=1.0):
        """Warm the picture (kelvin 1900-6500), set gamma (0.5-2.5) and software dimming (0.3-1). 6500/1.0/1.0 = off.
        True = set, None = set as far as Windows allows, False = refused."""
        dc = display_gdi32.CreateDCW("DISPLAY", dev, None, None)
        if not dc:
            return False
        try:
            want = [c * dim for c in _display_kelvin_rgb(kelvin)]
            for low in (0.0, 0.51, 0.7):                    # refused: the same tint, only as strong as Windows lets it be
                weak = min(1.0, (1 - low) / max(1e-6, 1 - min(want)))
                if low and weak == 1.0:
                    continue
                ramp = (ctypes.c_ushort * 768)()
                for c in range(3):
                    top = 1 - (1 - want[c]) * weak
                    for i in range(256):
                        ramp[c * 256 + i] = int(max(0.0, min(1.0, ((i / 255.0) ** (1.0 / gamma)) * top)) * 65535)
                if display_gdi32.SetDeviceGammaRamp(dc, ctypes.byref(ramp)):
                    return None if low else True
            return False
        finally:
            display_gdi32.DeleteDC(dc)


    # ------------------------------------------------------------------ system-wide display options
    _display_GPU = r"Software\Microsoft\DirectX\UserGpuPreferences"
    _display_GPU_VAL = "DirectXUserGlobalSettings"


    def _display_gpu_flags():
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _display_GPU) as k:
                s = winreg.QueryValueEx(k, _display_GPU_VAL)[0]
        except OSError:
            s = ""
        return dict(x.split("=", 1) for x in s.split(";") if "=" in x)


    def display_gpu_option(name):
        v = _display_gpu_flags().get(name)
        return None if v is None else v == "1"


    def display_set_gpu_option(name, on):
        f = _display_gpu_flags(); f[name] = "1" if on else "0"
        try:
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, _display_GPU) as k:
                winreg.SetValueEx(k, _display_GPU_VAL, 0, winreg.REG_SZ, "".join(f"{a}={b};" for a, b in f.items()))
            return True
        except OSError:
            return False


    display_GPU_OPTIONS = {"vrr": "VRROptimizeEnable", "autohdr": "AutoHDREnable", "windowed": "SwapEffectUpgradeEnable"}


    def display_text_scale():
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Accessibility") as k:
                return int(winreg.QueryValueEx(k, "TextScaleFactor")[0])
        except OSError:
            return 100


    def display_set_text_scale(pct):
        try:
            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Accessibility") as k:
                winreg.SetValueEx(k, "TextScaleFactor", 0, winreg.REG_DWORD, int(pct))
            display_user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "WindowMetrics", 2, 2000, None)   # WM_SETTINGCHANGE
            display_user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "TextScaleFactor", 2, 2000, None)
            return True
        except OSError:
            return False


    def display_cleartype():
        v = W.BOOL()
        return bool(display_user32.SystemParametersInfoW(0x1048, 0, ctypes.byref(v), 0)) and bool(v.value)   # SPI_GETCLEARTYPE


    def display_set_cleartype(on):
        return bool(display_user32.SystemParametersInfoW(0x1049, 0, ctypes.c_void_p(1 if on else 0), 3))     # SPI_SETCLEARTYPE


    # ------------------------------------------------------------------ colour profiles
    _display_ICC_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), r"System32\spool\drivers\color")


    def display_color_profiles():
        try:
            return sorted(f for f in os.listdir(_display_ICC_DIR) if f.lower().endswith((".icm", ".icc")))
        except OSError:
            return []


    def display_current_profile(dev_path):
        try:
            mscms = ctypes.windll.mscms
            buf = ctypes.create_unicode_buffer(520)
            n = W.DWORD(ctypes.sizeof(buf))
            if mscms.WcsGetDefaultColorProfile(1, dev_path, 0, 0, 0, n, buf) and buf.value:   # 1 = current user, CPT_ICC=0
                return os.path.basename(buf.value)
        except (OSError, AttributeError):
            pass
        return ""


    def display_set_profile(dev_path, profile):
        try:
            mscms = ctypes.windll.mscms
            ok = mscms.WcsAssociateColorProfileWithDevice(1, profile, dev_path)
            if ok:
                mscms.WcsSetDefaultColorProfile(1, dev_path, 0, 0, 0, profile)
            return bool(ok)
        except (OSError, AttributeError):
            return False


    # ------------------------------------------------------------------ Windows' own pages
    display_WINDOWS_PAGES = {
        "nightlight": "ms-settings:nightlight", "hdr": "ms-settings:display-hdr", "advanced": "ms-settings:display-advanced",
        "graphics": "ms-settings:display-advancedgraphics", "display": "ms-settings:display",
        "brightness": "ms-settings:display",
    }


    def display_open_windows_page(key):
        try:
            os.startfile(display_WINDOWS_PAGES[key])
            return True
        except OSError:
            return False


    def display_run_tool(name):
        """Colour calibration (dccw) or ClearType text tuner (cttune)."""
        try:
            subprocess.Popen([name + ".exe"], creationflags=display_NO_WINDOW)
            return True
        except OSError:
            return False
else:
    # Linux (X11, via xrandr): resolution, refresh rate, rotation, main monitor, placement, extend/clone and a software
    # night filter (gamma / brightness). Wayland sessions without XWayland xrandr and DDC/CI are not covered here.
    # Same public functions as display_win; features that do not exist return None / False and are listed missing in FEATURES.
    import re
    import shutil
    import subprocess

    display_IS_SUPPORTED = shutil.which("xrandr") is not None
    display_FEATURES = {"mode", "orient", "filter", "topology", "primary", "place", "identify"} if display_IS_SUPPORTED else set()
    display_ORIENT_NAMES = {0: "Fekvő", 1: "Álló", 2: "Fekvő, fordított", 3: "Álló, fordított"}
    display_DPI_LIST = ()
    display_GPU_OPTIONS = {}
    _display_ROT = {0: "normal", 1: "left", 2: "inverted", 3: "right"}
    _display_ROT_BACK = {v: k for k, v in _display_ROT.items()}


    def _display_x(*args):
        try:
            r = subprocess.run(["xrandr", *args], capture_output=True, text=True, errors="replace", timeout=10)
            return r.returncode == 0, r.stdout
        except (OSError, subprocess.SubprocessError):
            return False, ""


    def display_monitors():
        ok, txt = _display_x("--query")
        out, cur = [], None
        for line in txt.splitlines():
            m = re.match(r"^(\S+) connected( primary)? (?:(\d+)x(\d+)\+(\d+)\+(\d+))?\s*(normal|left|right|inverted)?", line)
            if m:
                cur = {"dev": m.group(1), "primary": bool(m.group(2)), "x": int(m.group(5) or 0), "y": int(m.group(6) or 0),
                       "cur": {}, "modes": [], "name": m.group(1), "label": m.group(1), "maker": "", "model": "",
                       "inch": None, "serial": "", "year": None, "tech": m.group(1).split("-")[0], "hdr": None,
                       "bits_color": None, "scale": None, "sdr": None, "active": bool(m.group(3)),
                       "rot": _display_ROT_BACK.get(m.group(7) or "normal", 0)}
                out.append(cur)
                continue
            if re.match(r"^\S+ disconnected", line):
                cur = None
                continue
            mm = re.match(r"^\s+(\d+)x(\d+)i?\s+(.*)$", line)
            if cur and mm:
                w, h = int(mm.group(1)), int(mm.group(2))
                for tok in re.findall(r"(\d+\.\d+)([*+ ]{0,2})", mm.group(3)):
                    hz = round(float(tok[0]))
                    cur["modes"].append((w, h, hz))
                    if "*" in tok[1]:
                        cur["cur"] = {"w": w, "h": h, "hz": hz, "bits": 32, "orient": cur["rot"]}
        for d in out:
            d["modes"] = sorted(set(d["modes"]), reverse=True)
        return [d for d in out if d["active"]]


    def display_topology():
        ms = display_monitors()
        if len(ms) <= 1:
            return "single"
        return "clone" if len({(m["x"], m["y"]) for m in ms}) == 1 else "extend"


    def display_set_mode(dev, w=None, h=None, hz=None, orient=None):
        args = ["--output", dev]
        if w and h:
            args += ["--mode", f"{w}x{h}"]
        if hz:
            args += ["--rate", str(hz)]
        if orient is not None:
            args += ["--rotate", _display_ROT[orient]]
        ok, _ = _display_x(*args)
        return ok, "" if ok else "Az xrandr elutasította."


    def display_set_primary(dev):
        return _display_x("--output", dev, "--primary")[0]


    def display_place(dev, side, ref):
        flag = {"right": "--right-of", "left": "--left-of", "above": "--above", "below": "--below"}[side]
        return _display_x("--output", dev, flag, ref["dev"])[0]


    def display_set_topology(kind):
        ms = display_monitors()
        if len(ms) < 2 or kind not in ("extend", "clone", "internal", "external"):
            return False
        a, b = ms[0]["dev"], ms[1]["dev"]
        if kind == "clone":
            return _display_x("--output", b, "--same-as", a)[0]
        if kind == "extend":
            return _display_x("--output", b, "--right-of", a)[0]
        keep, drop = (a, b) if kind == "internal" else (b, a)
        return _display_x("--output", drop, "--off", "--output", keep, "--auto")[0]


    def display_set_color_filter(dev, kelvin=6500, gamma=1.0, dim=1.0):
        t = max(0.0, min(1.0, (kelvin - 1900) / 4600.0))
        r, g, b = 1.0, 0.55 + 0.45 * t, 0.25 + 0.75 * t
        return _display_x("--output", dev, "--gamma", f"{r / gamma:.3f}:{g / gamma:.3f}:{b / gamma:.3f}", "--brightness",
                  f"{dim:.2f}")[0]


    def display_controls(dev, only=None):
        return {}


    def display_set_control(dev, name, value, laptop=False):
        return False


    def display_gpu_option(name):
        return None


    def display_set_gpu_option(name, on):
        return False


    def display_text_scale():
        return None


    def display_cleartype():
        return None


    def display_color_profiles():
        return []


# ==============================================================================
# eq  (devices/eq_win.py on Windows, devices/eq_linux.py on Linux)
# ==============================================================================
if IS_WIN:
    # System-wide equalizer through Equalizer APO (https://sourceforge.net/projects/equalizerapo, GPL-2.0).
    #
    # Windows has no built-in EQ, so Kheta Tool writes a small include file for Equalizer APO:
    #   <APO>\config\config.txt  gets one line  "Include: kheta_eq.txt"   (one-time, needs admin -> UAC prompt)
    #   <APO>\config\kheta_eq.txt  is made writable for the user, so later changes need no admin rights.
    # Equalizer APO reloads the files by itself, so every change is heard immediately.
    import ctypes
    import os
    import tempfile
    import winreg

    eq_BANDS = [31, 62, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
    eq_PRESETS = {
        "Sík": [0] * 10,
        "Basszus": [7, 6, 4, 2, 0, 0, 0, 0, 0, 0],
        "Játék (lépések)": [-2, -1, 0, 0, 1, 3, 5, 5, 3, 1],
        "Zene": [4, 3, 1, 0, -1, 0, 1, 3, 4, 4],
        "Beszéd": [-4, -3, -1, 0, 2, 4, 4, 3, 1, 0],
        "Mozi": [5, 4, 2, 0, 0, 1, 2, 3, 3, 2],
    }
    eq_INCLUDE = "kheta_eq.txt"
    eq_DOWNLOAD_URL = "https://downloads.sourceforge.net/project/equalizerapo/1.4.2/EqualizerAPO-x64-1.4.2.exe"
    eq_DOWNLOAD_SHA256 = "7403be7427bbe1936a40dded082829b6e217fc4f5990fee5cba501f0ae055afa"


    def eq_install_path():
        for view in (winreg.KEY_WOW64_64KEY, 0):
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\EqualizerAPO", 0, winreg.KEY_READ | view) as k:
                    p = winreg.QueryValueEx(k, "InstallPath")[0]
                    if os.path.isdir(p):
                        return p
            except OSError:
                pass
        p = os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "EqualizerAPO")
        return p if os.path.isdir(p) else None


    def eq_installed():
        return eq_install_path() is not None


    def _eq_cfg_dir():
        p = eq_install_path()
        return os.path.join(p, "config") if p else None


    def eq_linked():
        """True when config.txt includes our file and the file is writable (setup done)."""
        d = _eq_cfg_dir()
        if not d:
            return False
        try:
            with open(os.path.join(d, "config.txt"), encoding="utf-8", errors="replace") as f:
                if not any(line.strip().lower() == f"include: {eq_INCLUDE}" for line in f):
                    return False
            with open(os.path.join(d, eq_INCLUDE), "a", encoding="utf-8"):
                return True
        except OSError:
            return False


    def _eq_runas(exe, args, wait=True):
        """Starts exe elevated (Windows shows the UAC prompt). Returns the exit code, or None if cancelled."""
        class SEI(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_ulong), ("fMask", ctypes.c_ulong), ("hwnd", ctypes.c_void_p),
                        ("lpVerb", ctypes.c_wchar_p), ("lpFile", ctypes.c_wchar_p), ("lpParameters", ctypes.c_wchar_p),
                        ("lpDirectory", ctypes.c_wchar_p), ("nShow", ctypes.c_int), ("hInstApp", ctypes.c_void_p),
                        ("lpIDList", ctypes.c_void_p), ("lpClass", ctypes.c_wchar_p), ("hkeyClass", ctypes.c_void_p),
                        ("dwHotKey", ctypes.c_ulong), ("hIcon", ctypes.c_void_p), ("hProcess", ctypes.c_void_p)]
        sei = SEI(); sei.cbSize = ctypes.sizeof(SEI); sei.fMask = 0x40  # SEE_MASK_NOCLOSEPROCESS
        sei.lpVerb, sei.lpFile, sei.lpParameters, sei.nShow = "runas", exe, args, 0
        if not ctypes.windll.shell32.ShellExecuteExW(ctypes.byref(sei)):
            return None
        if not wait:
            return 0
        ctypes.windll.kernel32.WaitForSingleObject(sei.hProcess, 0xFFFFFFFF)
        code = ctypes.c_ulong()
        ctypes.windll.kernel32.GetExitCodeProcess(sei.hProcess, ctypes.byref(code))
        ctypes.windll.kernel32.CloseHandle(sei.hProcess)
        return code.value


    def eq_link():
        """One-time setup (UAC): adds our include line and lets the current user write our file."""
        d = _eq_cfg_dir()
        if not d:
            raise RuntimeError("Az Equalizer APO nincs telepítve.")
        cfg, inc = os.path.join(d, "config.txt"), os.path.join(d, eq_INCLUDE)
        user = os.environ.get("USERNAME", "")
        ps = (f"$c='{cfg}'; $i='{inc}'; if (-not (Test-Path $i)) {{ Set-Content -LiteralPath $i -Value '# Kheta Tool EQ' -Encoding UTF8 }}; "
              f"if (-not (Select-String -LiteralPath $c -SimpleMatch 'Include: {eq_INCLUDE}' -Quiet)) "
              f"{{ Add-Content -LiteralPath $c -Value \"`r`nInclude: {eq_INCLUDE}\" -Encoding UTF8 }}; "
              f"icacls $i /grant \"{user}:(M)\" | Out-Null")
        code = _eq_runas("powershell.exe", f'-NoProfile -ExecutionPolicy Bypass -Command "{ps}"')
        if code is None:
            raise RuntimeError("A beállítást megszakítottad (rendszergazdai jóváhagyás kellett volna).")
        if not eq_linked():
            raise RuntimeError("Nem sikerült összekapcsolni az Equalizer APO-val.")


    def eq_write(gains, enabled=True, device=None):
        """Writes the EQ. gains: 10 values in dB (-12..12). device: output name to limit the EQ to (None = all)."""
        d = _eq_cfg_dir()
        lines = ["# Kheta Tool EQ - ezt a fajlt a Kheta Tool irja"]
        if enabled and any(gains):
            if device:
                lines.append(f"Device: {device}")
            lines.append(f"Preamp: {-max(0, max(gains)):.1f} dB")  # avoid clipping when bands are boosted
            lines.append("GraphicEQ: " + "; ".join(f"{f} {g:.1f}" for f, g in zip(eq_BANDS, gains)))
            if device:
                lines.append("Device: all")
        with open(os.path.join(d, eq_INCLUDE), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


    def eq_open_configurator():
        p = eq_install_path()
        exe = os.path.join(p, "DeviceSelector.exe") if p else None
        if exe and os.path.exists(exe):
            _eq_runas(exe, "", wait=False)
            return True
        return False
else:
    # System-wide equalizer on Linux through PipeWire's own filter-chain module (no extra program to install).
    #
    # PipeWire is the sound server of every current Debian / Ubuntu / Mint / Arch desktop. A drop-in file
    #   ~/.config/pipewire/pipewire.conf.d/kheta-eq.conf
    # loads a "Kheta Tool EQ" virtual output (10 biquad bands: low shelf, 8 peaking, high shelf, plus a pre-gain that
    # keeps boosted bands from clipping). While the EQ is on, that virtual output is the default sound output and plays
    # into the real one (the headset / speakers); when it is off, the previous default output is restored. Band gains are
    # changed live (pw-cli), so dragging a slider is heard at once and needs no restart. Only the very first set-up
    # restarts the user's PipeWire services (about a second of silence).
    # The public names and meanings are the same as in eq_win, so the equalizer card is shared.
    import json
    import os
    import re
    import shutil
    import time


    eq_BANDS = [31, 62, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
    eq_PRESETS = {
        "Sík": [0] * 10,
        "Basszus": [7, 6, 4, 2, 0, 0, 0, 0, 0, 0],
        "Játék (lépések)": [-2, -1, 0, 0, 1, 3, 5, 5, 3, 1],
        "Zene": [4, 3, 1, 0, -1, 0, 1, 3, 4, 4],
        "Beszéd": [-4, -3, -1, 0, 2, 4, 4, 3, 1, 0],
        "Mozi": [5, 4, 2, 0, 0, 1, 2, 3, 3, 2],
    }
    eq_SINK = "effect_input.kheta_eq"
    eq_CONF_NAME = "kheta-eq.conf"
    eq_CONF_VERSION = 2  # bump when the generated file changes: link() is then offered again

    # Texts that differ from Windows (the equalizer card shows them)
    eq_TEXT_NOT_INSTALLED = ("A hangszínszabályzóhoz a PipeWire hangszerver kell (a mai Debian, Ubuntu, Mint és Arch asztalok "
                          "alapból ezt használják). Telepítsd: Debian/Ubuntu: sudo apt install pipewire pipewire-pulse "
                          "wireplumber – Arch: sudo pacman -S pipewire pipewire-pulse wireplumber.")
    eq_TEXT_NOT_LINKED = ("A PipeWire megvan. Egyszeri összekapcsolás kell: a Kheta Tool beír egy kis beállításfájlt a saját "
                       "mappádba, és újraindítja a hangszervert (egy másodpercnyi csend). Nem kell hozzá rendszergazdai jog.")
    eq_TEXT_LINKED = ("Az EQ a PipeWire beépített szűrőláncán keresztül működik. Bekapcsolva a „Kheta Tool EQ” lesz az "
                   "alapértelmezett kimenet, és az a kiválasztott hangeszközre játszik; kikapcsolva az eredeti kimenet "
                   "áll vissza.")
    eq_ACTION_INSTALL = "Telepítési útmutató"
    eq_SELECTOR_TEXT = "Kimenetek megnyitása"


    def _eq_state_path():
        return os.path.join(config_dir(), "eq_state.json")


    def _eq_state():
        try:
            with open(_eq_state_path(), encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError):
            return {}


    def _eq_save_state(st):
        os.makedirs(config_dir(), exist_ok=True)
        with open(_eq_state_path(), "w", encoding="utf-8") as f:
            json.dump(st, f)


    def eq_conf_path():
        base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
        return os.path.join(base, "pipewire", "pipewire.conf.d", eq_CONF_NAME)


    def _eq_module_file():
        import glob
        for pat in ("/usr/lib*/pipewire-0.3/libpipewire-module-filter-chain.so",
                    "/usr/lib/*/pipewire-0.3/libpipewire-module-filter-chain.so"):
            hits = glob.glob(pat)
            if hits:
                return hits[0]
        return None


    def eq_install_path():
        return _eq_module_file()


    def eq_installed():
        return bool(shutil.which("pw-cli") and shutil.which("pactl") and _eq_module_file())


    def _eq_sink_present():
        rc, out = plat_run(["pactl", "list", "short", "sinks"], timeout=5)
        return rc == 0 and any(l.split("\t")[1:2] == [eq_SINK] for l in out.splitlines())


    _eq_linked_cache = [0.0, False]


    def eq_linked():
        """True when our drop-in (current version) exists and PipeWire has loaded the virtual output."""
        now = time.monotonic()
        if now - _eq_linked_cache[0] < 2.0:
            return _eq_linked_cache[1]
        ok = False
        try:
            with open(eq_conf_path(), encoding="utf-8") as f:
                ok = f"# kheta-eq-version {eq_CONF_VERSION}" in f.read() and _eq_sink_present()
        except OSError:
            pass
        _eq_linked_cache[:] = [now, ok]
        return ok


    # --------------------------------------------------------------------------- configuration file
    def _eq_db_to_mult(db):
        return 10 ** (db / 20.0)


    def _eq_conf(target, gains):
        nodes, links = [], []
        labels = ["bq_lowshelf"] + ["bq_peaking"] * 8 + ["bq_highshelf"]
        nodes.append('          { type = builtin name = preamp label = linear control = { "Mult" = %.4f "Add" = 0.0 } }'
                     % _eq_db_to_mult(-max(0.0, max(gains))))
        prev = "preamp"
        for i, (f, lab, g) in enumerate(zip(eq_BANDS, labels, gains), 1):
            nodes.append('          { type = builtin name = eq_band_%d label = %s control = { "Freq" = %d "Q" = 1.0 "Gain" = %.2f } }'
                         % (i, lab, f, g))
            links.append('          { output = "%s:Out" input = "eq_band_%d:In" }' % (prev, i))
            prev = f"eq_band_{i}"
        tgt = f'        target.object = "{target}"\n' if target else ""
        return f"""# kheta-eq-version {eq_CONF_VERSION}
# Written by Kheta Tool (Equalizer). Safe to delete: the EQ is then simply gone.
context.modules = [
  {{ name = libpipewire-module-filter-chain
    args = {{
      node.description = "Kheta Tool EQ"
      media.name = "Kheta Tool EQ"
      filter.graph = {{
        nodes = [
{chr(10).join(nodes)}
        ]
        links = [
{chr(10).join(links)}
        ]
        inputs = [ "preamp:In" ]
        outputs = [ "eq_band_10:Out" ]
      }}
      audio.channels = 2
      audio.position = [ FL FR ]
      capture.props = {{
        node.name = "{eq_SINK}"
        media.class = Audio/Sink
      }}
      playback.props = {{
        node.name = "effect_output.kheta_eq"
        node.passive = true
{tgt}      }}
    }}
  }}
]
"""


    def _eq_write_conf(target, gains):
        """The drop-in always holds the current sound, so the EQ is the same after a restart or reboot."""
        path = eq_conf_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(_eq_conf(target, gains or [0.0] * 10))


    def _eq_restart_audio():
        if not shutil.which("systemctl"):
            raise RuntimeError("Indítsd újra a hangszervert (vagy jelentkezz ki és be), hogy az EQ betöltődjön.")
        rc, _ = plat_run(["systemctl", "--user", "restart", "pipewire.service", "pipewire-pulse.service", "wireplumber.service"],
                         timeout=30)
        if rc != 0:
            raise RuntimeError("A PipeWire nem indult újra (systemctl --user). Jelentkezz ki és be újra.")
        for _ in range(40):
            time.sleep(0.25)
            if _eq_sink_present():
                return
        raise RuntimeError("A Kheta Tool EQ kimenet nem jelent meg a PipeWire újraindítása után. Nézd meg: "
                           "journalctl --user -u pipewire")


    def _eq_real_output():
        """Node name of the output the EQ plays into: the user's selected / default one, never our own."""
        return headset_real_output()


    def eq_link():
        """One-time (and whenever the target output changes): writes the drop-in and restarts the user's audio services."""
        if not eq_installed():
            raise RuntimeError(eq_TEXT_NOT_INSTALLED)
        st = _eq_state()
        target = _eq_real_output()
        _eq_write_conf(target, st.get("gains") if st.get("on") else None)
        st["target"] = target
        _eq_save_state(st)
        _eq_linked_cache[0] = 0.0
        _eq_restart_audio()
        _eq_linked_cache[0] = 0.0


    # --------------------------------------------------------------------------- live control
    _eq_node_id = [None]


    def _eq_find_node():
        rc, out = plat_run(["pw-dump"], timeout=8)
        if rc != 0:
            return None
        try:
            for o in json.loads(out):
                if o.get("type") == "PipeWire:Interface:Node" and \
                        (o.get("info", {}).get("props", {}).get("node.name") == eq_SINK):
                    return o["id"]
        except ValueError:
            pass
        return None


    def _eq_set_params(gains):
        for attempt in (0, 1):
            if _eq_node_id[0] is None:
                _eq_node_id[0] = _eq_find_node()
            if _eq_node_id[0] is None:
                return False
            params = ['"preamp:Mult"', "%.4f" % _eq_db_to_mult(-max(0.0, max(gains)))]
            for i, g in enumerate(gains, 1):
                params += [f'"eq_band_{i}:Gain"', "%.2f" % g]
            rc, _ = plat_run(["pw-cli", "s", str(_eq_node_id[0]), "Props", "{ params = [ %s ] }" % " ".join(params)], timeout=6)
            if rc == 0:
                return True
            _eq_node_id[0] = None  # the daemon was restarted: the node has a new id
        return False


    def _eq_default_sink():
        rc, out = plat_run(["pactl", "get-default-sink"], timeout=4)
        return out.strip() if rc == 0 else ""


    def _eq_route(on, st):
        cur = _eq_default_sink()
        if on and cur != eq_SINK:
            st["previous"] = cur
            plat_run(["pactl", "set-default-sink", eq_SINK], timeout=4)
            rc, out = plat_run(["pactl", "list", "short", "sink-inputs"], timeout=4)
            for line in out.splitlines() if rc == 0 else []:
                idx = line.split("\t", 1)[0]
                if idx.isdigit():
                    plat_run(["pactl", "move-sink-input", idx, eq_SINK], timeout=4)
        elif not on and cur == eq_SINK:
            prev = st.get("previous") or st.get("target")
            if prev:
                plat_run(["pactl", "set-default-sink", prev], timeout=4)
                rc, out = plat_run(["pactl", "list", "short", "sink-inputs"], timeout=4)
                for line in out.splitlines() if rc == 0 else []:
                    idx = line.split("\t", 1)[0]
                    if idx.isdigit():
                        plat_run(["pactl", "move-sink-input", idx, prev], timeout=4)


    def eq_write(gains, enabled=True, device=None):
        """Applies the EQ. gains: 10 values in dB (-12..12). device: truthy = play into the selected output only (always
    the case on Linux: the EQ plays into exactly one real output)."""
        gains = [float(g) for g in gains]
        on = bool(enabled and any(gains))
        st = _eq_state()
        st["gains"], st["on"] = gains, on
        target = _eq_real_output()
        if on and target and st.get("target") != target and eq_linked():
            _eq_save_state(st)
            eq_link()  # the output changed: the module needs the new target
            st = _eq_state()
        if not _eq_set_params(gains if on else [0.0] * 10):
            raise OSError("A hangszerver nem érhető el (pw-cli).")
        _eq_route(on, st)
        try:
            _eq_write_conf(st.get("target") or target, gains if on else None)
        except OSError:
            pass
        _eq_save_state(st)


    def eq_real_target():
        """Node name of the output behind the EQ (headset_linux uses it while our virtual output is the default)."""
        st = _eq_state()
        return st.get("previous") if st.get("previous") and st["previous"] != eq_SINK else st.get("target")


    def eq_open_configurator():
        for cmd in (["pavucontrol"], ["gnome-control-center", "sound"], ["kcmshell6", "kcm_pulseaudio"],
                    ["systemsettings", "kcm_pulseaudio"], ["cinnamon-settings", "sound"], ["xfce4-settings-manager"]):
            if shutil.which(cmd[0]):
                import subprocess
                subprocess.Popen(cmd, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return True
        return False


# ==============================================================================
# headset  (devices/headset_win.py on Windows, devices/headset_linux.py on Linux)
# ==============================================================================
if IS_WIN:
    # Headset / audio control for any Windows audio device (volume, mute, microphone, default device).
    #
    # The controlled devices are the selected output and input (by default the Windows default devices).
    #
    # Microphone mute: most microphones obey the Windows endpoint mute. Some headsets report hardware mute to
    # Windows and then ignore it (measured on the Trust GXT Headset 145F:030B: the input level did not change when
    # muted, and per-application mute does not reach Discord either). For those the microphone is "hard muted":
    # the endpoint is disabled, like "Disable" in the Windows Sound panel, which always silences it (verified with
    # Discord). Known devices get hard mute automatically; it can also be switched on per user setting.
    import ctypes
    import threading
    from ctypes import POINTER

    import comtypes
    from comtypes import CLSCTX_ALL
    from pycaw.constants import EDataFlow, ERole
    from pycaw.constants import AudioDeviceState
    from pycaw.pycaw import AudioUtilities, IAudioMeterInformation
    from pycaw.utils import AudioDevice

    headset_STATE_ACTIVE, headset_STATE_DISABLED = 1, 2
    headset_IGNORES_MUTE = ("Trust GXT Headset",)  # microphones that ignore Windows mute -> hard mute
    headset_ROLES = [ERole.eConsole, ERole.eMultimedia, ERole.eCommunications]
    _headset_local = threading.local()
    _headset_cfg = {"out": None, "in": None, "hard_mute": None}  # device ids (None = Windows default), hard mute (None = auto)
    _headset_lock = threading.Lock()
    _headset_gen = [0]  # bumped when the controlled devices change: every thread then refreshes its endpoint cache


    class headset_HeadsetError(RuntimeError):
        pass


    def headset_configure(out_id=None, in_id=None, hard_mute=None):
        with _headset_lock:
            _headset_cfg.update({"out": out_id, "in": in_id, "hard_mute": hard_mute})
            _headset_gen[0] += 1


    def headset_current_ids():
        return dict(_headset_cfg)


    def _headset_ensure_com():
        # COM objects are per thread: initialise once per thread and keep a per-thread endpoint cache.
        if not getattr(_headset_local, "com", False):
            try:
                comtypes.CoInitialize()
            except OSError:
                pass
            _headset_local.com = True


    _headset_props = {}      # id -> (time, {name property: text})
    _headset_NAME = "{A45C254E-DF1C-4EFD-8020-67D146A850E0} 14"      # PKEY_Device_FriendlyName, as pycaw writes it


    def _headset_wrap(imm):
        """pycaw's AudioDevice without reading all ~50 properties each time (12 ms per device): the name is kept 60 s."""
        dev_id = imm.GetId()
        got = _headset_props.get(dev_id)
        if got and time.monotonic() - got[0] < 60:
            return AudioDevice(dev_id, AudioDeviceState(imm.GetState()), got[1], imm)
        dev = AudioUtilities.CreateDevice(imm)
        _headset_props[dev_id] = (time.monotonic(), {_headset_NAME: dev.FriendlyName})
        return dev


    def _headset_device(dev_id):
        """(AudioDevice, state) for an id, or (None, None) if it is not present."""
        if not dev_id:
            return None, None
        try:
            imm = AudioUtilities.GetDeviceEnumerator().GetDevice(dev_id)
            state = imm.GetState()
            if state not in (headset_STATE_ACTIVE, headset_STATE_DISABLED):
                return None, None
            return _headset_wrap(imm), state
        except comtypes.COMError:
            return None, None


    def _headset_default_id(flow):
        try:
            return AudioUtilities.GetDeviceEnumerator().GetDefaultAudioEndpoint(flow.value, ERole.eConsole.value).GetId()
        except comtypes.COMError:
            return None


    def _headset_target(kind):
        """(AudioDevice, state) of the controlled output ('out') or input ('in'), in any state."""
        _headset_ensure_com()
        dev, state = _headset_device(_headset_cfg[kind])
        if dev is None:
            dev, state = _headset_device(_headset_default_id(EDataFlow.eRender if kind == "out" else EDataFlow.eCapture))
        return dev, state


    def _headset_endpoints(refresh=False):
        """Active (speaker, microphone) devices, cached per thread."""
        _headset_ensure_com()
        if refresh or getattr(_headset_local, "eps_gen", -1) != _headset_gen[0]:
            spk, s1 = _headset_target("out")
            mic, s2 = _headset_target("in")
            _headset_local.eps = (spk if s1 == headset_STATE_ACTIVE else None, mic if s2 == headset_STATE_ACTIVE else None)
            _headset_local.eps_gen = _headset_gen[0]
        return _headset_local.eps


    def headset_is_connected():
        return _headset_target("out")[0] is not None or _headset_target("in")[0] is not None


    def headset_names():
        out, _ = _headset_target("out")
        mic, _ = _headset_target("in")
        return {"out": out.FriendlyName if out else None, "in": mic.FriendlyName if mic else None}


    def headset_hard_mute_for(name):
        if _headset_cfg["hard_mute"] is not None:
            return bool(_headset_cfg["hard_mute"])
        return any(n in (name or "") for n in headset_IGNORES_MUTE)


    def _headset_vol(kind):
        for attempt in (False, True):  # retry once with a fresh lookup (device may have been re-plugged)
            spk, mic = _headset_endpoints(refresh=attempt)
            d = spk if kind == "speaker" else mic
            if d is not None:
                try:
                    return d.EndpointVolume
                except comtypes.COMError:
                    continue
        raise headset_HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")


    def headset_mic_muted():
        mic, state = _headset_target("in")
        if mic is None:
            return False
        if state == headset_STATE_DISABLED:
            return True
        try:
            return bool(mic.EndpointVolume.GetMute())
        except comtypes.COMError:
            return False


    def headset_get_state():
        _headset_endpoints(refresh=True)
        out = {}
        try:
            v = _headset_vol("speaker")
            out["speaker"] = {"volume": round(v.GetMasterVolumeLevelScalar() * 100), "mute": bool(v.GetMute())}
        except headset_HeadsetError:
            pass
        mic, state = _headset_target("in")
        if mic is not None:
            m = {"mute": state == headset_STATE_DISABLED, "name": mic.FriendlyName, "hard": headset_hard_mute_for(mic.FriendlyName),
                 "volume": None}
            if state == headset_STATE_ACTIVE:
                try:
                    ev = mic.EndpointVolume
                    m["volume"] = round(ev.GetMasterVolumeLevelScalar() * 100)
                    m["mute"] = m["mute"] or bool(ev.GetMute())
                except comtypes.COMError:
                    pass
            out["mic"] = m
        return out


    def headset_set_volume(kind, percent):
        _headset_vol(kind).SetMasterVolumeLevelScalar(max(0, min(100, percent)) / 100.0, None)


    def _headset_set_visible(dev_id, visible):
        from pycaw.api.policyconfig import IPolicyConfig
        from pycaw.utils import CLSID_CPolicyConfigClient
        pc = comtypes.CoCreateInstance(CLSID_CPolicyConfigClient, IPolicyConfig, CLSCTX_ALL)
        pc.SetEndpointVisibility(dev_id, 1 if visible else 0)


    def headset_set_mute(kind, mute):
        if kind != "mic":
            v = _headset_vol(kind)
            v.SetMute(1 if mute else 0, None)
            if bool(v.GetMute()) != bool(mute):
                raise headset_HeadsetError("A Windows nem hajtotta végre a némítást.")
            return
        mic, state = _headset_target("in")
        if mic is None:
            raise headset_HeadsetError("Nem találom a mikrofont.")
        with _headset_lock:
            _headset_cfg["in"] = mic.id  # remember it: a disabled microphone is no longer the Windows default
            _headset_gen[0] += 1
        if state == headset_STATE_DISABLED and not mute:
            _headset_set_visible(mic.id, True)
        elif mute and headset_hard_mute_for(mic.FriendlyName):
            if state != headset_STATE_DISABLED:
                _headset_set_visible(mic.id, False)
        if state == headset_STATE_ACTIVE or not mute:
            dev, st = _headset_device(mic.id)
            if st == headset_STATE_ACTIVE and not (mute and headset_hard_mute_for(mic.FriendlyName)):
                ev = dev.EndpointVolume
                ev.SetMute(1 if mute else 0, None)
        _headset_endpoints(refresh=True)
        if headset_mic_muted() != bool(mute):
            raise headset_HeadsetError("A Windows nem hajtotta végre a mikrofon némítását.")


    def _headset_activate(dev, iface):
        """Activate a COM interface on an endpoint. QueryInterface takes its own reference: ctypes.cast would make a
    second Python wrapper of the same pointer and release it twice (access violation)."""
        return dev._dev.Activate(iface._iid_, CLSCTX_ALL, None).QueryInterface(iface)


    def _headset_peak(dev):
        """Peak level 0..1 of an endpoint; the meter interface is cached per thread and device."""
        cache = getattr(_headset_local, "meters", None)
        if cache is None:
            cache = _headset_local.meters = {}
        m = cache.get(dev.id)
        if m is None:
            m = cache[dev.id] = _headset_activate(dev, IAudioMeterInformation)
        try:
            return float(m.GetPeakValue())
        except comtypes.COMError:
            cache.pop(dev.id, None)
            raise


    def headset_mic_peak():
        _, mic = _headset_endpoints()
        if mic is None:
            return 0.0
        try:
            return _headset_peak(mic)
        except comtypes.COMError:
            _headset_endpoints(refresh=True)
            return 0.0


    def headset_speaker_peak():
        """Current output level 0..1 (what is being played)."""
        spk, _ = _headset_endpoints()
        if spk is None:
            return 0.0
        try:
            return _headset_peak(spk)
        except comtypes.COMError:
            _headset_endpoints(refresh=True)
            return 0.0


    class _headset_IAudioCaptureClient(comtypes.IUnknown):
        from ctypes import c_ubyte, c_uint32, c_uint64
        from ctypes.wintypes import DWORD
        _iid_ = comtypes.GUID("{C8ADBD64-E71E-48a0-A4DE-185C395CD317}")
        _methods_ = (
            comtypes.COMMETHOD([], comtypes.HRESULT, "GetBuffer",
                               (["out"], POINTER(POINTER(c_ubyte)), "ppData"), (["out"], POINTER(c_uint32), "pNumFrames"),
                               (["out"], POINTER(DWORD), "pdwFlags"), (["out"], POINTER(c_uint64), "pu64DevicePosition"),
                               (["out"], POINTER(c_uint64), "pu64QPCPosition")),
            comtypes.COMMETHOD([], comtypes.HRESULT, "ReleaseBuffer", (["in"], c_uint32, "NumFramesRead")),
            comtypes.COMMETHOD([], comtypes.HRESULT, "GetNextPacketSize", (["out"], POINTER(c_uint32), "pNumFrames")),
        )


    class headset_MicMonitor:
        """Keeps the microphone open (audio is read and thrown away, nothing is stored) so the Windows level meter
    works even when no other program is using the microphone. Used only while the headset page is visible."""

        def __init__(self):
            self.client = self.capture = self.dev = None

        def start(self):
            from pycaw.api.audioclient import IAudioClient
            self.stop()
            _, mic = _headset_endpoints(refresh=True)
            if mic is None:
                return False
            client = _headset_activate(mic, IAudioClient)
            fmt = client.GetMixFormat()
            try:
                client.Initialize(0, 0, 2_000_000, 0, fmt, None)  # shared mode, 200 ms buffer
            finally:
                ctypes.windll.ole32.CoTaskMemFree(fmt)
            cap = client.GetService(_headset_IAudioCaptureClient._iid_).QueryInterface(_headset_IAudioCaptureClient)
            client.Start()
            self.client, self.capture, self.dev = client, cap, mic
            return True

        def level(self):
            """Drain captured audio and return the current input peak 0..1."""
            if self.capture is None:
                return 0.0
            try:
                n = self.capture.GetNextPacketSize()
                while n:
                    _data, frames, _f, _p, _q = self.capture.GetBuffer()
                    self.capture.ReleaseBuffer(frames)
                    n = self.capture.GetNextPacketSize()
                return _headset_peak(self.dev)
            except comtypes.COMError:  # device unplugged or disabled (muted)
                self.stop()
                return 0.0

        def stop(self):
            if self.client is not None:
                try:
                    self.client.Stop()
                except comtypes.COMError:
                    pass
            self.client = self.capture = self.dev = None


    def headset_list_devices(kind):
        """[(id, name)] of active output ('out') or input ('in') devices, and the id of the controlled one."""
        _headset_ensure_com()
        flow = EDataFlow.eRender if kind == "out" else EDataFlow.eCapture
        en = AudioUtilities.GetDeviceEnumerator()
        coll = en.EnumAudioEndpoints(flow.value, headset_STATE_ACTIVE)
        out = []
        for i in range(coll.GetCount()):
            d = _headset_wrap(coll.Item(i))
            if d:
                out.append((d.id, d.FriendlyName or "Ismeretlen eszköz"))
        cur, _ = _headset_target(kind)
        return out, cur.id if cur else None


    def headset_set_default(kind, device_id):
        """Make a device the Windows default (all roles) and the one this app controls."""
        AudioUtilities.SetDefaultDevice(device_id, roles=headset_ROLES)
        with _headset_lock:
            _headset_cfg[kind] = device_id
            _headset_gen[0] += 1
else:
    # Headset / audio control on Linux: volume, mute, microphone, default device, level meters.
    #
    # Talks to the sound server through `pactl` / `parec` (pulseaudio-utils, or libpulse on Arch). That works the same on
    # PipeWire (pipewire-pulse) and on PulseAudio, so it covers every current desktop. The public functions are the same
    # as in headset_win, so the pages do not care which system they run on.
    #
    # Device ids are the server's sink / source names (e.g. "alsa_output.usb-..."). The controlled output and input are
    # the selected ones, by default the server's default devices.
    import json
    import os
    import subprocess
    import threading
    import time


    _headset_cfg = {"out": None, "in": None, "hard_mute": None}
    _headset_lock = threading.Lock()
    _headset_saved_vol = {}  # source name -> volume before a "hard mute" (restored when unmuted)


    class headset_HeadsetError(RuntimeError):
        pass


    def headset_configure(out_id=None, in_id=None, hard_mute=None):
        with _headset_lock:
            _headset_cfg.update({"out": out_id, "in": in_id, "hard_mute": hard_mute})


    def headset_current_ids():
        return dict(_headset_cfg)


    def _headset_env():
        env = dict(os.environ)
        sock = "/mnt/wslg/PulseServer"  # WSLg (Windows Subsystem for Linux) has no per-user runtime dir socket
        if "PULSE_SERVER" not in env and os.path.exists(sock) and not os.path.exists(f"/run/user/{os.getuid()}/pulse/native"):
            env["PULSE_SERVER"] = f"unix:{sock}"
        return env


    def _headset_pactl(*args, timeout=6):
        rc, out = plat_run(["pactl", *args], timeout=timeout, env=_headset_env())
        return rc, out


    def _headset_json(what):
        rc, out = _headset_pactl("--format=json", "list", what)
        if rc != 0:
            raise headset_HeadsetError("A hangszerver nem érhető el (pactl). Telepítsd a pulseaudio-utils csomagot, és ellenőrizd, "
                               "hogy fut a PipeWire vagy a PulseAudio.")
        try:
            return json.loads(out)
        except ValueError:
            return []


    def _headset_default(kind):
        rc, out = _headset_pactl("get-default-sink" if kind == "out" else "get-default-source")
        return out.strip() if rc == 0 and out.strip() else None


    headset_EQ_SINK = "effect_input.kheta_eq"  # the equalizer's virtual output (eq_linux): not a real device


    def headset_real_output():
        """Name of the real output that is controlled / that the equalizer plays into."""
        d = _headset_target("out")
        return d["name"] if d else None


    def _headset_devices(kind):
        """[{name, desc, mute, volume (0..100 or None), state}] of sinks ('out') or real sources ('in')."""
        items = []
        for d in _headset_json("sinks" if kind == "out" else "sources"):
            name = d.get("name", "")
            if name in (headset_EQ_SINK, headset_EQ_SINK + ".monitor"):
                continue
            if kind == "in" and (d.get("monitor_of_sink") not in (None, "n/a") or name.endswith(".monitor")):
                continue  # "monitor of ..." sources are loop-backs of outputs, not microphones
            vols = [v.get("value_percent", "0%") for v in (d.get("volume") or {}).values()]
            vol = None
            if vols:
                try:
                    vol = max(int(str(v).rstrip("%")) for v in vols)
                except ValueError:
                    vol = None
            items.append({"name": name, "desc": d.get("description") or name, "mute": bool(d.get("mute")),
                          "volume": vol, "state": d.get("state", "")})
        return items


    def _headset_target(kind):
        devs = _headset_devices(kind)
        want = _headset_cfg[kind]
        for d in devs:
            if want and d["name"] == want:
                return d
        default = _headset_default(kind)
        if kind == "out" and default == headset_EQ_SINK:  # the equalizer is the default: look through it to the real output
            default = eq_real_target() or default
        for d in devs:
            if d["name"] == default:
                return d
        return devs[0] if devs else None


    def headset_is_connected():
        try:
            return _headset_target("out") is not None or _headset_target("in") is not None
        except headset_HeadsetError:
            return False


    def headset_names():
        out, mic = _headset_target("out"), _headset_target("in")
        return {"out": out["desc"] if out else None, "in": mic["desc"] if mic else None}


    def headset_hard_mute_for(_name):
        """On Linux the server's own mute works for every microphone; 'hard mute' (volume to 0 as well) is opt-in."""
        return bool(_headset_cfg["hard_mute"])


    def headset_mic_muted():
        m = _headset_target("in")
        return bool(m and m["mute"])


    def headset_get_state():
        out = {}
        spk = _headset_target("out")
        if spk is not None:
            out["speaker"] = {"volume": spk["volume"] or 0, "mute": spk["mute"]}
        mic = _headset_target("in")
        if mic is not None:
            out["mic"] = {"mute": mic["mute"], "name": mic["desc"], "hard": headset_hard_mute_for(mic["desc"]),
                          "volume": mic["volume"]}
        return out


    def headset_set_volume(kind, percent):
        d = _headset_target("out" if kind == "speaker" else "in")
        if d is None:
            raise headset_HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")
        cmd = "set-sink-volume" if kind == "speaker" else "set-source-volume"
        rc, _ = _headset_pactl(cmd, d["name"], f"{max(0, min(100, int(percent)))}%")
        if rc != 0:
            raise headset_HeadsetError("A hangszerver nem fogadta el a hangerőt.")


    def headset_set_mute(kind, mute):
        d = _headset_target("out" if kind == "speaker" else "in")
        if d is None:
            raise headset_HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")
        if kind == "mic":
            with _headset_lock:
                _headset_cfg["in"] = d["name"]
            if headset_hard_mute_for(d["desc"]):
                if mute and d["volume"]:
                    _headset_saved_vol[d["name"]] = d["volume"]
                    _headset_pactl("set-source-volume", d["name"], "0%")
                elif not mute:
                    _headset_pactl("set-source-volume", d["name"], f"{_headset_saved_vol.pop(d['name'], d['volume'] or 100)}%")
        cmd = "set-sink-mute" if kind == "speaker" else "set-source-mute"
        rc, _ = _headset_pactl(cmd, d["name"], "1" if mute else "0")
        if rc != 0:
            raise headset_HeadsetError("A hangszerver nem hajtotta végre a némítást.")
        now = _headset_target("out" if kind == "speaker" else "in")
        if now and now["mute"] != bool(mute):
            raise headset_HeadsetError("A hangszerver nem hajtotta végre a némítást.")


    def headset_list_devices(kind):
        """[(id, name)] of the available outputs ('out') or inputs ('in'), and the id of the controlled one."""
        devs = _headset_devices(kind)
        cur = _headset_target(kind)
        return [(d["name"], d["desc"]) for d in devs], cur["name"] if cur else None


    def headset_set_default(kind, device_id):
        """Make a device the default and move the playing streams / recordings to it."""
        rc, _ = _headset_pactl("set-default-sink" if kind == "out" else "set-default-source", device_id)
        if rc != 0:
            raise headset_HeadsetError("A hangszerver nem fogadta el az eszközt.")
        rc, out = _headset_pactl("list", "short", "sink-inputs" if kind == "out" else "source-outputs")
        for line in out.splitlines() if rc == 0 else []:
            idx = line.split("\t", 1)[0]
            if idx.isdigit():
                _headset_pactl("move-sink-input" if kind == "out" else "move-source-output", idx, device_id)
        with _headset_lock:
            _headset_cfg[kind] = device_id


    # --------------------------------------------------------------------------- level meters (parec)
    class _headset_Peak:
        """Reads a device's audio through `parec` (small mono stream, thrown away) and keeps the latest peak 0..1."""

        def __init__(self, device):
            self.device = device
            self.peak, self.polled, self.proc = 0.0, time.monotonic(), None
            self.stop_flag = threading.Event()
            self.thread = threading.Thread(target=self._run, name="kheta-peak", daemon=True)
            self.thread.start()

        def _run(self):
            try:
                self.proc = subprocess.Popen(
                    ["parec", f"--device={self.device}", "--format=s16le", "--rate=8000", "--channels=1",
                     "--latency-msec=40", "--client-name=Kheta Tool level", "--stream-name=level"],
                    stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=_headset_env())
            except OSError:
                return
            import array
            while not self.stop_flag.is_set():
                data = self.proc.stdout.read(640)  # 40 ms
                if not data:
                    break
                a = array.array("h", data[: len(data) // 2 * 2])
                self.peak = max(abs(v) for v in a) / 32768.0 if a else 0.0
                if time.monotonic() - self.polled > 3.0:  # nobody asked for a while: stop recording
                    break
            self.close()

        def close(self):
            self.stop_flag.set()
            p, self.proc = self.proc, None
            if p:
                try:
                    p.terminate(); p.wait(1)
                except (OSError, subprocess.SubprocessError):
                    pass

        @property
        def alive(self):
            return self.thread.is_alive() and not self.stop_flag.is_set()

        def level(self):
            self.polled = time.monotonic()
            return self.peak


    _headset_peaks = {}


    def _headset_peak_for(device):
        p = _headset_peaks.get(device)
        if p is None or not p.alive:
            for k in [k for k, v in _headset_peaks.items() if not v.alive]:
                _headset_peaks.pop(k, None)
            p = _headset_peaks[device] = _headset_Peak(device)
        return p.level()


    def headset_mic_peak():
        d = _headset_target("in")
        return _headset_peak_for(d["name"]) if d else 0.0


    def headset_speaker_peak():
        """Current output level 0..1 (what is being played): the sink's monitor source."""
        d = _headset_target("out")
        return _headset_peak_for(d["name"] + ".monitor") if d else 0.0


    class headset_MicMonitor:
        """Keeps the microphone open while the headset page is visible, so the level shows even when no program uses
    the microphone. The audio is read and thrown away, nothing is stored."""

        def __init__(self):
            self.capture = self.dev = None
            self._p = None

        def start(self):
            self.stop()
            d = _headset_target("in")
            if d is None:
                return False
            self.dev, self._p = d["name"], _headset_Peak(d["name"])
            self.capture = self._p
            return True

        def level(self):
            if self._p is None or not self._p.alive:
                self.stop()
                return 0.0
            return self._p.level()

        def stop(self):
            if self._p is not None:
                self._p.close()
            self._p = self.capture = self.dev = None


# ==============================================================================
# inputsetup.py
# ==============================================================================
# Linux: gives the logged-in user access to the keyboard / mouse event devices that macros and the on-screen
# display's hotkey need. Opt-in, because it lets every program of that user read key presses (the same access the
# `input` group gives, and what an X11 session allows anyway).
#
#   kheta-tool --setup-input     installs /etc/udev/rules.d/71-kheta-tool-input.rules  (asks for the password via pkexec)
#   kheta-tool --remove-input    removes it again
import os
import shutil
import subprocess

RULE_NAME = "71-kheta-tool-input.rules"
RULE_PATH = "/etc/udev/rules.d/" + RULE_NAME
MODULES_PATH = "/etc/modules-load.d/kheta-tool.conf"
RULE = (
    "# Kheta Tool: macros and the on-screen display hotkey read the keyboard / mouse event devices and write a\n"
    "# virtual keyboard (uinput). 'uaccess' gives the user who is logged in at the machine access, nobody else.\n"
    'SUBSYSTEM=="input", KERNEL=="event*", ENV{ID_INPUT_KEYBOARD}=="1", TAG+="uaccess"\n'
    'SUBSYSTEM=="input", KERNEL=="event*", ENV{ID_INPUT_MOUSE}=="1", TAG+="uaccess"\n'
    'KERNEL=="uinput", SUBSYSTEM=="misc", TAG+="uaccess", OPTIONS+="static_node=uinput"\n'
)


def enabled():
    return os.path.exists(RULE_PATH)


def _pkexec(script):
    if not shutil.which("pkexec"):
        raise RuntimeError("A pkexec nem található (polkit csomag). Futtasd ezt rendszergazdaként: kheta-tool --setup-input")
    r = subprocess.run(["pkexec", "sh", "-c", script], capture_output=True, text=True, errors="replace", timeout=180)
    if r.returncode != 0:
        raise RuntimeError("A jogosultság megadása nem sikerült (megszakítottad a jelszókérést?).")


def enable():
    script = (f"printf '%s' '{RULE}' > {RULE_PATH} && echo uinput > {MODULES_PATH} && modprobe uinput; "
              "udevadm control --reload-rules && udevadm trigger --subsystem-match=input --subsystem-match=misc; true")
    _pkexec(script)


def disable():
    _pkexec(f"rm -f {RULE_PATH} {MODULES_PATH}; udevadm control --reload-rules; true")


def cli(arg):
    """Used by `kheta-tool --setup-input / --remove-input` (root: writes directly, otherwise via pkexec)."""
    try:
        if os.geteuid() == 0:
            if arg == "--setup-input":
                with open(RULE_PATH, "w", encoding="utf-8") as f:
                    f.write(RULE)
                with open(MODULES_PATH, "w", encoding="utf-8") as f:
                    f.write("uinput\n")
                subprocess.run(["modprobe", "uinput"])
                subprocess.run(["udevadm", "control", "--reload-rules"])
                subprocess.run(["udevadm", "trigger", "--subsystem-match=input", "--subsystem-match=misc"])
            else:
                for p in (RULE_PATH, MODULES_PATH):
                    if os.path.exists(p):
                        os.remove(p)
                subprocess.run(["udevadm", "control", "--reload-rules"])
        else:
            (enable if arg == "--setup-input" else disable)()
    except RuntimeError as e:
        print(e)
        return 1
    print("Kész. Jelentkezz ki és be újra (vagy indítsd újra a gépet), hogy a változás érvényesüljön.")
    return 0


# ==============================================================================
# macros  (macros_win.py on Windows, macros_linux.py on Linux)
# ==============================================================================
if IS_WIN:
    # Macros and button remapping for any keyboard and mouse (works with every brand, in software).
    #
    # A background thread installs Windows low-level keyboard/mouse hooks (WH_KEYBOARD_LL / WH_MOUSE_LL) while at
    # least one macro is enabled. When a trigger key/button is pressed, its action runs on a worker thread through
    # SendInput. Events that Kheta Tool injects itself are ignored, so macros never trigger each other.
    #
    # Macro (dict, stored in settings):
    #   {"name", "enabled", "trigger": {"dev": "key"|"mouse", "code": vk | "middle"|"x1"|"x2", "mods": ["ctrl",...]},
    #    "action": {"type": "keys"|"text"|"sequence"|"run"|"media"|"disable", "value": ...}, "block": True}
    #   keys:     "ctrl+shift+esc"       text: "gg wp"        run: path or URL       media: "playpause"/"next"/...
    #   sequence: [[vk, "down"|"up", delay_ms], ...]  (recorded)     disable: swallow the key/button
    import ctypes
    import ctypes.wintypes as wt
    import os
    import threading
    import time

    macros_user32 = ctypes.WinDLL("user32", use_last_error=True)
    macros_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)

    macros_WH_KEYBOARD_LL, macros_WH_MOUSE_LL = 13, 14
    macros_WM_KEYDOWN, macros_WM_KEYUP, macros_WM_SYSKEYDOWN, macros_WM_SYSKEYUP = 0x100, 0x101, 0x104, 0x105
    macros_WM_MBUTTONDOWN, macros_WM_MBUTTONUP, macros_WM_XBUTTONDOWN, macros_WM_XBUTTONUP = 0x207, 0x208, 0x20B, 0x20C
    macros_WM_QUIT, macros_WM_APP = 0x12, 0x8000
    macros_LLKHF_INJECTED, macros_LLMHF_INJECTED = 0x10, 0x01
    macros_KEYEVENTF_KEYUP, macros_KEYEVENTF_UNICODE, macros_KEYEVENTF_EXTENDEDKEY = 0x2, 0x4, 0x1
    macros_VK_CTRL, macros_VK_SHIFT, macros_VK_ALT, macros_VK_WIN = 0x11, 0x10, 0x12, 0x5B

    macros_ULONG_PTR = ctypes.c_size_t
    macros_LRESULT = ctypes.c_ssize_t


    class macros_KBDLLHOOKSTRUCT(ctypes.Structure):
        _fields_ = [("vkCode", wt.DWORD), ("scanCode", wt.DWORD), ("flags", wt.DWORD), ("time", wt.DWORD),
                    ("dwExtraInfo", macros_ULONG_PTR)]


    class macros_MSLLHOOKSTRUCT(ctypes.Structure):
        _fields_ = [("pt", wt.POINT), ("mouseData", wt.DWORD), ("flags", wt.DWORD), ("time", wt.DWORD),
                    ("dwExtraInfo", macros_ULONG_PTR)]


    class macros_KEYBDINPUT(ctypes.Structure):
        _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD), ("time", wt.DWORD),
                    ("dwExtraInfo", macros_ULONG_PTR)]


    class macros_MOUSEINPUT(ctypes.Structure):
        _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                    ("time", wt.DWORD), ("dwExtraInfo", macros_ULONG_PTR)]


    class _macros_INPUTUNION(ctypes.Union):
        _fields_ = [("ki", macros_KEYBDINPUT), ("mi", macros_MOUSEINPUT)]


    class macros_INPUT(ctypes.Structure):
        _fields_ = [("type", wt.DWORD), ("u", _macros_INPUTUNION)]


    macros_HOOKPROC = ctypes.WINFUNCTYPE(macros_LRESULT, ctypes.c_int, wt.WPARAM, wt.LPARAM)
    macros_user32.SetWindowsHookExW.argtypes = [ctypes.c_int, macros_HOOKPROC, wt.HINSTANCE, wt.DWORD]
    macros_user32.SetWindowsHookExW.restype = wt.HHOOK
    macros_user32.CallNextHookEx.argtypes = [wt.HHOOK, ctypes.c_int, wt.WPARAM, wt.LPARAM]
    macros_user32.CallNextHookEx.restype = macros_LRESULT
    macros_user32.UnhookWindowsHookEx.argtypes = [wt.HHOOK]
    macros_user32.GetMessageW.argtypes = [ctypes.POINTER(wt.MSG), wt.HWND, wt.UINT, wt.UINT]
    macros_user32.PeekMessageW.argtypes = [ctypes.POINTER(wt.MSG), wt.HWND, wt.UINT, wt.UINT, wt.UINT]
    macros_user32.PostThreadMessageW.argtypes = [wt.DWORD, wt.UINT, wt.WPARAM, wt.LPARAM]
    macros_user32.SendInput.argtypes = [wt.UINT, ctypes.POINTER(macros_INPUT), ctypes.c_int]
    macros_user32.GetAsyncKeyState.argtypes = [ctypes.c_int]
    macros_user32.GetAsyncKeyState.restype = ctypes.c_short
    macros_user32.GetKeyNameTextW.argtypes = [wt.LONG, wt.LPWSTR, ctypes.c_int]
    macros_user32.MapVirtualKeyW.argtypes = [wt.UINT, wt.UINT]

    # --------------------------------------------------------------------------- key names
    macros_NAMED = {
        "ctrl": 0x11, "shift": 0x10, "alt": 0x12, "win": 0x5B, "enter": 0x0D, "esc": 0x1B, "tab": 0x09, "space": 0x20,
        "backspace": 0x08, "delete": 0x2E, "insert": 0x2D, "home": 0x24, "end": 0x23, "pageup": 0x21, "pagedown": 0x22,
        "up": 0x26, "down": 0x28, "left": 0x25, "right": 0x27, "printscreen": 0x2C, "capslock": 0x14,
        **{f"f{i}": 0x6F + i for i in range(1, 25)},
    }
    macros_MEDIA = {"playpause": 0xB3, "next": 0xB0, "prev": 0xB1, "stop": 0xB2, "volup": 0xAF, "voldown": 0xAE,
             "mute": 0xAD}
    macros_MEDIA_HU = {"playpause": "Lejátszás / szünet", "next": "Következő szám", "prev": "Előző szám", "stop": "Leállítás",
                "volup": "Hangerő fel", "voldown": "Hangerő le", "mute": "Némítás"}
    macros_MOUSE_HU = {"middle": "Középső egérgomb", "x1": "Egér oldalgomb (hátra)", "x2": "Egér oldalgomb (előre)"}
    macros_EXTENDED = {0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x2D, 0x2E, 0x5B, 0x5C, 0x6F, 0x90, 0xA3, 0xA5}
    macros_MOD_VKS = {0x10: "shift", 0xA0: "shift", 0xA1: "shift", 0x11: "ctrl", 0xA2: "ctrl", 0xA3: "ctrl",
               0x12: "alt", 0xA4: "alt", 0xA5: "alt", 0x5B: "win", 0x5C: "win"}


    def macros_vk_name(vk):
        for n, v in macros_NAMED.items():
            if v == vk and n not in ("ctrl", "shift", "alt", "win"):
                return n.upper() if len(n) <= 3 else n.capitalize()
        sc = macros_user32.MapVirtualKeyW(vk, 0)
        buf = ctypes.create_unicode_buffer(32)
        if sc and macros_user32.GetKeyNameTextW((sc << 16) | ((1 << 24) if vk in macros_EXTENDED else 0), buf, 32):
            return buf.value
        return f"VK {vk}"


    def macros_trigger_text(t):
        if not t:
            return "—"
        mods = "+".join(m.capitalize() for m in t.get("mods", []))
        base = macros_MOUSE_HU.get(t["code"]) if t["dev"] == "mouse" else macros_vk_name(t["code"])
        return f"{mods}+{base}" if mods else base


    def macros_parse_combo(text):
        """'ctrl+shift+s' -> [0x11, 0x10, 0x53]; raises ValueError."""
        out = []
        for part in [p.strip().lower() for p in text.split("+") if p.strip()]:
            if part in macros_NAMED:
                out.append(macros_NAMED[part])
            elif len(part) == 1:
                vk = macros_user32.VkKeyScanW(ord(part)) & 0xFF
                if vk == 0xFF:
                    raise ValueError(part)
                out.append(vk)
            else:
                raise ValueError(part)
        if not out:
            raise ValueError(text)
        return out


    # --------------------------------------------------------------------------- output (SendInput)
    def _macros_key_input(vk=0, up=False, unicode_char=None):
        i = macros_INPUT(type=1)
        if unicode_char is not None:
            i.u.ki = macros_KEYBDINPUT(0, ord(unicode_char), macros_KEYEVENTF_UNICODE | (macros_KEYEVENTF_KEYUP if up else 0), 0, 0)
        else:
            flags = (macros_KEYEVENTF_KEYUP if up else 0) | (macros_KEYEVENTF_EXTENDEDKEY if vk in macros_EXTENDED else 0)
            i.u.ki = macros_KEYBDINPUT(vk, macros_user32.MapVirtualKeyW(vk, 0), flags, 0, 0)
        return i


    def macros_send(inputs):
        arr = (macros_INPUT * len(inputs))(*inputs)
        macros_user32.SendInput(len(inputs), arr, ctypes.sizeof(macros_INPUT))


    def macros_press_combo(vks):
        macros_send([_macros_key_input(v) for v in vks] + [_macros_key_input(v, up=True) for v in reversed(vks)])


    def macros_type_text(text):
        for ch in text:
            if ch == "\n":
                macros_press_combo([0x0D])
            else:
                macros_send([_macros_key_input(unicode_char=ch), _macros_key_input(unicode_char=ch, up=True)])
            time.sleep(0.004)


    def macros_run_action(action):
        t, v = action.get("type"), action.get("value")
        if t == "keys":
            macros_press_combo(macros_parse_combo(v))
        elif t == "text":
            macros_type_text(v or "")
        elif t == "media":
            macros_press_combo([macros_MEDIA[v]])
        elif t == "run":
            os.startfile(v)  # program, file or URL
        elif t == "sequence":
            for vk, kind, delay in v or []:
                time.sleep(max(0, min(delay, 5000)) / 1000)
                macros_send([_macros_key_input(vk, up=(kind == "up"))])


    # --------------------------------------------------------------------------- hook engine
    def _macros_mods_down():
        return {m for vk, m in ((macros_VK_CTRL, "ctrl"), (macros_VK_SHIFT, "shift"), (macros_VK_ALT, "alt"), (macros_VK_WIN, "win"))
                if macros_user32.GetAsyncKeyState(vk) & 0x8000}


    class macros_Engine:
        """Owns the hook thread. Callbacks may be called from that thread: keep them short."""

        def __init__(self):
            self.macros = []
            self.thread = None
            self.tid = 0
            self._ready = threading.Event()
            self.capture = None    # fn(trigger) - next key/button is captured instead of triggering
            self.recorder = None   # list of [vk, kind, t] while recording
            self.on_fire = None    # fn(macro) for the UI status line
            self._held = {}        # key / button that is down -> its macro (its release belongs to the same macro)
            self._lone_win = None  # Windows key pressed while capturing: it is the trigger if nothing follows it
            self.lock = threading.Lock()

        # -- lifecycle
        def set_macros(self, macros):
            with self.lock:
                self.macros = [m for m in macros if m.get("enabled") and m.get("trigger") and m.get("action")]
            self._update()

        def _needed(self):
            return bool(self.macros or self.capture or self.recorder is not None)

        def _want_mouse(self):
            """The mouse hook runs on every mouse movement (up to 1000/s): only there when a macro uses a mouse button."""
            return bool(self.capture) or any(m["trigger"]["dev"] == "mouse" for m in self.macros)

        def _update(self):
            if self._needed() and not self.thread:
                self._ready.clear()
                self.thread = threading.Thread(target=self._loop, name="kheta-macros", daemon=True); self.thread.start()
            elif not self._needed() and self.thread:
                self.stop()
            elif self.thread and self._ready.wait(1.0):
                macros_user32.PostThreadMessageW(self.tid, macros_WM_APP, 0, 0)     # mouse hook on / off

        def stop(self):
            if self.thread and self._ready.wait(1.0):       # just started: its message queue must exist first
                macros_user32.PostThreadMessageW(self.tid, macros_WM_QUIT, 0, 0)
                self.thread.join(1.0)
            self.thread, self.tid = None, 0

        def start_capture(self, fn):
            self.capture = fn; self._update()

        def start_recording(self):
            self.recorder = []; self._t0 = time.perf_counter(); self._update()

        def stop_recording(self):
            rec, self.recorder = self.recorder or [], None
            seq, last = [], None
            for vk, kind, t in rec:
                seq.append([vk, kind, 0 if last is None else int((t - last) * 1000)]); last = t
            self._update()
            return seq

        # -- hook thread
        def _loop(self):
            self.tid = macros_kernel32.GetCurrentThreadId()
            self._held.clear()
            kp, mp = macros_HOOKPROC(self._kb), macros_HOOKPROC(self._ms)      # must live as long as the hooks
            hk, hm = macros_user32.SetWindowsHookExW(macros_WH_KEYBOARD_LL, kp, None, 0), None
            msg = wt.MSG()
            macros_user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 0)       # creates the message queue
            self._ready.set()
            while True:
                want = self._want_mouse()
                if want and not hm:
                    hm = macros_user32.SetWindowsHookExW(macros_WH_MOUSE_LL, mp, None, 0)
                elif hm and not want:
                    macros_user32.UnhookWindowsHookEx(hm); hm = None
                if macros_user32.GetMessageW(ctypes.byref(msg), None, 0, 0) <= 0:
                    break
            for h in (hk, hm):
                if h:
                    macros_user32.UnhookWindowsHookEx(h)

        def _match(self, dev, code, mods):
            with self.lock:
                for m in self.macros:
                    t = m["trigger"]
                    if t["dev"] == dev and t["code"] == code and set(t.get("mods", [])) == mods:
                        return m
            return None

        def _fire(self, m):
            threading.Thread(target=self._safe_run, args=(m,), daemon=True).start()

        def _safe_run(self, m):
            try:
                if m["action"]["type"] != "disable":
                    macros_run_action(m["action"])
                if self.on_fire:
                    self.on_fire(m)
            except Exception:  # noqa: BLE001 - a broken macro must never break input
                pass

        def _key(self, key, down):
            """One press or release; True = it must not reach the other programs. The release always goes with its own
            press, whatever happened to Ctrl / Shift / Alt in between."""
            if down and key not in self._held:
                m = self._match(*key, _macros_mods_down() - {macros_MOD_VKS.get(key[1])})
                if not m:
                    return False
                self._held[key] = m; self._fire(m)
            else:
                m = self._held.get(key) if down else self._held.pop(key, None)
            return bool(m and m.get("block", True))

        def _kb(self, n, wparam, lparam):
            if n == 0:
                k = macros_KBDLLHOOKSTRUCT.from_address(lparam)
                if not k.flags & macros_LLKHF_INJECTED:
                    down = wparam in (macros_WM_KEYDOWN, macros_WM_SYSKEYDOWN)
                    vk = k.vkCode
                    if self.recorder is not None:
                        self.recorder.append([vk, "down" if down else "up", time.perf_counter()])
                    elif self.capture and down and vk not in macros_MOD_VKS:
                        fn, self.capture, self._lone_win = self.capture, None, None
                        fn({"dev": "key", "code": vk, "mods": sorted(_macros_mods_down())})
                        return 1
                    elif self.capture and vk in (0x5B, 0x5C):     # the Windows key alone can be a trigger too
                        if down:
                            self._lone_win = vk
                        elif self._lone_win == vk:
                            fn, self.capture, self._lone_win = self.capture, None, None
                            macros_send([_macros_key_input(0xE8), _macros_key_input(0xE8, up=True)])   # no Start menu
                            fn({"dev": "key", "code": vk, "mods": []})
                    elif vk not in macros_MOD_VKS or vk in (0x5B, 0x5C):
                        if self._key(("key", vk), down):
                            return 1
            return macros_user32.CallNextHookEx(None, n, wparam, lparam)

        def _ms(self, n, wparam, lparam):
            if n == 0 and wparam in (macros_WM_MBUTTONDOWN, macros_WM_MBUTTONUP, macros_WM_XBUTTONDOWN, macros_WM_XBUTTONUP):
                s = macros_MSLLHOOKSTRUCT.from_address(lparam)
                if not s.flags & macros_LLMHF_INJECTED:
                    down = wparam in (macros_WM_MBUTTONDOWN, macros_WM_XBUTTONDOWN)
                    code = "middle" if wparam in (macros_WM_MBUTTONDOWN, macros_WM_MBUTTONUP) else \
                        ("x1" if (s.mouseData >> 16) == 1 else "x2")
                    if self.capture and down:
                        fn, self.capture = self.capture, None
                        fn({"dev": "mouse", "code": code, "mods": sorted(_macros_mods_down())})
                        return 1
                    if down:
                        self._held.pop(("mouse", code), None)       # a mouse button does not repeat
                    if self._key(("mouse", code), down):
                        return 1
            return macros_user32.CallNextHookEx(None, n, wparam, lparam)


    macros_engine = macros_Engine()
else:
    # Macros and button remapping on Linux (any keyboard and mouse, any desktop - X11 and Wayland alike).
    #
    # Works below the desktop, on the kernel input layer (evdev), so it does not care which display server runs:
    #   * input is read from every keyboard / mouse node under /dev/input;
    #   * while a macro that blocks its key is enabled (or a key is being captured), the devices are grabbed and every
    #     event that is not a macro trigger is passed on through a virtual copy (uinput) - so typing keeps working and the
    #     trigger key never reaches the focused program;
    #   * macro output is sent through one virtual keyboard (uinput). Events Kheta Tool injects itself are never read
    #     back (the virtual devices are skipped), so macros never trigger each other.
    # Needs read access to /dev/input/event* and write access to /dev/uinput: the Kheta Tool package installs a udev rule
    # that gives both to the logged-in user (uaccess), and the user may also be put in the `input` group.
    #
    # Macro format (same as on Windows, only `code` is a Linux key code / button name instead of a Windows VK):
    #   {"name", "enabled", "trigger": {"dev": "key"|"mouse", "code": KEY_* code | "middle"|"x1"|"x2", "mods": [...]},
    #    "action": {"type": "keys"|"text"|"sequence"|"run"|"media"|"disable", "value": ...}, "block": True}
    import os
    import select
    import shutil
    import subprocess
    import threading
    import time


    try:
        import evdev as macros_evdev
        from evdev import ecodes as macros_ec
    except ImportError:  # python-evdev not installed: macros are reported as unavailable, the rest of the app works
        macros_evdev = macros_ec = None

    macros_MOD_CODES = {}
    macros_NAMED = {}
    macros_MEDIA = {}
    if macros_ec:
        macros_MOD_CODES = {macros_ec.KEY_LEFTCTRL: "ctrl", macros_ec.KEY_RIGHTCTRL: "ctrl", macros_ec.KEY_LEFTSHIFT: "shift", macros_ec.KEY_RIGHTSHIFT: "shift",
                     macros_ec.KEY_LEFTALT: "alt", macros_ec.KEY_RIGHTALT: "alt", macros_ec.KEY_LEFTMETA: "win", macros_ec.KEY_RIGHTMETA: "win"}
        macros_NAMED = {
            "ctrl": macros_ec.KEY_LEFTCTRL, "shift": macros_ec.KEY_LEFTSHIFT, "alt": macros_ec.KEY_LEFTALT, "win": macros_ec.KEY_LEFTMETA,
            "super": macros_ec.KEY_LEFTMETA, "enter": macros_ec.KEY_ENTER, "esc": macros_ec.KEY_ESC, "tab": macros_ec.KEY_TAB, "space": macros_ec.KEY_SPACE,
            "backspace": macros_ec.KEY_BACKSPACE, "delete": macros_ec.KEY_DELETE, "insert": macros_ec.KEY_INSERT, "home": macros_ec.KEY_HOME,
            "end": macros_ec.KEY_END, "pageup": macros_ec.KEY_PAGEUP, "pagedown": macros_ec.KEY_PAGEDOWN, "up": macros_ec.KEY_UP, "down": macros_ec.KEY_DOWN,
            "left": macros_ec.KEY_LEFT, "right": macros_ec.KEY_RIGHT, "printscreen": macros_ec.KEY_SYSRQ, "capslock": macros_ec.KEY_CAPSLOCK,
            **{f"f{i}": getattr(macros_ec, f"KEY_F{i}") for i in range(1, 25) if hasattr(macros_ec, f"KEY_F{i}")},
        }
        macros_MEDIA = {"playpause": macros_ec.KEY_PLAYPAUSE, "next": macros_ec.KEY_NEXTSONG, "prev": macros_ec.KEY_PREVIOUSSONG, "stop": macros_ec.KEY_STOPCD,
                 "volup": macros_ec.KEY_VOLUMEUP, "voldown": macros_ec.KEY_VOLUMEDOWN, "mute": macros_ec.KEY_MUTE}
    macros_MEDIA_HU = {"playpause": "Lejátszás / szünet", "next": "Következő szám", "prev": "Előző szám", "stop": "Leállítás",
                "volup": "Hangerő fel", "voldown": "Hangerő le", "mute": "Némítás"}
    macros_MOUSE_HU = {"middle": "Középső egérgomb", "x1": "Egér oldalgomb (hátra)", "x2": "Egér oldalgomb (előre)"}
    macros_MOUSE_CODES = {}  # evdev button -> our name
    if macros_ec:
        macros_MOUSE_CODES = {macros_ec.BTN_MIDDLE: "middle", macros_ec.BTN_SIDE: "x1", macros_ec.BTN_EXTRA: "x2"}

    # US-layout fallback for typing text without xdotool / wtype: char -> (key code name, needs shift)
    _macros_US = {}
    if macros_ec:
        for _macros_c in "abcdefghijklmnopqrstuvwxyz":
            _macros_US[_macros_c] = (getattr(macros_ec, f"KEY_{_macros_c.upper()}"), False); _macros_US[_macros_c.upper()] = (getattr(macros_ec, f"KEY_{_macros_c.upper()}"), True)
        for _macros_i, _macros_c in enumerate("1234567890"):
            _macros_US[_macros_c] = (getattr(macros_ec, f"KEY_{_macros_c}"), False)
        for _macros_c, _macros_k in zip("!@#$%^&*()", "1234567890"):
            _macros_US[_macros_c] = (getattr(macros_ec, f"KEY_{_macros_k}"), True)
        for _macros_c, (_macros_k, _macros_s) in {" ": ("SPACE", False), "\t": ("TAB", False), "-": ("MINUS", False), "_": ("MINUS", True),
                             "=": ("EQUAL", False), "+": ("EQUAL", True), "[": ("LEFTBRACE", False), "{": ("LEFTBRACE", True),
                             "]": ("RIGHTBRACE", False), "}": ("RIGHTBRACE", True), ";": ("SEMICOLON", False),
                             ":": ("SEMICOLON", True), "'": ("APOSTROPHE", False), '"': ("APOSTROPHE", True),
                             ",": ("COMMA", False), "<": ("COMMA", True), ".": ("DOT", False), ">": ("DOT", True),
                             "/": ("SLASH", False), "?": ("SLASH", True), "\\": ("BACKSLASH", False),
                             "|": ("BACKSLASH", True), "`": ("GRAVE", False), "~": ("GRAVE", True)}.items():
            _macros_US[_macros_c] = (getattr(macros_ec, f"KEY_{_macros_k}"), _macros_s)


    def macros_unavailable_reason():
        """None when macros can work, otherwise a Hungarian explanation of what is missing."""
        if macros_evdev is None:
            return "A makrókhoz a python-evdev csomag kell (Debian: python3-evdev, Arch: python-evdev)."
        if not os.path.exists("/dev/uinput"):
            return "A /dev/uinput nem létezik: töltsd be az uinput modult (sudo modprobe uinput)."
        if not os.access("/dev/uinput", os.W_OK):
            return ("Nincs jogod a /dev/uinput használatához. A Kheta Tool csomag udev-szabályt telepít hozzá: jelentkezz "
                    "ki és be újra, vagy add magad az input csoporthoz (sudo usermod -aG input $USER).")
        try:
            if not any(os.access(os.path.join("/dev/input", n), os.R_OK) for n in os.listdir("/dev/input")
                       if n.startswith("event")):
                return ("Nincs jogod a /dev/input/event* olvasásához: jelentkezz ki és be újra, vagy add magad az input "
                        "csoporthoz (sudo usermod -aG input $USER).")
        except OSError:
            return "A /dev/input nem olvasható."
        return None


    # --------------------------------------------------------------------------- key names
    def macros_vk_name(code):
        if not macros_ec:
            return str(code)
        for n, v in macros_NAMED.items():
            if v == code and n not in ("ctrl", "shift", "alt", "win", "super"):
                return n.upper() if len(n) <= 3 else n.capitalize()
        n = macros_ec.KEY.get(code) or macros_ec.BTN.get(code)
        if isinstance(n, (list, tuple)):
            n = n[0]
        if not n:
            return f"Key {code}"
        n = n.replace("KEY_", "").replace("BTN_", "")
        return n if len(n) <= 1 else n.capitalize()


    def macros_trigger_text(t):
        if not t:
            return "—"
        mods = "+".join(m.capitalize() for m in t.get("mods", []))
        base = macros_MOUSE_HU.get(t["code"]) if t["dev"] == "mouse" else macros_vk_name(t["code"])
        return f"{mods}+{base}" if mods else base


    def macros_parse_combo(text):
        """'ctrl+shift+s' -> [KEY_LEFTCTRL, KEY_LEFTSHIFT, KEY_S]; raises ValueError."""
        out = []
        for part in [p.strip().lower() for p in text.split("+") if p.strip()]:
            if part in macros_NAMED:
                out.append(macros_NAMED[part])
            elif len(part) == 1 and part in _macros_US and not _macros_US[part][1]:
                out.append(_macros_US[part][0])
            else:
                raise ValueError(part)
        if not out:
            raise ValueError(text)
        return out


    # --------------------------------------------------------------------------- output (uinput)
    _macros_out = None
    _macros_out_lock = threading.Lock()


    def _macros_output():
        global _macros_out
        with _macros_out_lock:
            if _macros_out is None:
                caps = {macros_ec.EV_KEY: sorted(set(range(1, 249)) | set(macros_MEDIA.values()))}
                _macros_out = macros_evdev.UInput(caps, name="Kheta Tool virtual keyboard")
            return _macros_out


    def macros_close_output():
        global _macros_out
        with _macros_out_lock:
            if _macros_out is not None:
                try:
                    _macros_out.close()
                except OSError:
                    pass
                _macros_out = None


    def macros_send(events):
        """events: [(code, 1|0)] written in order, each followed by a sync."""
        ui = _macros_output()
        for code, val in events:
            ui.write(macros_ec.EV_KEY, code, val); ui.syn()


    def macros_press_combo(codes):
        macros_send([(c, 1) for c in codes] + [(c, 0) for c in reversed(codes)])


    def macros_type_text(text):
        if session_type() == "wayland" and shutil.which("wtype"):
            subprocess.run(["wtype", "--", text], timeout=30, check=False)
            return
        if shutil.which("xdotool") and (session_type() == "x11" or os.environ.get("DISPLAY")):
            subprocess.run(["xdotool", "type", "--clearmodifiers", "--", text], timeout=30, check=False)
            return
        for ch in text:  # no helper installed: US keyboard layout, ASCII only
            if ch == "\n":
                macros_press_combo([macros_ec.KEY_ENTER])
            elif ch in _macros_US:
                code, shift = _macros_US[ch]
                macros_press_combo(([macros_ec.KEY_LEFTSHIFT] if shift else []) + [code])
            time.sleep(0.004)


    def macros_run_action(action):
        t, v = action.get("type"), action.get("value")
        if t == "keys":
            macros_press_combo(macros_parse_combo(v))
        elif t == "text":
            macros_type_text(v or "")
        elif t == "media":
            macros_press_combo([macros_MEDIA[v]])
        elif t == "run":
            target = os.path.expanduser(v or "")
            if os.path.isfile(target) and os.access(target, os.X_OK):
                subprocess.Popen([target], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.Popen(["xdg-open", target], start_new_session=True, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
        elif t == "sequence":
            for code, kind, delay in v or []:
                time.sleep(max(0, min(delay, 5000)) / 1000)
                macros_send([(code, 0 if kind == "up" else 1)])


    # --------------------------------------------------------------------------- input engine
    def _macros_wanted(dev):
        """Keyboards and mice (also those with several nodes), never our own virtual devices."""
        if dev.name.startswith("Kheta Tool"):
            return False
        keys = set(dev.capabilities().get(macros_ec.EV_KEY, []))
        return macros_ec.KEY_A in keys or macros_ec.BTN_MIDDLE in keys or macros_ec.BTN_SIDE in keys


    class macros_Engine:
        """Owns the input thread. Callbacks may be called from that thread: keep them short."""

        def __init__(self):
            self.macros = []
            self.thread = None
            self.capture = None    # fn(trigger) - next key/button is captured instead of triggering
            self.recorder = None   # list of [code, kind, t] while recording
            self.on_fire = None    # fn(macro) for the UI status line
            self.hotkey = None     # (mods set, evdev code, fn) - global key for the on-screen display, never grabbed
            self.last_error = None
            self._lone_win = None
            self._held, self._mods = {}, set()     # held: code that is down -> its macro
            self._stop = threading.Event()
            self.lock = threading.Lock()

        # -- lifecycle
        def set_macros(self, macros):
            with self.lock:
                self.macros = [m for m in macros if m.get("enabled") and m.get("trigger") and m.get("action")]
            self._update()

        def set_hotkey(self, hk):
            self.hotkey = hk; self._update()

        def _needed(self):
            return bool(self.macros or self.capture or self.recorder is not None or self.hotkey)

        def _want_grab(self):
            return bool(self.capture) or any(m.get("block", True) or m["action"].get("type") == "disable"
                                             for m in self.macros)

        def _update(self):
            if self._needed() and not (self.thread and self.thread.is_alive()):
                why = macros_unavailable_reason()
                self.last_error = why
                if why:
                    return
                self._stop.clear()
                self.thread = threading.Thread(target=self._loop, name="kheta-macros", daemon=True); self.thread.start()
            elif not self._needed() and self.thread:
                self.stop()

        def stop(self):
            self._stop.set()
            if self.thread:
                self.thread.join(2.0)
            self.thread = None
            macros_close_output()

        def start_capture(self, fn):
            self.capture = fn; self._update()

        def start_recording(self):
            self.recorder = []; self._update()

        def stop_recording(self):
            rec, self.recorder = self.recorder or [], None
            seq, last = [], None
            for code, kind, t in rec:
                seq.append([code, kind, 0 if last is None else int((t - last) * 1000)]); last = t
            self._update()
            return seq

        # -- input thread
        def _loop(self):
            devs = {}      # fd -> [InputDevice, UInput passthrough or None, grabbed]
            self._held.clear(); self._mods.clear()
            last_scan = 0.0
            try:
                while not self._stop.is_set():
                    now = time.monotonic()
                    if now - last_scan > 3.0:
                        self._scan(devs); last_scan = now
                    self._regrab(devs)
                    if not devs:
                        self._stop.wait(0.5); continue
                    try:
                        ready, _, _ = select.select(list(devs), [], [], 0.4)
                    except (OSError, ValueError):
                        self._scan(devs); continue
                    for fd in ready:
                        d = devs.get(fd)
                        if d is None:
                            continue
                        try:
                            for ev in d[0].read():
                                self._event(d, ev)
                        except OSError:  # unplugged
                            self._drop(devs, fd)
            finally:
                for fd in list(devs):
                    self._drop(devs, fd)

        def _scan(self, devs):
            known = {d[0].path for d in devs.values()}
            try:
                paths = macros_evdev.list_devices()
            except OSError:
                return
            for p in paths:
                if p in known:
                    continue
                try:
                    dev = macros_evdev.InputDevice(p)
                    if _macros_wanted(dev):
                        devs[dev.fd] = [dev, None, False]
                    else:
                        dev.close()
                except OSError:
                    pass
            for fd in [f for f, d in devs.items() if not os.path.exists(d[0].path)]:
                self._drop(devs, fd)

        def _drop(self, devs, fd):
            d = devs.pop(fd, None)
            if not d:
                return
            for obj in (d[1], d[0]):
                try:
                    if obj is d[0] and d[2]:
                        obj.ungrab()
                    obj.close()
                except OSError:
                    pass

        def _regrab(self, devs):
            want = self._want_grab()
            for d in devs.values():
                if want and not d[2]:
                    try:
                        d[1] = d[1] or macros_evdev.UInput.from_device(d[0], name=f"Kheta Tool passthrough {d[0].name}"[:80])
                        d[0].grab(); d[2] = True
                    except OSError:
                        d[2] = False
                elif not want and d[2]:
                    try:
                        d[0].ungrab()
                    except OSError:
                        pass
                    d[2] = False

        def _pass(self, d, ev):
            if d[2] and d[1] is not None:
                try:
                    d[1].write_event(ev)
                except OSError:
                    pass

        def _match(self, dev, code, mods):
            with self.lock:
                for m in self.macros:
                    t = m["trigger"]
                    if t["dev"] == dev and t["code"] == code and set(t.get("mods", [])) == mods:
                        return m
            return None

        def _fire(self, m):
            threading.Thread(target=self._safe_run, args=(m,), daemon=True).start()

        def _safe_run(self, m):
            try:
                if m["action"]["type"] != "disable":
                    macros_run_action(m["action"])
                if self.on_fire:
                    self.on_fire(m)
            except Exception:  # noqa: BLE001 - a broken macro must never break input
                pass

        def _win_key(self, d, code, val):
            """The Super key alone can be a trigger too (e.g. switched off for games). True = swallowed."""
            if self.capture:
                if val == 1:
                    self._lone_win = code
                elif val == 0 and self._lone_win == code:
                    fn, self.capture, self._lone_win = self.capture, None, None
                    fn({"dev": "key", "code": code, "mods": []})
                return False
            if val == 1:
                m = self._match("key", code, {macros_MOD_CODES[c] for c in self._mods if c != code})
                if m:
                    self._held[code] = m; self._fire(m)
            else:
                m = self._held.get(code) if val else self._held.pop(code, None)
            return bool(m and m.get("block", True) and d[2])

        def _event(self, d, ev):
            if ev.type != macros_ec.EV_KEY:
                self._pass(d, ev); return
            code, val = ev.code, ev.value          # val: 1 down, 0 up, 2 auto-repeat
            if code in macros_MOD_CODES:
                if macros_MOD_CODES[code] == "win" and self.recorder is None and self._win_key(d, code, val):
                    return
                (self._mods.add if val else self._mods.discard)(code)
                self._pass(d, ev); return
            self._lone_win = None
            mods = {macros_MOD_CODES[c] for c in self._mods}
            hk = self.hotkey
            if hk and val == 1 and code == hk[1] and mods == hk[0]:
                try:
                    hk[2]()
                except Exception:  # noqa: BLE001
                    pass
            mouse = code in macros_MOUSE_CODES
            if not mouse and code >= macros_ec.BTN_MISC:  # left/right button, touch, ... : never ours
                self._pass(d, ev); return
            if self.recorder is not None and not mouse:
                if val != 2:
                    self.recorder.append([code, "down" if val else "up", time.perf_counter()])
                self._pass(d, ev); return
            if self.capture and val == 1:
                fn, self.capture = self.capture, None
                fn({"dev": "mouse", "code": macros_MOUSE_CODES[code], "mods": sorted(mods)} if mouse
                   else {"dev": "key", "code": code, "mods": sorted(mods)})
                return                                    # swallowed (the device is grabbed while capturing)
            if val == 1:
                m = self._match("mouse" if mouse else "key", macros_MOUSE_CODES[code] if mouse else code, mods)
                if m:
                    self._held[code] = m; self._fire(m)
            else:       # repeat and release go with their own press, whatever happened to Ctrl / Shift in between
                m = self._held.get(code) if val else self._held.pop(code, None)
            if m and m.get("block", True) and d[2]:
                return
            self._pass(d, ev)


    macros_engine = macros_Engine()


# ==============================================================================
# devices/openrgb.py
# ==============================================================================
# OpenRGB bridge: lighting for every brand OpenRGB knows (500+ devices), incl. per-key colours.
#
# Kheta Tool talks to OpenRGB's SDK server (TCP, localhost:6742) with its own small client (protocol v3, the
# documented binary "ORGB" protocol), so no OpenRGB code is bundled. OpenRGB itself (GPL-2.0, https://openrgb.org)
# is downloaded on request into %LOCALAPPDATA%\Kheta Tool\OpenRGB and started hidden as a server.
import os
import socket
import struct
import subprocess
import threading
import time
import zipfile
from dataclasses import dataclass, field


openrgb_HOST, PORT = "127.0.0.1", 6742
PROTOCOL = 3
openrgb_DOWNLOAD_URL = "https://codeberg.org/OpenRGB/OpenRGB/releases/download/release_1.1/OpenRGB_1.1_Windows_64_8e16de2.zip"
openrgb_DOWNLOAD_SHA256 = "63291726c6fc84eb479ef2ee752e97e1187f6ce9c49fd27eee40ded588a8172a"
HOME = os.path.join(data_dir(), "OpenRGB")

# packet ids
COUNT, DATA, PROTO, NAME, UPDATE_LEDS, UPDATE_ZONE, CUSTOM, UPDATE_MODE = 0, 1, 40, 50, 1050, 1051, 1100, 1101
TYPES = {0: "motherboard", 1: "dram", 2: "gpu", 3: "cooler", 4: "ledstrip", 5: "keyboard", 6: "mouse", 7: "mousemat",
         8: "headset", 9: "headset_stand", 10: "gamepad", 11: "light", 12: "speaker", 13: "virtual", 14: "storage",
         15: "case", 16: "microphone", 17: "accessory", 18: "keypad"}


@dataclass
class Mode:
    name: str
    value: int
    flags: int
    raw: tuple  # remaining fields, re-sent unchanged by set_mode


@dataclass
class Zone:
    name: str
    type: int
    count: int
    matrix: list = None  # rows of LED indexes (0xFFFFFFFF = empty)


@dataclass
class Controller:
    index: int
    type: str
    name: str
    vendor: str
    description: str
    serial: str
    location: str
    modes: list
    active_mode: int
    zones: list
    leds: list  # LED names
    colors: list = field(default_factory=list)

    @property
    def vidpid(self):
        """(vid, pid) from a HID location like 'HID: \\\\?\\hid#vid_145f&pid_030b...', else None."""
        loc = self.location.lower()
        try:
            v = loc.index("vid_"); p = loc.index("pid_")
            return int(loc[v + 4:v + 8], 16), int(loc[p + 4:p + 8], 16)
        except ValueError:
            return None

    @property
    def per_led(self):
        return len(self.leds) > 1

    @property
    def keymap(self):
        """Matrix zone (rows of LED indexes) if the device has one – keyboards with per-key lighting."""
        for z in self.zones:
            if z.matrix:
                return z
        return None


class _Reader:
    def __init__(self, b):
        self.b, self.i = b, 0

    def u(self, fmt):
        v = struct.unpack_from("<" + fmt, self.b, self.i); self.i += struct.calcsize(fmt)
        return v if len(v) > 1 else v[0]

    def s(self):
        n = self.u("H"); v = self.b[self.i:self.i + n]; self.i += n
        return v.rstrip(b"\0").decode("utf-8", "replace")


def _string(s):
    b = s.encode() + b"\0"
    return struct.pack("<H", len(b)) + b


def _colors(cols):
    return struct.pack("<H", len(cols)) + b"".join(struct.pack("<BBBx", *c) for c in cols)


class Client:
    def __init__(self, timeout=2.0):
        self.lock = threading.Lock()
        self.sock = socket.create_connection((openrgb_HOST, PORT), timeout=timeout)
        self.sock.settimeout(5)
        self._send(PROTO, 0, struct.pack("<I", PROTOCOL))
        self.version = min(PROTOCOL, struct.unpack("<I", self._recv(PROTO))[0])
        self._send(NAME, 0, b"Kheta Tool\0")

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass

    def _send(self, pid, dev, data=b""):
        self.sock.sendall(b"ORGB" + struct.pack("<III", dev, pid, len(data)) + data)

    def _exact(self, n):
        buf = b""
        while len(buf) < n:
            chunk = self.sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("OpenRGB closed the connection")
            buf += chunk
        return buf

    def _recv(self, want):
        while True:
            head = self._exact(16)
            _, pid, size = struct.unpack("<III", head[4:])
            body = self._exact(size)
            if pid == want:
                return body  # other packets (e.g. device list updated) are skipped

    def controllers(self):
        with self.lock:
            self._send(COUNT, 0)
            n = struct.unpack("<I", self._recv(COUNT))[0]
            out = []
            for i in range(n):
                self._send(DATA, i, struct.pack("<I", self.version))
                out.append(self._parse(i, self._recv(DATA)))
            return out

    def _parse(self, idx, b):
        r = _Reader(b); r.u("I")
        typ = r.u("i"); name = r.s(); vendor = r.s() if self.version >= 1 else ""
        desc, _ver, serial, loc = r.s(), r.s(), r.s(), r.s()
        nmodes = r.u("H"); active = r.u("i"); modes = []
        for _ in range(nmodes):
            mname = r.s(); value, flags = r.u("iI")
            # v3: speed_min/max, brightness_min/max, colors_min/max, speed, brightness, direction, color_mode
            nums = r.u("I" * 10 if self.version >= 3 else "I" * 7)
            ncol = r.u("H"); cols = [r.u("BBBx") for _ in range(ncol)]
            modes.append(Mode(mname, value, flags, (nums, cols)))
        zones = []
        for _ in range(r.u("H")):
            zname = r.s(); ztype = r.u("i"); _mn, _mx, count = r.u("III"); mlen = r.u("H"); matrix = None
            if mlen:
                h, w = r.u("II"); flat = [r.u("I") for _ in range(h * w)]
                matrix = [flat[y * w:(y + 1) * w] for y in range(h)]
            zones.append(Zone(zname, ztype, count, matrix))
        leds = []
        for _ in range(r.u("H")):
            leds.append(r.s()); r.u("I")
        colors = [r.u("BBBx") for _ in range(r.u("H"))]
        return Controller(idx, TYPES.get(typ, "other"), name, vendor, desc, serial, loc, modes, active, zones, leds,
                          colors)

    def direct(self, idx):
        """Switch to the per-LED ('Direct'/'Custom') mode."""
        with self.lock:
            self._send(CUSTOM, idx)

    def set_mode(self, ctrl, mode_index, color=None, speed=None, brightness=None):
        m = ctrl.modes[mode_index]
        nums, cols = list(m.raw[0]), list(m.raw[1])
        v3 = self.version >= 3
        if speed is not None:
            nums[6 if v3 else 4] = speed
        if brightness is not None and v3:
            nums[7] = brightness
        if color is not None and cols:
            cols = [tuple(color)] * len(cols)
        body = struct.pack("<i", mode_index) + _string(m.name) + struct.pack("<iI", m.value, m.flags)
        body += struct.pack("<" + "I" * len(nums), *nums) + _colors(cols)
        with self.lock:
            self._send(UPDATE_MODE, ctrl.index, struct.pack("<I", len(body) + 4) + body)

    def set_leds(self, idx, colors):
        body = _colors(colors)
        with self.lock:
            self._send(UPDATE_LEDS, idx, struct.pack("<I", len(body) + 4) + body)


# ---------------------------------------------------------------- server management
def exe_path():
    if IS_LINUX:  # the distribution's own package (Arch: openrgb; Debian: the official .deb from openrgb.org)
        return which("openrgb")
    for root, _dirs, files in list(os.walk(addon_path("OpenRGB"))) + list(os.walk(HOME)):
        if "OpenRGB.exe" in files:
            return os.path.join(root, "OpenRGB.exe")
    for p in (os.path.join(os.environ.get("ProgramFiles", ""), "OpenRGB", "OpenRGB.exe"),):
        if os.path.exists(p):
            return p
    return None


def openrgb_installed():
    return exe_path() is not None


last_running = False  # cached result for the UI thread (a refused localhost connect can take ~2 s on Windows)


def openrgb_running_():
    """Network check - call it on a worker thread only."""
    global last_running
    try:
        socket.create_connection((openrgb_HOST, PORT), timeout=0.3).close()
        last_running = True
    except OSError:
        last_running = False
    return last_running


_proc = None


def start(wait=20.0):
    """Starts OpenRGB as a hidden SDK server (if not already serving). Returns True when it answers."""
    global _proc
    if openrgb_running_():
        return True
    exe = exe_path()
    if not exe:
        return False
    if IS_LINUX:
        _proc = subprocess.Popen([exe, "--server", "--server-port", str(PORT), "--noautoconnect"],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    else:
        si = subprocess.STARTUPINFO(); si.dwFlags |= subprocess.STARTF_USESHOWWINDOW; si.wShowWindow = 0
        _proc = subprocess.Popen([exe, "--server", "--server-port", str(PORT), "--noautoconnect"],
                                 cwd=os.path.dirname(exe), startupinfo=si, creationflags=0x08000000)
    end = time.monotonic() + wait
    while time.monotonic() < end:
        if openrgb_running_():
            return True
        time.sleep(0.3)
    return False


admin = False  # True after start_admin(): that elevated OpenRGB cannot be stopped from here


def start_admin(wait=25.0, prompt=False):
    """Starts OpenRGB as administrator: needed for motherboard and RAM lighting (SMBus). True when it answers.
    prompt=True (the button): Windows asks at once, and an OpenRGB that already runs is started again as administrator;
    None when the user said no - then nothing was changed. Otherwise the setup's task starts it without a prompt."""
    if IS_LINUX:  # no administrator mode: udev rules give the user access to the lights (SMBus: i2c-dev + group)
        return start(wait)
    exe = exe_path()
    if not exe:
        return False
    if prompt:
        args = f"--server --server-port {PORT} --noautoconnect --startminimized"
        if any((p.info["name"] or "").lower() == "openrgb.exe" for p in psutil.process_iter(["name"])):
            sysdir = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")     # closed only after the yes
            code = _eq_runas(os.path.join(sysdir, "cmd.exe"),
                             f'/d /c ""{sysdir}\\taskkill.exe" /f /im OpenRGB.exe & "{sysdir}\\ping.exe" -n 2 127.0.0.1 >nul & '
                             f'start "" /min /d "{os.path.dirname(exe)}" "{exe}" {args}"')
        else:
            code = _eq_runas(exe, args, wait=False)
        if code is None:
            return None
        reset()         # the old connection belongs to the closed one
        return _wait_admin(wait)
    stop()
    time.sleep(0.8)
    if openrgb_running_():
        return True  # someone else's OpenRGB is serving: leave it
    if not tasks_run(OPENRGB):  # the setup's task starts it as admin without a prompt
        if _eq_runas(exe, f'--server --server-port {PORT} --noautoconnect --startminimized', wait=False) is None:
            return False
    return _wait_admin(wait)


def _wait_admin(wait):
    global admin
    admin = True
    end = time.monotonic() + wait
    while time.monotonic() < end:
        if openrgb_running_():
            return True
        time.sleep(0.4)
    return False


def stop():
    """Stops the server only if Kheta Tool started it."""
    if _proc and _proc.poll() is None:
        _proc.terminate()


OPENRGB_IDLE = ("Az OpenRGB most nem fut, mert ezen a gépen nem talált hozzá való eszközt. Új eszköz csatlakoztatásakor "
                "magától újra keres, a gombbal bármikor te is elindíthatod.")


def openrgb_shut():
    """Ends the OpenRGB Kheta Tool started (as its own process or through the setup's task), nobody else's."""
    global admin
    reset(); stop()
    if IS_WIN:
        tasks_end(OPENRGB)
    end = time.monotonic() + 6
    while openrgb_running_() and time.monotonic() < end:
        time.sleep(0.4)
    if not last_running:
        admin = False
    return not last_running


def openrgb_hardware():
    """What decides whether OpenRGB can find anything besides USB devices: board, video cards, memory size, version."""
    out = {"openrgb " + openrgb_DOWNLOAD_SHA256[:8], f"ram {round(psutil.virtual_memory().total / 2 ** 30)}"}
    if IS_WIN:
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\BIOS") as k:
                out.add("board " + str(winreg.QueryValueEx(k, "BaseBoardProduct")[0]))
        except OSError:
            pass
        for i in range(8):
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SYSTEM\CurrentControlSet\Control\Class"
                                    rf"\{{4d36e968-e325-11ce-bfc1-08002be10318}}\{i:04d}") as k:
                    out.add("gpu " + str(winreg.QueryValueEx(k, "MatchingDeviceId")[0]))
            except OSError:
                pass
    return out


_client = None


def client():
    """Shared connection (reconnects when needed); None if OpenRGB is not serving."""
    global _client
    if _client is None:
        try:
            _client = Client()
        except OSError:
            return None
    return _client


def reset():
    global _client
    if _client:
        _client.close()
    _client = None


def controllers():
    c = client()
    if not c:
        return []
    try:
        return c.controllers()
    except (OSError, ConnectionError, struct.error):
        reset()
        return []


# ==============================================================================
# pages2.py
# ==============================================================================
# Pages added in 2.1: RGB devices of every brand (OpenRGB), macros, equalizer, device chooser, updates.
import copy

from PySide6.QtCore import QObject, Qt, QTimer, Signal
from PySide6.QtWidgets import (QButtonGroup, QCheckBox, QComboBox, QDialog, QFileDialog, QFrame, QGridLayout,
                               QHBoxLayout, QLabel, QLineEdit, QPushButton, QSlider, QVBoxLayout, QWidget)


def _btn(text, kind="ghost", fn=None):
    b = QPushButton(); b.setObjectName(kind); glyph_text(b, text); b.setCursor(Qt.PointingHandCursor)
    if fn:
        b.clicked.connect(lambda *_: fn())
    return b


def _hint(text):
    lab = QLabel(text); lab.setObjectName("hint"); lab.setWordWrap(True)
    return lab


def _clear(lay):
    while lay.count():
        it = lay.takeAt(0)
        if it.widget():
            it.widget().deleteLater()
        elif it.layout():
            _clear(it.layout())


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(c):
    return "#%02x%02x%02x" % tuple(c[:3])


# --------------------------------------------------------------------------- device chooser
class DeviceChooser(QFrame):
    """'Controlled device' selector shown on the Keyboard/Mouse pages when several are connected."""

    def __init__(self, win, kind):
        super().__init__()
        self.win, self.kind = win, kind
        self.setObjectName("row")
        h = QHBoxLayout(self); h.setContentsMargins(16, 8, 16, 8)
        h.addWidget(QLabel("Több " + ("billentyűzet" if kind == "keyboard" else "egér") + " van csatlakoztatva. Ezt állítod:"))
        self.combo = QComboBox(); self.combo.setMinimumWidth(320); h.addWidget(self.combo, 1)
        self.combo.activated.connect(self._picked)
        self.hide()

    def set_devices(self, devices, current):
        cands = [d for d in devices if d.kind == self.kind]
        self.combo.blockSignals(True); self.combo.clear()
        for d in cands:
            self.combo.addItem(f"{d.title}  ({d.key}){'  · teljes támogatás' if d.driver else ''}", d.key)
            if current is d:
                self.combo.setCurrentIndex(self.combo.count() - 1)
        self.combo.blockSignals(False)
        self.setVisible(len(cands) > 1)

    def _picked(self, i):
        self.win.choose_device(self.kind, self.combo.itemData(i))


# --------------------------------------------------------------------------- RGB (OpenRGB)
class _pages2_Bridge(QObject):
    progress = Signal(float)


class LedEditor(QWidget):
    """Per-key / per-LED painter. Keyboards with a key map are drawn as a grid, other devices as a LED list."""

    def __init__(self, ctrl, colors):
        super().__init__()
        self.ctrl = ctrl
        self.colors = list(colors) if colors and len(colors) == len(ctrl.leds) else ["#000000"] * len(ctrl.leds)
        self.brush = "#8b5cff"
        self.buttons = {}
        lay = QVBoxLayout(self); lay.setContentsMargins(0, 0, 0, 0); lay.setSpacing(8)
        top = QHBoxLayout(); top.addWidget(QLabel("Ecset"))
        self.brush_sw = Swatch(self.brush, 28); self.brush_sw.changed.connect(self._set_brush); top.addWidget(self.brush_sw)
        top.addLayout(palette_row(24, self._set_brush))
        top.addStretch(1)
        top.addWidget(_btn("Mind ilyen", fn=self.fill))
        lay.addLayout(top)
        grid = QGridLayout(); grid.setSpacing(4)
        km = ctrl.keymap
        if km:
            for y, row in enumerate(km.matrix):
                for x, idx in enumerate(row):
                    if idx < len(ctrl.leds):
                        grid.addWidget(self._led_button(idx, small=True), y, x)
        else:
            for i in range(len(ctrl.leds)):
                grid.addWidget(self._led_button(i), i // 8, i % 8)
        lay.addLayout(grid)
        lay.addWidget(_hint("Kattints a gombokra/LED-ekre az ecset színével festéshez, majd nyomd meg az Alkalmaz gombot"))

    def _led_button(self, idx, small=False):
        name = self.ctrl.leds[idx].replace("Key: ", "")
        b = QPushButton(name if len(name) <= (5 if small else 14) else name[:4] + "…")
        b.setToolTip(self.ctrl.leds[idx]); b.setCursor(Qt.PointingHandCursor)
        b.setFixedHeight(30 if small else 32)
        if small:
            b.setMinimumWidth(34)
        b.clicked.connect(lambda _=False, i=idx: self.paint(i))
        self.buttons[idx] = b; self._style(idx)
        return b

    def _style(self, idx):
        c = self.colors[idx]
        r, g, b = hex_rgb(c)
        fg = "#000" if (r * 299 + g * 587 + b * 114) / 1000 > 140 else "#fff"
        self.buttons[idx].setStyleSheet(f"background:{c}; color:{fg}; border:1px solid #323235; border-radius:6px;"
                                        "font-size:11px; padding:2px;")

    def _set_brush(self, c):
        self.brush = c; self.brush_sw.set_color(c)

    def paint(self, idx):
        self.colors[idx] = self.brush; self._style(idx)

    def fill(self):
        for i in range(len(self.colors)):
            self.colors[i] = self.brush; self._style(i)


class RgbDeviceCard(QFrame):
    def __init__(self, page, ctrl, saved):
        super().__init__()
        self.page, self.ctrl = page, ctrl
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
        head = QHBoxLayout()
        t = QLabel(page.title_of(ctrl)); t.setStyleSheet("font-size:16px; font-weight:600;"); head.addWidget(t)
        typ = {"keyboard": "Billentyűzet", "mouse": "Egér", "headset": "Fejhallgató", "mousemat": "Egérpad",
               "headset_stand": "Fejhallgató-tartó", "ledstrip": "LED-szalag", "speaker": "Hangszóró",
               "motherboard": "Alaplap", "dram": "Memória", "gpu": "Videókártya", "cooler": "Hűtő", "case": "Gépház",
               "microphone": "Mikrofon", "keypad": "Billentyűzet (kicsi)", "gamepad": "Kontroller"}.get(ctrl.type, "Eszköz")
        extra = [typ, f"{len(ctrl.leds)} LED"] + (["billentyűnként színezhető"] if ctrl.keymap else [])
        sub = QLabel(" · ".join(extra)); sub.setObjectName("hint"); head.addWidget(sub); head.addStretch(1)
        lay.addLayout(head)

        row = QHBoxLayout(); row.addWidget(QLabel("Mód"))
        self.mode = QComboBox()
        for i, m in enumerate(ctrl.modes):
            self.mode.addItem(m.name, i)
        self.mode.setCurrentIndex(max(0, saved.get("mode", ctrl.active_mode)))
        row.addWidget(self.mode, 1); row.addSpacing(16); row.addWidget(QLabel("Szín"))
        self.color = Swatch(saved.get("color", "#8b5cff"), 30); row.addWidget(self.color)
        row.addLayout(palette_row(24, self.color.set_color, PRESET_COLORS[:7]))
        lay.addLayout(row)

        self.editor = None
        if ctrl.per_led:
            self.per = QCheckBox("Billentyűnkénti / LED-enkénti színezés")
            self.per.setChecked(bool(saved.get("leds")) or bool(ctrl.keymap and saved.get("per", False)))
            self.per.toggled.connect(self._toggle_editor); lay.addWidget(self.per)
            self.editor_box = QVBoxLayout(); lay.addLayout(self.editor_box)
            self._saved_leds = saved.get("leds")
            self._toggle_editor(self.per.isChecked())
        btns = QHBoxLayout()
        self.in_combos = QCheckBox("A kombók és a Szinkron is állítsák"); self.in_combos.setChecked(saved.get("in_combos", True))
        self.in_combos.toggled.connect(self._combos); btns.addWidget(self.in_combos); btns.addStretch(1)
        btns.addWidget(_btn("Alkalmaz", "primary", self.apply)); lay.addLayout(btns)

    def _toggle_editor(self, on):
        if on and not self.editor:
            self.editor = LedEditor(self.ctrl, self._saved_leds); self.editor_box.addWidget(self.editor)
        if self.editor:
            self.editor.setVisible(on)
        self.mode.setEnabled(not on)

    def _combos(self, on):
        key = self.page.key_of(self.ctrl)
        self.page.win.cfg["openrgb"].setdefault("devices", {}).setdefault(key, self.config())["in_combos"] = on
        settings_save(self.page.win.cfg)

    def config(self):
        c = {"mode": self.mode.currentIndex(), "color": self.color.color, "in_combos": self.in_combos.isChecked()}
        if self.editor and self.editor.isVisible():
            c["leds"] = list(self.editor.colors); c["per"] = True
        return c

    on_apply = None  # optional callback(config), e.g. the Headset page updates its picture

    def apply(self):
        c = self.config()
        self.page.apply_device(self.ctrl, c, save=True)
        if self.on_apply:
            self.on_apply(c)


class HeadsetLight(QWidget):
    """'Headset light' block on the Headset page. The scan decides: if the connected headset's lighting can be
    controlled (found through OpenRGB), its colour/effect controls appear here; otherwise the page says so."""

    def __init__(self, win, hs_page):
        super().__init__()
        self.win, self.hs_page = win, hs_page
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(0, 0, 0, 0)
        self.ctrl_key = None
        self.set_controller(None)

    def set_controller(self, ctrl):
        key = self.win.rgb.key_of(ctrl) if ctrl else None
        state = (key, last_running)
        if state == self.ctrl_key and self.lay.count():
            return
        self.ctrl_key = state
        _clear(self.lay)
        if ctrl:
            saved = self.win.cfg["openrgb"].get("devices", {}).get(key, {})
            c = RgbDeviceCard(self.win.rgb, ctrl, saved)
            c.findChild(QLabel).setText(f"Fejhallgató fénye · {self.win.rgb.title_of(ctrl)}")
            c.on_apply = lambda cfg: self.hs_page.show_light(cfg.get("color"))
            self.lay.addWidget(c)
            if saved.get("color"):
                self.hs_page.show_light(saved["color"])
            return
        f, l = card("Fejhallgató fénye")
        if last_running:
            l.addWidget(_hint("A szkennelés alapján a fejhallgatód fénye nem vezérelhető (sem a Kheta Tool, sem az "
                              "OpenRGB nem ismeri a vezérlését). A bal oldali kép színét kézzel állíthatod be, hogy "
                              "hasonlítson a valódira."))
        else:
            l.addWidget(_hint("A fejhallgatók fényét az OpenRGB-n keresztül ismeri fel a Kheta Tool. Kapcsold be, és a "
                              "szkennelés eldönti, hogy a tiéd vezérelhető-e – ha igen, itt állíthatod a színét."))
            r = QHBoxLayout(); r.addWidget(_btn("Felismerés bekapcsolása (RGB eszközök)", fn=lambda: self.win.go_page(self.win.rgb)))
            r.addStretch(1); l.addLayout(r)
        self.lay.addWidget(f)


class OrgbLight(QWidget):
    """Lighting controls of a keyboard / mouse that Kheta Tool has no own driver for but OpenRGB can control:
    shown right on that device's page, so it gets full lighting support there."""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(0, 0, 0, 0)
        self.state = None

    def set_controller(self, ctrl):
        key = self.win.rgb.key_of(ctrl) if ctrl else None
        if key == self.state:
            return
        self.state = key
        _clear(self.lay)
        if ctrl:
            c = RgbDeviceCard(self.win.rgb, ctrl, self.win.cfg["openrgb"].get("devices", {}).get(key, {}))
            c.findChild(QLabel).setText(f"Világítás · {self.win.rgb.title_of(ctrl)} (OpenRGB)")
            self.lay.addWidget(c)
        self.setVisible(bool(ctrl))


class RgbPage(Page):
    def __init__(self, win):
        super().__init__(win, "rgb", "RGB eszközök", "Minden márka világítása az OpenRGB-n keresztül")
        self.controllers = []
        self.bridge = _pages2_Bridge(); self.bridge.progress.connect(self._progress)
        c, l = card("OpenRGB kapcsolat")
        self.info = _hint(""); l.addWidget(self.info)
        r = QHBoxLayout(); self.action = _btn("", "primary", self._action); r.addWidget(self.action)
        self.conn = QLabel(""); self.conn.setObjectName("pill"); r.addWidget(self.conn)
        self.refresh_btn = _btn("⟳  Újraolvasás", fn=self.refresh); r.addWidget(self.refresh_btn)
        r.addStretch(1)
        self.auto = QCheckBox("Bekapcsolás a Kheta Toollal együtt")
        self.auto.setChecked(win.cfg["openrgb"].get("enabled", False)); self.auto.toggled.connect(self._auto)
        r.addWidget(self.auto); l.addLayout(r)
        m = QHBoxLayout(); m.addWidget(QLabel("Kézi kapcsolat (cím:port)"))
        self.addr = QLineEdit(win.cfg["openrgb"].get("address", f"{openrgb_HOST}:{PORT}")); self.addr.setMaximumWidth(220)
        m.addWidget(self.addr); m.addWidget(_btn("Kapcsolódás", fn=self._manual_connect)); m.addStretch(1)
        l.addLayout(m)
        l.addWidget(_hint("Az OpenRGB ingyenes, nyílt forrású program (openrgb.org, GPL-2.0), több mint 500 eszköz "
                          "világítását ismeri (Logitech, Razer, Corsair, SteelSeries, HyperX, Redragon, ASUS, MSI…). "
                          "A Kheta Tool a háttérben, ablak nélkül futtatja. Ha egy eszközöd itt sem jelenik meg, annak "
                          "a vezérlését még senki nem fejtette vissza. Ha az OpenRGB-t magad futtatod (SDK szerver "
                          "bekapcsolva), a kézi kapcsolattal is csatlakozhatsz."))
        self.outer.addWidget(c)
        self.list = QVBoxLayout(); self.list.setSpacing(16); self.outer.addLayout(self.list)
        self.outer.addStretch(1)
        self._update_state()

    # -- helpers
    def title_of(self, c):
        return c.name or c.vendor or c.description or "RGB eszköz"

    def key_of(self, c):
        return f"{self.title_of(c)}|{c.serial or c.location}"

    def own(self, c):
        """Devices Kheta Tool already drives itself are left out (no double control)."""
        vp = c.vidpid
        return bool(vp and any((d.vid, d.pid) == vp and d.driver for d in self.win.devices))

    def _update_state(self, text=None):
        inst, run = openrgb_installed(), last_running
        if run:
            self.conn.setText("● Kapcsolódva"); self.conn.setStyleSheet("color: #4cc38a;")
        elif inst:
            self.action.setText("OpenRGB bekapcsolása"); self.action.setEnabled(True)
        else:
            self.action.setText("OpenRGB nincs telepítve" if IS_WIN else "OpenRGB telepítési útmutató")
            self.action.setEnabled(not IS_WIN)
            self.conn.setText("OpenRGB nincs telepítve"); self.conn.setStyleSheet("color: #85858b;")
        self.conn.setVisible(run or (not inst and IS_WIN)); self.action.setVisible(self.conn.isHidden())     # a state is a text, not a dead button
        self.refresh_btn.setVisible(run)
        if text:
            self.info.setText(text)
        elif not inst and IS_LINUX:
            self.info.setText("Az OpenRGB nincs telepítve. Arch: sudo pacman -S openrgb. Debian / Ubuntu / Mint: a "
                              "https://openrgb.org oldalról a hozzád való .deb csomag (sudo apt install ./fájl.deb). "
                              "Telepítés után jelentkezz ki és be (udev-szabályok), majd nyomd meg újra ezt a gombot.")
        elif not inst:
            self.info.setText("Az OpenRGB nincs telepítve. Futtasd újra a telepítőt (Kheta Tool Setup).")
        elif not run:
            self.info.setText(OPENRGB_IDLE if self.win.openrgb_known_empty() else "Az OpenRGB telepítve van, de nem fut.")
        usable = any(not self.own(c) for c in self.controllers)
        self.set_present("full" if run and usable else "empty" if run else None)

    def _auto(self, on):
        self.win.cfg["openrgb"]["enabled"] = on; settings_save(self.win.cfg)

    def _progress(self, f):
        self.action.setText(f"Letöltés… {int(f * 100)}%")

    def _action(self):
        if IS_LINUX and not openrgb_installed():
            from PySide6.QtCore import QUrl
            from PySide6.QtGui import QDesktopServices
            QDesktopServices.openUrl(QUrl("https://openrgb.org/"))
            return
        if not openrgb_installed():
            self.win.status("Az OpenRGB nincs telepítve: futtasd újra a telepítőt.", error=True)
            return
        self.action.setEnabled(False)

        def job():
            if not start():
                raise RuntimeError("Az OpenRGB nem indult el.")
            return True
        self.win.run(job, done=lambda _: self._started(), ok="OpenRGB bekapcsolva.")
        QTimer.singleShot(200, self, lambda: self.action.setText("Indítás…"))

    def _started(self):
        if not self.auto.isChecked():
            self.auto.setChecked(True)
        QTimer.singleShot(1500, self.refresh)  # detection inside OpenRGB takes a moment

    def _manual_connect(self):
        global PORT, openrgb_HOST
        try:
            host, port = self.addr.text().strip().rsplit(":", 1)
            openrgb_HOST, PORT = host or "127.0.0.1", int(port)
        except ValueError:
            self.win.status("A cím formája: 127.0.0.1:6742", error=True); return
        self.win.cfg["openrgb"]["address"] = f"{openrgb_HOST}:{PORT}"; settings_save(self.win.cfg)
        reset(); self.refresh()

    # -- device list
    def refresh(self, quiet=False):
        def job():
            return controllers()
        self.win.run(job, done=self._show, ok=None if quiet else "OpenRGB eszközök beolvasva.")

    def _show(self, ctrls):
        self.controllers = ctrls or []
        _clear(self.list)
        shown = [c for c in self.controllers if not self.own(c)]
        order = {"keyboard": 0, "mouse": 1, "headset": 2}
        shown.sort(key=lambda c: (order.get(c.type, 3), self.title_of(c).lower()))
        saved = self.win.cfg["openrgb"].get("devices", {})
        for c in shown:
            self.list.addWidget(RgbDeviceCard(self, c, saved.get(self.key_of(c), {})))
        n_own = len(self.controllers) - len(shown)
        txt = f"OpenRGB-vel vezérelhető eszközök: {len(shown)}"
        if n_own:
            txt += f". A saját oldalukon állíthatók: {n_own}"
        if not self.controllers:
            txt = "Az OpenRGB fut, de nem talált általa ismert RGB eszközt ezen a gépen."
        self._update_state(txt)
        self.win.rgb_changed(shown)
        self.win.openrgb_found(self.controllers, bool(shown))

    def apply_device(self, ctrl, cfg, save=False):
        if save:
            self.win.cfg["openrgb"].setdefault("devices", {})[self.key_of(ctrl)] = cfg; settings_save(self.win.cfg)
        self.win.run(apply_openrgb, ctrl, cfg, ok=f"„{self.title_of(ctrl)}” világítása beállítva.")

    def apply_saved(self):
        saved = self.win.cfg["openrgb"].get("devices", {})
        todo = [(c, saved[self.key_of(c)]) for c in self.controllers if not self.own(c) and self.key_of(c) in saved]
        for c, cfg in todo:
            self.win.run(apply_openrgb, c, cfg)


def apply_openrgb(ctrl, cfg):
    cl = client()
    if not cl:
        raise RuntimeError("Az OpenRGB nem fut.")
    if cfg.get("leds"):
        cl.direct(ctrl.index)
        cl.set_leds(ctrl.index, [hex_rgb(h) for h in cfg["leds"]])
    else:
        cl.set_mode(ctrl, cfg.get("mode", 0), color=hex_rgb(cfg.get("color", "#ffffff")))
        m = ctrl.modes[cfg.get("mode", 0)]
        if m.name.lower() in ("direct", "static", "custom") and len(ctrl.leds) and not m.raw[1]:
            cl.set_leds(ctrl.index, [hex_rgb(cfg.get("color", "#ffffff"))] * len(ctrl.leds))


# --------------------------------------------------------------------------- macros
ACTIONS = [("keys", "Billentyűkombináció"), ("text", "Szöveg beírása"), ("sequence", "Felvett billentyűsorozat"),
           ("media", "Médiavezérlés"), ("run", "Program / weboldal megnyitása"), ("disable", "Gomb letiltása")]
ACTION_HU = dict(ACTIONS)


def action_text(a):
    t, v = a.get("type"), a.get("value")
    if t == "keys":
        return f"Kombináció: {v}"
    if t == "text":
        return f"Szöveg: „{(v or '')[:24]}{'…' if v and len(v) > 24 else ''}”"
    if t == "sequence":
        return f"Sorozat ({len([e for e in v or [] if e[1] == 'down'])} leütés)"
    if t == "media":
        return macros_MEDIA_HU.get(v, v)
    if t == "run":
        return f"Megnyitás: {v}"
    return "Letiltva"


class _Capture(QObject):
    got = Signal(dict)


class MacroDialog(QDialog):
    def __init__(self, parent, macro=None):
        super().__init__(parent)
        self.setWindowTitle("Makró")
        self.setMinimumWidth(560)
        self.m = copy.deepcopy(macro) if macro else {"name": "", "enabled": True, "trigger": None,
                                                    "action": {"type": "keys", "value": ""}, "block": True}
        self.cap = _Capture(); self.cap.got.connect(self._got)
        lay = QVBoxLayout(self); lay.setContentsMargins(24, 20, 24, 20); lay.setSpacing(12)
        t = QLabel("Makró / gombkiosztás"); t.setStyleSheet("font-size:20px; font-weight:600;"); lay.addWidget(t)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(12)
        self.name = QLineEdit(self.m.get("name", "")); self.name.setPlaceholderText("pl. Discord némítás")
        g.addWidget(QLabel("Név"), 0, 0); g.addWidget(self.name, 0, 1)
        tr = QHBoxLayout()
        self.trig = QLabel(macros_trigger_text(self.m.get("trigger"))); self.trig.setStyleSheet("font-weight:600;")
        self.trig_btn = _btn("Gomb felvétele…", fn=self._capture)
        tr.addWidget(self.trig, 1); tr.addWidget(self.trig_btn)
        g.addWidget(QLabel("Indító gomb"), 1, 0); g.addLayout(tr, 1, 1)
        self.kind = QComboBox()
        for k, label in ACTIONS:
            self.kind.addItem(label, k)
        self.kind.setCurrentIndex([k for k, _ in ACTIONS].index(self.m["action"]["type"]))
        g.addWidget(QLabel("Művelet"), 2, 0); g.addWidget(self.kind, 2, 1)
        self.val_row = QHBoxLayout()
        self.value = QLineEdit(); self.media = QComboBox()
        for k, label in macros_MEDIA_HU.items():
            self.media.addItem(label, k)
        self.rec_btn = _btn("● Felvétel", fn=self._record); self.browse = _btn("Tallózás…", fn=self._browse)
        self.rec_info = QLabel("")
        for w in (self.value, self.media, self.rec_info, self.rec_btn, self.browse):
            self.val_row.addWidget(w)
        g.addWidget(QLabel("Érték"), 3, 0); g.addLayout(self.val_row, 3, 1)
        lay.addLayout(g)
        self.block = QCheckBox("Az eredeti gomb funkciója ne működjön (átállítás)")
        self.block.setChecked(self.m.get("block", True)); lay.addWidget(self.block)
        self.help = _hint(""); lay.addWidget(self.help)
        self.err = QLabel(""); self.err.setStyleSheet("color:#f2777a;"); lay.addWidget(self.err)
        b = QHBoxLayout(); b.addStretch(1); b.addWidget(_btn("Mégse", fn=self.reject)); b.addWidget(_btn("Mentés", "primary", self._ok))
        lay.addLayout(b)
        a = self.m["action"]
        if a["type"] in ("keys", "text", "run"):
            self.value.setText(a.get("value") or "")
        elif a["type"] == "media":
            self.media.setCurrentIndex(max(0, self.media.findData(a.get("value"))))
        self._seq = a.get("value") if a["type"] == "sequence" else []
        self.kind.currentIndexChanged.connect(self._kind_changed); self._kind_changed()

    def _kind_changed(self, *_):
        k = self.kind.currentData()
        self.value.setVisible(k in ("keys", "text", "run")); self.media.setVisible(k == "media")
        self.rec_btn.setVisible(k == "sequence"); self.rec_info.setVisible(k == "sequence")
        self.browse.setVisible(k == "run")
        self.value.setPlaceholderText({"keys": "pl. ctrl+shift+m  vagy  alt+f4  vagy  f13",
                                       "text": "a beírandó szöveg", "run": "pl. C:\\Games\\game.exe vagy https://…" if IS_WIN
                                       else "pl. /usr/bin/steam vagy https://…"}.get(k, ""))
        self.rec_info.setText(f"{len([e for e in self._seq if e[1] == 'down'])} leütés felvéve" if self._seq else "nincs felvétel")
        self.help.setText({
            "keys": "Gombnevek: ctrl, shift, alt, win, enter, esc, tab, space, f1–f24, nyilak (up/down/left/right), "
                    "betűk és számok. Pl. a Discord némítás gyorsgombjához.",
            "sequence": "Nyomd meg a Felvétel gombot, gépeld be a sorozatot (az időzítést is rögzíti), majd Stop.",
            "disable": "A gomb semmit nem csinál, amíg a Kheta Tool fut (pl. a Windows / Super gomb letiltása játékhoz).",
        }.get(k, "") + " A makrók minden márkájú billentyűzettel és egérrel működnek, amíg a Kheta Tool fut "
                       "(a tálcán is). Egyes játékok csalásvédelme tilthatja a makrókat.")

    def _capture(self):
        self.trig.setText("Nyomd meg a gombot (billentyű, középső vagy oldalsó egérgomb)…")
        macros_engine.start_capture(self.cap.got.emit)

    def _got(self, t):
        self.m["trigger"] = t; self.trig.setText(macros_trigger_text(t))
        self.parent().win.sync_macros()

    def _record(self):
        if macros_engine.recorder is None:
            macros_engine.start_recording(); glyph_text(self.rec_btn, "■ Stop"); self.rec_info.setText("felvétel…")
        else:
            seq = macros_engine.stop_recording()
            while IS_WIN and seq and seq[-1][0] == 0x01:
                seq.pop()
            self._seq = seq; self.rec_btn.setIcon(QIcon()); self.rec_btn.setText("● Felvétel"); self._kind_changed()
            self.parent().win.sync_macros()

    def _browse(self):
        p, _ = QFileDialog.getOpenFileName(self, "Program kiválasztása", "", "Programok (*.exe *.lnk *.bat);;Minden fájl (*)"
                                              if IS_WIN else "Minden fájl (*)")
        if p:
            self.value.setText(p)

    def _ok(self):
        k = self.kind.currentData()
        if not self.m.get("trigger"):
            self.err.setText("Vedd fel az indító gombot."); return
        if k == "keys":
            try:
                macros_parse_combo(self.value.text())
            except ValueError as e:
                self.err.setText(f"Ismeretlen gomb a kombinációban: {e}"); return
            val = self.value.text().strip().lower()
        elif k in ("text", "run"):
            val = self.value.text()
            if not val:
                self.err.setText("Add meg az értéket."); return
        elif k == "media":
            val = self.media.currentData()
        elif k == "sequence":
            if not self._seq:
                self.err.setText("Vegyél fel egy sorozatot."); return
            val = self._seq
        else:
            val = None
        self.m.update(name=self.name.text().strip() or macros_trigger_text(self.m["trigger"]),
                      action={"type": k, "value": val}, block=self.block.isChecked())
        self.accept()

    def done(self, result):
        """However the window closes: a running capture / recording ends and the hooks go back to what the macros need."""
        macros_engine.capture = None
        if macros_engine.recorder is not None:
            macros_engine.stop_recording()
        self.parent().win.sync_macros()
        super().done(result)


class _MacroAccessMixin:
    """Linux only: the macros need access to the input devices (opt-in udev rule)."""

    def _access_state(self):
        why = macros_unavailable_reason()
        self.access.setVisible(bool(why))
        if why:
            self.access_txt.setText(why + " Egy kattintással megadhatod: a Kheta Tool beír egy udev-szabályt, ami a "
                                    "bejelentkezett felhasználónak hozzáférést ad a billentyűzet- és egéresemények "
                                    "olvasásához (és egy virtuális billentyűzet írásához). Bármikor visszavonható: "
                                    "kheta-tool --remove-input.")

    def _grant(self):
        self.access_btn.setEnabled(False)

        def done(_):
            self.access_btn.setEnabled(True)
            self.access_txt.setText("A hozzáférés be van állítva. Jelentkezz ki és be újra (vagy indítsd újra a gépet), "
                                    "utána a makrók és a képernyő-kijelző gyorsbillentyűje működik.")
            self.access_btn.hide()
        self.win.run(enable, done=done, ok="A makró-hozzáférés beállítva – jelentkezz ki és be.")
        QTimer.singleShot(6000, self, lambda: self.access_btn.setEnabled(True))


class MacroPage(_MacroAccessMixin, Page):
    def __init__(self, win):
        super().__init__(win, "macro", "Makrók", "Gombkiosztás és makrók – bármilyen billentyűzethez és egérhez")
        c, l = card("Makrók")
        top = QHBoxLayout()
        self.on = QCheckBox("Makrók bekapcsolva"); self.on.setChecked(win.cfg.get("macros_on", True))
        self.on.toggled.connect(self._on); top.addWidget(self.on); top.addStretch(1)
        top.addWidget(_btn("+  Új makró", "primary", self.add)); l.addLayout(top)
        if IS_LINUX:
            self.access = QFrame(); al = QVBoxLayout(self.access); al.setContentsMargins(0, 0, 0, 0)
            self.access_txt = _hint(""); al.addWidget(self.access_txt)
            self.access_btn = _btn("Makró-hozzáférés engedélyezése (jelszót kér)", "primary", self._grant)
            ar = QHBoxLayout(); ar.addWidget(self.access_btn); ar.addStretch(1); al.addLayout(ar)
            l.addWidget(self.access); self._access_state()
        self.list = QVBoxLayout(); self.list.setSpacing(8); l.addLayout(self.list)
        l.addWidget(_hint("Bármely billentyűhöz, a középső és az oldalsó egérgombokhoz rendelhetsz billentyűkombinációt, "
                          "szöveget, felvett sorozatot, médiavezérlést, program indítását, vagy letilthatod a gombot. "
                          "Módosítóval (Ctrl/Shift/Alt) együtt külön makró adható. Ha a makrók be vannak kapcsolva, az "
                          "ablak bezárásakor a Kheta Tool a tálcán (az óra mellett) fut tovább."))
        self.outer.addWidget(c)
        q, ql = card("Gyors ötletek")
        qr = QGridLayout(); qr.setSpacing(8)
        ideas = [("Oldalgomb (előre) → Másolás", {"dev": "mouse", "code": "x2", "mods": []}, "keys", "ctrl+c"),
                 ("Oldalgomb (hátra) → Beillesztés", {"dev": "mouse", "code": "x1", "mods": []}, "keys", "ctrl+v"),
                 ("Középső gomb → Lejátszás/szünet", {"dev": "mouse", "code": "middle", "mods": []}, "media", "playpause"),
                 (("Windows" if IS_WIN else "Super") + " gomb letiltása (játék)",
                  {"dev": "key", "code": 0x5B if IS_WIN else 125, "mods": []}, "disable", None)]
        for i, (label, trig, typ, val) in enumerate(ideas):
            b = _btn(label, "chip")
            b.clicked.connect(lambda _=False, a=(label, trig, typ, val): self._idea(*a)); qr.addWidget(b, i // 2, i % 2)
        ql.addLayout(qr)
        self.outer.addWidget(q); self.outer.addStretch(1)
        self.render()

    def _on(self, v):
        self.win.cfg["macros_on"] = v; settings_save(self.win.cfg); self.win.sync_macros()

    def _idea(self, label, trig, typ, val):
        if any(m.get("trigger") == trig and m.get("action") == {"type": typ, "value": val} for m in self.win.cfg["macros"]):
            self.win.status("Ez a makró már szerepel a listában."); return
        self.win.cfg["macros"].append({"name": label.split(" → ")[-1] if "→" in label else label, "enabled": True,
                                       "trigger": trig, "action": {"type": typ, "value": val}, "block": True})
        self._saved(f"„{label}” hozzáadva.")

    def _saved(self, msg=None):
        settings_save(self.win.cfg); self.render(); self.win.sync_macros()
        if msg:
            self.win.status(msg)

    def add(self):
        d = MacroDialog(self)
        if d.exec() == QDialog.Accepted:
            self.win.cfg["macros"].append(d.m); self._saved("Makró mentve.")
        self.win.sync_macros()

    def edit(self, i):
        d = MacroDialog(self, self.win.cfg["macros"][i])
        if d.exec() == QDialog.Accepted:
            self.win.cfg["macros"][i] = d.m; self._saved("Makró mentve.")
        self.win.sync_macros()

    def delete(self, i):
        self.win.cfg["macros"].pop(i); self._saved("Makró törölve.")

    def toggle(self, i, on):
        self.win.cfg["macros"][i]["enabled"] = on; self._saved()

    def render(self):
        _clear(self.list)
        ms = self.win.cfg["macros"]
        if not ms:
            self.list.addWidget(_hint("Még nincs makró. Kattints az „Új makró” gombra, vagy válassz egy ötletet lent."))
        for i, m in enumerate(ms):
            f = QFrame(); f.setObjectName("row"); h = QHBoxLayout(f); h.setContentsMargins(16, 8, 16, 8)
            cb = QCheckBox(); cb.setChecked(m.get("enabled", True)); cb.toggled.connect(lambda v, i=i: self.toggle(i, v))
            h.addWidget(cb)
            t = QVBoxLayout(); t.setSpacing(1)
            n = QLabel(m.get("name", "")); n.setStyleSheet("font-weight:600;")
            s = QLabel(f"{macros_trigger_text(m.get('trigger'))}  →  {action_text(m['action'])}"); s.setObjectName("hint")
            t.addWidget(n); t.addWidget(s); h.addLayout(t, 1)
            h.addWidget(_btn("Szerkesztés", fn=lambda i=i: self.edit(i)))
            h.addWidget(_btn("Törlés", fn=lambda i=i: self.delete(i)))
            self.list.addWidget(f)
        self.set_present("full" if self.on.isChecked() and any(m.get("enabled") for m in ms) else "basic")
        live = self.on.isChecked() and any(m.get("enabled") for m in ms)
        self.pill.setText("● Aktív" if live else "○ Nincs aktív makró"); self.pill.setStyleSheet("color:#4cc38a;" if live else "color:#85858b;")


# --------------------------------------------------------------------------- equalizer
class EqCard(QFrame):
    def __init__(self, win):
        super().__init__()
        self.win = win
        self.cfg = win.cfg["eq"]
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
        t = QLabel("Hangszínszabályzó (EQ)"); t.setObjectName("cardTitle"); lay.addWidget(t)
        self.state = _hint(""); lay.addWidget(self.state)
        r = QHBoxLayout(); self.action = _btn("", "primary", self._action); r.addWidget(self.action)
        self.selector = _btn("Eszközök kiválasztása (Equalizer APO)" if IS_WIN else "Hangbeállítások megnyitása",
                             fn=eq_open_configurator); r.addWidget(self.selector)
        r.addStretch(1); lay.addLayout(r)

        self.body = QWidget(); bl = QVBoxLayout(self.body); bl.setContentsMargins(0, 0, 0, 0); bl.setSpacing(12)
        top = QHBoxLayout()
        self.enabled = QCheckBox("EQ bekapcsolva"); self.enabled.setChecked(self.cfg.get("enabled", False))
        self.enabled.toggled.connect(self._changed); top.addWidget(self.enabled)
        self.only = QCheckBox("Csak a kiválasztott kimeneten"); self.only.setChecked(self.cfg.get("device_only", True))
        self.only.toggled.connect(self._changed); top.addWidget(self.only); top.addStretch(1)
        bl.addLayout(top)
        pr = QHBoxLayout(); pr.setSpacing(8)
        self.presets = QButtonGroup(self); self.presets.setExclusive(True)
        for i, name in enumerate(eq_PRESETS):
            b = QPushButton(name); b.setObjectName("chip"); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor)
            b.setChecked(name == self.cfg.get("preset")); self.presets.addButton(b, i); pr.addWidget(b)
        self.presets.idClicked.connect(self._preset); pr.addStretch(1); bl.addLayout(pr)
        g = QGridLayout(); g.setHorizontalSpacing(2)
        self.sliders, self.vals = [], []
        for i, f in enumerate(eq_BANDS):
            s = QSlider(Qt.Vertical); s.setRange(-12, 12); s.setValue(int(self.cfg["gains"][i])); s.setMinimumHeight(140)
            v = QLabel(f"{s.value():+d}"); v.setAlignment(Qt.AlignCenter); v.setObjectName("hint")
            lab = QLabel(f"{f // 1000}k" if f >= 1000 else str(f)); lab.setAlignment(Qt.AlignCenter); lab.setObjectName("hint")
            s.valueChanged.connect(lambda val, v=v: (v.setText(f"{val:+d}"), self._manual()))
            g.addWidget(v, 0, i); g.addWidget(s, 1, i, Qt.AlignHCenter); g.addWidget(lab, 2, i)
            self.sliders.append(s)
        bl.addLayout(g)
        bl.addWidget(_hint("dB értékek, Hz-ben. A változás azonnal hallható. A torzítás ellen a Kheta Tool "
                           "automatikusan csökkenti az alapszintet, ha valamit felhúzol."))
        lay.addWidget(self.body)
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(150)
        self._timer.timeout.connect(self.write)
        self._busy = False
        self.update_state()
        if IS_LINUX and self.cfg.get("enabled"):  # a restarted sound server starts flat: apply the saved sound
            QTimer.singleShot(2500, self.write)

    def update_state(self):
        inst, ok = eq_installed(), eq_linked()
        self.body.setVisible(ok); self.selector.setVisible(inst)
        if IS_LINUX:
            if not inst:
                self.state.setText(eq_TEXT_NOT_INSTALLED); self.action.hide()
            elif not ok:
                self.state.setText(eq_TEXT_NOT_LINKED); self.action.setText("Összekapcsolás"); self.action.show()
            else:
                self.state.setText(eq_TEXT_LINKED); self.action.hide()
            return
        if not inst:
            self.state.setText("A Windowsnak nincs beépített hangszínszabályzója. Az ingyenes, nyílt forrású "
                               "Equalizer APO-val bármilyen fejhallgatóhoz és hangszóróhoz lesz 10 sávos EQ. "
                               "A Kheta Tool telepítője magától telepíti; jelöld be a fejhallgatódat, a hangszolgáltatást pedig újraindítja (gép-újraindítás nem kell).")
            self.action.hide()
        elif not ok:
            self.state.setText("Az Equalizer APO telepítve van. Egyszeri összekapcsolás kell (a Windows "
                               "rendszergazdai jóváhagyást kér), utána a Kheta Tool állítja az EQ-t.")
            self.action.setText("Összekapcsolás"); self.action.show()
        else:
            self.state.setText("Az EQ az Equalizer APO-n keresztül működik. Ha nem hallod a változást, az "
                               "„Eszközök kiválasztása” gombbal ellenőrizd, hogy a fejhallgatód be van-e jelölve "
                               "(a változás azonnal él, ha nem, kapcsold ki-be a hangeszközt).")
            self.action.hide()

    def _action(self):
        self.action.setEnabled(False)
        if not eq_installed():
            self.win.status("Az Equalizer APO nincs telepítve: futtasd újra a telepítőt.", error=True)
        else:
            self.win.run(eq_link, done=lambda _: (self._after(), self.write()), ok="EQ összekapcsolva.")
        QTimer.singleShot(4000, self, lambda: self.action.setEnabled(True))

    def _after(self):
        self.action.setEnabled(True); self.update_state()

    def _preset(self, i):
        name = list(eq_PRESETS)[i]
        self.presets.button(i).setChecked(True)
        self._busy = True
        for s, g in zip(self.sliders, eq_PRESETS[name]):
            s.setValue(g)
        self._busy = False
        self.cfg["preset"] = name
        if not self.enabled.isChecked():
            self.enabled.setChecked(True)
        self._changed()

    def _manual(self):
        if self._busy:
            return
        b = self.presets.checkedButton()
        if b:
            self.presets.setExclusive(False); b.setChecked(False); self.presets.setExclusive(True)
        self.cfg["preset"] = None
        self._changed()

    def _changed(self, *_):
        self.cfg.update(enabled=self.enabled.isChecked(), device_only=self.only.isChecked(),
                        gains=[s.value() for s in self.sliders])
        settings_save(self.win.cfg)
        self._timer.start()

    def write(self):
        if not eq_linked():
            return
        dev = None
        if self.cfg.get("device_only"):
            try:
                dev = audio_short(headset_mod().names().get("out"))
            except Exception:  # noqa: BLE001
                dev = None
        try:
            eq_write(self.cfg["gains"], self.cfg.get("enabled"), dev)
        except OSError as e:
            self.win.status(f"Nem sikerült az EQ-t írni: {e}", error=True)


# ==============================================================================
# logcard.py
# ==============================================================================
# The "Adatnapló" card of the System page: switches the text-file data log on, chooses what is logged, how often,
# and the limits above which a value is flagged critical (see datalog.py). Same on Windows and Linux.
import os

from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QCheckBox, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLabel, QSpinBox,
                               QVBoxLayout)


class LogCard(QFrame):
    def __init__(self, page):
        super().__init__()
        self.page, self.win = page, page.win
        self.cfg = cfg_of(self.win.cfg)
        self.log = DataLog(self.cfg)
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
        t = QLabel("Adatnapló (szövegfájlba)"); t.setObjectName("cardTitle"); lay.addWidget(t)
        lay.addWidget(_hint("Folyamatosan fájlba írja a kiválasztott értékeket (fogyasztás, terhelés, hőmérsékletek, "
                            "ventilátorok…), soronként egy mintát. A kritikus értéket külön kiemeli a fájlban "
                            "(„!!! KRITIKUS”), és üzenetet is küld. Naponta új fájl készül; a régieket törli."))
        r = QHBoxLayout(); r.setSpacing(12)
        self.on = QCheckBox("Naplózás bekapcsolva"); self.on.setChecked(bool(self.cfg["enabled"]))
        self.on.toggled.connect(lambda v: self._set("enabled", v)); r.addWidget(self.on)
        r.addWidget(QLabel("Mintavétel"))
        self.iv = QComboBox()
        for k, v in datalog_INTERVALS.items():
            self.iv.addItem(v, k)
        self.iv.setCurrentIndex(max(0, self.iv.findData(self.cfg["interval"])))
        self.iv.currentIndexChanged.connect(lambda _i: self._set("interval", self.iv.currentData())); r.addWidget(self.iv)
        r.addWidget(QLabel("Megőrzés"))
        self.keep = QSpinBox(); self.keep.setRange(1, 365); self.keep.setSuffix(" days" if LANG == "en" else " nap"); self.keep.setToolTip("Ennél régebbi napi fájlokat törli (csak azokat)."); self.keep.setValue(int(self.cfg["keep_days"]))
        self.keep.valueChanged.connect(lambda v: self._set("keep_days", v)); r.addWidget(self.keep)
        r.addStretch(1); lay.addLayout(r)

        self.where = _hint(""); lay.addWidget(self.where)
        r = QHBoxLayout(); r.setSpacing(8)
        r.addWidget(_btn("Mai napló megnyitása", fn=self.open_file))
        r.addWidget(_btn("Mappa megnyitása", fn=self.open_folder))
        r.addWidget(_btn("Mappa módosítása…", fn=self.pick_folder))
        r.addStretch(1); lay.addLayout(r)

        sub = QLabel("Kritikus határok (ennél nagyobb értéknél kiemeli)"); sub.setStyleSheet("font-weight: 600;"); sub.setContentsMargins(0, 8, 0, 0)
        lay.addWidget(sub)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(8)
        self.limit_boxes = {}
        for i, (k, (name, unit)) in enumerate(LIMIT_NAMES.items()):
            lab = QLabel(name); lab.setObjectName("hint")
            sb = QSpinBox(); sb.setRange(0, 5000 if unit == "W" else 150); sb.setSuffix("%" if unit == "%" else f" {unit}")
            sb.setValue(int(self.cfg["limits"].get(k, 0))); sb.valueChanged.connect(lambda v, k=k: self._limit(k, v))
            g.addWidget(lab, i, 0); g.addWidget(sb, i, 1); g.setColumnStretch(0, 1)
            self.limit_boxes[k] = sb
        lay.addLayout(g)
        lay.addWidget(_hint("A processzor és a memória terhelése akkor számít kritikusnak, ha 3 mintán át a határ fölött "
                            "marad (egy rövid kiugrás nem). A hőmérséklet azonnal kritikus. A határt figyeli akkor is, ha "
                            "az adott érték nincs kijelölve a naplóba."))

        sub = QLabel("Mi kerüljön a naplóba"); sub.setStyleSheet("font-weight: 600;"); sub.setContentsMargins(0, 8, 0, 0); lay.addWidget(sub)
        r = QHBoxLayout(); r.setSpacing(8)
        self.all = QCheckBox("Minden mért érték"); self.all.setChecked(bool(self.cfg["all"]))
        self.all.toggled.connect(lambda v: (self._set("all", v), self._items_enabled())); r.addWidget(self.all)
        r.addWidget(_btn("Alap", fn=lambda: self._preset(datalog_DEFAULTS["items"])))
        r.addWidget(_btn("Egyik sem", fn=lambda: self._preset([])))
        r.addStretch(1); lay.addLayout(r)
        self.more_btn = _btn("", fn=self._toggle_more); lay.addWidget(self.more_btn, 0, Qt.AlignLeft)
        self.more_w = QWidget(); self.more_w.setVisible(False); lay.addWidget(self.more_w)
        self.grid = QGridLayout(self.more_w); self.grid.setContentsMargins(0, 0, 0, 0)
        self.grid.setHorizontalSpacing(16); self.grid.setVerticalSpacing(4)
        self._ids = None; self.boxes = {}
        self.empty = _hint("Az értékek az első mérés után jelennek meg (nyisd meg a Rendszer oldalt, vagy várj egy kicsit)")
        lay.addWidget(self.empty)
        self._more_label(); self._refresh_where()

    def _toggle_more(self):
        self.more_w.setVisible(self.more_w.isHidden()); self._more_label()

    def _more_label(self):
        ids = self._ids or ()
        n = len(ids) if self.all.isChecked() else sum(i in ids for i in self.cfg["items"])
        self.more_btn.setVisible(bool(ids))
        glyph_text(self.more_btn, f"▼  Értékek kiválasztása ({n} kijelölve)" if self.more_w.isHidden() else "▲  Értékek elrejtése")

    # -- settings
    def _save(self):
        self.win.cfg["datalog"] = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v)
                                   for k, v in self.cfg.items()}
        settings_save(self.win.cfg)
        self.log.configure(self.cfg)

    def _set(self, key, value):
        if self.cfg.get(key) == value:
            return
        self.cfg[key] = value; self._save(); self._refresh_where()
        if key in ("enabled", "interval"):
            self.win.sync_macros()          # keeps running in the tray while the log is on
            self.page._timer_update()
            if key == "enabled" and value:
                self.page.tick()

    def _limit(self, key, value):
        self.cfg["limits"][key] = value; self._save()

    def _preset(self, items):
        self.cfg["items"] = list(items); self._save()
        for k, b in self.boxes.items():
            b.blockSignals(True); b.setChecked(k in items); b.blockSignals(False)
        self._more_label()

    def _toggle(self, mid, on):
        items = [i for i in self.cfg["items"] if i != mid]
        if on:
            items.append(mid)
        self.cfg["items"] = items; self._save(); self._more_label()

    def _items_enabled(self):
        for b in self.boxes.values():
            b.setEnabled(not self.all.isChecked())
        self._more_label()

    # -- list of values (rebuilt when the set of measured values changes)
    def update_values(self, metrics, names):
        ids = tuple(sorted(metrics))
        if ids == self._ids:
            return
        self._ids = ids
        _clear(self.grid); self.boxes = {}
        self.empty.setVisible(not ids)
        cols = 2
        for i, mid in enumerate(sorted(ids, key=lambda m: (m.split(":")[0] in ("t", "f", "v"), names.get(m, m).lower()))):
            full = tr(names.get(mid) or metrics[mid][0])
            cb = QCheckBox(full if len(full) <= 48 else full[:47] + "…"); cb.setToolTip(full)   # a check box cannot wrap
            cb.setChecked(mid in self.cfg["items"])
            cb.toggled.connect(lambda on, mid=mid: self._toggle(mid, on))
            self.grid.addWidget(cb, i // cols, i % cols); self.boxes[mid] = cb
        self._items_enabled()

    # -- files
    def _refresh_where(self):
        p = self.log.path or os.path.join(self.log.folder(), "kheta-" + __import__("time").strftime("%Y-%m-%d") + ".txt")
        err = f"  ·  Nem írható: {self.log.error}" if self.log.error else ""
        soft = p.replace("\\", "\\\u200b").replace("/", "/\u200b")   # lets a long path wrap at its separators
        self.where.setText(f"Fájl: {soft}{err}")

    def open_file(self):
        p = self.log.path or self.log._file(__import__("time").time())
        if os.path.exists(p):
            QDesktopServices.openUrl(QUrl.fromLocalFile(p))
        else:
            self.win.status("Még nincs mai napló: kapcsold be a naplózást, és várj egy mintavételt.")

    def open_folder(self):
        os.makedirs(self.log.folder(), exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(self.log.folder()))

    def pick_folder(self):
        d = QFileDialog.getExistingDirectory(self, "Napló mappája", self.log.folder())
        if d:
            self._set("dir", d)

    # -- called by the System page after every measurement
    def enabled(self):
        return bool(self.cfg["enabled"])

    def interval_s(self):
        return max(1, int(self.cfg["interval"]))

    def tick(self, metrics, names):
        self.update_values(metrics, names)
        if not self.enabled():
            return
        self.log.levels = {"ram": self.page.last["ram_percent"]} if self.page.last else {}
        started = self.log.sample(metrics, names)
        if self.log.error:
            self._refresh_where()
        elif started is not None:
            self._refresh_where()
        if started:
            text = "; ".join(t for _m, t in started)
            self.win.status("KRITIKUS: " + text, error=True)
            tray = getattr(self.win, "tray", None)
            if tray is not None and tray.isVisible():
                tray.showMessage("Kheta Tool – kritikus érték", text)


# ==============================================================================
# monitor.py
# ==============================================================================
# Added in 2.4: power meter (per part and in total) and the on-screen display (overlay) shown above games.
#
# Power: what a sensor measures is used as it is (CPU package via LibreHardwareMonitor, video card via nvidia-smi or
# LibreHardwareMonitor); parts without a sensor (memory, drives, fans, motherboard) get a typical value and are marked
# "becsült". The wall reading divides the total by the power supply's efficiency (set by the user, 87 % default).
import ctypes
import time

from PySide6.QtCore import QObject, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetricsF, QGuiApplication, QPainter
from PySide6.QtWidgets import QWidget


# ------------------------------------------------------------------ power model
RAM_W = {"DDR5": 4.0, "DDR4": 3.0, "DDR3": 3.5}  # typical per module under normal use
FAN_W, PUMP_W = 1.5, 3.5
BOARD_W_DESKTOP, BOARD_W_LAPTOP = 20.0, 6.0  # chipset, VRM losses, USB, onboard audio / network


def _disk_w(d):
    media, bus = (d.get("media") or "").upper(), (d.get("bus") or "").upper()
    if "HDD" in media:
        return 5.0
    if "NVME" in bus:
        return 3.0
    if "SSD" in media:
        return 2.0
    return 3.0


def power_parts(x, sens, static):
    """[{id, name, watts or None, measured, detail}] - every part of the PC that uses power."""
    sens = sens or []
    parts = []

    def lhm(kind, *words):
        for w in words:
            v = next((s["value"] for s in sens if s["kind"] == kind and s["type"].lower().startswith("power")
                      and w in s["name"].lower() and s["value"] is not None), None)
            if v is not None:
                return v
        return None

    cpu = lhm("cpu", "package", "cpu ppt", "total")
    if cpu is not None and not 0 <= cpu <= 600:     # a glitchy reading (counter overflow): not a real CPU power
        cpu = None
    parts.append({"id": "pw_cpu", "name": "Processzor", "watts": cpu, "measured": cpu is not None,
                  "detail": "szenzor (CPU Package)" if cpu is not None else "a részletes szenzorok kellenek hozzá"})
    gpus = (x or {}).get("gpus") or []
    if gpus:
        for i, g in enumerate(gpus):
            gw = g.get("power")
            if gw is not None and not 0 <= gw <= max(900.0, (g.get("power_limit") or 0) * 1.6):
                gw = None
            parts.append({"id": "pw_gpu" if i == 0 else f"pw_gpu{i}", "name": "Videókártya" + (f" {i + 1}" if i else ""),
                          "watts": gw, "measured": gw is not None,
                          "detail": f"szenzor ({g['name']})"})
    else:
        gp = lhm("gpu", "package", "total", "board", "power")
        if gp is not None and not 0 <= gp <= 900:
            gp = None
        real = ((static or {}).get("gpu_real") or [{}])
        parts.append({"id": "pw_gpu", "name": "Videókártya", "watts": gp, "measured": gp is not None,
                      "detail": f"szenzor ({real[0].get('name', '')})".replace(" ()", "") if gp is not None
                      else "a részletes szenzorok kellenek hozzá"})
    ram = (static or {}).get("ram") or []
    if ram:
        w = sum(RAM_W.get((m.get("type") or "").upper(), 3.0) for m in ram)
        parts.append({"id": "pw_ram", "name": "Memória", "watts": w, "measured": False,
                      "detail": f"becsült · {len(ram)} modul"})
    disks = (static or {}).get("disks") or []
    if disks:
        parts.append({"id": "pw_disk", "name": "Tárolók", "watts": sum(_disk_w(d) for d in disks), "measured": False,
                      "detail": "becsült · " + ", ".join(f"{d.get('media') or 'lemez'}" for d in disks)})
    fans = [s for s in sens if s["type"].lower().startswith("fan") and s["kind"] != "gpu" and (s["value"] or 0) > 0]
    if sens:
        w = sum(PUMP_W if "pump" in s["name"].lower() else FAN_W for s in fans)
        parts.append({"id": "pw_fan", "name": "Ventilátorok, szivattyú", "watts": w, "measured": False,
                      "detail": f"becsült · {len(fans)} forog"})
    laptop = bool((x or {}).get("battery"))
    parts.append({"id": "pw_board", "name": "Alaplap, chipset, USB", "watts": BOARD_W_LAPTOP if laptop else BOARD_W_DESKTOP,
                  "measured": False, "detail": "becsült"})
    return parts


def power_total(parts, eff=87):
    """(dc watts, wall watts, complete) - complete is False when the CPU or the video card has no reading."""
    dc = sum(p["watts"] for p in parts if p["watts"] is not None)
    complete = all(p["watts"] is not None for p in parts)
    return dc, dc / max(0.5, min(1.0, (eff or 87) / 100)), complete


# ------------------------------------------------------------------ overlay
OVERLAY_DEFAULTS = {"enabled": False, "items": ["cpu", "cpu_temp", "gpu", "gpu_temp", "ram", "pw_wall"],
                    "corner": "tr", "screen": 0, "size": 1, "opacity": 60, "labels": True, "colors": True,
                    "row": False, "interval": 2, "hotkey": "Ctrl+Shift+O", "margin": 12, "pos": None, "locked": False}
CORNERS = {"tr": "Jobb felül", "tl": "Bal felül", "br": "Jobb alul", "bl": "Bal alul"}
SIZES = {0: ("Kicsi", 8.5), 1: ("Közepes", 10.5), 2: ("Nagy", 13.0), 3: ("Nagyon nagy", 16.0)}
monitor_INTERVALS = {1: "1 mp", 2: "2 mp", 5: "5 mp"}

MOD_ALT, MOD_CONTROL, MOD_SHIFT, MOD_NOREPEAT = 0x1, 0x2, 0x4, 0x4000
HOTKEYS = {"Ctrl+Shift+O": (MOD_CONTROL | MOD_SHIFT, ord("O")), "Ctrl+Alt+O": (MOD_CONTROL | MOD_ALT, ord("O")),
           "Ctrl+Shift+F10": (MOD_CONTROL | MOD_SHIFT, 0x79), "Alt+F12": (MOD_ALT, 0x7B),
           "Ctrl+Shift+H": (MOD_CONTROL | MOD_SHIFT, ord("H")), "Nincs": None}
HOTKEY_ID = 0xB0A1


def ocfg(cfg):
    o = dict(OVERLAY_DEFAULTS); o.update(cfg.get("overlay") or {})
    return o


class _monitor_Bridge(QObject):
    fired = Signal()  # emitted from the input thread, delivered in the Qt thread


_bridge = None
hotkey_error = None  # Linux: why the global key cannot work (Hungarian text), else None


def hotkey_signal():
    """Linux: Qt signal fired when the global on/off key is pressed (on Windows the key arrives as WM_HOTKEY)."""
    global _bridge
    if _bridge is None:
        _bridge = _monitor_Bridge()
    return _bridge.fired


def _linux_hotkey(name):
    """'Ctrl+Shift+O' -> ({'ctrl','shift'}, evdev code); None for 'Nincs'."""
    from evdev import ecodes as ec
    if not HOTKEYS.get(name):
        return None
    *mods, key = name.split("+")
    key = key.strip()
    code = getattr(ec, f"KEY_{key.upper()}")
    return {m.strip().lower() for m in mods}, code


def register_hotkey(hwnd, name):
    """Registers the overlay on/off key for our window (WM_HOTKEY arrives in MainWindow.nativeEvent; on Linux the
    evdev input engine reads it, which works on X11 and Wayland alike). Returns False when it cannot work."""
    global hotkey_error
    if IS_LINUX:
        hotkey_error = None
        try:
            hk = _linux_hotkey(name)
        except (ImportError, AttributeError):
            hk = None
        eng = macros_engine
        if hk is None:
            eng.set_hotkey(None)
            return True
        why = macros_unavailable_reason()
        if why:
            hotkey_error = why
            return False
        sig = hotkey_signal()
        eng.set_hotkey((hk[0], hk[1], sig.emit))
        return True
    u = ctypes.windll.user32
    u.UnregisterHotKey(ctypes.c_void_p(hwnd), HOTKEY_ID)
    hk = HOTKEYS.get(name)
    if not hk:
        return True
    return bool(u.RegisterHotKey(ctypes.c_void_p(hwnd), HOTKEY_ID, hk[0] | MOD_NOREPEAT, hk[1]))


class RightClickTrap(QObject):
    """Windows: catches the right click over the locked (click-through) display. The mouse hook exists only while the
    visible pointer is over the display, so it costs nothing the rest of the time; every other button passes through."""
    clicked = Signal(int, int)

    def __init__(self):
        super().__init__()
        self.rect, self.down, self._tid, self._thread = None, False, 0, None

    def arm(self, rect):
        self.rect = rect
        if self._thread is None:
            ready = threading.Event()
            self._thread = threading.Thread(target=self._run, args=(ready,), daemon=True)
            self._thread.start(); ready.wait(1)

    def disarm(self):
        if self._thread is not None:
            macros_user32.PostThreadMessageW(self._tid, macros_WM_QUIT, 0, 0)
            self._thread, self.down = None, False

    def _run(self, ready):
        msg = wt.MSG()
        macros_user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 0)      # creates this thread's message queue
        self._tid = macros_kernel32.GetCurrentThreadId()

        def proc(n, wparam, lparam):
            if n >= 0 and wparam in (0x204, 0x205):        # right button down / up
                pt = macros_MSLLHOOKSTRUCT.from_address(lparam).pt
                l, t, r, b = self.rect
                inside = l <= pt.x < r and t <= pt.y < b
                if wparam == 0x204 and inside:
                    self.down = True
                    return 1
                if wparam == 0x205 and self.down:
                    self.down = False
                    if inside:
                        self.clicked.emit(pt.x, pt.y)
                    return 1
            return macros_user32.CallNextHookEx(None, n, wparam, lparam)
        cb = macros_HOOKPROC(proc)
        hook = macros_user32.SetWindowsHookExW(macros_WH_MOUSE_LL, cb, None, 0)
        ready.set()
        while macros_user32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
            pass
        if hook:
            macros_user32.UnhookWindowsHookEx(hook)


class _CURSORINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint32), ("flags", ctypes.c_uint32), ("hCursor", ctypes.c_void_p),
                ("x", ctypes.c_int32), ("y", ctypes.c_int32)]


class Overlay(QWidget):
    """Small always-on-top window in a corner of the screen; drag it with the mouse to any place."""

    def __init__(self):
        super().__init__(None, Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
                         | Qt.NoDropShadowWindowHint | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_TranslucentBackground); self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setWindowTitle("Kheta Tool – képernyő-kijelző")
        self.setCursor(Qt.SizeAllCursor)          # always draggable with the mouse
        self.o = dict(OVERLAY_DEFAULTS)
        self.rows = []  # [(label, value, colour)]
        self._last_top = 0.0

    on_moved = None       # called with [x, y] when the display has been dragged to a new place
    on_set = None         # right-click menu: called with (option, value)
    on_reset = None       # right-click menu: back to the default look
    _grab = None

    def configure(self, o):
        self.o = dict(o)
        locked = bool(self.o.get("locked"))
        if locked:
            self._grab = None                      # locked from the tray in the middle of a drag
        # locked: clicks pass through; unlocked: it can be dragged
        if bool(self.windowFlags() & Qt.WindowTransparentForInput) != locked:
            shown = self.isVisible()
            self.setWindowFlag(Qt.WindowTransparentForInput, locked)   # changing a flag hides the window
            if shown:
                self.show()
        self.setCursor(Qt.ArrowCursor if locked else Qt.SizeAllCursor)
        self._relayout(); self.update()
        if IS_WIN:
            if self._trap is None:
                self._trap = RightClickTrap(); self._trap.clicked.connect(lambda *_: self._menu(QCursor.pos()))
                self._watch = QTimer(self); self._watch.setInterval(40); self._watch.timeout.connect(self._watch_pointer)
            self._watch_update()

    def _watch_update(self):
        """The pointer is only watched while a locked display is really on the screen."""
        if self._trap is None:
            return
        if self.o.get("locked") and self.isVisible():
            self._watch.start()
        else:
            self._watch.stop(); self._trap.disarm()

    _trap = None
    _open = False

    def _watch_pointer(self):
        """Locked: arm the right-click trap while the pointer is over the display. A hidden pointer means a game is
        using the mouse (aiming), then nothing is caught."""
        ci = _CURSORINFO(); ci.cbSize = ctypes.sizeof(ci)
        r = wt.RECT()
        over = False
        if self.isVisible() and not self._open and ctypes.windll.user32.GetCursorInfo(ctypes.byref(ci)) and ci.flags & 1:
            ctypes.windll.user32.GetWindowRect(ctypes.c_void_p(int(self.winId())), ctypes.byref(r))
            over = r.left <= ci.x < r.right and r.top <= ci.y < r.bottom
        if over:
            self._trap.arm((r.left, r.top, r.right, r.bottom))
        elif not self._trap.down:
            self._trap.disarm()

    def hideEvent(self, e):
        super().hideEvent(e)
        self._grab = None                          # hidden (hotkey) while being dragged: the drag is over
        self._watch_update()

    def contextMenuEvent(self, e):
        self._menu(e.globalPos())

    def _menu(self, pos):
        if self._open or not self.on_set:
            return
        m, todo = QMenu(), {}
        locked = bool(self.o.get("locked"))

        def add(menu, text, fn, checked=None):
            a = menu.addAction(text)
            if checked is not None:
                a.setCheckable(True); a.setChecked(bool(checked))
            todo[a] = fn
            return a
        if locked:
            add(m, "Feloldás (mozgatható lesz)", lambda: self.on_set("locked", False))
        else:
            add(m, "Zárolás (átkattintható lesz)", lambda: self.on_set("locked", True))
        m.addSeparator()
        sub = m.addMenu("Méret")
        for k, (name, _pt) in SIZES.items():
            add(sub, name, lambda k=k: self.on_set("size", k), self.o.get("size", 1) == k)
        sub = m.addMenu("Háttér")
        for v in (0, 20, 40, 60, 80, 100):
            add(sub, f"{v}%", lambda v=v: self.on_set("opacity", v), abs(int(self.o.get("opacity", 60)) - v) < 10)
        sub = m.addMenu("Hely")
        for k, name in CORNERS.items():
            add(sub, name, lambda k=k: self.on_set("corner", k), self.o.get("corner") == k and not self.o.get("pos"))
        for key, text in (("row", "Egy sorban"), ("labels", "Címkék"), ("colors", "Színes értékek")):
            add(m, text, lambda key=key: self.on_set(key, not self.o.get(key)), self.o.get(key))
        m.addSeparator()
        add(m, "Alapbeállítások visszaállítása", lambda: self.on_reset and self.on_reset())
        add(m, "Kijelző kikapcsolása", lambda: self.on_set("enabled", False))
        closer = QTimer()
        if IS_WIN:      # this window never becomes active, so a click elsewhere has to close the menu by hand
            def outside():
                if any(macros_user32.GetAsyncKeyState(b) & 0x8000 for b in (1, 2)) and \
                        not isinstance(QApplication.widgetAt(QCursor.pos()), QMenu):
                    m.close()
            closer.timeout.connect(outside); closer.start(30)
        self._open = True
        try:
            act = m.exec(pos)
        finally:
            self._open = False; closer.stop()
        if act in todo:
            QTimer.singleShot(0, todo[act])           # after the menu is gone (a change may hide / show this window)

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton and not self.o.get("locked"):
            self._grab = e.globalPosition().toPoint() - self.pos()

    def mouseMoveEvent(self, e):
        if self._grab is not None:
            self.move(e.globalPosition().toPoint() - self._grab)

    def mouseReleaseEvent(self, e):
        if self._grab is None:
            return
        self._grab = None
        scr = QGuiApplication.screenAt(self.geometry().center()) or self.screen()
        if scr is not None:                        # never left hanging off the edge of the monitor
            g = scr.geometry()
            self.move(max(g.left(), min(self.x(), g.right() + 1 - self.width())),
                      max(g.top(), min(self.y(), g.bottom() + 1 - self.height())))
        self.o["pos"] = [self.x(), self.y()]
        if self.on_moved:
            self.on_moved(self.o["pos"])

    def set_rows(self, rows):
        self.rows = rows; self._relayout(); self.update()
        if time.time() - self._last_top > 3:  # games that grab "topmost" themselves: take it back now and then
            self._last_top = time.time(); self._topmost()

    def _font(self, bold=False):
        f = QFont(UI_FONT); f.setPointSizeF(SIZES.get(self.o.get("size", 1), SIZES[1])[1]); f.setBold(bold)
        return f

    def _cells(self):
        lab = self.o.get("labels", True)
        return [((label + "  ") if lab else "", value, color) for label, value, color in self.rows] or [("", "—", "#ffffff")]

    def _relayout(self):
        fl, fv = QFontMetricsF(self._font()), QFontMetricsF(self._font(True))
        pad, gap = fv.height() * 0.55, fv.height() * 0.9
        cells = self._cells()
        if self.o.get("row"):
            w = sum(fl.horizontalAdvance(a) + fv.horizontalAdvance(b) for a, b, _c in cells) + gap * (len(cells) - 1)
            h = fv.height()
        else:
            lw = max(fl.horizontalAdvance(a) for a, _b, _c in cells)
            vw = max(fv.horizontalAdvance(b) for _a, b, _c in cells)
            w, h = lw + vw, fv.height() * len(cells)
        self._label_w = 0 if self.o.get("row") else max(fl.horizontalAdvance(a) for a, _b, _c in cells)
        W, H = int(w + pad * 2 + 1), int(h + pad * 1.4 + 1)
        screens = QGuiApplication.screens()
        scr = screens[self.o.get("screen", 0)] if 0 <= self.o.get("screen", 0) < len(screens) else QGuiApplication.primaryScreen()
        g, m, c = scr.geometry(), int(self.o.get("margin", 12)), self.o.get("corner", "tr")
        x = g.x() + m if c in ("tl", "bl") else g.x() + g.width() - W - m
        y = g.y() + m if c in ("tl", "tr") else g.y() + g.height() - H - m
        pos = self.o.get("pos")
        if self._grab is not None:          # being dragged: only the size may change
            x, y = self.x(), self.y()
        elif pos and QGuiApplication.screenAt(QPoint(int(pos[0]) + 8, int(pos[1]) + 8)):
            x, y = int(pos[0]), int(pos[1])    # the dragged place, as long as a monitor is still there
            sg = QGuiApplication.screenAt(QPoint(x + 8, y + 8)).geometry()      # longer values must not run off its edge
            x, y = min(x, sg.right() + 1 - W), min(y, sg.bottom() + 1 - H)
        self.setGeometry(x, y, W, H)

    def _topmost(self):
        if self._open:  # its own menu is open: the display must not jump in front of it
            return
        if not IS_WIN:  # X11: WindowStaysOnTopHint is honoured by the window manager; Wayland: compositor decides
            return
        try:
            ctypes.windll.user32.SetWindowPos(ctypes.c_void_p(int(self.winId())), ctypes.c_void_p(-1), 0, 0, 0, 0,
                                              0x0001 | 0x0002 | 0x0010)  # HWND_TOPMOST, NOSIZE|NOMOVE|NOACTIVATE
        except (OSError, AttributeError):
            pass

    def showEvent(self, e):
        super().showEvent(e); self._watch_update(); QTimer.singleShot(0, self._topmost)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing); p.setRenderHint(QPainter.TextAntialiasing)
        a = int(255 * max(0, min(100, self.o.get("opacity", 60))) / 100)
        if a:
            p.setPen(Qt.NoPen); p.setBrush(_QColorBase(15, 15, 16, a))
            p.drawRoundedRect(QRectF(0, 0, self.width(), self.height()), 8, 8)
        fl, fv = self._font(), self._font(True)
        mv = QFontMetricsF(fv); fm = QFontMetricsF(fl)
        pad, gap, lh = mv.height() * 0.55, mv.height() * 0.9, mv.height()
        colors = self.o.get("colors", True)
        x, y = pad, pad * 0.7
        for label, value, color in self._cells():
            if self.o.get("row"):
                p.setFont(fl); p.setPen(_QColorBase(0, 0, 0, 170)); p.drawText(QRectF(x + 1, y + 1, 2000, lh), Qt.AlignVCenter, label)
                p.setPen(_QColorBase("#c4c4c8")); p.drawText(QRectF(x, y, 2000, lh), Qt.AlignVCenter, label)
                x += fm.horizontalAdvance(label)
                p.setFont(fv); p.setPen(_QColorBase(0, 0, 0, 170)); p.drawText(QRectF(x + 1, y + 1, 2000, lh), Qt.AlignVCenter, value)
                p.setPen(_QColorBase(color if colors else "#ffffff")); p.drawText(QRectF(x, y, 2000, lh), Qt.AlignVCenter, value)
                x += mv.horizontalAdvance(value) + gap
            else:
                p.setFont(fl); p.setPen(_QColorBase(0, 0, 0, 170)); p.drawText(QRectF(pad + 1, y + 1, 2000, lh), Qt.AlignVCenter, label)
                p.setPen(_QColorBase("#c4c4c8")); p.drawText(QRectF(pad, y, 2000, lh), Qt.AlignVCenter, label)
                p.setFont(fv); vx = pad + self._label_w
                p.setPen(_QColorBase(0, 0, 0, 170)); p.drawText(QRectF(vx + 1, y + 1, 2000, lh), Qt.AlignVCenter, value)
                p.setPen(_QColorBase(color if colors else "#ffffff")); p.drawText(QRectF(vx, y, 2000, lh), Qt.AlignVCenter, value)
                y += lh
        p.end()


# ==============================================================================
# devices/nettest.py
# ==============================================================================
# Internet speed test and network facts (same code on Windows and Linux, standard library + psutil only).
#
# Measures against Cloudflare's public speed-test servers (speed.cloudflare.com): ping / jitter / packet loss, download,
# upload and the ping while the line is loaded ("bufferbloat"). Only what the test itself needs is sent: random bytes
# for the upload, nothing about the user. Also collects the local network picture (adapter, Wi-Fi, gateway, DNS, public
# address, provider) from the operating system.
import http.client
import json
import os
import re
import socket
import ssl
import statistics
import subprocess
import threading
import time

import psutil

nettest_HOST = "speed.cloudflare.com"
_CTX = ssl.create_default_context()
_nettest_NOWIN = 0x08000000 if os.name == "nt" else 0


class Cancelled(Exception):
    pass


def _conn(timeout=8):
    return http.client.HTTPSConnection(nettest_HOST, timeout=timeout, context=_CTX)


# --------------------------------------------------------------------------- latency
def _rtt(conn):
    t = time.perf_counter()
    conn.request("GET", "/__down?bytes=0", headers={"Connection": "keep-alive"})
    conn.getresponse().read()
    return (time.perf_counter() - t) * 1000


def nettest_ping(count=20, stop=lambda: False, progress=None):
    """-> dict(min, avg, jitter, loss) in ms / percent. Uses one kept-alive connection (no TLS cost in the numbers)."""
    c, samples, lost = None, [], 0
    count = min(count, 6)                 # gentle on the router: never more than 6 pings
    for i in range(count):
        if stop():
            raise Cancelled()
        try:
            if c is None:
                c = _conn(4)
                _rtt(c)               # the first request carries the TCP + TLS set-up: not counted
            samples.append(_rtt(c))
        except (OSError, http.client.HTTPException):
            lost += 1; c = None
        if progress:
            progress(i + 1, count)
        time.sleep(0.5)
    if not samples:
        raise OSError("Nincs internetkapcsolat (a mérőszerver nem érhető el).")
    jit = statistics.mean(abs(a - b) for a, b in zip(samples, samples[1:])) if len(samples) > 1 else 0.0
    return {"min": min(samples), "avg": statistics.mean(samples), "jitter": jit, "loss": 100.0 * lost / count}


class _Meter:
    """Counts the bytes of a test; the clock starts with the first one (connecting is not part of the speed)."""

    def __init__(self):
        self.total, self.t0, self.points = 0, None, []
        self.refused = 0                  # answers other than 200 (e.g. 429 = the test server is rate-limiting us)

    def add(self, n):
        now = time.perf_counter()
        if self.t0 is None:
            self.t0 = now; self.points.append((0.0, 0)); return      # what arrived before the clock started has no time
        self.total += n
        if now - self.t0 - self.points[-1][0] >= 0.02:
            self.points.append((now - self.t0, self.total))

    def end(self):
        if self.t0 is not None:
            self.points.append((time.perf_counter() - self.t0, self.total))

    def mbit(self, window=1.0):
        """Mbit/s over the last `window` seconds."""
        pts = self.points[-60:]
        if len(pts) < 2:
            return 0.0
        t1, b1 = pts[-1]
        for t0, b0 in reversed(pts):
            if t1 - t0 >= window:
                break
        return (b1 - b0) * 8 / 1e6 / max(1e-6, t1 - t0)

    def final(self, ramp=0.25):
        """Mbit/s of the steady state: without the first quarter of the time, while the speed still climbs."""
        if len(self.points) < 2:
            return 0.0
        t1, b1 = self.points[-1]
        t0, b0 = next(p for p in self.points if p[0] >= t1 * ramp)
        if t1 - t0 < 0.02:
            t0, b0 = 0.0, 0
        return (b1 - b0) * 8 / 1e6 / max(1e-3, t1 - t0)


def _run(worker, seconds, stop, on_sample, meter, loaded_ping=None):
    done, over, loaded = threading.Event(), threading.Event(), []

    def pinger(c):
        while not done.wait(0.1 if not loaded else 0.7):
            try:
                if c is None:
                    c = _conn(4); _rtt(c)
                ms = _rtt(c)
                if not over.is_set():
                    loaded.append(ms)
            except (OSError, http.client.HTTPException):
                c = None
        if c:
            c.close()
    if loaded_ping:
        c = None
        try:                              # connected before the load starts: the set-up is no ping
            c = _conn(4); _rtt(c)
        except (OSError, http.client.HTTPException):
            c = None
        threading.Thread(target=pinger, args=(c,), daemon=True).start()

    def work():
        try:
            worker(done, meter)
        finally:
            over.set()
    threading.Thread(target=work, daemon=True).start()
    t0 = time.perf_counter()
    try:
        while time.perf_counter() - t0 < seconds and not over.wait(0.2):
            if stop():
                raise Cancelled()
            if on_sample and meter.points:
                on_sample(meter.points[-1][0], meter.mbit(1.0))
            if meter.refused >= 2 and meter.total == 0:
                raise OSError("A mérőszerver most túl sok kérést kapott tőled (429) – próbáld újra pár perc múlva.")
    finally:
        over.set(); done.set()
    if stop():
        raise Cancelled()
    if on_sample and meter.points:
        on_sample(meter.points[-1][0], meter.final())
    return loaded


MAX_DOWN_BYTES = 30_000_000              # a download test never moves more than this
MAX_UP_BYTES = 10_000_000                # ... and an upload test never more than this


def nettest_download(seconds=6, stop=lambda: False, on_sample=None, loaded_ping=True, size=MAX_DOWN_BYTES):
    """-> (Mbit/s, bytes, loaded-ping samples). One connection, one file: when it is here, the test is over."""
    meter = _Meter()
    size = min(size, MAX_DOWN_BYTES)

    def worker(done, m):
        buf = bytearray(262144)           # one buffer for the whole test
        while not done.is_set() and m.total < size // 2:
            try:
                c = _conn(10)
                c.request("GET", f"/__down?bytes={size - m.total}")
                r = c.getresponse()
                if r.status != 200:
                    r.read(); c.close(); m.refused += 1
                    done.wait(3.0)        # never hammer a server that says "too many requests"
                    continue
                while not done.is_set():
                    n = r.readinto(buf)
                    if not n:
                        break
                    m.add(n)
                m.end(); c.close()
            except (OSError, http.client.HTTPException):
                done.wait(2.0)            # no reconnect storm when the line or router struggles
    loaded = _run(worker, min(seconds, 6), stop, on_sample, meter, loaded_ping)
    return meter.final(), meter.total, loaded


def upload(seconds=5, stop=lambda: False, on_sample=None, loaded_ping=True, size=MAX_UP_BYTES):
    """-> (Mbit/s, bytes, loaded-ping samples)."""
    meter = _Meter()
    size = min(size, MAX_UP_BYTES)

    def worker(done, m):
        block = os.urandom(65536)
        while not done.is_set() and m.total < size // 2:
            try:
                c = _conn(10)
                c.putrequest("POST", "/__up"); c.putheader("Content-Length", str(size))
                c.putheader("Content-Type", "application/octet-stream"); c.endheaders()
                sent = 0
                while sent < size and not done.is_set():
                    part = block[:size - sent]
                    c.send(part); sent += len(part); m.add(len(part))
                if sent >= size:
                    c.getresponse().read(); m.end()      # only the answer proves that everything got there
                c.close()
            except (OSError, http.client.HTTPException):
                done.wait(2.0)
    loaded = _run(worker, min(seconds, 5), stop, on_sample, meter, loaded_ping)
    return meter.final(0.0), meter.total, loaded


def bufferbloat(idle_ms, loaded):
    """Grade A-F from how much the ping grows while the line is busy (None when there was no sample)."""
    if not loaded:
        return None, 0.0
    extra = max(0.0, statistics.median(loaded) - idle_ms)
    for grade, limit in (("A", 15), ("B", 40), ("C", 90), ("D", 200)):
        if extra < limit:
            return grade, extra
    return "F", extra


# --------------------------------------------------------------------------- who / where
def _get_json(path, timeout=6):
    c = _conn(timeout)
    try:   # the same headers Cloudflare's own speed-test page sends (without them /meta answers with nothing)
        c.request("GET", path, headers={"Referer": "https://speed.cloudflare.com/", "Origin": "https://speed.cloudflare.com"})
        return json.loads(c.getresponse().read().decode("utf-8", "replace"))
    finally:
        c.close()


def internet_info():
    """Public address, provider and test server as seen by Cloudflare. {} when offline."""
    try:
        m = _get_json("/meta")
    except (OSError, ValueError, http.client.HTTPException):
        return {}
    return {"ip": m.get("clientIp", ""), "provider": m.get("asOrganization", ""), "asn": m.get("asn", ""),
            "city": m.get("city", ""), "region": m.get("region", ""), "country": m.get("country", ""),
            "server": f"{m.get('colo', {}).get('city', '')} ({m.get('colo', {}).get('iata', '')})"
                      if isinstance(m.get("colo"), dict) else str(m.get("colo", ""))}


def ipv6_available():
    try:
        s = socket.socket(socket.AF_INET6, socket.SOCK_DGRAM)
        s.settimeout(2)
        s.connect(("2606:4700:4700::1111", 53))
        ok = not s.getsockname()[0].startswith("fe80")
        s.close()
        return ok
    except OSError:
        return False


def dns_time(names=("www.google.com", "www.cloudflare.com", "www.wikipedia.org")):
    """Average time of a DNS lookup in ms (cached answers are possible, so it is an estimate)."""
    out = []
    for n in names:
        t = time.perf_counter()
        try:
            socket.getaddrinfo(n, 443)
            out.append((time.perf_counter() - t) * 1000)
        except OSError:
            pass
    return statistics.mean(out) if out else None


# --------------------------------------------------------------------------- local network (Windows + Linux)
def _nettest_out(cmd, timeout=6):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, creationflags=_nettest_NOWIN,
                              errors="replace").stdout or ""
    except (OSError, subprocess.SubprocessError):
        return ""


def _default_route():
    """-> (interface name or '', gateway ip or '')."""
    if os.name == "nt":
        try:                              # asks Windows directly: no program has to start
            row = (ctypes.c_uint32 * 14)()
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sk:
                sk.connect(("1.1.1.1", 53)); local = sk.getsockname()[0]        # sends nothing
            if ctypes.windll.iphlpapi.GetBestRoute(0x01010101, 0, row) == 0:
                name = next((n for n, addrs in psutil.net_if_addrs().items() if any(a.address == local for a in addrs)), "")
                gw = socket.inet_ntoa(int(row[3]).to_bytes(4, "little"))
                if name:
                    return name, "" if gw in ("0.0.0.0", local) else gw
        except (OSError, AttributeError):
            pass
        out = _nettest_out(["route", "print", "-4", "0.0.0.0"])
        best = None
        for m in re.finditer(r"^\s*0\.0\.0\.0\s+0\.0\.0\.0\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+\.\d+\.\d+\.\d+)\s+(\d+)", out, re.M):
            gw, local, metric = m.group(1), m.group(2), int(m.group(3))
            if best is None or metric < best[2]:
                best = (gw, local, metric)
        if best:
            for name, addrs in psutil.net_if_addrs().items():
                if any(a.family == socket.AF_INET and a.address == best[1] for a in addrs):
                    return name, best[0]
            return "", best[0]
        return "", ""
    out = _nettest_out(["ip", "route", "show", "default"])
    m = re.search(r"default via (\S+) dev (\S+)", out)
    return (m.group(2), m.group(1)) if m else ("", "")


def _wifi(iface):
    """Wi-Fi details of the active connection, {} when it is not Wi-Fi."""
    info = {}
    if os.name == "nt":
        out = _nettest_out(["netsh", "wlan", "show", "interfaces"])
        def f(*keys):
            for k in keys:
                m = re.search(rf"^\s*{k}\s*:\s*(.+)$", out, re.M | re.I)
                if m:
                    return m.group(1).strip()
            return ""
        if f("State", "Állapot").lower() in ("connected", "csatlakoztatva", "csatlakozva"):
            info = {"ssid": f("SSID"), "signal": f("Signal", "Jel"), "band": f("Band", "Sáv"),
                    "standard": f("Radio type", "Rádió típusa", "Rádiótípus"), "channel": f("Channel", "Csatorna"),
                    "rx": f("Receive rate \\(Mbps\\)", "Fogadási sebesség \\(Mbit/s\\)"),
                    "tx": f("Transmit rate \\(Mbps\\)", "Átviteli sebesség \\(Mbit/s\\)")}
    else:
        out = _nettest_out(["nmcli", "-t", "-f", "ACTIVE,SSID,SIGNAL,RATE,CHAN,FREQ", "dev", "wifi"])
        for line in out.splitlines():
            p = line.replace("\\:", "\0").split(":")
            if p and p[0] == "yes" and len(p) >= 4:
                info = {"ssid": p[1].replace("\0", ":"), "signal": p[2] + "%", "rx": p[3], "channel": p[4] if len(p) > 4 else "",
                        "band": p[5] if len(p) > 5 else ""}
                break
    return {k: v for k, v in info.items() if v}


class _IpAddrString(ctypes.Structure):
    pass


_IpAddrString._fields_ = [("next", ctypes.POINTER(_IpAddrString)), ("ip", ctypes.c_char * 16),
                          ("mask", ctypes.c_char * 16), ("context", ctypes.c_uint32)]


class _FixedInfo(ctypes.Structure):
    _fields_ = [("host", ctypes.c_char * 132), ("domain", ctypes.c_char * 132), ("current", ctypes.c_void_p),
                ("dns", _IpAddrString)]


def _win_dns():
    """The DNS servers from Windows itself (PowerShell needed 2 seconds for the same list)."""
    size = ctypes.c_uint32(0); f = ctypes.windll.iphlpapi.GetNetworkParams
    f(None, ctypes.byref(size))
    buf = ctypes.create_string_buffer(max(size.value, ctypes.sizeof(_FixedInfo)))
    if f(buf, ctypes.byref(size)) != 0:
        return []
    out, a = [], _FixedInfo.from_buffer(buf).dns
    while True:
        ip = a.ip.decode("ascii", "replace")
        if ip and ip not in out:
            out.append(ip)
        if not a.next:
            return out
        a = a.next.contents


def _dns_servers():
    if os.name == "nt":
        found = _win_dns()
        if found:
            return found
        out = _nettest_out(["powershell", "-NoProfile", "-Command",
                    "(Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object {$_.ServerAddresses} | "
                    "Select-Object -ExpandProperty ServerAddresses) -join ','"], 10)
        return [s for s in dict.fromkeys(out.strip().split(",")) if s]
    try:
        return [l.split()[1] for l in open("/etc/resolv.conf", encoding="utf-8", errors="replace")
                if l.startswith("nameserver") and len(l.split()) > 1]
    except OSError:
        return []


def local_info():
    """The local picture: adapter, connection type, link speed, addresses, gateway, DNS, Wi-Fi."""
    iface, gw = _default_route()
    d = {"adapter": iface, "gateway": gw, "kind": "", "speed": 0, "ip": "", "mac": "", "wifi": {}, "dns": []}
    stats, addrs = psutil.net_if_stats(), psutil.net_if_addrs()
    if iface in stats:
        d["speed"] = stats[iface].speed
    for a in addrs.get(iface, []):
        if a.family == socket.AF_INET:
            d["ip"] = a.address
        elif a.family == psutil.AF_LINK:
            d["mac"] = a.address.replace("-", ":").upper()
    d["wifi"] = _wifi(iface)
    low = iface.lower()
    d["kind"] = ("Wi-Fi" if d["wifi"] or any(k in low for k in ("wi-fi", "wifi", "wlan", "wireless", "wlp")) else
                 "Mobil / VPN" if any(k in low for k in ("ppp", "wwan", "tun", "tap", "vpn", "wg")) else
                 "Vezetékes (Ethernet)" if iface else "Ismeretlen")
    d["dns"] = _dns_servers()
    return d


def gateway_ping(gw, count=2):
    """Average ping of the router in ms (TCP connect to port 80/443/53, no admin rights or ping command needed);
    None if it does not answer on any of them."""
    if not gw:
        return None
    for port in (80,):
        res = []
        for _ in range(count):
            time.sleep(0.3)
            t = time.perf_counter()
            try:
                socket.create_connection((gw, port), timeout=1.0).close()
            except ConnectionRefusedError:
                pass                      # a refusal also shows how fast the router answers
            except OSError:
                break
            res.append((time.perf_counter() - t) * 1000)
        if len(res) == count:
            return statistics.mean(res)
    return None


def traffic_now():
    c = psutil.net_io_counters()
    return c.bytes_recv, c.bytes_sent


# ==============================================================================
# netutil.py
# ==============================================================================
# Small HTTPS helpers (download with SHA-256 check) shared by the updater and the add-on installers.
import hashlib
import json
import os
import urllib.request

UA = {"User-Agent": "Kheta-Tool"}


class DownloadError(RuntimeError):
    pass


def get_json(url, timeout=15):
    req = urllib.request.Request(url, headers={**UA, "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch(url, dest, sha256=None, progress=None, timeout=30):
    """Downloads url to dest. With sha256 the file is checked and deleted if it does not match."""
    req = urllib.request.Request(url, headers=UA)
    h = hashlib.sha256()
    part = dest + ".part"
    with urllib.request.urlopen(req, timeout=timeout) as r, open(part, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0); done = 0
        while True:
            chunk = r.read(65536)
            if not chunk:
                break
            f.write(chunk); h.update(chunk); done += len(chunk)
            if progress and total:
                progress(done / total)
    if sha256 and h.hexdigest().lower() != sha256.lower():
        os.remove(part)
        raise DownloadError("A letöltött fájl ellenőrzőkódja nem egyezik, ezért töröltem.")
    os.replace(part, dest)
    return dest


# ==============================================================================
# devices/pcrgb.py
# ==============================================================================
# PC case RGB (motherboard headers, fans, RAM, GPU, case controllers): what is in this PC and what drives it.
#
# The lighting itself goes through OpenRGB (it knows ASUS Aura, MSI Mystic Light, Gigabyte RGB Fusion, ASRock
# Polychrome, Corsair, NZXT, Lian Li, Thermaltake, G.Skill/Kingston/Corsair RAM, GPUs ...). Motherboard and RAM
# lighting sits on the SMBus, which needs the PawnIO driver and OpenRGB running as administrator.
# This module finds: the motherboard, the RGB software/drivers installed or running (they can fight over the
# devices - close them while Kheta Tool/OpenRGB controls the lighting) and whether PawnIO is installed.
import glob
import os
import subprocess


if IS_WIN:
    import winreg

# name shown -> (process names, words in installed program names)
SOFTWARE = {
    "ASUS Armoury Crate / Aura": (("armourycrate.service", "lightingservice", "armourysocketserver", "aacambientlighting"),
                                  ("armoury crate", "aura")),
    "MSI Center / Mystic Light": (("msi.centralserver", "msi_central_service", "mysticlight", "ledkeeper2"),
                                  ("msi center", "mystic light", "dragon center")),
    "Gigabyte RGB Fusion / Control Center": (("rgbfusion", "gcc"), ("rgb fusion", "gigabyte control center")),
    "ASRock Polychrome": (("polychromesync", "asrpolychromergb"), ("polychrome",)),
    "Corsair iCUE": (("icue", "corsair.service"), ("icue",)),
    "NZXT CAM": (("nzxt cam",), ("nzxt cam",)),
    "Razer Synapse / Chroma": (("razer synapse", "rzsdkservice", "razer central"), ("razer synapse",)),
    "Logitech G HUB": (("lghub", "lghub_agent"), ("g hub",)),
    "SteelSeries GG": (("steelseriesgg", "steelseriesengine"), ("steelseries gg",)),
    "SignalRGB": (("signalrgb",), ("signalrgb",)),
    "Lian Li L-Connect": (("l-connect", "l-connect 3"), ("l-connect",)),
    "Thermaltake TT RGB Plus": (("tt rgb plus",), ("tt rgb plus",)),
}
RGB_BOARD_MAKERS = {"asus": "ASUS Aura", "asustek": "ASUS Aura", "micro-star": "MSI Mystic Light", "msi": "MSI Mystic Light",
                    "gigabyte": "Gigabyte RGB Fusion", "asrock": "ASRock Polychrome", "nzxt": "NZXT", "biostar": "Biostar"}


# Linux: programs that drive the same lights (they fight with OpenRGB over the devices) - process names
LINUX_SOFTWARE = {
    "ckb-next (Corsair)": ("ckb-next", "ckb-next-daemon"),
    "OpenRazer / Polychromatic (Razer)": ("openrazer-daemon", "polychromatic"),
    "Solaar (Logitech)": ("solaar",),
    "liquidctl": ("liquidctl",),
    "g810-led / g910-led (Logitech)": ("g810-led", "g910-led", "g915-led"),
    "SignalRGB": ("signalrgb",),
    "CoreCtrl": ("corectrl",),
}


def motherboard():
    if IS_LINUX:
        d = "/sys/class/dmi/id/"

        def r(n):
            try:
                with open(d + n, encoding="utf-8", errors="replace") as f:
                    return f.read().strip()
            except OSError:
                return ""
        maker, model = r("board_vendor"), r("board_name")
        if not maker:
            return None, None, None
        return maker, model, next((v for key, v in RGB_BOARD_MAKERS.items() if key in maker.lower()), None)
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\BIOS") as k:
            maker = winreg.QueryValueEx(k, "BaseBoardManufacturer")[0].strip()
            model = winreg.QueryValueEx(k, "BaseBoardProduct")[0].strip()
    except OSError:
        return None, None, None
    rgb = next((v for key, v in RGB_BOARD_MAKERS.items() if key in maker.lower()), None)
    return maker, model, rgb


def _processes():
    if IS_LINUX:
        import psutil
        out = set()
        for p in psutil.process_iter(["name"]):
            n = (p.info.get("name") or "").lower()
            if n:
                out.add(n)
        return out
    try:
        out = subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True, text=True, errors="replace", timeout=8,
                             creationflags=0x08000000).stdout
    except (OSError, subprocess.SubprocessError):
        return set()
    return {line.split('","')[0].strip('"').lower().removesuffix(".exe") for line in out.splitlines() if line}


def _installed_names():
    if IS_LINUX:  # installed packages of the two supported families, as lower-case names
        fam = distro_family()
        rc, out = plat_run(["pacman", "-Qq"] if fam == "arch" else ["dpkg-query", "-W", "-f=${Package}\\n"], timeout=15)
        return [l.strip().lower() for l in out.splitlines()] if rc == 0 else []
    names = []
    for root, path in ((winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"),
                       (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"),
                       (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall")):
        try:
            with winreg.OpenKey(root, path) as k:
                for i in range(winreg.QueryInfoKey(k)[0]):
                    try:
                        with winreg.OpenKey(k, winreg.EnumKey(k, i)) as sub:
                            names.append(winreg.QueryValueEx(sub, "DisplayName")[0].lower())
                    except OSError:
                        pass
        except OSError:
            pass
    return names


def rgb_software():
    """[(name, running, installed)] for the known RGB programs found on this PC."""
    procs = _processes()
    inst = _installed_names()
    found = []
    if IS_LINUX:
        for name, pnames in LINUX_SOFTWARE.items():
            running = any(p in procs for p in pnames)
            installed = any(p == n for p in pnames for n in inst)
            if running or installed:
                found.append((name, running, installed))
        return found
    for name, (pnames, words) in SOFTWARE.items():
        running = any(p in procs for p in pnames)
        installed = any(w in n for w in words for n in inst)
        if running or installed:
            found.append((name, running, installed))
    return found


def pawnio_installed():
    """Windows: PawnIO, the signed driver OpenRGB 1.x uses for motherboard / RAM (SMBus) lighting.
    Linux: the same job is done by the i2c-dev kernel module - True when /dev/i2c-* exists and is usable."""
    if IS_LINUX:
        devs = glob.glob("/dev/i2c-*")
        return bool(devs) and any(os.access(d, os.R_OK | os.W_OK) for d in devs)
    for path in (r"SYSTEM\CurrentControlSet\Services\PawnIO", r"SOFTWARE\PawnIO"):
        try:
            winreg.CloseKey(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path))
            return True
        except OSError:
            pass
    return False


PAWNIO_PAGE = "https://pawnio.eu/" if IS_WIN else "https://openrgb.org/udev.html"


def summary():
    maker, model, rgb = motherboard()
    return {"board": f"{maker} {model}".strip() if maker else None, "board_rgb": rgb,
            "software": rgb_software(), "pawnio": pawnio_installed()}


# ==============================================================================
# devices/strips.py
# ==============================================================================
# LED strips and smart lights over WiFi and Bluetooth (the ones normally driven by a phone app).
#
# Discovery (all local, no cloud account):
#   WiFi  WLED (mDNS _wled._tcp), Magic Home / Zengge (UDP 48899), Govee (LAN API, UDP 4001/4002 - "LAN control"
#         must be on in the Govee app), Yeelight (SSDP 1982 - "LAN control" on in the Yeelight app)
#   BT    ELK-BLEDOM / duoCo / Lotus Lantern (service FFF0), Triones / Happy Lighting / LEDBLE (FFD5/FFD9),
#         iLink lamps (service A032), and lamps known by name (Govee, LEDnetWF, SP LED, BJ_LED, LEDDMX, iDeal, ...)
# Devices that are found but not recognised can be added by hand with one of these protocols.
import base64
import colorsys
import json
import os
import re
import socket
import struct
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass

PROTOCOLS = {
    "wled": "WLED (WiFi)",
    "magichome": "Magic Home / Zengge (WiFi)",
    "govee": "Govee LAN (WiFi)",
    "yeelight": "Yeelight (WiFi)",
    "hue": "Philips Hue (híd)",
    "lifx": "LIFX (WiFi)",
    "wiz": "WiZ / Philips WiZ (WiFi)",
    "kasa": "TP-Link Kasa (WiFi)",
    "nanoleaf": "Nanoleaf (WiFi)",
    "twinkly": "Twinkly (WiFi)",
    "elgato": "Elgato Key Light / Light Strip (WiFi)",
    "shelly": "Shelly RGB / fényerő (WiFi)",
    "tasmota": "Tasmota-lámpa (WiFi)",
    "ble_elk": "ELK-BLEDOM / duoCo / Lotus Lantern (Bluetooth)",
    "ble_triones": "Triones / Happy Lighting (Bluetooth)",
    "ble_magic": "Magic Home BLE / FFE5-FFE9 (Bluetooth)",
    "ble_ilink": "iLink (Bluetooth)",
    "ble_lednet": "LEDnetWF / Surplife (Bluetooth)",
    "ble_govee": "Govee (Bluetooth)",
    "ble_banlanx": "SP LED / BanlanX SP6xxE (Bluetooth)",
    "ble_sp110": "SP110E / SP107E (Bluetooth)",
    "ble_bj": "BJ_LED / MohuanLED (Bluetooth)",
    "ble_leddmx": "LEDDMX (Bluetooth)",
    "ble_ideal": "iDeal LED (Bluetooth)",
    "ble_playbulb": "MiPow Playbulb (Bluetooth)",
    "ble_fairy": "Hello Fairy (Bluetooth)",
}
BLE_NAMES = {"ble_elk": ("ELK-", "BLEDOM", "MELK", "ELK_", "DUOCO"),
             "ble_triones": ("TRIONES", "LEDBLE", "QHM-", "HAPPY", "DREAM")}
ELK_CHAR = "0000fff3-0000-1000-8000-00805f9b34fb"
TRIONES_CHAR = "0000ffd9-0000-1000-8000-00805f9b34fb"
MAGIC_CHAR = "0000ffe9-0000-1000-8000-00805f9b34fb"
ILINK_CHAR = "0000a040-0000-1000-8000-00805f9b34fb"
BLE_CHARS = {"ble_elk": ELK_CHAR, "ble_triones": TRIONES_CHAR, "ble_magic": MAGIC_CHAR, "ble_ilink": ILINK_CHAR,
             "ble_govee": "00010203-0405-0607-0809-0a0b0c0d2b11", "ble_ideal": "d44bc439-abfd-45a2-b575-925416129600",
             "ble_fairy": "49535343-8841-43f4-a8d4-ecbe34729bb3", "ble_bj": "0000ee01-0000-1000-8000-00805f9b34fb",
             "ble_playbulb": "0000fffc-0000-1000-8000-00805f9b34fb", "ble_lednet": "0000ff01-0000-1000-8000-00805f9b34fb"}
SERIAL_CHAR = "0000ffe1-0000-1000-8000-00805f9b34fb"      # used by many gadgets, so it tells nothing about the lamp


@dataclass
class Strip:
    proto: str          # key of PROTOCOLS, or None = found but unknown (needs manual protocol)
    address: str        # IP address or Bluetooth address
    name: str
    model: str = ""
    info: str = ""      # e.g. signal strength / MAC of a device found by the "everything nearby" scans
    key: str = ""       # Hue bridge / Nanoleaf: what the lamp gave after its button was pressed

    @property
    def id(self):
        return f"{self.proto}:{self.address}"

    @property
    def kind(self):
        return "Bluetooth" if (self.proto or "").startswith("ble") or ":" in self.address else "WiFi"

    def to_dict(self):
        d = asdict(self)
        if not d["key"]:
            del d["key"]            # an older version can still read the list
        return d


# --------------------------------------------------------------------------- WiFi discovery
def _udp(timeout):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    s.settimeout(timeout)
    return s


def _collect(s, until, fn):
    while time.monotonic() < until:
        try:
            data, (ip, _port) = s.recvfrom(4096)
        except socket.timeout:
            continue
        except OSError:
            break
        try:
            fn(data, ip)
        except Exception:  # noqa: BLE001 - ignore malformed answers
            pass


def _magichome(found, t):
    s = _udp(0.5)
    try:
        s.sendto(b"HF-A11ASSISTHREAD", ("255.255.255.255", 48899))

        def got(data, ip):
            parts = data.decode(errors="replace").split(",")
            if len(parts) >= 3:
                found.append(Strip("magichome", parts[0], f"Magic Home {parts[2]}", parts[2]))
        _collect(s, time.monotonic() + t, got)
    finally:
        s.close()


def _govee(found, t):
    rx = _udp(0.5)
    try:
        rx.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        rx.bind(("", 4002))
    except OSError:
        rx.close(); return
    tx = _udp(0.5)
    try:
        msg = json.dumps({"msg": {"cmd": "scan", "data": {"account_topic": "reserve"}}}).encode()
        tx.sendto(msg, ("239.255.255.250", 4001))

        def got(data, ip):
            d = json.loads(data)["msg"]["data"]
            found.append(Strip("govee", d.get("ip", ip), f"Govee {d.get('sku', '')}".strip(), d.get("sku", "")))
        _collect(rx, time.monotonic() + t, got)
    finally:
        tx.close(); rx.close()


def _yeelight(found, t):
    s = _udp(0.5)
    try:
        s.sendto(b'M-SEARCH * HTTP/1.1\r\nHOST: 239.255.255.250:1982\r\nMAN: "ssdp:discover"\r\nST: wifi_bulb\r\n',
                 ("239.255.255.250", 1982))

        def got(data, ip):
            h = {k.strip().lower(): v.strip() for k, _, v in
                 (line.partition(":") for line in data.decode(errors="replace").split("\r\n"))}
            if "yeelight" in h.get("location", ""):
                found.append(Strip("yeelight", ip, h.get("name") or f"Yeelight {h.get('model', '')}".strip(),
                                   h.get("model", "")))
        _collect(s, time.monotonic() + t, got)
    finally:
        s.close()


def _mdns_query(name):
    q = struct.pack(">HHHHHH", 0, 0, 1, 0, 0, 0)
    for part in name.split("."):
        q += bytes([len(part)]) + part.encode()
    return q + b"\0" + struct.pack(">HH", 12, 0x8001)  # PTR, class IN with "unicast response" bit


def discover_wifi(t=2.5):
    found = []
    threads = [threading.Thread(target=f, args=(found, t), daemon=True) for f in WIFI_FINDERS]
    for th in threads:
        th.start()
    end = time.monotonic() + t + 7
    for th in threads:
        th.join(max(0, end - time.monotonic()))
    uniq = {}
    for s in list(found):
        uniq.setdefault(s.id, s)
    return list(uniq.values())


# --------------------------------------------------------------------------- Bluetooth discovery
def ble_available():
    """Bluetooth module present? Checked without importing it (the WinRT import costs ~40 ms at start)."""
    import importlib.util
    try:
        return importlib.util.find_spec("bleak") is not None
    except (ImportError, ValueError):
        return False


def _bleak():
    try:
        import bleak
    except ImportError as e:
        raise RuntimeError("A Bluetooth-modul hiányzik: telepítsd a python3-bleak (Arch: python-bleak) csomagot.") from e
    return bleak


# What a nearby Bluetooth device surely is when it is no light: (maker number in its advertisement, words of its name)
BLE_MAKERS = {76: "Apple-eszköz", 6: "Windows-gép", 117: "Samsung-eszköz", 196: "LG-eszköz", 224: "Google-eszköz"}
BLE_TV = re.compile(r"\b(TV|WEBOS|BRAVIA|ROKU|CHROMECAST)\b")


def ble_what(name, makers, uuids=""):
    """"tévé", "Apple-eszköz", ... or "" when it may be a light."""
    if BLE_TV.search(name.upper()):
        return "tévé"
    if "00001812" in uuids:
        return "billentyűzet, egér vagy kontroller"
    return next((BLE_MAKERS[m] for m in makers if m in BLE_MAKERS), "")


def ble_signal(rssi):
    return "" if rssi is None else "erős jel" if rssi >= -65 else "közepes jel" if rssi >= -80 else "gyenge jel"


def discover_ble(t=6.0):
    """Returns (recognised strips, other named Bluetooth devices that could be added by hand)."""
    _ble_links.drop()               # a connected lamp is silent, the search would miss it
    BleakScanner = _bleak().BleakScanner

    async def scan():
        return await BleakScanner.discover(timeout=t, return_adv=True)
    try:
        import asyncio  # loaded only when a Bluetooth scan / write needs it (saves memory)
        res = asyncio.run(scan())
    except Exception as e:  # noqa: BLE001 - BleakError, OSError, WinRT errors: Bluetooth off or missing
        raise RuntimeError("A Bluetooth nem érhető el: kapcsold be a rendszer Bluetooth-beállításaiban "
                           "(vagy ennek a gépnek nincs Bluetooth-adaptere).") from e
    strips, other = [], []
    for addr, (dev, adv) in res.items():
        name = (adv.local_name or dev.name or "").strip()
        rssi = getattr(adv, "rssi", None)
        info = ble_signal(rssi)
        uuids = " ".join(adv.service_uuids or []).lower()
        up = name.upper()
        proto, model = ble_lamp(name, adv.manufacturer_data or {}) or (None, "")
        if proto:
            pass
        elif "0000fff0" in uuids or any(up.startswith(p) for p in BLE_NAMES["ble_elk"]):
            proto = "ble_elk"
        elif "0000ffd5" in uuids or "0000ffd0" in uuids or any(up.startswith(p) for p in BLE_NAMES["ble_triones"]):
            proto = "ble_triones"
        elif "0000a032" in uuids:
            proto = "ble_ilink"
            name = "iLink lámpa" if name.lower() in ("", "app") else name    # many of them are called just " app"
        if proto:
            strips.append(Strip(proto, addr, name or "Bluetooth LED", model, info))
        else:  # everything else nearby is listed too (also nameless ones): it can still be tried by hand
            d = Strip(None, addr, name or "Névtelen Bluetooth-eszköz", "", info)
            d.what = ble_what(name, adv.manufacturer_data or {}, uuids)
            # a strip in the room has a name or at least a good signal; the rest is shown on request
            d.unlikely = bool(d.what) or (not name and (rssi is None or rssi < -80))
            d.rssi = rssi if rssi is not None else -999
            other.append(d)
    return strips, sorted(other, key=lambda s: (s.name.startswith("Névtelen"), -s.rssi))


def probe_ble(address):
    """Connects and looks at the GATT services to guess the protocol. Returns (proto or None, text for the user)."""
    _ble_links.drop(address)
    BleakClient = _bleak().BleakClient

    async def go():
        async with BleakClient(address, timeout=12) as c:
            chars = {ch.uuid.lower() for sv in c.services for ch in sv.characteristics}
            return chars, sorted({sv.uuid.lower()[4:8] for sv in c.services})
    try:
        import asyncio  # loaded only when a Bluetooth scan / write needs it (saves memory)
        chars, svcs = asyncio.run(go())
    except Exception as e:  # noqa: BLE001
        return None, f"Nem sikerült csatlakozni ({e}). Ha a telefonos app épp csatlakozik hozzá, azt zárd be."
    for proto, ch in BLE_CHARS.items():
        if ch in chars:
            return proto, ""
    return None, "Nem ismerem fel a vezérlését (szolgáltatások: " + (", ".join(svcs) or "nincs") + \
                 "). Válassz protokollt kézzel – kipróbálhatod egyiket a másik után."


def probe_wifi(host):
    """Guesses the protocol of a WiFi device by asking its usual ports. Returns proto or None."""
    host = host.split(":")[0]

    def tcp(port, t=1.0):
        try:
            socket.create_connection((host, port), timeout=t).close()
            return True
        except OSError:
            return False
    try:
        with urllib.request.urlopen(f"http://{host}/json/info", timeout=1.5) as r:
            if "ver" in json.loads(r.read()):
                return "wled"
    except Exception:  # noqa: BLE001
        pass
    for proto, port, path, word in (("hue", 80, "/api/0/config", "bridgeid"), ("shelly", 80, "/shelly", "type"),
                                    ("shelly", 80, "/shelly", "gen"), ("twinkly", 80, "/xled/v1/gestalt", "product_name"),
                                    ("elgato", 9123, "/elgato/accessory-info", "productName")):
        try:
            if word in _http(_base(host, port) + path, t=1.2) and (proto != "shelly" or _shelly_model(host)):
                return proto
        except (OSError, RuntimeError, TypeError, AttributeError):
            pass
    if _is_tasmota(host):
        return "tasmota"
    if tcp(16021):
        return "nanoleaf"
    try:
        if _kasa_model(_kasa_ask(host, {"system": {"get_sysinfo": {}}})["system"]["get_sysinfo"]):
            return "kasa"
    except (OSError, ValueError, KeyError, struct.error):
        pass
    for proto, port, q in (("wiz", 38899, b'{"method":"getPilot","params":{}}'), ("lifx", 56700, _lifx_packet(2))):
        try:
            _udp_ask(host, port, q, 2, 0.5)
            return proto
        except OSError:
            pass
    if tcp(55443):
        return "yeelight"
    if tcp(5577):
        return "magichome"
    return None


# --------------------------------------------------------------------------- more WiFi lamps (all local, no cloud account)
_lan = urllib.request.build_opener(urllib.request.ProxyHandler({}))      # a lamp at home is never behind a proxy


def _base(a, port=80):
    """"192.168.1.5" (or "ip:port", or "ip/lamp" of a Hue bridge) -> "http://192.168.1.5:80"."""
    a = a.split("/")[0]
    return f"http://{a}" if ":" in a else f"http://{a}:{port}"


def _http(url, data=None, method=None, headers=None, t=4):
    """Asks a lamp in JSON. data: dict = sent as JSON. An empty answer is {}."""
    h = {"Content-Type": "application/json", **(headers or {})}
    req = urllib.request.Request(url, None if data is None else json.dumps(data).encode(), h, method=method)
    try:
        with _lan.open(req, timeout=t) as r:
            body = r.read(400_000)
    except urllib.error.HTTPError as e:
        code = e.code; e.close()
        raise LampError(code, "A lámpa jelszót kér, vagy elutasította a kérést." if code in (401, 403) else
                        f"A lámpa hibát jelzett ({code}).") from None
    except urllib.error.URLError:
        raise TimeoutError from None
    except http.client.HTTPException:
        raise LampError(0, "A lámpa érthetetlen választ adott.") from None
    try:
        return json.loads(body) if body.strip() else {}
    except ValueError:
        raise LampError(0, "A lámpa érthetetlen választ adott.") from None


class LampError(RuntimeError):
    def __init__(self, code, text):
        super().__init__(text)
        self.code = code


def _hsv(color):
    """(r, g, b) 0-255 -> hue 0-360, saturation 0-100 (the brightness has its own slider)."""
    h, s, _v = colorsys.rgb_to_hsv(*(c / 255 for c in color))
    return h * 360, s * 100


def _udp_ask(ip, port, data, tries=3, t=0.7):
    """One question, one answer over UDP; asked again when a packet is lost."""
    s = _udp(t)
    try:
        for _i in range(tries):
            s.sendto(data, (ip, port))
            until = time.monotonic() + t
            while time.monotonic() < until:
                try:
                    got, (who, _p) = s.recvfrom(4096)
                except socket.timeout:
                    break
                except OSError:                 # Windows: "port unreachable" of the packet before
                    time.sleep(0.05); continue
                if who == ip:
                    return got
    finally:
        s.close()
    raise TimeoutError


def _ip_port(a, port):
    host, _, p = a.split("/")[0].partition(":")
    return host, int(p) if p.isdigit() else port


# LIFX: 36-byte header, then the values (documented by the maker)
def _lifx_packet(kind, body=b"", seq=0):
    return struct.pack("<HHI8s6sBB8sHH", 36 + len(body), 0x3400, 0x4B484554, b"", b"", 1 if kind in (2, 23, 101) else 2,
                       seq, b"", kind, 0) + body


def _lifx_label(ip):
    try:
        d = _udp_ask(ip, 56700, _lifx_packet(23), 2, 0.5)
        return d[36:68].split(b"\0")[0].decode(errors="replace") if struct.unpack_from("<H", d, 32)[0] == 25 else ""
    except (OSError, struct.error):
        return ""


def _lifx(found, t):
    s, ips = _udp(0.5), set()
    try:
        s.sendto(_lifx_packet(2), ("255.255.255.255", 56700))
        _collect(s, time.monotonic() + t, lambda d, ip: ips.add(ip) if len(d) >= 36 and struct.unpack_from("<H", d, 32)[0] == 3
                 else None)
    finally:
        s.close()
    for ip in ips:
        found.append(Strip("lifx", ip, _lifx_label(ip) or "LIFX"))


def _wiz_ask(ip, method, params=None):
    host, port = _ip_port(ip, 38899)
    return json.loads(_udp_ask(host, port, json.dumps({"method": method, "params": params or {}}).encode()))


def _wiz(found, t):
    s, ips = _udp(0.5), set()
    try:
        s.sendto(b'{"method":"getPilot","params":{}}', ("255.255.255.255", 38899))
        _collect(s, time.monotonic() + t, lambda d, ip: ips.add(ip) if "mac" in json.loads(d).get("result", {}) else None)
    finally:
        s.close()
    for ip in ips:
        try:
            mod = str(_wiz_ask(ip, "getSystemConfig").get("result", {}).get("moduleName", ""))
        except (OSError, ValueError):
            mod = ""
        if "SOCKET" not in mod.upper():         # a smart plug is no lamp: a combo must not switch it off
            found.append(Strip("wiz", ip, f"WiZ {mod}".strip(), mod))


def _kasa_code(data):
    k, out = 171, bytearray()
    for b in data:
        k ^= b; out.append(k)
    return bytes(out)


def _kasa_decode(data):
    k, out = 171, bytearray()
    for b in data:
        out.append(b ^ k); k = b
    return bytes(out)


def _kasa_model(info):
    """sysinfo -> "strip", "bulb", "white" (no colours), or None when it is a plug or a switch."""
    if "light_state" not in info and "bulb" not in str(info.get("mic_type", info.get("type", ""))).lower():
        return None
    return "white" if not info.get("is_color") else "strip" if info.get("length") else "bulb"


def _kasa_ask(a, cmd):
    msg = _kasa_code(json.dumps(cmd).encode())
    with socket.create_connection(_ip_port(a, 9999), timeout=3) as c:
        c.sendall(struct.pack(">I", len(msg)) + msg)
        buf = b""
        while len(buf) < 4 or len(buf) < 4 + min(65536, struct.unpack_from(">I", buf)[0]):
            part = c.recv(8192)
            if not part:
                break
            buf += part
    return json.loads(_kasa_decode(buf[4:]))


def _kasa(found, t):
    s = _udp(0.5)
    try:
        s.sendto(_kasa_code(b'{"system":{"get_sysinfo":{}}}'), ("255.255.255.255", 9999))

        def got(data, ip):
            i = json.loads(_kasa_decode(data))["system"]["get_sysinfo"]
            m = _kasa_model(i)
            if m:
                found.append(Strip("kasa", ip, i.get("alias") or f"Kasa {i.get('model', '')}".strip(), m))
        _collect(s, time.monotonic() + t, got)
    finally:
        s.close()


def _twinkly(found, t):
    s, ips = _udp(0.5), {}
    try:
        s.sendto(b"\x01discover", ("255.255.255.255", 5555))
        _collect(s, time.monotonic() + t, lambda d, ip: ips.setdefault(ip, d[6:].split(b"\0")[0].decode(errors="replace"))
                 if d[4:6] == b"OK" else None)
    finally:
        s.close()
    for ip, name in ips.items():
        found.append(Strip("twinkly", ip, name or "Twinkly"))


def _shelly_model(a):
    """"1:color" / "1:white" (first generation), "2:rgb" / "2:rgbw" / "2:light" (newer), None = no lamp."""
    b = _base(a)
    i = _http(b + "/shelly", t=2)
    if i.get("gen", 1) >= 2:
        st = _http(b + "/rpc/Shelly.GetStatus", t=3)
        return next((f"2:{k}" for k in ("rgb", "rgbw", "light") if f"{k}:0" in st), None)
    typ = str(i.get("type", ""))
    if typ.startswith(("SHBLB", "SHCB")):
        return "1:color"
    if typ.startswith("SHRGBW"):
        return "1:color" if _http(b + "/settings", t=3).get("mode", "color") == "color" else "1:white"
    return "1:white" if typ.startswith(("SHDM", "SHBDUO", "SHVIN")) else None


def _mdns(found, t):
    """WLED, Shelly, Elgato, Nanoleaf and Hue all announce themselves on the network; one question for each."""
    kinds = {b"_wled": set(), b"_shelly": set(), b"_elg": set(), b"_nanoleafapi": set(), b"_hue": set()}
    s = _udp(0.5)

    def got(data, ip):
        for k, ips in kinds.items():
            if bytes([len(k)]) + k in data:
                ips.add(ip)
    try:
        for _again in range(2):
            for k in kinds:
                s.sendto(_mdns_query(k.decode() + "._tcp.local"), ("224.0.0.251", 5353))
            _collect(s, time.monotonic() + t / 2, got)
    finally:
        s.close()

    def look(job):
        k, ip = job
        try:
            if k == b"_wled":
                found.append(Strip("wled", ip, _http(f"http://{ip}/json/info", t=2).get("name") or "WLED", "WLED"))
            elif k == b"_shelly":
                m = _shelly_model(ip)
                if m:
                    found.append(Strip("shelly", ip, _http(f"http://{ip}/shelly", t=2).get("name") or "Shelly", m))
            elif k == b"_elg":
                i = _http(_base(ip, 9123) + "/elgato/accessory-info", t=2)
                found.append(Strip("elgato", ip, i.get("displayName") or i.get("productName") or "Elgato"))
            elif k == b"_nanoleafapi":
                found.append(Strip("nanoleaf", ip, "Nanoleaf"))
            else:
                found.append(Strip("hue", ip, _http(f"http://{ip}/api/0/config", t=2).get("name") or "Hue"))
        except (OSError, RuntimeError, AttributeError):
            if k in (b"_wled", b"_hue"):
                found.append(Strip(k.decode()[1:], ip, "WLED" if k == b"_wled" else "Hue"))
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(8) as ex:
        list(ex.map(look, [(k, ip) for k, ips in kinds.items() for ip in ips]))


def _is_tasmota(ip, t=1.2):
    try:
        return "HSBColor" in _http(_base(ip) + "/cm?cmnd=HSBColor", t=t)     # only a question; plugs do not know it
    except (OSError, RuntimeError, ValueError, TypeError):
        return False


def _tasmota(found, _t):
    from concurrent.futures import ThreadPoolExecutor
    ips = list(_arp_table())[:128]
    with ThreadPoolExecutor(32) as ex:
        found += [Strip("tasmota", ip, f"Tasmota {ip.split('.')[-1]}") for ip, ok in zip(ips, ex.map(_is_tasmota, ips)) if ok]


def strip_join(d):
    """Hue bridge / Nanoleaf: they give a key only after a button on them was pressed. Returns the lamps to add."""
    if d.proto == "hue":
        r = _http(_base(d.address) + "/api", {"devicetype": "kheta_tool#pc"}, "POST")
        r = r[0] if isinstance(r, list) and r else {}
        key = r.get("success", {}).get("username")
        if not key:
            raise RuntimeError("Nyomd meg a Hue-híd nagy gombját, majd fél percen belül kattints újra a „Csatlakozás”-ra.")
        lamps = _http(f"{_base(d.address)}/api/{key}/lights")
        out = [Strip("hue", f"{d.address}/{n}", v.get("name") or f"Hue {n}",
                     "" if "color" in str(v.get("type", "")).lower() else "white", "", key)
               for n, v in lamps.items() if "plug" not in str(v.get("type", "")).lower()]
        if not out:
            raise RuntimeError("A Hue-hídhoz még nincs lámpa párosítva.")
        return out
    if d.proto == "nanoleaf":
        try:
            key = _http(_base(d.address, 16021) + "/api/v1/new", {}, "POST").get("auth_token")
        except LampError as e:
            if e.code not in (401, 403):
                raise
            key = None
        if not key:
            raise RuntimeError("Tartsd nyomva a Nanoleaf bekapcsológombját 5-7 másodpercig, amíg villogni nem kezd, majd fél "
                               "percen belül kattints újra a „Csatlakozás”-ra.")
        return [Strip(d.proto, d.address, d.name, d.model, "", key)]
    return [d]


def needs_join(d):
    return d.proto in ("hue", "nanoleaf") and not d.key


def strip_has_color(d):
    """False for lamps that are surely only white: their card has no colours."""
    if d.model == "white" or (d.proto == "shelly" and d.model.endswith((":white", ":light"))):
        return False
    if d.proto == "ble_lednet":
        return _lednet_model(d)[0] not in LEDNET_WHITE
    if d.proto == "ble_banlanx":
        return _banlanx_model(d) not in BANLANX_WHITE
    return True


def _set_wifi_lamp(p, strip, color, bri, on):
    a, (h, s) = strip.address, _hsv(color)
    if p == "lifx":
        ip = _ip_port(a, 56700)
        body = [(117, struct.pack("<HI", 65535 if on else 0, 300))]
        if on:
            body.insert(0, (102, struct.pack("<BHHHHI", 0, round(h / 360 * 65535) & 0xFFFF, round(s / 100 * 65535),
                                             max(655, round(bri / 100 * 65535)), 5000, 300)))
        for n, (kind, b) in enumerate(body):
            _udp_ask(*ip, _lifx_packet(kind, b, n + 1))              # it says "got it"; asked again when it does not
    elif p == "wiz":
        par = {"state": False}
        if on:
            par = {"state": True, "dimming": max(10, bri),
                   **({"temp": 5000} if s < 1 else dict(zip("rgb", color)))}
        r = _wiz_ask(a, "setPilot", par)
        if "error" in r or not r.get("result", {}).get("success", True):
            raise RuntimeError("A WiZ-lámpa elutasította a kérést. Az appban kapcsold be a helyi vezérlést "
                               "(„Allow local communication”).")
    elif p == "kasa":
        m = strip.model or _kasa_model(_kasa_ask(a, {"system": {"get_sysinfo": {}}})["system"]["get_sysinfo"])
        st = {"on_off": 1 if on else 0, "transition_period": 300}
        if on:
            st.update(brightness=max(1, bri), ignore_default=1)
            if m != "white":
                st.update(hue=round(h) % 360, saturation=round(s), color_temp=0)
        svc, cmd = (("smartlife.iot.lightStrip", "set_light_state") if m == "strip" else
                    ("smartlife.iot.smartbulb.lightingservice", "transition_light_state"))
        r = _kasa_ask(a, {svc: {cmd: st}}).get(svc, {}).get(cmd, {})
        if r.get("err_code"):
            raise RuntimeError(f"A lámpa hibát jelzett ({r['err_code']}).")
    elif p == "elgato":
        url = _base(a, 9123) + "/elgato/lights"
        now = _http(url).get("lights") or [{}]
        new = {"on": 1 if on else 0}
        if on:
            new["brightness"] = max(3, bri)
            if "hue" in now[0]:                                      # Light Strip; Key Light keeps its warmth
                new.update(hue=round(h, 1), saturation=round(s, 1))
        _http(url, {"numberOfLights": len(now), "lights": [new] * len(now)}, "PUT")
    elif p == "tasmota":
        cmd = f"Backlog Power 1;HSBColor {round(h) % 360},{round(s)},{max(1, bri)}" if on else "Power 0"
        r = _http(f"{_base(a)}/cm?cmnd={urllib.parse.quote(cmd)}")
        if "Command" in r or "WARNING" in r:
            raise RuntimeError("A Tasmota-eszköz nem érti a parancsot, vagy jelszót kér.")
    elif p == "shelly":
        m = strip.model or _shelly_model(a) or ""
        b, r, g, bl = _base(a), *color
        if m.startswith("2:"):
            kind = m[2:]
            par = {"id": 0, "on": bool(on)}
            if on:
                par["brightness"] = max(1, bri)
                if kind != "light":
                    par["rgb"] = [r, g, bl]
            _http(f"{b}/rpc/{ {'rgb': 'RGB', 'rgbw': 'RGBW'}.get(kind, 'Light') }.Set", par, "POST")
        elif m == "1:color":
            _http(b + "/color/0?turn=" + (f"on&red={r}&green={g}&blue={bl}&white=0&gain={max(1, bri)}" if on else "off"))
        elif m == "1:white":
            _http(b + "/light/0?turn=" + (f"on&brightness={max(1, bri)}" if on else "off"))
        else:
            raise RuntimeError("Ez a Shelly-eszköz nem lámpa.")
    elif p == "nanoleaf":
        st = {"on": {"value": bool(on)}}
        if on:
            st.update(brightness={"value": max(1, bri)}, hue={"value": round(h) % 360}, sat={"value": round(s)})
        _http(f"{_base(a, 16021)}/api/v1/{strip.key}/state", st, "PUT")
    elif p == "twinkly":
        b = _base(a) + "/xled/v1/"
        r = _http(b + "login", {"challenge": base64.b64encode(os.urandom(32)).decode()}, "POST")
        hd = {"X-Auth-Token": r["authentication_token"]}
        _http(b + "verify", {"challenge-response": r.get("challenge-response", "")}, "POST", hd)
        if on:
            _http(b + "led/color", dict(zip(("red", "green", "blue"), color)), "POST", hd)
            _http(b + "led/out/brightness", {"mode": "enabled", "type": "A", "value": max(1, bri)}, "POST", hd)
        _http(b + "led/mode", {"mode": "color" if on else "off"}, "POST", hd)
    elif p == "hue":
        ip, _, n = a.partition("/")
        if not n:
            raise RuntimeError("A Hue-hídat a „Csatlakozás” gombbal add hozzá.")
        st = {"on": bool(on)}
        if on:
            st["bri"] = max(1, round(bri * 2.54))
            if strip.model != "white":
                st.update(hue=round(h / 360 * 65535) % 65536, sat=round(s * 2.54))
        r = _http(f"{_base(ip)}/api/{strip.key}/lights/{n}/state", st, "PUT")
        err = next((x["error"] for x in r if isinstance(x, dict) and "error" in x), None) if isinstance(r, list) else None
        if err:
            raise RuntimeError(f"A Hue-híd hibát jelzett: {err.get('description', '')}")


# --------------------------------------------------------------------------- more Bluetooth lamps
# LEDnetWF (Magic Home / Surplife Bluetooth): which colour command a model takes. pid -> firmware it needs for the newer one.
LEDNET_V2 = {53: 8, 14: 8, 30: 8, 51: 9, 8: 1, 6: 2, 7: 2, 41: 8, 62: 8, 72: 2, 60: 1, 77: 8, 85: 8, 164: 1, 166: 1, 16: 1, 26: 1,
             **dict.fromkeys((163, 170, 171, 172, 173, 174, 175, 179, 57, 61, 181, 182, 183, 184, 185, 186, 187, 188, 69, 76,
                              86, 83), 0)}
LEDNET_WHITE = {33, 82, 9, 22, 23, 28, 65, 98, 54, 55, 71, 73, 70, 79, 178}
LEDNET_SHORT = {68: (0, 0xF0), 84: (0, 0xF0), 6: (0, 0xF0), 72: (0, 0xF0), 51: (0, 0), 8: (0, 0), 161: (0, 0), 60: (0, 0)}
BANLANX_WHITE = {"SP631E", "SP641E", "SP632E", "SP642E", "SP636E", "SP646E", "SP637E", "SP647E"}
BANLANX_IDS = {i: f"SP{n}E" for i, n in zip(range(0x1F, 0x2A), (630, 631, 632, 633, 634, 635, 636, 637, 638, 639, "63A"))}
BANLANX_IDS.update({i: f"SP{n}E" for i, n in zip(range(0x2C, 0x36), (641, 642, 643, 644, 645, 646, 647, 648, 649, "64A"))})
GOVEE_PERCENT = {"H6004", "H6061", "H6088", "H6102", "H600B"}         # brightness 0-100 there, 0-255 elsewhere
GOVEE_CRYPT = {"H61F6", "H6870", "H6871", "H600B"}                    # these talk in a secret code
IDEAL_KEY = bytes.fromhex("34522A5B7A6E492C08090A9D8D2A23F8")


def ble_lamp(name, makers):
    """Lamps known by their name or by the maker data they send. Returns (proto, model) or None."""
    up = name.upper()
    m = re.search(r"\bSP6[0-6][0-9A]E", up)
    if m:
        return "ble_banlanx", m.group(0)
    d = bytes(makers.get(0x5053, b""))
    if len(d) >= 2 and d[1] == 0x10 and d[0] in BANLANX_IDS:
        return "ble_banlanx", BANLANX_IDS[d[0]]
    if up.startswith(("SP110E", "SP107E")):
        return "ble_sp110", up[:6]
    if up.startswith("BJ_LED"):
        return "ble_bj", ""
    if up.startswith("LEDDMX"):
        return "ble_leddmx", ""
    if up.startswith(("LEDNETWF", "IOTWF")):
        d = next((bytes(v) for v in makers.values() if len(v) >= 12), b"")
        return "ble_lednet", f"{d[8] << 8 | d[9]}:{d[11]}" if d else ""
    m = re.match(r"(?:IHOMENT|GOVEE|MINGER|GBK)_?(H[0-9A-Z]{4})", up)
    if m and m.group(1)[:2] in ("H6", "H7", "H8"):
        return "ble_govee", m.group(1)
    d = bytes(makers.get(0x5254, b""))
    if d[:2] == b"\x00\x61" and len(d) > 2:
        if d[2] in (0x0D, 0x0E, 0x18, 0x19, 0x1A, 0x1B, 0x1C):
            return "ble_ideal", "1"
        return ("ble_ideal", "2") if d[2] in (0x10, 0x11) else None
    if bytes(makers.get(0x05D6, b""))[:2] == b"AT":
        return "ble_ideal", "2"
    if up.startswith(("ISP-", "IDL-", "ULK-")):
        return "ble_ideal", "1"
    if "PLAYBULB" in up:
        return "ble_playbulb", ""
    if up.startswith("HELLO FAIRY"):
        return "ble_fairy", ""
    return None


def _lednet_model(d):
    try:
        pid, _, ver = d.model.partition(":")
        return int(pid), int(ver or 0)
    except ValueError:
        return 0, 0


def _banlanx_model(d):
    m = re.search(r"SP6[0-6][0-9A]E", f"{d.model} {d.name}".upper())
    return m.group(0) if m else ""


def _plus_sum(*p):
    return [*p, sum(p) & 0xFF]


def _aes_block(key, block):
    """AES-128, one block. Only iDeal LED lamps need it, so no crypto library is carried for them."""
    if not _aes_block.box:
        p = q = 1
        box = [0x63] * 256
        while True:
            p = p ^ (p << 1) & 0xFF ^ (0x1B if p & 0x80 else 0)
            for n in (1, 2, 4):
                q ^= q << n & 0xFF
            if q & 0x80:
                q ^= 0x09
            box[p] = q ^ (q << 1 | q >> 7) & 0xFF ^ (q << 2 | q >> 6) & 0xFF ^ (q << 3 | q >> 5) & 0xFF ^ (q << 4 | q >> 4) & 0xFF ^ 0x63
            if p == 1:
                break
        _aes_block.box = box
    box = _aes_block.box
    w, rcon = [list(key[i:i + 4]) for i in range(0, 16, 4)], 1
    for i in range(4, 44):
        t = w[-1]
        if i % 4 == 0:
            t = [box[t[1]] ^ rcon, box[t[2]], box[t[3]], box[t[0]]]
            rcon = rcon << 1 ^ (0x11B if rcon & 0x80 else 0)
        w.append([a ^ b for a, b in zip(w[i - 4], t)])
    rk = [sum(w[i:i + 4], []) for i in range(0, 44, 4)]
    s = [a ^ b for a, b in zip(block, rk[0])]
    for r in range(1, 11):
        s = [box[s[(i + 4 * (i % 4)) % 16]] for i in range(16)]
        if r < 10:
            out = []
            for c in range(0, 16, 4):
                a = s[c:c + 4]
                x = [v << 1 & 0xFF ^ (0x1B if v & 0x80 else 0) for v in a]
                out += [x[i] ^ x[(i + 1) % 4] ^ a[(i + 1) % 4] ^ a[(i + 2) % 4] ^ a[(i + 3) % 4] for i in range(4)]
            s = out
        s = [a ^ b for a, b in zip(s, rk[r])]
    return bytes(s)


_aes_block.box = None


def _ble_lamp_packets(strip, color, bri, on):
    """What the lamp gets, in order."""
    p, (r, g, b), k = strip.proto, color, bri / 100
    lvl = max(1, round(bri * 2.55))
    R, G, B = round(r * k), round(g * k), round(b * k)
    if p == "ble_bj":
        return [[0x69, 0x96, 0x02, 0x01, 1 if on else 0]] + ([[0x69, 0x96, 0x05, 0x02, R, G, B]] if on else [])
    if p == "ble_leddmx":
        out = [[0x7B, 0xFF, 0x04, 3 if on else 2, 0xFF, 0xFF, 0xFF, 0xFF, 0xBF]]
        if on:
            out += [[0x7B, 0xFF, 0x07, r, g, b, 0, 0xFF, 0xBF],
                    [0x7B, 0xFF, 0x01, max(1, bri * 32 // 100), max(1, bri), 0, 0xFF, 0xFF, 0xBF]]
        return out
    if p == "ble_sp110":
        if (strip.model or strip.name.upper()).startswith("SP107E"):
            return [[0, 0, 0, 0xAA], [0xB5, 0, 0, 8], [r, g, b, 0x0C], [lvl, 0, 0, 0x0A]] if on else [[0, 0, 0, 0xBB]]
        return [[0, 0, 0, 0xAA], [r, g, b, 0x1E], [lvl, 0, 0, 0x2A]] if on else [[0, 0, 0, 0xAB]]
    if p == "ble_banlanx":
        m = _banlanx_model(strip)
        o = 1 if on else 0
        if m in ("SP611E", "SP617E", "SP620E", "SP621E"):
            return [[0xA0, 0x62, 1, o]] + ([[0xA0, 0x63, 1, 0xBE], [0xA0, 0x66, 1, lvl], [0xA0, 0x69, 4, r, g, b, lvl]] if on else [])
        if m in ("SP613E", "SP614E", "SP623E", "SP624E"):
            return [[0x0F, 1, o]] + ([[0x15, 1, 0x63], [0x12, 1, lvl], [0x13, 4, r, g, b, lvl]] if on else [])
        if m == "SP601E":
            return [[0xAA, 0x22, 2, 0xFF, o]] + ([[0xAA, 0x23, 2, 0xFF, 0x19], [0xAA, 0x25, 2, 0xFF, lvl],
                                                  [0xAA, 0x29, 5, 0xFF, r, g, b, 0xFF]] if on else [])
        if m in ("SP602E", "SP608E"):
            return [[0x88, 0x82, 2, 0xFF, o]] + ([[0x88, 0x83, 2, 0xFF, 0x19], [0x88, 0x85, 2, 0xFF, lvl],
                                                  [0x88, 0x89, 5, 0xFF, r, g, b, 0xFF]] if on else [])
        if re.match(r"SP6[34][0-9A]E", m):
            def f(cmd, *d):
                return [0x53, cmd, 0, 1, 0, len(d), *d]
            if not on:
                return [f(0x50, 0)]
            if m in BANLANX_WHITE:
                return [f(0x50, 1), f(0x51, 1, lvl)]
            return [f(0x50, 1), f(0x53, 1, 1), f(0x51, 0, lvl), f(0x52, r, g, b, lvl)]
        raise RuntimeError("Az SP LED vezérlőnek nem ismerem a típusát. Írd be a nevébe (pl. SP611E), és add hozzá újra.")
    if p == "ble_govee":
        m = strip.model or (re.search(r"H[678][0-9A-Z]{3}", strip.name.upper()) or [""])[0]
        if m in GOVEE_CRYPT:
            raise RuntimeError("Ez a Govee-lámpa Bluetooth-on titkosítva beszél, így nem vezérelhető. Ha tud WiFi-t, kapcsold be "
                               "az appban a „LAN Control”-t, és a WiFi-s keresővel add hozzá.")

        def gv(*d):
            d = [0x33, *d] + [0] * (18 - len(d))
            x = 0
            for v in d:
                x ^= v
            return d + [x]
        if not on:
            return [gv(1, 0)]
        if m in ("H6004", "H6005"):
            col = gv(5, 0x0D, r, g, b)
        elif m == "H6061":
            col = gv(5, 0x15, 1, r, g, b, 0, 0, 0xFF, 0x03)
        elif m == "H6088":
            col = gv(5, 0x15, 1, r, g, b, 0, 0, 0, 0, 0, 0x3F)
        elif m in ("H6053", "H6072", "H6102", "H6199", "H619D"):
            col = gv(5, 0x15, 1, r, g, b, 0, 0, 0, 0, 0, 0xFF, 0x7F)
        else:
            col = gv(5, 2, r, g, b)
        return [gv(1, 1), col, gv(4, max(1, bri) if m in GOVEE_PERCENT else lvl)]
    if p == "ble_lednet":
        pid, ver = _lednet_model(strip)
        cmds = [_plus_sum(0x71, 0x23 if on else 0x24, 0x0F)]
        if on and pid in LEDNET_V2 and ver >= LEDNET_V2[pid]:
            h, s = _hsv(color)
            hs = (round(h) % 360) << 7 | round(s)
            cmds.append(_plus_sum(0x3B, 0xA1, hs >> 8, hs & 0xFF, max(1, bri), 0, 0, 0, 0, 0, 0, 0))
        elif on and pid == 162:
            cmds.append(_plus_sum(0x46, R, G, B, 0, 0))
        elif on and pid not in LEDNET_WHITE:
            cmds.append(_plus_sum(0x31, R, G, B, *LEDNET_SHORT.get(pid, (0, 0, 0xF0)), 0x0F))
        return [[0, n, 0x80, 0, 0, len(c), len(c) + 1, 0x0B, *c] for n, c in enumerate(cmds)]
    if p == "ble_ideal":
        if strip.model == "2":
            cmds = [b"\x05TURN" + bytes([1 if on else 0])]
            if on:
                cmds.append(b"\x0fSGLS" + bytes([0, 0, 100, 50, R, G, B, R, G, B, max(5, bri)]))
        else:
            cmds = [b"\x06LEDON"] if on else [b"\x06LEDOFF"]
            if on:
                cmds += [b"\x07COLO" + bytes([g, r, b]), b"\x06LIGHT" + bytes([max(1, bri)])]
        return [_aes_block(IDEAL_KEY, c.ljust(16, b"\0")) for c in cmds]
    if p == "ble_playbulb":
        return [[0, R, G, B] if on else [0, 0, 0, 0]]
    if p == "ble_fairy":
        if not on:
            return [_plus_sum(0xAA, 2, 1, 0)]
        h, s = _hsv(color)
        h, s, v = round(h) % 360, round(s * 10), max(10, bri * 10)
        return [_plus_sum(0xAA, 2, 1, 1), _plus_sum(0xAA, 3, 7, 1, h >> 8, h & 255, s >> 8, s & 255, v >> 8, v & 255)]
    raise RuntimeError("Ismeretlen protokoll – add hozzá kézzel egy protokollal.")


WIFI_FINDERS = (_magichome, _govee, _yeelight, _mdns, _lifx, _wiz, _kasa, _twinkly, _tasmota)


# --------------------------------------------------------------------------- every device of the LAN (no filtering)
def _arp_table():
    import re
    import subprocess
    import sys
    out = ""
    try:
        if sys.platform.startswith("win"):
            out = subprocess.run(["arp", "-a"], capture_output=True, text=True, errors="replace", timeout=6,
                                 creationflags=0x08000000).stdout
        else:
            out = subprocess.run(["ip", "neigh"], capture_output=True, text=True, errors="replace", timeout=6).stdout
            if not out.strip():
                out = open("/proc/net/arp", encoding="utf-8", errors="replace").read()
    except (OSError, subprocess.SubprocessError):
        return {}
    res = {}
    for m in re.finditer(r"(\d+\.\d+\.\d+\.\d+)\D+?((?:[0-9a-fA-F]{2}[:-]){5}[0-9a-fA-F]{2})", out):
        ip, mac = m.group(1), m.group(2).replace("-", ":").upper()
        if mac not in ("FF:FF:FF:FF:FF:FF", "00:00:00:00:00:00") and not ip.startswith(("224.", "239.", "255.")) \
                and not ip.endswith(".255"):
            res[ip] = mac
    return res


def discover_lan(timeout=1.0):
    """Every device that answers on the local network (ping-sweep of the own /24 + ARP table), not only strips.
    Returns [Strip(proto None, ip, name, info)] with the host name and MAC when known."""
    import ipaddress
    from concurrent.futures import ThreadPoolExecutor
    import psutil
    hosts = []
    for addrs in psutil.net_if_addrs().values():
        for a in addrs:
            if a.family == socket.AF_INET and a.address and not a.address.startswith(("127.", "169.254.")) and a.netmask:
                net = ipaddress.ip_network(f"{a.address}/{a.netmask}", strict=False)
                if net.prefixlen < 24:
                    net = ipaddress.ip_network(f"{a.address}/24", strict=False)
                hosts += [str(h) for h in net.hosts() if str(h) != a.address]

    def poke(ip):
        try:                      # any attempt makes the host answer ARP, which is all that is needed
            socket.create_connection((ip, 80), timeout=timeout * 0.35).close()
        except OSError:
            pass
    with ThreadPoolExecutor(128) as ex:
        list(ex.map(poke, hosts[:1024]))
    table = _arp_table()

    def name_of(ip):
        try:
            socket.setdefaulttimeout(1.0)
            return socket.gethostbyaddr(ip)[0].split(".")[0]
        except OSError:
            return ""
    with ThreadPoolExecutor(32) as ex:
        names = dict(zip(table, ex.map(name_of, table)))
    out = [Strip(None, ip, names.get(ip) or f"Eszköz {ip}", "", f"MAC: {mac}") for ip, mac in table.items()]
    return sorted(out, key=lambda s: tuple(int(x) for x in s.address.split(".")))


# --------------------------------------------------------------------------- control
def _magichome_send(ip, payload):
    payload = bytes(payload)
    payload += bytes([sum(payload) & 0xFF])
    with socket.create_connection((ip, 5577), timeout=3) as c:
        c.sendall(payload)


BLE_AWAY = ("A lámpa nem elérhető Bluetooth-on. Zárd be a telefonos appot (egyszerre csak egy eszköz csatlakozhat hozzá), "
            "áramtalanítsd a lámpát 10 másodpercre, vidd közelebb a géphez, és próbáld újra.")


def _ble_away(e):
    """Was the device simply not there (switched off, too far, or taken by the phone app)?"""
    return isinstance(e, TimeoutError) or type(e).__name__ == "BleakDeviceNotFoundError" or "not found" in str(e).lower()


class _BleLinks:
    """Keeps the connection of lamps that cannot stand a new one for every command. They take a single connection, blink
    or vanish from the air for a while when it is dropped, so it stays open and is closed after a minute of rest."""
    REST = 60

    def __init__(self):
        self.loop, self.links, self.lock = None, {}, threading.Lock()

    def call(self, coro):
        import asyncio  # loaded only when a Bluetooth scan / write needs it (saves memory)
        with self.lock:
            if self.loop is None:
                self.loop = asyncio.new_event_loop()
                threading.Thread(target=self.loop.run_forever, daemon=True, name="ble-links").start()
        return asyncio.run_coroutine_threadsafe(coro, self.loop).result(90)

    async def open(self, address, notify):
        """{"c": client, "say": queue of its answers, "look": what was sent last}, connected."""
        import asyncio
        x = self.links.get(address)
        if x and x["c"].is_connected:
            if x["timer"]:
                x["timer"].cancel()
            return x
        if x:
            await self.close(address)
        for last in (False, True):
            c = _bleak().BleakClient(address, timeout=12)
            try:
                await c.connect()
                break
            except Exception as e:  # noqa: BLE001 - BleakError, OSError, timeout: they often answer the second time
                if last:
                    raise RuntimeError(BLE_AWAY) if _ble_away(e) else e
                await asyncio.sleep(1)
        x = self.links[address] = {"c": c, "say": asyncio.Queue(), "look": None, "timer": None}
        try:
            await asyncio.wait_for(c.start_notify(notify, lambda _ch, d: x["say"].put_nowait(bytes(d))), 3)
        except Exception:  # noqa: BLE001 - it can be controlled without its answers as well
            pass
        return x

    def rest(self, address):
        import asyncio
        x = self.links.get(address)
        if x:
            x["timer"] = self.loop.call_later(self.REST, lambda: asyncio.ensure_future(self.close(address)))

    async def close(self, address):
        import asyncio
        x = self.links.pop(address, None)
        if x:
            if x["timer"]:
                x["timer"].cancel()
            try:
                await asyncio.wait_for(x["c"].disconnect(), 5)
            except Exception:  # noqa: BLE001 - it is gone anyway
                pass

    def drop(self, address=None):
        """Lets go of a lamp (or all): only then can a search or another program see it."""
        for a in [address] if address else list(self.links):
            if a in self.links:
                self.call(self.close(a))


_ble_links = _BleLinks()
ILINK_NOTIFY = "0000a042-0000-1000-8000-00805f9b34fb"
WHITES = {"white_cold": 1, "white": 3, "white_warm": 5}      # iLink: 1 = 6000 K ... 5 = 3000 K


def _ilink_state(d):
    """(on, brightness, (r, g, b)) from the lamp's status message, None for any other message."""
    return (d[11] == 1, d[10], tuple(d[5:8])) if len(d) >= 12 and d[:5] == bytes((0x55, 0xAA, 0x09, 0x88, 0x15)) else None


async def _ilink_set(address, on, look, bri):
    """look: packet of the colour or white tone. Sends only what is needed: a repeated "on" or colour makes it blink.
    Returns the brightness the lamp itself reports afterwards (0-255), None if it does not say."""
    import asyncio
    x = await _ble_links.open(address, ILINK_NOTIFY)
    c = x["c"]
    ch = c.services.get_characteristic(ILINK_CHAR)
    sure = ch is not None and "write-without-response" not in ch.properties and "write" in ch.properties

    async def send(p, wait):
        try:
            await asyncio.wait_for(c.write_gatt_char(ILINK_CHAR, bytes(p), response=sure), 1.5)
        except (TimeoutError, asyncio.TimeoutError):
            pass                        # the command is carried out at once, some lamps only never confirm it
        await asyncio.sleep(wait)

    async def ask():
        while not x["say"].empty():
            x["say"].get_nowait()
        await send(_ilink_packet(0x01, 0x08, 0x15, 0x06), 0)
        state, end = None, time.monotonic() + 1
        while state is None and time.monotonic() < end:
            try:
                state = _ilink_state(await asyncio.wait_for(x["say"].get(), 0.5))
            except (TimeoutError, asyncio.TimeoutError):
                pass
        return state
    try:
        state = await ask()
        if not on:
            await send(_ilink_packet(0x01, 0x08, 0x05, 0), 0.1)
            x["look"] = None
            return None
        if not (state and state[0]):
            await send(_ilink_packet(0x01, 0x08, 0x05, 1), 0.3)
            x["look"] = None
        level = max(1, round(bri * 2.55))
        same = x["look"] == look
        if not same:
            await send(look, 0.1)       # the lamp forgets its brightness here, so that comes after it
        if not (same and state and state[1] == level):
            dim = _ilink_packet(0x01, 0x08, 0x01, level)
            await send(dim, 0.1)
            for _ in range(3):          # sent while it still fades to the colour it can be lost, and the colour stays dim
                if state is None:       # a lamp that never answers: once more, without asking
                    await asyncio.sleep(0.3)
                    await send(dim, 0.1)
                    break
                now = await ask()
                state = now or state
                if now is None or abs(now[1] - level) <= 3:
                    break
                await asyncio.sleep(0.3)
                await send(dim, 0.1)
        x["look"] = look
        return state[1] if state else None
    except Exception as e:  # noqa: BLE001 - the connection broke meanwhile: a fresh one next time
        await _ble_links.close(address)
        raise RuntimeError(BLE_AWAY) if _ble_away(e) else e
    finally:
        _ble_links.rest(address)


def _ilink_send(address, *a):
    try:
        return _ble_links.call(_ilink_set(address, *a))
    except Exception as e:  # noqa: BLE001
        if str(e) == BLE_AWAY:
            raise
        return _ble_links.call(_ilink_set(address, *a))     # broken connection: once more on a new one


def _ble_write(address, char, packets):
    BleakClient = _bleak().BleakClient

    async def go():
        async with BleakClient(address, timeout=12) as c:
            ch = c.services.get_characteristic(char)    # some take only confirmed writes
            sure = ch is not None and "write-without-response" not in ch.properties and "write" in ch.properties
            for p in packets:
                await c.write_gatt_char(char, bytes(p), response=sure)
                await asyncio.sleep(0.05)
    import asyncio  # loaded only when a Bluetooth scan / write needs it (saves memory)
    try:
        asyncio.run(go())
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(BLE_AWAY) if _ble_away(e) else e


def _ilink_packet(*data):
    """iLink lamps: 55 AA, mode (1 = lamp, 3 = colour), command, values, checksum (documented by donandren/ilink_light)."""
    p = [0x55, 0xAA, *data]
    return p + [(0xFF - sum(p)) & 0xFF]


def set_state(strip, color=(255, 255, 255), brightness=100, on=True, effect="static"):
    """Sets colour (r, g, b), brightness 0-100, power and effect ("static" or "rainbow"; rainbow is built in on
    WLED and Magic Home, the others show the colour). strip: Strip or dict."""
    if isinstance(strip, dict):
        strip = Strip(**strip)
    r, g, b = color
    bri = max(0, min(100, int(brightness)))
    p, a = strip.proto, strip.address
    if p == "wled":
        seg = {"col": [[r, g, b]], "fx": 9 if effect == "rainbow" else 0}
        body = json.dumps({"on": on, "bri": round(bri * 2.55), "seg": [seg]}).encode()
        req = urllib.request.Request(f"http://{a}/json/state", data=body, headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=4).close()
    elif p == "magichome":
        if not on:
            _magichome_send(a, [0x71, 0x24, 0x0F]); return
        k = bri / 100
        _magichome_send(a, [0x71, 0x23, 0x0F])
        time.sleep(0.05)
        if effect == "rainbow":  # built-in pattern 0x25: seven-colour cross fade
            _magichome_send(a, [0x61, 0x25, 0x10, 0x0F]); return
        _magichome_send(a, [0x31, round(r * k), round(g * k), round(b * k), 0x00, 0xF0, 0x0F])
    elif p == "govee":
        s = _udp(1)
        try:
            for cmd in ([{"cmd": "turn", "data": {"value": 1 if on else 0}}] +
                        ([{"cmd": "brightness", "data": {"value": max(1, bri)}},
                          {"cmd": "colorwc", "data": {"color": {"r": r, "g": g, "b": b}, "colorTemInKelvin": 0}}]
                         if on else [])):
                s.sendto(json.dumps({"msg": cmd}).encode(), (a, 4003)); time.sleep(0.05)
        finally:
            s.close()
    elif p == "yeelight":
        cmds = [{"id": 1, "method": "set_power", "params": ["on" if on else "off", "smooth", 300]}]
        if on:
            cmds += [{"id": 2, "method": "set_rgb", "params": [(r << 16) | (g << 8) | b, "smooth", 300]},
                     {"id": 3, "method": "set_bright", "params": [max(1, bri), "smooth", 300]}]
        with socket.create_connection((a, 55443), timeout=3) as c:
            for cmd in cmds:
                c.sendall((json.dumps(cmd) + "\r\n").encode()); time.sleep(0.05)
    elif p == "ble_elk":
        pk = [[0x7E, 0x00, 0x04, 0xF0 if on else 0x00, 0x00, 0x01 if on else 0x00, 0xFF, 0x00, 0xEF]]
        if on:
            pk += [[0x7E, 0x00, 0x05, 0x03, r, g, b, 0x00, 0xEF], [0x7E, 0x00, 0x01, bri, 0x00, 0x00, 0x00, 0x00, 0xEF]]
        _ble_write(a, ELK_CHAR, pk)
    elif p in ("ble_triones", "ble_magic"):
        k = bri / 100
        pk = [[0xCC, 0x23 if on else 0x24, 0x33]]
        if on:
            pk.append([0x56, round(r * k), round(g * k), round(b * k), 0x00, 0xF0, 0xAA])
        _ble_write(a, BLE_CHARS[p], pk)
    elif p == "ble_ilink":
        # white has its own LEDs; many of these lamps have no others and go dark when they get a colour
        tone = WHITES.get(effect) or (3 if r == g == b and r else 0)
        top = max(r, g, b)
        if top:         # its colour LEDs are weak: the colour goes out at full strength, only the slider makes it darker
            r, g, b = (round(v * 255 / top) for v in (r, g, b))
        look = _ilink_packet(0x01, 0x08, 0x09, tone) if tone else _ilink_packet(0x03, 0x08, 0x02, r, g, b)
        return _ilink_send(a, on, look, bri)
    elif p in PROTOCOLS and p.startswith("ble_"):
        _ble_write(a, BLE_CHARS.get(p, SERIAL_CHAR), _ble_lamp_packets(strip, (r, g, b), bri, on))
    elif p in PROTOCOLS:
        try:
            _set_wifi_lamp(p, strip, (r, g, b), bri, on)
        except (KeyError, TypeError, AttributeError, ValueError, IndexError, struct.error) as e:
            raise RuntimeError("A lámpa érthetetlen választ adott.") from e
    else:
        raise RuntimeError("Ismeretlen protokoll – add hozzá kézzel egy protokollal.")


def strips_ping(strip):
    """Quick reachability check for WiFi strips (Bluetooth ones are checked when used)."""
    if isinstance(strip, dict):
        strip = Strip(**strip)
    port = {"wled": 80, "magichome": 5577, "yeelight": 55443, "kasa": 9999, "elgato": 9123, "nanoleaf": 16021, "hue": 80,
            "shelly": 80, "tasmota": 80, "twinkly": 80}.get(strip.proto)
    if not port:
        return True
    host = strip.address.split("/")[0]
    if host.count(":") == 1:  # "ip:port" given by hand
        host, port = host.split(":")[0], int(host.split(":")[1])
    try:
        socket.create_connection((host, port), timeout=1.5).close()
        return True
    except OSError:
        return False


# ==============================================================================
# pages3.py
# ==============================================================================
# Pages added in 2.2: WiFi / Bluetooth LED strips, PC case RGB, and combos reaching every device.
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QLineEdit, QSlider, QVBoxLayout


# --------------------------------------------------------------------------- combos -> every device
def combo_look(c):
    """(effect, colour) of a combo for devices that only know simple effects: static / breathing / rainbow / off."""
    m, k = c.get("mouse", {}), c.get("keyboard", {})
    mode = m.get("mode", "static")
    if mode == "off" or (k.get("brightness", 1) == 0 and mode == "off"):
        return "off", "#000000"
    if mode in ("static", "breathing"):
        return mode, m.get("color") or k.get("rgb", "#ffffff")
    return "rainbow", k.get("rgb", "#ffffff")


MODE_NAMES = {"static": ("static", "direct", "custom", "fixed"),
              "breathing": ("breathing", "pulse", "breath"),
              "rainbow": ("rainbow wave", "spectrum cycle", "rainbow", "color cycle", "colour cycle", "cycle", "wave"),
              "off": ("off",)}


def openrgb_mode_for(ctrl, effect):
    names = [m.name.lower() for m in ctrl.modes]
    for want in MODE_NAMES[effect]:
        for i, n in enumerate(names):
            if n == want or (len(want) > 4 and want in n):
                return i
    return None


def combo_targets(win):
    """Devices a combo also sets, besides the keyboard and the mouse: OpenRGB devices and LED strips with
    'Kombók is állítsák' on (default on)."""
    saved = win.cfg["openrgb"].get("devices", {})
    o = [c for c in win.rgb_shown if saved.get(win.rgb.key_of(c), {}).get("in_combos", True)]
    s = [x for x in win.cfg.get("strips", []) if x.get("in_combos", True)]
    return o, s


def apply_combo_everywhere(win, c):
    """Called by MainWindow.apply_combo: the combo's look on every OpenRGB device and LED strip that takes part."""
    effect, color = combo_look(c)
    o, s = combo_targets(win)
    for ctrl in o:
        idx = openrgb_mode_for(ctrl, effect)
        if idx is None and effect == "off":
            cfg = {"mode": openrgb_mode_for(ctrl, "static") or 0, "color": "#000000"}
        elif idx is None:
            cfg = {"mode": openrgb_mode_for(ctrl, "static") or 0, "color": color}
        else:
            cfg = {"mode": idx, "color": color}
        key = win.rgb.key_of(ctrl)
        old = win.cfg["openrgb"].setdefault("devices", {}).get(key, {})
        win.cfg["openrgb"]["devices"][key] = {**cfg, "in_combos": old.get("in_combos", True)}
        win.run(apply_openrgb, ctrl, cfg, coalesce=f"orgb:{key}")
    for x in s:
        x["on"] = effect != "off"
        if effect != "off":
            x["color"] = color
        if not str(x.get("effect")).startswith("white"):      # a lamp set to white may have no colours at all
            x["effect"] = "rainbow" if effect == "rainbow" else "static"
        win.run(apply_strip, x, coalesce=f"strip:{x['dev']['address']}")
    settings_save(win.cfg)
    win.strips.render()
    return len(o) + len(s)


def apply_strip(x):
    return set_state(x["dev"], hex_rgb(x.get("color", "#ffffff")), x.get("brightness", 100), x.get("on", True),
                     x.get("effect", "static"))


# --------------------------------------------------------------------------- LED strips page
class StripCard(QFrame):
    def __init__(self, page, x):
        super().__init__()
        self.page, self.x = page, x
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
        d = Strip(**x["dev"])
        head = QHBoxLayout()
        t = QLabel(d.name); t.setStyleSheet("font-size:16px; font-weight:600;"); head.addWidget(t)
        sub = QLabel(f"{d.kind} · {PROTOCOLS.get(d.proto, d.proto)} · {d.address}"); sub.setObjectName("hint")
        head.addWidget(sub); head.addStretch(1)
        self.on = QCheckBox("Bekapcsolva"); self.on.setChecked(x.get("on", True)); head.addWidget(self.on)
        lay.addLayout(head)

        row = QHBoxLayout()
        self.color = Swatch(x.get("color", "#8b5cff"), 30)
        if strip_has_color(d):
            row.addWidget(QLabel("Szín")); row.addWidget(self.color)
            row.addLayout(palette_row(24, self._pick)); row.addSpacing(16)
        else:
            self.color.setParent(self); self.color.hide()       # a white lamp: only on/off and brightness
        row.addWidget(QLabel("Fényerő"))
        self.bri = QSlider(Qt.Horizontal); self.bri.setRange(1, 100); self.bri.setValue(x.get("brightness", 100))
        row.addWidget(self.bri, 1)
        self.effect = QComboBox(); self.effect.addItem("Állandó szín", "static"); self.effect.addItem("Szivárvány", "rainbow")
        if d.proto == "ble_ilink":
            self.effect.removeItem(1)
            for text, k in (("Hideg fehér", "white_cold"), ("Fehér", "white"), ("Meleg fehér", "white_warm")):
                self.effect.addItem(text, k)
            self.effect.setToolTip("Ha a lámpa színre állítva elalszik, csak fehéren tud világítani: válassz fehéret.")
        self.effect.setCurrentIndex(max(0, self.effect.findData(x.get("effect", "static"))))
        if d.proto not in ("wled", "magichome", "ble_ilink"):
            self.effect.setEnabled(False); self.effect.setToolTip("Ennél a típusnál csak állandó szín állítható.")
        row.addWidget(self.effect)
        lay.addLayout(row)

        b = QHBoxLayout()
        self.combo = QCheckBox("A kombók és a Szinkron is állítsák"); self.combo.setChecked(x.get("in_combos", True))
        self.combo.toggled.connect(self._combo); b.addWidget(self.combo); b.addStretch(1)
        b.addWidget(_btn("Eltávolítás", fn=lambda: page.remove(x)))
        b.addWidget(_btn("Alkalmaz", "primary", self.apply)); lay.addLayout(b)
        self.color.changed.connect(lambda *_: self._picked())

    def _pick(self, c):
        self.color.set_color(c); self._picked()

    def _picked(self):
        if str(self.effect.currentData()).startswith("white"):
            self.effect.setCurrentIndex(0)          # a colour was chosen: it replaces the white tone
        self.apply()

    def _combo(self, on):
        self.x["in_combos"] = on; settings_save(self.page.win.cfg)

    def apply(self):
        self.x.update(on=self.on.isChecked(), color=self.color.color, brightness=self.bri.value(),
                      effect=self.effect.currentData())
        settings_save(self.page.win.cfg)
        x, name = dict(self.x), self.x["dev"]["name"]

        def done(level):
            full = (x["dev"]["proto"] == "ble_ilink" and x["on"] and x["effect"] == "static" and x["brightness"] == 100
                    and (level or 0) >= 250)
            self.page.win.status(f"„{name}” beállítva: a lámpa teljes fényerőt jelez. Ha a szín így is halvány, a lámpa "
                                 "színes LED-jei ennyit tudnak." if full else f"„{name}” beállítva.")
        self.page.win.run(apply_strip, self.x, coalesce=f"strip:{x['dev']['address']}", done=done)


class StripPage(Page):
    def __init__(self, win):
        super().__init__(win, "strip", "LED-szalagok", "WiFi-s és Bluetooth-os szalagok, lámpák – telefonos app nélkül")
        self.found, self.other = [], []
        c, l = card("Keresés")
        l.addWidget(_hint("A Kheta Tool a helyi hálózaton és Bluetooth-on keresi a szalagokat, nem kell hozzá fiók. "
                          "WiFi-n ismeri: WLED, Philips Hue, LIFX, WiZ, TP-Link Kasa, Nanoleaf, Twinkly, Elgato, Shelly, Tasmota, "
                          "Magic Home / Zengge, Govee (az appban kapcsold be a „LAN Control”-t), Yeelight („LAN vezérlés”). "
                          "Bluetooth-on: ELK-BLEDOM / duoCo / Lotus Lantern, Triones / Happy Lighting, iLink, LEDnetWF, Govee, "
                          "SP LED (SP6xxE), SP110E, BJ_LED, LEDDMX, iDeal LED, Playbulb, Hello Fairy. Bluetooth-nál a telefonos "
                          "app ne legyen épp csatlakozva a lámpához."))
        r = QHBoxLayout()
        self.wifi_btn = _btn("WiFi-s szalagok keresése", "primary", self.scan_wifi); r.addWidget(self.wifi_btn)
        self.ble_btn = _btn("Bluetooth-os szalagok keresése", fn=self.scan_ble); r.addWidget(self.ble_btn)
        if not ble_available():
            self.ble_btn.setEnabled(False); self.ble_btn.setToolTip("A Bluetooth-modul hiányzik ebből a változatból.")
        r.addStretch(1); l.addLayout(r)
        self.results = QVBoxLayout(); self.results.setSpacing(8); l.addLayout(self.results)
        self.outer.addWidget(c); self.gear_slot = gear_slot(self.outer)

        ca, la = card("Minden közeli eszköz (szűrés nélkül)")
        la.addWidget(_hint("A fenti keresés csak a felismert szalagokat mutatja. Itt minden Bluetooth-eszköz és minden "
                           "eszköz látszik a WiFi-hálózaton (a tévék, telefonok is) – ha a szalagod olyan telefonos appot "
                           "kér, amit nem ismerünk, itt kiválaszthatod, és kipróbálhatod vele a vezérlést."))
        ra = QHBoxLayout()
        self.allb_btn = _btn("Minden Bluetooth", fn=self.scan_all_ble); ra.addWidget(self.allb_btn)
        self.allw_btn = _btn("Minden WiFi-eszköz", fn=self.scan_all_lan); ra.addWidget(self.allw_btn)
        if not ble_available():
            self.allb_btn.setEnabled(False)
        ra.addWidget(QLabel("Hozzáadás ezzel"))
        self.all_proto = QComboBox(); self.all_proto.addItem("Automatikus felismerés", None)
        for k, v in PROTOCOLS.items():
            self.all_proto.addItem(v, k)
        ra.addWidget(self.all_proto); ra.addStretch(1); la.addLayout(ra)
        self.all_results = QVBoxLayout(); self.all_results.setSpacing(4); la.addLayout(self.all_results)
        self.outer.addWidget(ca)

        c2, l2 = card("Kézi hozzáadás")
        l2.addWidget(_hint("Ha a keresés nem találja (pl. másik hálózatrészen van), add meg a címét: WiFi-nél az IP-címét "
                           "(a routerben vagy az appban látod), Bluetooth-nál a címét (pl. BE:58:00:12:34:56)."))
        r2 = QHBoxLayout()
        self.m_name = QLineEdit(); self.m_name.setPlaceholderText("Név (pl. Asztal alatti szalag)")
        self.m_proto = QComboBox()
        for k, v in PROTOCOLS.items():
            self.m_proto.addItem(v, k)
        self.m_addr = QLineEdit(); self.m_addr.setPlaceholderText("IP-cím vagy Bluetooth-cím"); self.m_addr.setFixedWidth(210)
        r2.addWidget(self.m_name, 1); r2.addWidget(self.m_proto); r2.addWidget(self.m_addr)
        r2.addWidget(_btn("Hozzáadás", fn=self._manual)); l2.addLayout(r2)
        self.outer.addWidget(c2)

        self.list = QVBoxLayout(); self.list.setSpacing(16); self.outer.addLayout(self.list)
        self.outer.addStretch(1)
        self.render()

    # -- scanning
    def scan_wifi(self):
        self.wifi_btn.setEnabled(False); self.wifi_btn.setText("Keresés…")

        def back():
            self.wifi_btn.setEnabled(True); self.wifi_btn.setText("WiFi-s szalagok keresése")

        def done(found):
            back()
            self.found = [f for f in self.found if f.kind != "WiFi"] + found
            self._show_results("WiFi", found)
        self.win.run(discover_wifi, done=done, fail=back)

    def scan_ble(self):
        self.ble_btn.setEnabled(False); self.ble_btn.setText("Keresés… (6 mp)")

        def back():
            self.ble_btn.setEnabled(True); self.ble_btn.setText("Bluetooth-os szalagok keresése")

        def done(res):
            back()
            found, self.other = res
            self.found = [f for f in self.found if f.kind != "Bluetooth"] + found
            self._show_results("Bluetooth", found)
            if self.other:
                self._show_all(found + self.other, "Bluetooth")
        self.win.run(discover_ble, done=done, fail=back)
        self.win.status("Bluetooth-keresés…")

    def scan_all_ble(self):
        self.allb_btn.setEnabled(False); self.allb_btn.setText("Keresés… (8 mp)")

        def back():
            self.allb_btn.setEnabled(True); self.allb_btn.setText("Minden Bluetooth")

        def done(res):
            back()
            found, self.other = res
            self._show_all(found + self.other, "Bluetooth")
        self.win.run(discover_ble, 8.0, done=done, fail=back)

    def scan_all_lan(self):
        self.allw_btn.setEnabled(False); self.allw_btn.setText("Keresés…")

        def back():
            self.allw_btn.setEnabled(True); self.allw_btn.setText("Minden WiFi-eszköz")

        def done(res):
            back()
            self._show_all(res, "WiFi")
        self.win.run(discover_lan, done=done, fail=back)

    def _show_all(self, devs, kind):
        _clear(self.all_results)
        if not devs:
            self.all_results.addWidget(_hint(f"Nem találtam {kind}-eszközt. " + (
                "Be van kapcsolva a Bluetooth?" if kind == "Bluetooth" else "Csatlakozik a gép a hálózathoz?")))
            return
        devs = devs[:80]
        likely = [d for d in devs if d.proto or not getattr(d, "unlikely", False)]
        rest = [d for d in devs if d not in likely]
        self.all_results.addWidget(_hint(f"{len(devs)} {kind}-eszköz található" if likely else
                                         "Egyik közeli eszköz sem tűnik szalagnak. Kapcsold be a szalagot, vidd közelebb a géphez, és keress újra."))
        for d in likely:
            self.all_results.addWidget(self._any_row(d))
        if not rest:
            return
        box = QWidget(); bl = QVBoxLayout(box); bl.setContentsMargins(0, 0, 0, 0); bl.setSpacing(4); box.hide()
        for d in rest:
            bl.addWidget(self._any_row(d))
        b = _btn("")

        def caption():
            glyph_text(b, f"▼  Valószínűleg nem szalag ({len(rest)})" if box.isHidden() else "▲  Elrejtés")
        b.clicked.connect(lambda *_: (box.setVisible(box.isHidden()), caption())); caption()
        self.all_results.addWidget(b, 0, Qt.AlignLeft); self.all_results.addWidget(box)

    def _any_row(self, d):
        w = QWidget(); r = QHBoxLayout(w); r.setContentsMargins(0, 0, 0, 0)
        tag = f"  <span style='color:#4c9ffe'>LED-szalag: {PROTOCOLS.get(d.proto, '')}</span>" if d.proto else ""
        info = " · ".join(tr(x) for x in (getattr(d, "what", ""), d.info, d.address) if x)
        lab = QLabel(f"<b>{tr(d.name)}</b>  <span style='color:#a1a1a6'>{info}</span>{tag}"); lab.setWordWrap(True)
        r.addWidget(lab, 1)
        r.addWidget(_btn("Hozzáadás", "primary" if d.proto else "ghost", lambda: self._add_any(d)))
        return w

    def _add_any(self, d):
        """Adds a device from the full list: with the chosen protocol, or guesses it (automatic)."""
        proto = d.proto or self.all_proto.currentData()
        if proto:
            self.add(Strip(proto, d.address, d.name, d.model if d.proto else "")); return
        self.win.status(f"„{d.name}” vezérlésének felismerése…")
        wifi = d.kind == "WiFi"

        def done(res):
            p, note = (res, "") if wifi else res
            if p:
                self.add(Strip(p, d.address, d.name))
            else:
                self.win.status(note or "Nem ismerem fel a vezérlését – válassz protokollt a „Hozzáadás ezzel” listában.",
                                error=True)
        self.win.run(probe_wifi if wifi else probe_ble, d.address, done=done)

    def _show_results(self, kind, found):
        _clear(self.results)
        known = {x["dev"]["address"] for x in self.win.cfg.get("strips", [])}
        new = [f for f in self.found if f.address not in known]
        if not self.found:
            self.results.addWidget(_hint(f"Nem találtam {kind}-os szalagot. Be van kapcsolva, és ugyanazon a hálózaton / "
                                         "közelben van? Ha a típusát nem ismeri a Kheta Tool, add hozzá kézzel."))
        for f in new:
            self.results.addLayout(self._row(f))
        if self.found and not new:
            self.results.addWidget(_hint("A talált szalagok már mind hozzá vannak adva"))
        if self.other and kind == "Bluetooth":
            self.results.addWidget(_hint(f"Mellette még {len(self.other)} másik Bluetooth-eszköz van a közelben – "
                                         "azokat lent, a „Minden közeli eszköz” kártyán látod, és kézzel is hozzáadhatod."))
        n = len(new)
        self.win.status(f"{n} új szalag található – kattints a „Csatlakozás”-ra." if n else f"{kind}-keresés kész.")

    def _row(self, f):
        r = QHBoxLayout()
        lab = QLabel(f"<b>{f.name}</b>  <span style='color:#a1a1a6'>{f.kind} · {PROTOCOLS[f.proto]} · {f.address}</span>")
        r.addWidget(lab, 1); r.addWidget(_btn("Csatlakozás", "primary", lambda f=f: self.add(f)))
        return r

    def _manual(self):
        addr, name = self.m_addr.text().strip(), self.m_name.text().strip()
        if not addr:
            self.win.status("Add meg a szalag címét.", error=True); return
        proto = self.m_proto.currentData()
        self.add(Strip(proto, addr, name or PROTOCOLS[proto].split(" (")[0]))
        self.m_addr.clear(); self.m_name.clear()

    # -- saved strips
    def add(self, d):
        """Adds the strip and connects to it right away: it lights up in the accent colour when it worked."""
        if needs_join(d):
            self.win.status(f"Csatlakozás: {d.name}…")
            self.win.run(strip_join, d, done=lambda lamps: [self.add(x) for x in lamps])
            return
        lst = self.win.cfg.setdefault("strips", [])
        lst[:] = [x for x in lst if x["dev"]["address"] != d.address]
        x = {"dev": d.to_dict(), "color": "#8b5cff", "brightness": 100, "on": True, "in_combos": True, "effect": "static"}
        white = d.proto == "ble_ilink"           # every model can do white, not all of them colours
        if white:
            x["effect"] = "white"
        lst.append(x); settings_save(self.win.cfg)
        self.render()
        if self.found:
            self._show_results(d.kind, [])
        self.win.status(f"Csatlakozás: {d.name}…")
        self.win.run(apply_strip, x, ok=f"„{d.name}” csatlakoztatva – fehéren kell világítania." if white else
                     f"„{d.name}” csatlakoztatva – lilán kell világítania." if strip_has_color(d) else f"„{d.name}” csatlakoztatva.")

    def remove(self, x):
        self.win.cfg["strips"].remove(x); settings_save(self.win.cfg); self.render()
        if x["dev"]["proto"] == "ble_ilink":
            self.win.run(_ble_links.drop, x["dev"]["address"])

    def render(self):
        _clear(self.list)
        lst = self.win.cfg.get("strips", [])
        for x in lst:
            self.list.addWidget(StripCard(self, x))
        self.set_present("full" if lst else None)

    def apply_saved(self):
        for x in self.win.cfg.get("strips", []):
            self.win.run(apply_strip, x, coalesce=f"strip:{x['dev']['address']}")


# --------------------------------------------------------------------------- PC case RGB (on the RGB page)
class CaseCard(QFrame):
    """What lights this PC's case: motherboard, RGB programs/drivers found, PawnIO, OpenRGB as administrator."""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setObjectName("card")
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(20, 16, 20, 20); self.lay.setSpacing(12)
        t = QLabel("Gépház RGB (alaplap, ventilátorok, memória, videókártya)"); t.setObjectName("cardTitle")
        self.lay.addWidget(t)
        self.body = QVBoxLayout(); self.body.setSpacing(8); self.lay.addLayout(self.body)
        self.body.addWidget(_hint("Felismerés…"))
        from PySide6.QtCore import QTimer
        QTimer.singleShot(300, self.scan)  # after the main window is complete

    def scan(self):
        self.win.run(summary, done=self.show_summary)

    def show_summary(self, s):
        _clear(self.body)
        if s["board"]:
            rgb = f" – gyártói fényrendszer: {s['board_rgb']}" if s["board_rgb"] else ""
            self.body.addWidget(QLabel(f"<b>Alaplap:</b> {s['board']}{rgb}"))
        sw = s["software"]
        if sw:
            for name, running, _inst in sw:
                st = "<span style='color:#e5b454'>fut</span>" if running else "telepítve"
                self.body.addWidget(QLabel(f"<b>Felismert RGB-program:</b> {name} ({st})"))
            if any(r for _n, r, _i in sw):
                self.body.addWidget(_hint("A futó gyári RGB-programok átállíthatják a színeket, amit a Kheta Tool beállít. "
                                          "Ha a Kheta Toollal vezérled a gépházat, zárd be őket (vagy kapcsold ki bennük a "
                                          "világítás vezérlését)."))
        else:
            self.body.addWidget(_hint("Gyári RGB-programot (Armoury Crate, MSI Center, RGB Fusion, iCUE, NZXT CAM…) nem találtam"))
        if IS_LINUX:
            ok = "<span style='color:#4cc38a'>elérhető</span>" if s["pawnio"] else "<span style='color:#f2777a'>nem elérhető</span>"
            self.body.addWidget(QLabel(f"<b>I²C busz</b> (alaplap / memória fényéhez): {ok}"))
            self.body.addWidget(_hint("A ventilátor-, szalag- és videókártya-vezérlőket az OpenRGB magától látja – fent, az "
                                      "eszközlistában jelennek meg. Az alaplapon és a memórián lévő fényhez a Linux i2c-dev "
                                      "modulja és az openrgb udev-szabályai kellenek (a Kheta Tool csomag ezeket "
                                      "beállítja; utána jelentkezz ki és be, majd nyomj Újrafelismerést)."))
            r = QHBoxLayout(); r.addWidget(_btn("⟳  Újrafelismerés", fn=self.scan)); r.addStretch(1)
            self.admin_btn = _btn("", "primary", lambda: None); self.admin_btn.hide()
            self.body.addLayout(r)
            return
        pw = "<span style='color:#4cc38a'>telepítve</span>" if s["pawnio"] else "<span style='color:#f2777a'>nincs telepítve</span>"
        self.body.addWidget(QLabel(f"<b>PawnIO driver</b> (alaplap / memória fényéhez): {pw}"))
        self.body.addWidget(_hint("A ventilátor-, szalag- és videókártya-vezérlőket (Corsair, NZXT, Lian Li, Thermaltake, "
                                  "ASUS/MSI/Gigabyte USB-s vezérlők) az OpenRGB magától látja – fent, az eszközlistában "
                                  "jelennek meg. Az alaplapon és a memórián lévő fényhez az OpenRGB-nek rendszergazdaként "
                                  "kell futnia, és kell hozzá a PawnIO driver."))
        r = QHBoxLayout()
        if not s["pawnio"]:
            r.addWidget(_btn("PawnIO driver oldalának megnyitása",
                             fn=lambda: QDesktopServices.openUrl(QUrl(PAWNIO_PAGE))))
        self.admin_btn = _btn("Indítás", "primary", self.start_admin)
        self.admin_btn.setToolTip("OpenRGB indítása rendszergazdaként")
        self.admin_btn.setEnabled(not admin)
        if admin:
            self.admin_btn.setText("Rendszergazdaként fut")
        r.addWidget(self.admin_btn); r.addWidget(_btn("⟳  Újrafelismerés", fn=self.scan)); r.addStretch(1)
        self.body.addLayout(r)

    def start_admin(self):
        self.admin_btn.setEnabled(False); self.admin_btn.setText("Indítás… (Windows-jóváhagyás)")

        def done(ok):
            self.admin_btn.setText("Rendszergazdaként fut" if ok else "Indítás")
            self.admin_btn.setEnabled(not ok)
            self.win.rgb._update_state()
            if ok:
                self.win.status("OpenRGB rendszergazdaként fut – a gépház eszközei beolvasva.")
                from PySide6.QtCore import QTimer
                QTimer.singleShot(2500, self.win.rgb.refresh)
            elif ok is None:
                self.win.status("Az OpenRGB nem indult el: a Windows engedélykérésére nem jött igen.", error=True)
            else:
                self.win.status("Az OpenRGB nem indult el." if openrgb_installed()
                                else "Az OpenRGB nincs telepítve: futtasd újra a telepítőt.", error=True)
        self.win.run(start_admin, prompt=True, done=done)


# ==============================================================================
# devices/sysinfo_linux.py
# ==============================================================================
# PC information on Linux: hardware facts, GPU load, and every sensor the kernel exposes (hwmon, RAPL).
#
# No extra program is needed (Windows needs LibreHardwareMonitor for the same): temperatures, fans, voltages and power
# come straight from /sys/class/hwmon, /sys/class/powercap and /sys/class/drm. Everything here works without root,
# except what the kernel itself restricts (CPU energy counters are readable by root only - see rapl_enable()).
# The functions replace the Windows ones of the same name in sysinfo.py and return the same structures.
import glob
import json
import os
import platform
import re
import socket
import time


SYS = "/sys"


def _sysinfo_linux_read(path, default=""):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read().strip()
    except OSError:
        return default


def _sysinfo_linux_num(path):
    v = _sysinfo_linux_read(path)
    try:
        return float(v)
    except ValueError:
        return None


# --------------------------------------------------------------------------- static information
_CPU = []


def _cpu_model():
    if not _CPU:
        _CPU.append(_cpus()[0]["name"])
    return _CPU[0]


def _cpus():
    model = ""
    for line in _sysinfo_linux_read("/proc/cpuinfo").splitlines():
        if line.startswith("model name") and not model:
            model = line.split(":", 1)[1].strip()
    if not model:  # ARM boards: lscpu knows the name
        rc, out = plat_run(["lscpu"], timeout=4)
        m = re.search(r"Model name:\s*(.+)", out or "")
        model = m.group(1).strip() if m else platform.processor() or "CPU"
    import psutil
    cores = psutil.cpu_count(logical=False) or psutil.cpu_count() or 1
    base = _sysinfo_linux_num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/base_frequency") or _sysinfo_linux_num(f"{SYS}/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq")
    caches = {}
    for d in glob.glob(f"{SYS}/devices/system/cpu/cpu0/cache/index*"):
        lvl, typ = _sysinfo_linux_read(d + "/level"), _sysinfo_linux_read(d + "/type")
        size = _sysinfo_linux_read(d + "/size")
        m = re.match(r"(\d+)([KM])", size)
        if m and typ in ("Unified", "Data"):
            kb = int(m.group(1)) * (1024 if m.group(2) == "M" else 1)
            caches[lvl] = kb
    maker = "GenuineIntel" if "Intel" in model else "AuthenticAMD" if "AMD" in model else ""
    return [{"name": model, "maker": maker, "cores": cores, "threads": psutil.cpu_count() or cores,
             "base": (base / 1000) if base else None, "socket": "", "l2": (caches.get("2", 0) * cores) or None,
             "l3": caches.get("3")}]


def _dmi(name):
    return _sysinfo_linux_read(f"{SYS}/class/dmi/id/{name}")


def _board():
    date = _dmi("bios_date")
    m = re.match(r"(\d\d)/(\d\d)/(\d{4})", date)
    if m:
        date = f"{m.group(3)}-{m.group(1)}-{m.group(2)}"
    return {"maker": _dmi("board_vendor"), "model": _dmi("board_name"), "version": _dmi("board_version"),
            "bios": _dmi("bios_version"), "bios_maker": _dmi("bios_vendor"), "bios_date": date,
            "pc_maker": _dmi("sys_vendor"), "pc_model": _dmi("product_name")}


def _ram():
    """Memory modules: only `dmidecode` knows them, and it needs root - without it the list stays empty and the page
    shows the total from the live data."""
    rc, out = plat_run(["dmidecode", "-t", "memory"], timeout=6)
    if rc != 0:
        return [], None
    mods, cur, slots = [], None, 0
    for line in out.splitlines():
        s = line.strip()
        if s.startswith("Number Of Devices:"):
            try:
                slots += int(s.split(":")[1])
            except ValueError:
                pass
        if s == "Memory Device":
            cur = {}
            mods.append(cur)
        elif cur is not None and ":" in s:
            k, v = [x.strip() for x in s.split(":", 1)]
            cur[k] = v
    res = []
    for m in mods:
        size = m.get("Size", "")
        mm = re.match(r"(\d+)\s*(MB|GB)", size)
        if not mm:
            continue
        cap = int(mm.group(1)) * (1024 ** 3 if mm.group(2) == "GB" else 1024 ** 2)
        sp = re.match(r"(\d+)", m.get("Configured Memory Speed", "") or m.get("Speed", ""))
        res.append({"slot": m.get("Locator", ""), "size": cap, "speed": int(sp.group(1)) if sp else None,
                    "max_speed": None, "maker": m.get("Manufacturer", ""), "part": m.get("Part Number", ""),
                    "type": m.get("Type", "")})
    return res, slots or None


def _lspci():
    """[(slot, class, name)] of display controllers."""
    rc, out = plat_run(["lspci", "-mm"], timeout=6)
    res = []
    for line in out.splitlines() if rc == 0 else []:
        parts = re.findall(r'"([^"]*)"', line)
        if len(parts) >= 3 and re.search(r"VGA|3D|Display", parts[0]):
            res.append((line.split()[0], parts[0], f"{parts[1]} {parts[2]}".replace("Corporation ", "").replace("Advanced Micro Devices, Inc. ", "AMD ")))
    return res


def _cards():
    """[{card, path, vendor, device_dir}] of DRM render cards (cardN, not connectors)."""
    out = []
    for p in sorted(glob.glob(f"{SYS}/class/drm/card[0-9]*")):
        if "-" in os.path.basename(p):
            continue
        dev = os.path.realpath(p + "/device")
        out.append({"card": os.path.basename(p), "path": p, "dev": dev, "vendor": _sysinfo_linux_read(dev + "/vendor"),
                    "slot": os.path.basename(dev)})
    return out


def _gpus():
    pci = {s.split(":", 1)[-1] if s.count(":") > 1 else s: n for s, _c, n in _lspci()}
    res = []
    cards = _cards()
    for c in cards:
        slot = c["slot"].split(":", 1)[-1]
        name = pci.get(slot) or pci.get(c["slot"]) or ""
        if not name:
            continue
        drv = os.path.basename(os.path.realpath(c["dev"] + "/driver")) if os.path.exists(c["dev"] + "/driver") else ""
        g = {"name": name, "driver": drv, "driver_date": "", "w": None, "h": None, "hz": None, "card": c["card"]}
        # the display modes of the connectors that belong to this card
        for con in sorted(glob.glob(f"{SYS}/class/drm/{c['card']}-*")):
            if _sysinfo_linux_read(con + "/status") == "connected":
                mode = (_sysinfo_linux_read(con + "/modes").splitlines() or [""])[0]
                m = re.match(r"(\d+)x(\d+)", mode)
                if m:
                    g["w"], g["h"] = int(m.group(1)), int(m.group(2))
                    break
        res.append(g)
    if not res:  # no DRM info (container, WSL): lspci only
        res = [{"name": n, "driver": "", "driver_date": "", "w": None, "h": None, "hz": None} for _s, _c, n in _lspci()]
    return res


def _edid_name(raw):
    if len(raw) < 128:
        return ""
    for off in (54, 72, 90, 108):
        blk = raw[off:off + 18]
        if blk[:3] == b"\x00\x00\x00" and blk[3] == 0xFC:
            return blk[5:18].split(b"\n")[0].decode("ascii", "replace").strip()
    return ""


def _monitors():
    res = []
    for con in sorted(glob.glob(f"{SYS}/class/drm/card*-*")):
        if _sysinfo_linux_read(con + "/status") != "connected":
            continue
        try:
            with open(con + "/edid", "rb") as f:
                raw = f.read()
        except OSError:
            raw = b""
        name = _edid_name(raw)
        res.append({"name": name or os.path.basename(con).split("-", 1)[1], "maker": ""})
    return res


def _disks():
    rc, out = plat_run(["lsblk", "-J", "-d", "-b", "-o", "NAME,MODEL,SIZE,ROTA,TRAN,TYPE"], timeout=6)
    res = []
    if rc != 0:
        return res
    try:
        devs = json.loads(out).get("blockdevices", [])
    except ValueError:
        return res
    for d in devs:
        if d.get("type") != "disk" or str(d.get("name", "")).startswith(("loop", "ram", "zram", "sr")):
            continue
        tran = (d.get("tran") or "").lower()
        bus = {"nvme": "NVMe", "sata": "SATA", "usb": "USB", "sas": "SAS", "ata": "ATA"}.get(tran, tran.upper())
        if not bus and str(d.get("name", "")).startswith("nvme"):
            bus = "NVMe"
        rota = str(d.get("rota")).lower() in ("1", "true")
        res.append({"id": d.get("name"), "name": (d.get("model") or d.get("name") or "").strip(), "media": "HDD" if rota else "SSD",
                    "bus": bus, "size": int(d.get("size") or 0), "health": "", "fw": ""})
    return res


def _os():
    pretty = distro()[1]
    ver = ""
    for line in _sysinfo_linux_read("/etc/os-release").splitlines():
        if line.startswith("VERSION_ID="):
            ver = line.split("=", 1)[1].strip('"')
    inst = ""
    rc, out = plat_run(["stat", "-c", "%W", "/"], timeout=3)
    if rc == 0 and out.strip().isdigit() and int(out.strip()) > 0:
        inst = time.strftime("%Y-%m-%d", time.localtime(int(out.strip())))
    return {"name": pretty, "version": platform.release(), "build": ver, "arch": platform.machine(), "installed": inst,
            "computer": socket.gethostname(), "kernel": platform.release()}


def sysinfo_linux_static_info():
    """Hardware facts that do not change while running (call on a worker thread)."""
    import psutil
    ram, slots = _ram()
    d = {"cpu": _cpus(), "board": _board(), "ram": ram, "ram_slots": slots, "gpu": _gpus(), "disks": _disks(),
         "monitors": _monitors(), "os": _os()}
    vram = sysinfo_linux_gpu_vram()
    for g in d["gpu"]:
        g["vram"] = vram.get(g.get("name"))
    d["gpu_real"] = list(d["gpu"])
    d["boot"] = psutil.boot_time()
    return d


# --------------------------------------------------------------------------- GPU (sysfs: amdgpu, i915/xe)
def sysinfo_linux_gpu_vram():
    """{adapter name: dedicated video memory in bytes} - amdgpu exposes it; NVIDIA comes from nvidia-smi."""
    pci = {s: n for s, _c, n in _lspci()}
    res = {}
    for c in _cards():
        total = _sysinfo_linux_num(c["dev"] + "/mem_info_vram_total")
        slot = c["slot"].split(":", 1)[-1]
        name = next((n for s, n in pci.items() if s.endswith(slot) or slot.endswith(s)), None)
        if total and name:
            res[name] = int(total)
    return res


def sysinfo_linux_gpu_counters():
    """Load % and video memory per GPU that exposes it through sysfs (amdgpu). Same shape as the Windows counters."""
    out = []
    for c in _cards():
        busy = _sysinfo_linux_num(c["dev"] + "/gpu_busy_percent")
        used = _sysinfo_linux_num(c["dev"] + "/mem_info_vram_used")
        if busy is None and used is None:
            continue
        out.append({"luid": c["card"], "load": busy or 0.0, "mem_used": used or 0.0})
    return sorted(out, key=lambda g: -g["mem_used"])


def sysinfo_linux_cpu_clock(_base_mhz):
    """Real current clock: the kernel already reports it (no performance counters needed)."""
    import psutil
    f = psutil.cpu_freq()
    return f.current if f else None


# --------------------------------------------------------------------------- sensors (hwmon + RAPL)
_seen = {}  # sensor id -> [min, max] observed while running (hwmon has no min/max history)


def _chip_kind(chip):
    c = chip.lower()
    if c in ("coretemp", "k10temp", "zenpower", "cpu_thermal", "k8temp", "intel_rapl") or c.startswith("cpu"):
        return "cpu"
    if c in ("amdgpu", "radeon", "nouveau", "i915", "xe"):
        return "gpu"
    if c in ("nvme", "drivetemp"):
        return "disk"
    if c.startswith(("spd", "jc42", "ee1004")):
        return "ram"
    return "board"


def _hw_name(chip, kind, hwdir, cpu_model):
    if kind == "cpu":
        return cpu_model
    dev = os.path.realpath(hwdir + "/device")
    if kind == "disk":
        if chip == "nvme":
            m = _sysinfo_linux_read(dev + "/model")
            if m:
                return m
        for b in glob.glob(dev + "/nvme/nvme*") + glob.glob(dev + "/block/*"):
            m = _sysinfo_linux_read(b + "/model") or _sysinfo_linux_read(b + "/device/model")
            if m:
                return m
        return chip
    if kind == "gpu":
        slot = os.path.basename(dev).split(":", 1)[-1]
        for s, _c, n in _lspci():
            if s.endswith(slot):
                return n
    return {"acpitz": "ACPI", "amdgpu": "AMD GPU"}.get(chip, chip)


def _sensor(hw, kind, typ, name, value, unit, text, key, lo=None, hi=None):
    mm = _seen.setdefault(key, [value, value])
    mm[0], mm[1] = min(mm[0], value), max(mm[1], value)
    return {"hw": hw, "kind": kind, "type": typ, "name": name, "value": value, "min": lo if lo is not None else mm[0],
            "max": hi if hi is not None else mm[1], "unit": unit, "text": text}


_RAPL_LAST = {}


def _rapl_power():
    """CPU package power (W) from the Intel / AMD RAPL energy counter; None when unreadable (root only)."""
    for d in sorted(glob.glob(f"{SYS}/class/powercap/*-rapl:[0-9]")):
        if _sysinfo_linux_read(d + "/name").startswith("package"):
            try:
                with open(d + "/energy_uj", "r") as f:
                    e = int(f.read())
            except (OSError, ValueError):
                return None
            now = time.monotonic()
            prev = _RAPL_LAST.get(d)
            _RAPL_LAST[d] = (now, e)
            if prev and now > prev[0] and e >= prev[1]:
                return (e - prev[1]) / 1e6 / (now - prev[0])
            return None
    return None


def rapl_available():
    """(exists, readable) - the counter exists on most Intel and recent AMD CPUs, but only root may read it."""
    files = glob.glob(f"{SYS}/class/powercap/*-rapl:[0-9]/energy_uj")
    return bool(files), bool(files) and all(os.access(f, os.R_OK) for f in files)


def rapl_enable():
    """Lets the current user read the CPU energy counters (asks for the password through polkit; lasts until the next
    restart). The kernel restricts them to root because they can leak side-channel information, so this is opt-in."""
    files = glob.glob(f"{SYS}/class/powercap/*-rapl:*/energy_uj")
    if not files:
        raise RuntimeError("Ez a processzor nem ad energiaszámlálót (RAPL).")
    user = os.environ.get("USER") or os.environ.get("LOGNAME") or str(os.getuid())
    script = "setfacl -m u:{0}:r {1}".format(user, " ".join(f"'{f}'" for f in files))
    rc, _ = plat_run(["pkexec", "sh", "-c", script], timeout=120)
    if rc != 0:
        raise RuntimeError("A jogosultság megadása nem sikerült (megszakítottad, vagy hiányzik a pkexec / setfacl).")
    return rapl_available()[1]


def sysinfo_linux_sensors():
    """[{hw, kind, type, name, value, min, max, unit, text}] - same as the LibreHardwareMonitor reader on Windows."""
    out = []
    cpu_model = _cpu_model()
    for hw in sorted(glob.glob(f"{SYS}/class/hwmon/hwmon*")):
        chip = _sysinfo_linux_read(hw + "/name")
        if not chip or chip in ("acpi_fan", "ucsi_source_psy_USBC000:001"):
            continue
        kind = _chip_kind(chip)
        label = _hw_name(chip, kind, hw, cpu_model)
        base = os.path.basename(hw)
        for f in sorted(glob.glob(hw + "/temp*_input")):
            n = re.search(r"temp(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None or v <= 0 or v > 250000:
                continue
            v /= 1000.0
            nm = _sysinfo_linux_read(f"{hw}/temp{n}_label") or ("Temperature" if n == "1" else f"Temperature #{n}")
            out.append(_sensor(label, kind, "Temperature", nm, v, "°C", f"{v:.1f} °C", f"{base}/t{n}"))
        for f in sorted(glob.glob(hw + "/fan*_input")):
            n = re.search(r"fan(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None:
                continue
            nm = _sysinfo_linux_read(f"{hw}/fan{n}_label") or f"Fan #{n}"
            out.append(_sensor(label, "board" if kind != "gpu" else "gpu", "Fan", nm, v, "RPM", f"{v:.0f} RPM", f"{base}/f{n}"))
        for f in sorted(glob.glob(hw + "/in*_input")):
            n = re.search(r"in(\d+)_input", f).group(1)
            v = _sysinfo_linux_num(f)
            if v is None or kind == "disk":
                continue
            v /= 1000.0
            nm = _sysinfo_linux_read(f"{hw}/in{n}_label") or f"Voltage #{n}"
            out.append(_sensor(label, kind, "Voltage", nm, v, "V", f"{v:.3f} V", f"{base}/v{n}"))
        for pat in ("power*_average", "power*_input"):
            done = set()
            for f in sorted(glob.glob(f"{hw}/{pat}")):
                n = re.search(r"power(\d+)_", f).group(1)
                v = _sysinfo_linux_num(f)
                if v is None or n in done:
                    continue
                done.add(n)
                v /= 1e6
                nm = _sysinfo_linux_read(f"{hw}/power{n}_label") or ("GPU Package" if kind == "gpu" else f"Power #{n}")
                out.append(_sensor(label, kind, "Power", nm, v, "W", f"{v:.1f} W", f"{base}/p{n}"))
    cp = _rapl_power()
    if cp is not None:
        out.append(_sensor(cpu_model, "cpu", "Power", "CPU Package", cp, "W", f"{cp:.1f} W", "rapl"))
    return out


def sensor_sources():
    """Hungarian one-paragraph explanation of what the sensors come from and what is missing (for the page)."""
    exists, readable = rapl_available()
    txt = ("A hőmérsékleteket, ventilátorokat, feszültségeket és a teljesítményt közvetlenül a Linux kernel (hwmon) adja – "
           "nincs szükség külön programra. Ha egy érték hiányzik, a kernelmodulja nincs betöltve (pl. az alaplap "
           "chipjéhez: sudo sensors-detect, lm-sensors csomag).")
    if exists and not readable:
        txt += (" A processzor fogyasztását a kernel csak rendszergazdának engedi olvasni; az alábbi gombbal "
                "megadhatod a jogot magadnak (újraindításig érvényes).")
    return txt, exists and not readable


# ==============================================================================
# devices/sysinfo.py
# ==============================================================================
# Everything about this PC: hardware, live load, temperatures.
#
# Sources (no admin rights needed unless noted):
#   static   one PowerShell/CIM query (CPU, board, BIOS, RAM modules, GPUs, disks, displays, OS)
#   live     psutil (CPU per core, clocks, RAM, disks, network), nvidia-smi (NVIDIA GPU temperature, load, fan, power)
#   sensors  LibreHardwareMonitor (MPL-2.0, optional, downloaded on request, runs as administrator with the PawnIO
#            driver): CPU / motherboard / RAM / disk temperatures, fan speeds, voltages. Its built-in web server is
#            bound to 127.0.0.1 and read as data.json.
import json
import os
import re
import shutil
import subprocess
import time
import urllib.request
import zipfile

import psutil


class CpuLoad:
    """Load of every core in percent since the last call, whichever thread asks. psutil.cpu_percent() remembers its last
    reading per thread, so a measurement that runs in a new thread every time always gets 0."""
    def __init__(self):
        self.last = self._read()

    @staticmethod
    def _read():
        out = []
        for t in psutil.cpu_times(percpu=True):
            total = sum(t) - getattr(t, "guest", 0) - getattr(t, "guest_nice", 0)
            out.append((total, total - t.idle - getattr(t, "iowait", 0)))
        return out

    def cores(self):
        old, self.last = self.last, self._read()
        if len(old) != len(self.last):
            return [0.0] * len(self.last)
        return [min(100.0, max(0.0, (b[1] - a[1]) * 100 / (b[0] - a[0]))) if b[0] > a[0] else 0.0 for a, b in zip(old, self.last)]


_cpu_load = CpuLoad()  # baseline: the first real reading is then already meaningful

sysinfo_NO_WINDOW = 0x08000000 if IS_WIN else 0  # subprocess creationflags (Windows only)

# --------------------------------------------------------------------------- static information
_PS = r"""
$ErrorActionPreference = 'SilentlyContinue'
function Get-C($c, $ns = 'root/cimv2') { @(Get-CimInstance -Namespace $ns -ClassName $c) }
$o = [ordered]@{}
$o.cpu = Get-C Win32_Processor | ForEach-Object { [ordered]@{ name = $_.Name.Trim(); maker = $_.Manufacturer;
  cores = $_.NumberOfCores; threads = $_.NumberOfLogicalProcessors; base = $_.MaxClockSpeed; socket = $_.SocketDesignation;
  l2 = $_.L2CacheSize; l3 = $_.L3CacheSize } }
$b = (Get-C Win32_BaseBoard)[0]; $bi = (Get-C Win32_BIOS)[0]; $cs = (Get-C Win32_ComputerSystem)[0]
$o.board = [ordered]@{ maker = $b.Manufacturer; model = $b.Product; version = $b.Version;
  bios = $bi.SMBIOSBIOSVersion; bios_maker = $bi.Manufacturer;
  bios_date = $(if ($bi.ReleaseDate) { $bi.ReleaseDate.ToString('yyyy-MM-dd') } else { '' });
  pc_maker = $cs.Manufacturer; pc_model = $cs.Model }
$o.ram = Get-C Win32_PhysicalMemory | ForEach-Object { [ordered]@{ slot = $_.DeviceLocator; size = [int64]$_.Capacity;
  speed = $_.ConfiguredClockSpeed; max_speed = $_.Speed; maker = $_.Manufacturer; part = ($_.PartNumber -as [string]).Trim();
  type = $_.SMBIOSMemoryType } }
$o.ram_slots = ((Get-C Win32_PhysicalMemoryArray) | Measure-Object -Property MemoryDevices -Sum).Sum
$o.gpu = Get-C Win32_VideoController | ForEach-Object { [ordered]@{ name = $_.Name; driver = $_.DriverVersion;
  driver_date = $(if ($_.DriverDate) { $_.DriverDate.ToString('yyyy-MM-dd') } else { '' });
  w = $_.CurrentHorizontalResolution; h = $_.CurrentVerticalResolution; hz = $_.CurrentRefreshRate } }
$o.disks = Get-C MSFT_PhysicalDisk 'root/Microsoft/Windows/Storage' | ForEach-Object { [ordered]@{ id = $_.DeviceId;
  name = $_.FriendlyName; media = $_.MediaType; bus = $_.BusType; size = [int64]$_.Size; health = $_.HealthStatus;
  fw = $_.FirmwareVersion } }
$o.monitors = Get-C WmiMonitorID 'root/wmi' | ForEach-Object { [ordered]@{
  name = (($_.UserFriendlyName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ }) -join '');
  maker = (($_.ManufacturerName | Where-Object { $_ -ne 0 } | ForEach-Object { [char]$_ }) -join '') } }
$os = (Get-C Win32_OperatingSystem)[0]
$o.os = [ordered]@{ name = $os.Caption; version = $os.Version; build = $os.BuildNumber; arch = $os.OSArchitecture;
  installed = $(if ($os.InstallDate) { $os.InstallDate.ToString('yyyy-MM-dd') } else { '' }); computer = $os.CSName }
$o | ConvertTo-Json -Depth 4 -Compress
"""

sysinfo_MEDIA = {3: "HDD", 4: "SSD", 5: "SCM", "HDD": "HDD", "SSD": "SSD"}
BUS = {17: "NVMe", 11: "SATA", 7: "USB", 8: "RAID", 10: "SAS", 3: "ATA", 15: "File", "NVMe": "NVMe", "SATA": "SATA", "USB": "USB"}
HEALTH = {0: "Egészséges", 1: "Figyelmeztetés", 2: "Hibás", 5: "Ismeretlen", "Healthy": "Egészséges",
          "Warning": "Figyelmeztetés", "Unhealthy": "Hibás"}
RAM_TYPE = {20: "DDR", 21: "DDR2", 24: "DDR3", 26: "DDR4", 34: "DDR5", 35: "LPDDR5"}


def _list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def sysinfo_static_info():
    """Hardware facts that do not change while running (takes ~1-3 s: call on a worker thread)."""
    try:
        out = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", _PS], capture_output=True,
                             timeout=40, creationflags=sysinfo_NO_WINDOW).stdout
        d = json.loads(out.decode("utf-8", errors="replace") or "{}")
    except (OSError, subprocess.SubprocessError, ValueError):
        d = {}
    for k in ("cpu", "ram", "gpu", "disks", "monitors"):
        d[k] = _list(d.get(k))
    for disk in d["disks"]:
        disk["media"] = sysinfo_MEDIA.get(disk.get("media"), "")
        disk["bus"] = BUS.get(disk.get("bus"), str(disk.get("bus") or ""))
        disk["health"] = HEALTH.get(disk.get("health"), str(disk.get("health") or ""))
    for m in d["ram"]:
        m["type"] = RAM_TYPE.get(m.get("type"), "")
    d.setdefault("board", {}); d.setdefault("os", {})
    vram = sysinfo_gpu_vram()
    for g in d["gpu"]:
        g["vram"] = vram.get(g.get("name"))
    # display adapters that are not real GPUs (remote desktop, virtual displays) are left out of the gauges
    d["gpu_real"] = [g for g in d["gpu"] if not re.search(r"basic display|remote|virtual|parsec|meta|spacedesk|indirect",
                                                          g.get("name", ""), re.I)]
    d["boot"] = psutil.boot_time()
    return d


# --------------------------------------------------------------------------- live values
import ctypes
import functools

_last_io = {}
_slow_facts = {"t": 0.0}


def _swap():
    """(used, total) bytes of the page file. psutil's own reading froze the whole program for ~0.4 s the first time."""
    if not IS_WIN:
        sw = psutil.swap_memory()
        return sw.used, sw.total
    global _swap_perf

    class MS(ctypes.Structure):
        _fields_ = [("len", ctypes.c_ulong), ("load", ctypes.c_ulong)] + \
                   [(k, ctypes.c_ulonglong) for k in ("phys", "aphys", "page", "apage", "virt", "avirt", "ext")]
    m = MS(); m.len = ctypes.sizeof(MS)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
    total = max(0, m.page - m.phys)
    try:
        if _swap_perf is None:
            _swap_perf = _CpuPerf("\\Paging File(_Total)\\% Usage")
        pct = _swap_perf.percent() or 0.0
    except OSError:
        pct = 0.0
    return int(total * pct / 100), total


_swap_perf = None


def _rate(key, value):
    now = time.monotonic()
    prev = _last_io.get(key)
    _last_io[key] = (now, value)
    if not prev or now <= prev[0]:
        return 0.0
    return max(0.0, (value - prev[1]) / (now - prev[0]))


NVSMI_FIELDS = ("name", "temperature.gpu", "utilization.gpu", "utilization.memory", "memory.used", "memory.total",
                "fan.speed", "power.draw", "power.limit", "clocks.gr", "clocks.mem", "driver_version", "pstate")


@functools.lru_cache(maxsize=1)
def _nvsmi_path():
    p = shutil.which("nvidia-smi")
    if p:
        return p
    p = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "nvidia-smi.exe")
    return p if os.path.exists(p) else None


def _sysinfo_num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


class _Nvml:
    """NVIDIA's own library, called directly: the same values as nvidia-smi without starting a program every time."""

    class _Mem(ctypes.Structure):
        _fields_ = [("version", ctypes.c_uint), ("total", ctypes.c_ulonglong), ("reserved", ctypes.c_ulonglong),
                    ("free", ctypes.c_ulonglong), ("used", ctypes.c_ulonglong)]

    class _Util(ctypes.Structure):
        _fields_ = [("gpu", ctypes.c_uint), ("mem", ctypes.c_uint)]

    def __init__(self):
        n = self.n = ctypes.WinDLL(os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32", "nvml.dll")) \
            if IS_WIN else ctypes.CDLL("libnvidia-ml.so.1")
        if n.nvmlInit_v2() != 0:
            raise OSError("nvml")
        cnt = ctypes.c_uint()
        if n.nvmlDeviceGetCount_v2(ctypes.byref(cnt)) != 0:
            raise OSError("nvml count")
        drv = ctypes.create_string_buffer(96); n.nvmlSystemGetDriverVersion(drv, 96)
        self.driver, self.gpus = drv.value.decode("utf-8", "replace"), []
        for i in range(cnt.value):
            h = ctypes.c_void_p()
            if n.nvmlDeviceGetHandleByIndex_v2(i, ctypes.byref(h)) != 0:
                continue
            name = ctypes.create_string_buffer(128); n.nvmlDeviceGetName(h, name, 128)
            self.gpus.append((h, name.value.decode("utf-8", "replace")))

    def _u(self, fn, h, *a, div=1.0):
        v = ctypes.c_uint()
        return v.value / div if getattr(self.n, fn)(h, *a, ctypes.byref(v)) == 0 else None

    def read(self):
        out = []
        for h, name in self.gpus:
            m = self._Mem(); m.version = ctypes.sizeof(self._Mem) | (2 << 24)
            if self.n.nvmlDeviceGetMemoryInfo_v2(h, ctypes.byref(m)) != 0:
                raise OSError("nvml memory")             # driver updated / reset: start again
            ut = self._Util(); ok = self.n.nvmlDeviceGetUtilizationRates(h, ctypes.byref(ut)) == 0
            ps = self._u("nvmlDeviceGetPerformanceState", h)
            out.append({"name": name, "driver": self.driver, "temp": self._u("nvmlDeviceGetTemperature", h, 0),
                        "load": float(ut.gpu) if ok else None, "mem_load": float(ut.mem) if ok else None,
                        "mem_used": m.used / 1048576, "mem_total": m.total / 1048576,
                        "fan": self._u("nvmlDeviceGetFanSpeed", h),
                        "power": self._u("nvmlDeviceGetPowerUsage", h, div=1000.0),
                        "power_limit": self._u("nvmlDeviceGetEnforcedPowerLimit", h, div=1000.0),
                        "clock": self._u("nvmlDeviceGetClockInfo", h, 0),
                        "mem_clock": self._u("nvmlDeviceGetClockInfo", h, 2),
                        "pstate": f"P{ps:.0f}" if ps is not None else "—"})
        return out


_nvml = {"lib": None, "retry": 0.0}


def nvidia():
    """[{...}] one entry per NVIDIA GPU (empty without an NVIDIA driver)."""
    if not _nvsmi_path():
        return []
    if time.monotonic() >= _nvml["retry"]:
        try:
            if _nvml["lib"] is None:
                _nvml["lib"] = _Nvml()
            return _nvml["lib"].read()
        except (OSError, AttributeError):       # old driver without these calls: nvidia-smi below, retry in 5 minutes
            _nvml["lib"], _nvml["retry"] = None, time.monotonic() + 300
    return nvidia_smi()


def nvidia_smi():
    """The same through the nvidia-smi program (slow: only when the library cannot be used)."""
    exe = _nvsmi_path()
    if not exe:
        return []
    try:
        out = subprocess.run([exe, "--query-gpu=" + ",".join(NVSMI_FIELDS), "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, errors="replace", timeout=5, creationflags=sysinfo_NO_WINDOW).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    gpus = []
    for line in out.strip().splitlines():
        v = [x.strip() for x in line.split(",")]
        if len(v) != len(NVSMI_FIELDS):
            continue
        g = dict(zip(("name", "temp", "load", "mem_load", "mem_used", "mem_total", "fan", "power", "power_limit",
                      "clock", "mem_clock", "driver", "pstate"), v))
        for k in ("temp", "load", "mem_load", "mem_used", "mem_total", "fan", "power", "power_limit", "clock", "mem_clock"):
            g[k] = _sysinfo_num(g[k])  # "[N/A]" -> None
        gpus.append(g)
    return gpus


class _PdhValue(ctypes.Structure):
    _fields_ = [("status", ctypes.c_ulong), ("pad", ctypes.c_ulong), ("value", ctypes.c_double)]


class _PdhItem(ctypes.Structure):
    # one type for the whole run: ctypes keeps every type a pointer was made of for ever, so a new one per reading
    # lost 12 KB each time (half a gigabyte a day with the on-screen display on)
    _fields_ = [("name", ctypes.c_wchar_p), ("status", ctypes.c_ulong), ("pad", ctypes.c_ulong), ("value", ctypes.c_double)]


class _CpuPerf:
    """Real current CPU clock: base clock x '% Processor Performance' (Windows performance counter, no admin)."""

    def __init__(self, path="\\Processor Information(_Total)\\% Processor Performance"):
        self.ct = ctypes
        self.pdh = ctypes.WinDLL("pdh")
        self.q, self.c = ctypes.c_void_p(), ctypes.c_void_p()
        if self.pdh.PdhOpenQueryW(None, None, ctypes.byref(self.q)) != 0:
            raise OSError("pdh")
        if self.pdh.PdhAddEnglishCounterW(self.q, path, None, ctypes.byref(self.c)) != 0:
            raise OSError("pdh counter")
        self.pdh.PdhCollectQueryData(self.q)

    def percent(self):
        ct = self.ct
        self.pdh.PdhCollectQueryData(self.q)
        v = _PdhValue()
        if self.pdh.PdhGetFormattedCounterValue(self.c, 0x00000200, None, ct.byref(v)) != 0:  # PDH_FMT_DOUBLE
            return None
        return v.value


class _PdhArray:
    """Wildcard performance counter (e.g. every GPU engine) -> {instance: value}. No admin rights needed."""

    def __init__(self, path):
        import ctypes
        self.ct, self.pdh = ctypes, ctypes.WinDLL("pdh")
        self.q, self.c = ctypes.c_void_p(), ctypes.c_void_p()
        if self.pdh.PdhOpenQueryW(None, None, ctypes.byref(self.q)) != 0 or \
                self.pdh.PdhAddEnglishCounterW(self.q, path, None, ctypes.byref(self.c)) != 0:
            raise OSError("pdh " + path)
        self.pdh.PdhCollectQueryData(self.q)

    def read(self):
        ct, Item = self.ct, _PdhItem
        self.pdh.PdhCollectQueryData(self.q)
        size, count = ct.c_ulong(0), ct.c_ulong(0)
        self.pdh.PdhGetFormattedCounterArrayW(self.c, 0x200, ct.byref(size), ct.byref(count), None)
        if not size.value:
            return {}
        buf = (ct.c_byte * size.value)()
        if self.pdh.PdhGetFormattedCounterArrayW(self.c, 0x200, ct.byref(size), ct.byref(count), buf) != 0:
            return {}
        items = ct.cast(buf, ct.POINTER(Item))
        return {items[i].name: items[i].value for i in range(count.value)}


_gpu_pdh = {}


def sysinfo_gpu_counters():
    """Load % and dedicated memory per GPU adapter (LUID) from Windows' own counters - every vendor (NVIDIA, AMD,
    Intel), like the Task Manager: load = busiest engine type, summed over processes."""
    try:
        if not _gpu_pdh:
            _gpu_pdh["eng"] = _PdhArray("\\GPU Engine(*)\\Utilization Percentage")
            _gpu_pdh["mem"] = _PdhArray("\\GPU Adapter Memory(*)\\Dedicated Usage")
        eng, mem = _gpu_pdh["eng"].read(), _gpu_pdh["mem"].read()
    except OSError:
        return []
    per = {}
    for name, v in eng.items():
        m = re.search(r"luid_(0x[0-9a-fA-F]+_0x[0-9a-fA-F]+)_phys_\d+_eng_(\d+)_engtype_(.*)$", name)
        if m:
            d = per.setdefault(m.group(1), {})
            d[m.group(2)] = d.get(m.group(2), 0.0) + v
    out = []
    for name, v in mem.items():
        m = re.search(r"luid_(0x[0-9a-fA-F]+_0x[0-9a-fA-F]+)", name)
        if m:
            luid = m.group(1)
            out.append({"luid": luid, "load": min(100.0, max(per.get(luid, {"0": 0.0}).values())), "mem_used": v})
    return sorted(out, key=lambda g: -g["mem_used"])


def sysinfo_gpu_vram():
    """{adapter name: dedicated memory in bytes} from the display driver's registry entry (the CIM value stops
    at 4 GB)."""
    import winreg
    res = {}
    base = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base) as k:
            for i in range(winreg.QueryInfoKey(k)[0]):
                sub = winreg.EnumKey(k, i)
                if not sub.isdigit():
                    continue
                try:
                    with winreg.OpenKey(k, sub) as a:
                        name = winreg.QueryValueEx(a, "DriverDesc")[0]
                        try:
                            size = winreg.QueryValueEx(a, "HardwareInformation.qwMemorySize")[0]
                        except OSError:
                            size = winreg.QueryValueEx(a, "HardwareInformation.MemorySize")[0]
                        if isinstance(size, bytes):
                            size = int.from_bytes(size, "little")
                        res[name] = int(size)
                except OSError:
                    pass
    except OSError:
        pass
    return res


_perf = None


def sysinfo_cpu_clock(base_mhz):
    global _perf
    try:
        if _perf is None:
            _perf = _CpuPerf()
        pct = _perf.percent()
    except OSError:
        return None
    return base_mhz * pct / 100 if pct else None


def _volumes():
    vols = []
    for p in psutil.disk_partitions(all=False):
        if "cdrom" in p.opts or not p.fstype:
            continue
        if IS_LINUX and (p.fstype in ("squashfs", "overlay", "tmpfs", "devtmpfs", "fuse.portal", "iso9660")
                              or p.device.startswith("/dev/loop") or p.mountpoint.startswith(("/snap", "/var/lib/docker",
                                                                                              "/run", "/boot/efi"))):
            continue  # snap / loop images and pseudo file systems are not "drives" for the user
        try:
            u = psutil.disk_usage(p.mountpoint)
        except OSError:
            continue
        vols.append({"mount": p.mountpoint, "fs": p.fstype, "total": u.total, "used": u.used, "free": u.free,
                     "percent": u.percent})
    return vols


def _adapters():
    nets = []
    stats = psutil.net_if_stats()
    for name, addrs in psutil.net_if_addrs().items():
        st = stats.get(name)
        if not st or not st.isup or name.lower().startswith(("loopback", "vethernet", "lo", "docker", "veth", "br-",
                                                             "virbr", "tun", "tap")):
            continue
        ip4 = next((a.address for a in addrs if a.family == 2 and not a.address.startswith("169.254")), None)
        if ip4:
            nets.append({"name": name, "ip": ip4, "speed": st.speed if st.speed in (10, 100, 1000, 2500, 5000, 10000, 25000, 40000) else None})
    return nets


def live():
    """Current load, clocks, memory, storage and network (fast: call every 1-2 s on a worker thread)."""
    cores = _cpu_load.cores()
    freq = psutil.cpu_freq()
    vm, (sw_used, sw_total) = psutil.virtual_memory(), _swap()
    dio = psutil.disk_io_counters()
    nio = psutil.net_io_counters()
    now = time.time()
    if now - _slow_facts["t"] > 10 or now < _slow_facts["t"]:      # free space and addresses hardly change: every 10 s
        _slow_facts.update(vols=_volumes(), nets=_adapters(), t=now)
    vols, nets = _slow_facts["vols"], _slow_facts["nets"]
    bat = psutil.sensors_battery() if hasattr(psutil, "sensors_battery") else None
    return {
        "cpu": sum(cores) / len(cores) if cores else 0.0, "cores": cores,
        "freq": (sysinfo_cpu_clock(freq.max) if freq else None) or (freq.current if freq else None),
        "freq_base": freq.max if freq else None,
        "ram_used": vm.total - vm.available, "ram_total": vm.total, "ram_percent": vm.percent,
        "swap_used": sw_used, "swap_total": sw_total,
        "vols": vols,
        "disk_read": _rate("dr", dio.read_bytes) if dio else 0, "disk_write": _rate("dw", dio.write_bytes) if dio else 0,
        "net_down": _rate("nr", nio.bytes_recv), "net_up": _rate("ns", nio.bytes_sent), "nets": nets,
        "procs": len(psutil.pids()), "uptime": time.time() - psutil.boot_time(),
        "battery": {"percent": bat.percent, "plugged": bat.power_plugged} if bat else None,
        "gpus": nvidia(),
        "gpu_win": sysinfo_gpu_counters(),
    }


# --------------------------------------------------------------------------- LibreHardwareMonitor (sensors)
LHM_URL = "https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases/download/v0.9.6/LibreHardwareMonitor.zip"
LHM_SHA256 = "086d9f1b5a99e643edc2cfaaac16051685b551e4c5ac0b32a57c58c0e529c001"
LHM_HOME = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "Kheta Tool", "LibreHardwareMonitor")
LHM_PORT = 8086  # not the default 8085, so a separately used LibreHardwareMonitor is not disturbed
LHM_CONFIG = """<?xml version="1.0" encoding="utf-8"?>
<configuration>
  <appSettings>
    <add key="runWebServerMenuItem" value="true" />
    <add key="listenerIp" value="127.0.0.1" />
    <add key="listenerPort" value="{port}" />
    <add key="authWebServerMenuItem" value="false" />
    <add key="startMinMenuItem" value="true" />
    <add key="minTrayMenuItem" value="true" />
    <add key="minCloseMenuItem" value="true" />
    <add key="celsiusMenuItem" value="true" />
    <add key="cpuMenuItem" value="true" />
    <add key="gpuMenuItem" value="true" />
    <add key="mainboardMenuItem" value="true" />
    <add key="ramMenuItem" value="true" />
    <add key="hddMenuItem" value="true" />
    <add key="fanControllerMenuItem" value="true" />
    <add key="nicMenuItem" value="false" />
    <add key="psuMenuItem" value="true" />
    <add key="batteryMenuItem" value="true" />
    <add key="powerMonitorMenuItem" value="true" />
    <add key="updateIntervalMenuItem" value="3" />
  </appSettings>
</configuration>
"""


def lhm_exe():
    """Kheta Tool's own windowless reader (installer/KhetaSensors.cs); the LibreHardwareMonitor program of setups
    before 2.17 is still used until the setup is run again (an automatic update never asks for administrator rights)."""
    for p in (addon_path("Sensors", "KhetaSensors.exe"),
              addon_path("LibreHardwareMonitor", "LibreHardwareMonitor.exe"),
              os.path.join(LHM_HOME, "LibreHardwareMonitor.exe")):
        if os.path.exists(p):
            return p
    return None


def lhm_own():
    return os.path.basename(lhm_exe() or "") == "KhetaSensors.exe"


def lhm_no_prompt():
    """True when the setup registered the task that starts the sensor reader without a Windows prompt."""
    return exists(SENSORS)


def lhm_write_config():
    """Our settings: web server on 127.0.0.1 only, start minimised to the tray (written before every start)."""
    path = os.path.join(LHM_HOME, "LibreHardwareMonitor.config")
    os.makedirs(LHM_HOME, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LHM_CONFIG.format(port=LHM_PORT))


def lhm_running():
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{LHM_PORT}/data.json", timeout=1.5) as r:
            r.read(16)
        return True
    except OSError:
        return False


def lhm_start(wait=40.0):
    """Starts the sensor reader as administrator (UAC prompt only without the setup's task)."""
    if lhm_running():
        return True
    if not tasks_run(SENSORS):  # no task (setup without admin step): the normal Windows prompt
        exe = os.path.join(LHM_HOME, "LibreHardwareMonitor.exe")
        if os.path.exists(exe) and not lhm_own():
            lhm_write_config()
        else:
            exe = lhm_exe()  # the setup's copy: its config was written by the setup
        if not exe:
            return False
        if _eq_runas(exe, "", wait=False) is None:
            return False
    end = time.monotonic() + wait
    while time.monotonic() < end:
        if lhm_running():
            return True
        time.sleep(0.7)
    return False


_sysinfo_NUM = re.compile(r"-?\d+(?:[.,]\d+)?")

# LibreHardwareMonitor hardware icon -> our group
HW_KIND = {"cpu": "cpu", "mainboard": "board", "chip": "board", "ram": "ram", "hdd": "disk", "nvidia": "gpu",
           "ati": "gpu", "amd": "gpu", "intel": "gpu", "nic": "net", "battery": "battery", "bigng": "board", "psu": "board"}
# LibreHardwareMonitor sensor-group icons (a group of sensors inside a hardware node, never hardware itself)
_GROUP_ICONS = ("temperature", "fan", "load", "clock", "voltage", "power", "control", "level", "factor", "data",
                "throughput", "energy", "current", "frequency", "noise", "humidity", "timing")


def _value(s):
    m = _sysinfo_NUM.search(s or "")
    return float(m.group(0).replace(",", ".")) if m else None


# not readings: "Distance to TjMax" is the headroom before throttling, Warning/Critical are the drive's fixed limits
_NOT_READING = re.compile(r"distance to tjmax|warning temperature|critical temperature|tjmax|thermal limit", re.I)


def _real_reading(name, typ, unit, value):
    if _NOT_READING.search(name or ""):
        return False
    if "°C" in (unit or "") or (typ or "").lower().startswith("temp"):
        return value is not None and value > 0  # 0 °C = the sensor has no reading yet
    return True


def sysinfo_sensors():
    """[{hw, kind, type, name, value, min, max, unit}] from the sensor reader, or None if it is not running."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{LHM_PORT}/data.json", timeout=2) as r:
            root = json.loads(r.read().decode("utf-8", errors="replace"))
    except (OSError, ValueError):
        return None
    out = []

    def walk(node, hw=None, kind=None, typ=None):
        img = (node.get("ImageURL") or "").lower()
        base = os.path.splitext(os.path.basename(img))[0]
        children = node.get("Children") or []
        if node.get("SensorId") or (node.get("Type") and not children and node.get("Value") not in (None, "")):
            val = node.get("Value") or ""
            unit = re.sub(r"^[-\d.,\s]+", "", val).strip()
            if not _real_reading(node.get("Text", ""), node.get("Type") or typ or "", unit, _value(val)):
                return
            out.append({"hw": hw or "", "kind": kind or "other", "type": node.get("Type") or typ or "",
                        "name": node.get("Text", ""), "value": _value(val), "min": _value(node.get("Min")),
                        "max": _value(node.get("Max")), "unit": unit, "text": val})
            return
        if base in _GROUP_ICONS and hw is not None:
            typ = node.get("Text")
        elif base in HW_KIND:
            hw, kind = node.get("Text", hw), HW_KIND[base]
        for ch in children:
            walk(ch, hw, kind, typ)
    walk(root)
    return out


# --------------------------------------------------------------------------- formatting helpers
def human_bytes(n, digits=1):
    if n is None:
        return "—"
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unit == "TB":
            return f"{n:.{digits if unit not in ('B', 'KB') else 0}f} {unit}".replace(".", ",")
        n /= 1024


def human_rate(n):
    return human_bytes(n) + "/s"


def human_uptime(sec):
    sec = int(sec)
    d, h, m = sec // 86400, sec % 86400 // 3600, sec % 3600 // 60
    return (f"{d} nap " if d else "") + f"{h} óra {m} perc"


# --------------------------------------------------------------------------- Linux: the kernel provides it all
if not IS_WIN:
    # hardware facts from /sys, /proc and lsblk; sensors straight from hwmon / RAPL (no LibreHardwareMonitor needed)
    sysinfo_cpu_clock = sysinfo_linux_cpu_clock
    sysinfo_gpu_counters = sysinfo_linux_gpu_counters
    sysinfo_gpu_vram = sysinfo_linux_gpu_vram
    sysinfo_sensors = sysinfo_linux_sensors
    sysinfo_static_info = sysinfo_linux_static_info

    def lhm_exe():
        return None

    def lhm_own():
        return False

    def lhm_running():
        return False

    def lhm_start(wait=0):
        return False

    def lhm_no_prompt():
        return False


# ==============================================================================
# pages4.py
# ==============================================================================
# Page added in 2.3: 'Rendszer' - everything about this PC (hardware, live load, temperatures, fans).
# 2.4: power meter, and every live value can be pinned to the on-screen display (overlay).
import re
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, QThreadPool, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDoubleSpinBox, QFrame, QGridLayout, QHBoxLayout,
                               QLabel, QSlider, QSpinBox, QToolButton, QVBoxLayout, QWidget)


def temp_color(t):
    if t is None:
        return "#85858b"
    return "#4cc38a" if t < 75 else "#e5b454" if t < 88 else "#f2777a"


def load_color(p):
    return "#4cc38a" if p < 85 else "#e5b454" if p < 95 else "#f2777a"


def fmt(v, unit="", digits=0):
    if v is None:
        return "—"
    return f"{v:.{digits}f}".replace(".", ",") + ("%" if unit == "%" else f" {unit}" if unit else "")


OK_COLOR = "#4cc38a"


def quiet(color, neutral="#ededed"):
    """On the pages a normal value stays neutral: only a warning gets a colour."""
    return neutral if color == OK_COLOR else color


class Ring(QWidget):
    """Round gauge: percentage arc, big value in the middle, caption below."""

    def __init__(self, caption, size=128):
        super().__init__()
        self.caption, self.pct, self.big, self.small, self.color = caption, 0.0, "—", "", OK_COLOR
        self.setFixedSize(size, size + 4)

    def set(self, pct, big, small="", color=None):
        self.pct = max(0.0, min(100.0, pct or 0.0)); self.big, self.small = big, small
        self.color = color or load_color(self.pct)
        self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        s = self.width()
        r = QRectF(8, 8, s - 16, s - 16)
        pen = QPen(_QC("#2a2a2c"), 6); pen.setCapStyle(Qt.RoundCap); p.setPen(pen); p.setBrush(Qt.NoBrush)
        p.drawArc(r, 225 * 16, -270 * 16)
        if self.pct > 0:
            pen.setColor(_QC(quiet(self.color, "#c4c4c8"))); p.setPen(pen)
            p.drawArc(r, 225 * 16, int(-270 * 16 * self.pct / 100))
        p.setPen(_QC("#ededed")); f = QFont(self.font()); f.setPointSizeF(24 if s > 180 else 15); f.setWeight(QFont.DemiBold); p.setFont(f)
        p.drawText(QRectF(0, s / 2 - 34, s, 36), Qt.AlignCenter, self.big)
        f.setPointSizeF(9); f.setWeight(QFont.Normal); p.setFont(f); p.setPen(_QC("#a1a1a6"))
        p.drawText(QRectF(0, s / 2 + 4, s, 18), Qt.AlignCenter, self.small)
        p.setPen(_QC("#ededed"))
        p.drawText(QRectF(0, s / 2 + (s / 2 - 8) * 0.707 + 8, s, 18), Qt.AlignCenter, self.caption)      # below the ends of the arc
        p.end()


class Bar(QWidget):
    """Thin horizontal bar."""

    def __init__(self, height=8):
        super().__init__()
        self.pct, self.color = 0.0, "#4cc38a"
        self.setFixedHeight(height); self.setMinimumWidth(60)

    def set(self, pct, color=None):
        self.pct = max(0.0, min(100.0, pct or 0.0)); self.color = color or load_color(self.pct); self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing); p.setPen(Qt.NoPen)
        h = self.height(); r = h / 2
        p.setBrush(_QC("#2a2a2c")); p.drawRoundedRect(QRectF(0, 0, self.width(), h), r, r)
        if self.pct > 0:
            p.setBrush(_QC(quiet(self.color, "#c4c4c8"))); p.drawRoundedRect(QRectF(0, 0, max(h, self.width() * self.pct / 100), h), r, r)
        p.end()


class Pin(QToolButton):
    """Small screen toggle: show this value on the on-screen display (overlay)."""

    def __init__(self, page, mid, parent=None):
        super().__init__(parent)
        self.page, self.mid = page, mid
        self.setCheckable(True); self.setFixedSize(22, 22); self.setCursor(Qt.PointingHandCursor)
        self.setToolTip("Megjelenítés a képernyőn (játék közben is)")
        self.setChecked(mid in page.ov["items"])
        self.toggled.connect(lambda on: page.pin(mid, on))
        page.pins.setdefault(mid, []).append(self)

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        on, hov = self.isChecked(), self.underMouse()
        if on or hov:
            p.setPen(Qt.NoPen); p.setBrush(_QC("#16283d" if on else "#232325")); p.drawRoundedRect(QRectF(0, 0, 22, 22), 6, 6)
        p.setPen(QPen(_QC("#4c9ffe" if on else "#85858b"), 1.4)); p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(QRectF(6, 6.5, 10, 7), 1.2, 1.2)
        p.drawLine(QPointF(11, 13.5), QPointF(11, 15.5)); p.drawLine(QPointF(8.5, 15.8), QPointF(13.5, 15.8))
        p.end()


def rail_ok(name, value):
    """False for a supply rail that cannot be true: the PC would not run with +5V at 6 V. The sensor library does not know
    how this motherboard divides that voltage, so no number is better than a wrong one."""
    m = re.match(r"\+(12|5|3[.,]3)\s?V\b", name)
    want = float(m.group(1).replace(",", ".")) if m else None
    return want is None or abs(value - want) <= want * 0.12


def _kv(grid, row, key, value="", pin=None):
    k = QLabel(key); k.setObjectName("hint"); v = QLabel(value); v.setTextInteractionFlags(Qt.TextSelectableByMouse)
    v.setWordWrap(True); v.setProperty("key", key)
    grid.addWidget(k, row, 0, Qt.AlignTop); grid.addWidget(v, row, 1)
    if pin is not None:
        grid.addWidget(pin, row, 2, Qt.AlignTop)
    return v


def _pages4_plain(t):
    return re.sub(r"<[^>]+>", "", t or "")


def _pages4_grid():
    g = QGridLayout(); g.setHorizontalSpacing(20); g.setVerticalSpacing(8); g.setColumnStretch(1, 1)
    return g


class _pages4_Bridge(QObject):
    progress = Signal(float)


class SystemPage(Page):
    def __init__(self, win):
        super().__init__(win, "system", "Rendszer", "Minden a gépedről: hőmérsékletek, terhelés, alkatrészek")
        self.pill.hide()
        self.static, self.last, self.sens = None, None, None
        self._row_cache = {}
        self.ov = ocfg(win.cfg)
        self.pins, self.metrics, self.mnames = {}, {}, {}
        self.overlay = None
        self.energy_wh, self.energy_s, self.peak_w, self._last_t, self.wall_w = 0.0, 0.0, 0.0, None, None
        self._prev_w = None
        self.pool = QThreadPool(self); self.pool.setMaxThreadCount(1)
        self._busy = False

        # gauges
        top = QFrame(); top.setObjectName("card"); tl = QGridLayout(top); tl.setContentsMargins(20, 16, 20, 16)  # wraps on narrow windows
        self.g_cpu, self.g_gpu, self.g_ram, self.g_disk = Ring("Processzor"), Ring("Videókártya"), Ring("Memória"), Ring("C: meghajtó")
        self.g_ctemp, self.g_gtemp = Ring("CPU hőmérséklet"), Ring("GPU hőmérséklet")
        for gi, (g, mid) in enumerate(((self.g_cpu, "cpu"), (self.g_ctemp, "cpu_temp"), (self.g_gpu, "gpu"),
                                       (self.g_gtemp, "gpu_temp"), (self.g_ram, "ram"), (self.g_disk, "disk"))):
            tl.addWidget(g, 0, gi, Qt.AlignCenter); tl.setColumnStretch(gi, 1)
            Pin(self, mid, g).move(g.width() - 24, 0)
        self.outer.addWidget(top)

        # power meter
        c, l = card("Fogyasztásmérő")
        h = QHBoxLayout(); h.setSpacing(28)
        self.pw_wall_lbl, self.pw_dc_lbl, self.pw_peak_lbl = QLabel("—"), QLabel("—"), QLabel("—")
        for lab, cap, mid in ((self.pw_wall_lbl, "A konnektorból (egész gép)", "pw_wall"),
                              (self.pw_dc_lbl, "Alkatrészek összesen", "pw_dc"), (self.pw_peak_lbl, "Csúcs (mérés óta)", None)):
            box = QVBoxLayout(); box.setSpacing(0)
            top_row = QHBoxLayout(); cl = QLabel(cap); cl.setObjectName("hint"); top_row.addStrut(24); top_row.addWidget(cl)
            cl.setMinimumWidth(min(180, int(cl.fontMetrics().horizontalAdvance(tr(cap)) * 1.12)))
            if mid:
                top_row.addWidget(Pin(self, mid))
            top_row.addStretch(1); box.addLayout(top_row)
            lab.setStyleSheet("font-size: 28px; font-weight: 600; color: #4c9ffe;" if mid == "pw_wall" else "font-size: 28px; font-weight: 600;")
            box.addWidget(lab); h.addLayout(box, 1)
        l.addLayout(h)
        self.pw_box = QVBoxLayout(); self.pw_box.setSpacing(4); l.addLayout(self.pw_box)
        r = QHBoxLayout(); r.setSpacing(12)
        self.pw_energy = QLabel("—"); r.addWidget(self.pw_energy, 1); r.addWidget(Pin(self, "pw_energy")); l.addLayout(r)
        r = QHBoxLayout(); r.setSpacing(12)
        pc = win.cfg.get("power") or {}
        r.addWidget(QLabel("Áram ára"))
        self.price = QDoubleSpinBox(); self.price.setRange(0, 500); self.price.setDecimals(1); self.price.setSuffix(" Ft/kWh")
        self.price.setLocale(QLocale(QLocale.English if LANG == "en" else QLocale.Hungarian))      # 36.0 / 36,0 as in the other texts
        self.price.setValue(float(pc.get("price", 36.0))); self.price.valueChanged.connect(self._power_cfg); r.addWidget(self.price)
        r.addWidget(QLabel("Tápegység hatásfoka"))
        self.eff = QSpinBox(); self.eff.setRange(50, 99); self.eff.setSuffix("%"); self.eff.setValue(int(pc.get("eff", 87)))
        self.eff.valueChanged.connect(self._power_cfg); r.addWidget(self.eff)
        b = _btn("Nullázás", fn=self._reset_energy); r.addStretch(1); r.addWidget(b)
        l.addLayout(r)
        l.addWidget(_hint("A „szenzor” értékeket a gép méri, a „becsült” értékek az adott alkatrész szokásos fogyasztása. "
                          "A konnektorból felvett teljesítmény = alkatrészek ÷ tápegység-hatásfok (80 Plus Bronze ≈ 85%, "
                          "Gold ≈ 90%). A monitor fogyasztása nincs benne. Az energia és a költség addig számolódik, "
                          "amíg a Kheta Tool mér (ez az oldal nyitva van, vagy be van kapcsolva a képernyő-kijelző)."))
        self.outer.addWidget(c)

        # on-screen display
        self._build_overlay_card()
        self.logcard = LogCard(self); self.outer.addWidget(self.logcard)

        # temperatures + fans
        c, l = card("Hőmérsékletek")
        self.temp_box = QVBoxLayout(); self.temp_box.setSpacing(4); l.addLayout(self.temp_box)
        self.temp_more_w = QWidget(); self.temp_more = QVBoxLayout(self.temp_more_w)
        self.temp_more.setContentsMargins(0, 0, 0, 0); self.temp_more.setSpacing(4); self.temp_more_w.setVisible(False)
        self.temp_more_btn = _btn("", fn=self._toggle_temp_more); self._temp_more_n = 0
        l.addWidget(self.temp_more_btn, 0, Qt.AlignLeft); l.addWidget(self.temp_more_w)
        self.lhm_info = _hint(""); l.addWidget(self.lhm_info)
        r = QHBoxLayout(); self.lhm_btn = _btn("", "primary", self._lhm_action); r.addWidget(self.lhm_btn)
        self.lhm_state = QLabel(""); self.lhm_state.setObjectName("pill"); self.lhm_state.hide(); r.addWidget(self.lhm_state); r.setSpacing(16)
        self.lhm_auto = QCheckBox("Bekapcsolás a Kheta Toollal együtt")
        self.lhm_auto.setChecked(bool(win.cfg.get("sensors_auto", False)))
        self.lhm_auto.toggled.connect(self._lhm_auto); r.addWidget(self.lhm_auto); r.addStretch(1)
        l.addLayout(r)
        c2, l2 = card("Ventilátorok és feszültségek")
        self.fan_box = QVBoxLayout(); self.fan_box.setSpacing(4); l2.addLayout(self.fan_box)
        self.fan_more_w = QWidget(); self.fan_more = QVBoxLayout(self.fan_more_w)
        self.fan_more.setContentsMargins(0, 0, 0, 0); self.fan_more.setSpacing(4); self.fan_more_w.setVisible(False)
        self.fan_more_btn = _btn("", fn=self._toggle_fan_more); self._fan_more_n = 0
        l2.addWidget(self.fan_more_btn, 0, Qt.AlignLeft); l2.addWidget(self.fan_more_w)
        self.outer.addWidget(c); self.outer.addWidget(c2)

        # hardware cards (filled when the static info arrives)
        self.cards = QGridLayout(); self.cards.setSpacing(16); self.cards.setColumnStretch(0, 1); self.cards.setColumnStretch(1, 1)
        self.outer.addLayout(self.cards)
        self.v = {}
        self._build_cards()

        b = QHBoxLayout(); b.addStretch(1)
        b.addWidget(_btn("Jelentés másolása a vágólapra", fn=self.copy_report))
        b.addWidget(_btn("⟳  Alkatrészek újraolvasása", fn=self.load_static)); self.outer.addLayout(b)
        self.outer.addStretch(1)

        self.timer = QTimer(self); self.timer.setInterval(2000); self.timer.timeout.connect(self.tick)
        self._update_lhm_state()
        QTimer.singleShot(1500, self.load_static)
        if self.lhm_auto.isChecked() and lhm_exe():
            QTimer.singleShot(2500, self._lhm_start)
        elif not win.cfg.get("sensors_off") and lhm_exe():
            # installed by the setup with its no-prompt task: detailed sensors start by themselves (until turned off)
            QTimer.singleShot(2500, self, lambda: self._job(lhm_no_prompt, self._auto_sensors))
        QTimer.singleShot(0, self._register_hotkey)
        if self.ov.get("enabled") or self.logcard.enabled():
            QTimer.singleShot(1200, self._start_overlay)   # starts the measuring (overlay and / or data log)

    # -- background jobs (own thread: never waits for device jobs)
    def _job(self, fn, done, *a):
        j = Job(fn, *a); j.signals.done.connect(done)
        j.signals.failed.connect(lambda m: (self.win.status(f"Rendszer: {m}", error=True), self._free()))
        self.pool.start(j)

    def _free(self):
        self._busy = False

    def showEvent(self, e):
        super().showEvent(e); self._timer_update()
        QTimer.singleShot(60, self.tick)                 # the page appears first

    def hideEvent(self, e):
        super().hideEvent(e); self._timer_update()

    def _timer_update(self):
        """Measures while this page is open, or all the time while the on-screen display is on."""
        if self._gone:
            return
        from math import gcd
        vis, ov = self.isVisible(), bool(self.ov.get("enabled"))
        lg = getattr(self, "logcard", None) is not None and self.logcard.enabled()
        if not vis and not ov and not lg:
            self.timer.stop(); self._last_t = None
            return
        secs = ([2] if vis else []) + ([int(self.ov.get("interval", 2))] if ov else []) + \
               ([self.logcard.interval_s()] if lg else [])
        iv = 0
        for s in secs:
            iv = gcd(iv, s)               # one tick that lines up with every consumer (e.g. 2 s and 5 s -> 1 s)
        self.timer.setInterval(max(1, iv) * 1000)
        if not self.timer.isActive():
            self.timer.start()

    def load_static(self):
        self._job(sysinfo_static_info, self._got_static)

    def _got_static(self, d):
        self.static = d
        self._fill_static()
        if self.last:
            self._fill_live()

    def tick(self):
        if self._busy or self._gone:
            return
        self._busy = True

        def job():
            return live(), sysinfo_sensors()
        self._job(job, self._got_live)

    def _got_live(self, res):
        self._busy = False
        if self._gone:
            return
        self.last, self.sens = res
        if IS_WIN and bool(self.sens) != self._lhm_on:  # started or stopped outside Kheta Tool too
            self._update_lhm_state()
        self._fill_live()

    # -- values for the on-screen display
    KV_PINS = {"cpu_clock": "CPU órajel", "gpu_vram": "VRAM", "gpu_clock": "GPU órajel", "gpu_fan": "GPU ventilátor",
               "ram_swap": "Lapozófájl", "disk_io": "Lemez", "net_rate": "Hálózat", "uptime": "Bekapcsolva",
               "procs": "Folyamatok", "battery": "Akku"}

    def _kvpin(self, k):
        return Pin(self, k) if k in self.KV_PINS else None

    def _m(self, mid, short, text, color="#ffffff", name=None):
        self.metrics[mid] = (short, text, color)
        self.mnames[mid] = name or short

    def pin(self, mid, on):
        items = [i for i in self.ov["items"] if i != mid]
        if on:
            items.append(mid)
        self.ov["items"] = items
        self._sync_pins(mid, on)
        self._save_ov()
        self._render_ov_list()
        if on and not self.ov.get("enabled"):
            self.ov_on.setChecked(True)  # pinning something means: show it
            hk = self.ov.get("hotkey")
            self.win.status("Képernyő-kijelző bekapcsolva" + (f" – ki/be: {hk}" if hk and hk != "Nincs" else "") + ".")
        else:
            self._push_overlay()

    def _sync_pins(self, mid, on):
        from shiboken6 import isValid
        alive = [b for b in self.pins.get(mid, []) if isValid(b)]
        self.pins[mid] = alive
        for b in alive:
            if b.isChecked() != on:
                b.blockSignals(True); b.setChecked(on); b.blockSignals(False); b.update()

    def _save_ov(self):
        self.win.cfg["overlay"] = dict(self.ov); settings_save(self.win.cfg)

    def _build_overlay_card(self):
        c, l = card("Képernyő-kijelző (játék közben)")
        r = QHBoxLayout(); r.setSpacing(12)
        self.ov_on = QCheckBox("Bekapcsolva"); self.ov_on.setChecked(bool(self.ov.get("enabled")))
        self.ov_on.toggled.connect(lambda on: self._ov_set("enabled", on)); r.addWidget(self.ov_on); r.addSpacing(16)
        self._ovw = {"enabled": self.ov_on}
        r.addWidget(QLabel("Ki/be gyorsbillentyű"))
        self.ov_hk = QComboBox()
        for k in HOTKEYS:
            self.ov_hk.addItem(k, k)
        self.ov_hk.setCurrentIndex(max(0, self.ov_hk.findData(self.ov.get("hotkey"))))
        self.ov_hk.currentIndexChanged.connect(lambda _i: self._ov_set("hotkey", self.ov_hk.currentData())); r.addWidget(self.ov_hk)
        r.addStretch(1); l.addLayout(r)

        r = QHBoxLayout(); r.setSpacing(12)

        def combo(label, items, key):
            r.addWidget(QLabel(label)); cb = QComboBox()
            for data, text in items:
                cb.addItem(text, data)
            cb.setCurrentIndex(max(0, cb.findData(self.ov.get(key))))
            cb.currentIndexChanged.connect(lambda _i: self._ov_set(key, cb.currentData())); r.addWidget(cb)
            self._ovw[key] = cb
            return cb
        combo("Hely", list(CORNERS.items()), "corner")
        screens = QApplication.screens()
        combo("Monitor", [(i, f"{i + 1}." + ((" (main)" if LANG == "en" else " (fő)") if sc == QApplication.primaryScreen() else "") +
                            f" {sc.geometry().width()}×{sc.geometry().height()}") for i, sc in enumerate(screens)], "screen")
        combo("Méret", [(k, v[0]) for k, v in SIZES.items()], "size")
        combo("Frissítés", list(monitor_INTERVALS.items()), "interval")
        r.addStretch(1); l.addLayout(r)

        r = QHBoxLayout(); r.setSpacing(12)
        r.addWidget(QLabel("Háttér"))
        sl = QSlider(Qt.Horizontal); sl.setRange(0, 100); sl.setValue(int(self.ov.get("opacity", 60))); sl.setFixedWidth(160)
        val = QLabel(f"{sl.value()}%"); val.setMinimumWidth(40)
        sl.valueChanged.connect(lambda v: (val.setText(f"{v}%"), self._ov_set("opacity", v)))
        r.addWidget(sl); r.addWidget(val); r.addSpacing(12)
        self._ovw["opacity"], self._ov_val = sl, val
        for key, text in (("labels", "Címkék"), ("colors", "Színes értékek"), ("row", "Egy sorban"), ("locked", "Zárolva (átkattintható)")):
            cb = QCheckBox(text); cb.setChecked(bool(self.ov.get(key)))
            cb.toggled.connect(lambda on, k=key: self._ov_set(k, on)); r.addWidget(cb); self._ovw[key] = cb
        r.addStretch(1); l.addLayout(r)

        t = QLabel("Megjelenített értékek (sorrendben)"); t.setStyleSheet("font-weight: 600;"); t.setContentsMargins(0, 8, 0, 0); l.addWidget(t)
        self.ov_list = QVBoxLayout(); self.ov_list.setSpacing(4); l.addLayout(self.ov_list)
        l.addWidget(_hint("Bármelyik értéket a mellette lévő kis képernyő gombbal teheted ki vagy veheted le – a mérőórákon, a "
                          "fogyasztásmérőben, a hőmérsékleteknél, a ventilátoroknál és a kártyákon is. A kijelző az "
                          "egérrel bárhová húzható, a helyét megjegyzi, és a játék felett marad ablakos vagy keret nélküli "
                          "(borderless) teljes képernyős módban. Kizárólagos teljes képernyős (exclusive fullscreen) "
                          "módban a Windows nem enged más ablakot a játék fölé – ott állítsd a játékot keret nélkülire."
                          if IS_WIN else
                          "A kijelző az egérrel bárhová húzható, a helyét megjegyzi. X11 alatt (és XWaylanden) a játék felett marad; "
                          "tiszta Waylanden a kompozitor dönti el, ezért ott a játékot keret nélküli ablakos módban "
                          "futtasd. A gyorsbillentyű mindkét esetben működik (a bemeneti eszközöket olvassa)."))
        l.addWidget(_hint("Jobb klikk a kijelzőn: zárolás / feloldás és gyors beállítások. Zárolva a bal klikk átmegy rajta, és nem mozdul el."
                          if IS_WIN else
                          "Jobb klikk a kijelzőn: zárolás (átkattinthatóvá tétel) és gyors beállítások. Zárolt állapotban a tálcaikon menüjében "
                          "(jobb klikk) vagy itt lehet feloldani."))
        self.outer.addWidget(c)
        self._ovlist_sig = None
        self._render_ov_list()

    def _render_ov_list(self):
        items = self.ov["items"]
        sig = tuple((m, self.mnames.get(m)) for m in items)
        if sig == self._ovlist_sig:
            return
        self._ovlist_sig = sig
        _clear(self.ov_list)
        if not items:
            self.ov_list.addWidget(_hint("Még nincs kiválasztott érték"))
        for i, mid in enumerate(items):
            r = QHBoxLayout(); r.setSpacing(8)
            name = self.mnames.get(mid) or "(most nem mérhető)"
            r.addWidget(QLabel(f"{i + 1}.  {name}"), 1)
            for txt, tip, fn, en in (("↑", "Feljebb", lambda _=False, i=i: self._move(i, -1), i > 0),
                                     ("↓", "Lejjebb", lambda _=False, i=i: self._move(i, 1), i < len(items) - 1),
                                     ("×", "Levétel a kijelzőről", lambda _=False, m=mid: self.pin(m, False), True)):
                b = _btn(txt); b.setFixedSize(32, 28); b.setStyleSheet("padding: 0px;"); b.setToolTip(tip); b.setAccessibleName(tr(tip))
                b.setEnabled(en); b.clicked.connect(fn); r.addWidget(b)
            self.ov_list.addLayout(r)

    def _move(self, i, d):
        it = self.ov["items"]; j = i + d
        if 0 <= j < len(it):
            it[i], it[j] = it[j], it[i]
            self._save_ov(); self._render_ov_list(); self._push_overlay()

    def _ov_set(self, key, value):
        if self.ov.get(key) == value:
            return
        self.ov[key] = value
        if key in ("corner", "screen"):    # choosing a corner or monitor puts it back there
            self.ov["pos"] = None
        self._save_ov()
        if key == "hotkey":
            self._register_hotkey()
        if key == "enabled":
            self.win.sync_macros()  # keeps running in the tray while the display is on
            if value:
                self._start_overlay()
            elif self.overlay:
                self.overlay.hide()
            self._timer_update()
            return
        if key == "interval":
            self._timer_update()
        self._push_overlay()

    def _sync_ov_widgets(self):
        for key, w in self._ovw.items():
            w.blockSignals(True)
            if isinstance(w, QComboBox):
                w.setCurrentIndex(max(0, w.findData(self.ov.get(key))))
            elif isinstance(w, QSlider):
                w.setValue(int(self.ov.get(key, 60))); self._ov_val.setText(f"{w.value()}%")
            else:
                w.setChecked(bool(self.ov.get(key)))
            w.blockSignals(False)

    def _ov_menu_set(self, key, value):
        """Change coming from the display's right-click menu or the tray menu."""
        self._ov_set(key, value); self._sync_ov_widgets()
        if key == "locked" and value:
            self.win.toast_text("A kijelző zárolva: a bal klikk átmegy rajta. Feloldás: jobb klikk a kijelzőn." if IS_WIN else
                                "A kijelző zárolva: átkattinthatsz rajta. Feloldás: tálcaikon jobb klikk, vagy Rendszer → Képernyő-kijelző.", 5000)

    def _ov_reset_look(self):
        for k in ("size", "opacity", "labels", "colors", "row", "corner"):
            self.ov[k] = OVERLAY_DEFAULTS[k]
        self.ov["pos"] = None; self._save_ov(); self._push_overlay(); self._sync_ov_widgets()

    def _ov_moved(self, pos):
        self.ov["pos"] = pos; self._save_ov()

    def toggle_overlay(self):
        self.ov_on.setChecked(not self.ov_on.isChecked())

    def shutdown(self):
        """This page is being replaced or the program quits: a measurement still running must not bring the display back."""
        self._gone = True
        self.timer.stop()
        if IS_WIN:                                 # free the hotkeys, or the window replacing this one cannot have them
            hwnd = ctypes.c_void_p(int(self.win.winId()))
            for i in (HOTKEY_ID, *MON_HK):
                ctypes.windll.user32.UnregisterHotKey(hwnd, i)
        if self.overlay is not None:
            self.overlay.close(); self.overlay.deleteLater(); self.overlay = None

    _gone = False

    def _start_overlay(self):
        if self._gone:
            return
        self._timer_update(); self._push_overlay(); self.tick()   # also used to start measuring for the data log

    def _push_overlay(self):
        if self._gone or not self.ov.get("enabled"):
            return
        if self.overlay is None:
            self.overlay = Overlay()
            self.overlay.on_moved = self._ov_moved
            self.overlay.on_set, self.overlay.on_reset = self._ov_menu_set, self._ov_reset_look
        self.overlay.configure(self.ov)
        self.overlay.set_rows([self.metrics.get(m, (self.mnames.get(m, "…"), "—", "#85858b")) for m in self.ov["items"]])
        if not self.overlay.isVisible():
            self.overlay.show()

    def _register_hotkey(self):
        name = self.ov.get("hotkey") or "Nincs"
        if not register_hotkey(int(self.win.winId()), name):
            if IS_LINUX and hotkey_error:
                self.win.status("A kijelző gyorsbillentyűje nem működik: " + hotkey_error, error=True)
            else:
                self.win.status(f"A(z) {name} billentyűt már egy másik program használja – válassz másikat a "
                                f"Rendszer → Képernyő-kijelző részben.", error=True)
        elif IS_LINUX and not getattr(self, "_hk_connected", False):
            self._hk_connected = True
            hotkey_signal().connect(self.toggle_overlay)

    # -- power meter
    def _power_cfg(self):
        self.win.cfg["power"] = {"price": self.price.value(), "eff": self.eff.value()}; settings_save(self.win.cfg)
        if self.last:
            self._fill_power(self.last, self.sens or [], count=False)

    def _reset_energy(self):
        self.energy_wh, self.energy_s, self.peak_w, self._prev_w = 0.0, 0.0, 0.0, None
        if self.last:
            self._fill_power(self.last, self.sens or [], count=False)

    def _fill_power(self, x, sens, count=True):
        parts = power_parts(x, sens, self.static)
        dc, wall, complete = power_total(parts, self.eff.value())
        pre = "" if complete else "legalább "
        now = time.monotonic()
        if count:
            if self._last_t is not None:
                dt = min(now - self._last_t, 15.0)
                self.energy_wh += wall * dt / 3600; self.energy_s += dt
            self._last_t = now
            # the peak counts only what two samples in a row confirm: one odd reading never becomes "the peak"
            self.peak_w = max(self.peak_w, min(wall, self._prev_w if self._prev_w is not None else 0.0))
            self._prev_w = wall
        self.wall_w = wall
        self.pw_wall_lbl.setText(f"{pre}{fmt(wall, 'W')}"); self.pw_dc_lbl.setText(f"{pre}{fmt(dc, 'W')}")
        self.pw_peak_lbl.setText(fmt(max(self.peak_w, wall), "W"))      # never below the reading shown next to it
        self._m("pw_wall", "Gép", f"{fmt(wall, 'W')}", "#4c9ffe", "Fogyasztás: egész gép (konnektorból)")
        self._m("pw_dc", "Alkatrészek", f"{fmt(dc, 'W')}", "#4c9ffe", "Fogyasztás: alkatrészek összesen")
        short = {"pw_cpu": "CPU W", "pw_gpu": "GPU W", "pw_ram": "RAM W", "pw_disk": "Lemez W", "pw_fan": "Vent. W",
                 "pw_board": "Alaplap W"}
        items = []
        for prt in parts:
            w = prt["watts"]
            col = "#4c9ffe" if prt["measured"] else "#a1a1a6"
            items.append({"id": prt["id"], "name": f"{prt['name']}", "short": short.get(prt["id"], prt["name"]),
                          "text": fmt(w, "W", 1) if w is not None else "—", "color": col if w is not None else "#85858b",
                          "pct": (w / dc * 100) if (w is not None and dc) else 0, "extra": prt["detail"]})
            self._m(prt["id"], short.get(prt["id"], prt["name"]), fmt(w, "W") if w is not None else "—", col,
                    f"Fogyasztás: {prt['name']}")
        self._rows(self.pw_box, items, "")
        price = self.price.value()
        kwh = self.energy_wh / 1000
        mins = int(self.energy_s // 60)
        dur = f"{mins // 60} ó {mins % 60} p" if mins >= 60 else f"{mins} perc"
        self.pw_energy.setText(f"Mérés óta ({dur}): <b>{fmt(kwh, 'kWh', 3)}</b> · <b>{fmt(kwh * price, 'Ft', 1)}</b> "
                               f"<span style='color:#85858b'>· most óránként {fmt(wall / 1000 * price, 'Ft', 1)}</span>")
        self._m("pw_energy", "Energia", f"{fmt(kwh, 'kWh', 3)} · {fmt(kwh * price, 'Ft', 1)}", "#4c9ffe",
                "Fogyasztás: energia és költség a mérés óta")

    # -- LibreHardwareMonitor
    _lhm_on = None

    def _update_lhm_state(self, running=None):
        running = self._lhm_on = bool(self.sens) if running is None else running
        if IS_LINUX:  # the kernel provides the sensors: no extra program; only the CPU energy counter needs a nudge
            txt, need = sensor_sources()
            self.lhm_info.setText(txt)
            self.lhm_auto.hide()
            self.lhm_btn.setText("CPU-fogyasztás engedélyezése (jelszót kér)"); self.lhm_btn.setVisible(need)
            self.lhm_btn.setEnabled(need)
            return
        self.lhm_state.setVisible(bool(running or not lhm_exe())); self.lhm_btn.setVisible(self.lhm_state.isHidden())
        if running:
            own = lhm_own()
            self.lhm_state.setText("● Fut (beépített mérő)" if own else "● Fut (LibreHardwareMonitor)")
            self.lhm_state.setStyleSheet("color: #4cc38a;")
            self.lhm_info.setText("A CPU, az alaplap, a memória és a lemezek szenzorait a Kheta Tool beépített mérője "
                                  "olvassa (a háttérben, ablak nélkül)." if own else
                                  "A CPU, az alaplap, a memória és a lemezek szenzorait a LibreHardwareMonitor olvassa "
                                  "(a tálcán fut, rendszergazdaként).")
        elif lhm_exe():
            self.lhm_btn.setText("Részletes szenzorok bekapcsolása"); self.lhm_btn.setEnabled(True)
            self.lhm_info.setText("A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a "
                                  "lemezek hőmérsékletéhez és a ventilátorokhoz be kell kapcsolni a részletes "
                                  "szenzorokat (Windows-jóváhagyást kérhet).")
        else:
            self.lhm_state.setText("A részletes szenzorok nincsenek telepítve"); self.lhm_state.setStyleSheet("color: #85858b;")
            self.lhm_info.setText("A videókártya hőmérséklete mindig látszik. A processzor, az alaplap, a memória és a "
                                  "lemezek hőmérsékletéhez és a ventilátorokhoz futtasd újra a telepítőt (Kheta Tool Setup).")

    def _lhm_auto(self, on):
        self.win.cfg["sensors_auto"] = on; self.win.cfg["sensors_off"] = not on; settings_save(self.win.cfg)

    def _auto_sensors(self, no_prompt):
        if no_prompt and not self.lhm_auto.isChecked():
            self.lhm_auto.blockSignals(True); self.lhm_auto.setChecked(True); self.lhm_auto.blockSignals(False)
            self._lhm_start()

    def _lhm_action(self):
        self.lhm_btn.setEnabled(False)
        if IS_LINUX:
            self._job(rapl_enable, lambda ok: (self._update_lhm_state(),
                                                  self.win.status("A processzor fogyasztása olvasható." if ok
                                                                  else "A jogosultság nem sikerült.", error=not ok)))
            return

        self._lhm_start(lhm_start)

    def _lhm_start(self, job=None):
        self.lhm_btn.setText("Indítás… (Windows-jóváhagyás)")

        def done(ok):
            self._update_lhm_state(ok)
            if ok:
                if not self.lhm_auto.isChecked():
                    self.lhm_auto.setChecked(True)
                self.win.status("Részletes szenzorok bekapcsolva.")
            else:
                self.win.status("A részletes szenzorok nem indultak el (a Windows-jóváhagyás elmaradt?).", error=True)
        self._job(job or lhm_start, done)

    # -- cards
    def _card(self, title, r, c, span=1):
        f, l = card(title); l.setAlignment(Qt.AlignTop); g = _pages4_grid(); l.addLayout(g); self.cards.addWidget(f, r, c, 1, span)
        return f, l, g

    def _build_cards(self):
        _f, self.l_cpu, g = self._card("Processzor", 0, 0)
        for k in ("cpu_name", "cpu_cores", "cpu_clock", "cpu_cache", "cpu_socket"):
            self.v[k] = _kv(g, len(self.v), {"cpu_name": "Típus", "cpu_cores": "Magok / szálak", "cpu_clock": "Órajel",
                                             "cpu_cache": "Gyorsítótár", "cpu_socket": "Foglalat"}[k], pin=self._kvpin(k))
        self.core_grid = QGridLayout(); self.core_grid.setHorizontalSpacing(12); self.core_grid.setVerticalSpacing(4)
        self.l_cpu.addLayout(self.core_grid); self.core_bars = []

        _f, _l, g = self._card("Videókártya", 0, 1)
        names = {"gpu_name": "Típus", "gpu_driver": "Driver", "gpu_vram": "Videómemória", "gpu_clock": "Órajel (GPU / memória)",
                 "gpu_power": "Fogyasztás", "gpu_fan": "Ventilátor", "gpu_state": "Energiaállapot", "gpu_disp": "Kijelző"}
        for i, (k, t) in enumerate(names.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))

        _f, self.l_ram, g = self._card("Memória", 1, 0)
        for i, (k, t) in enumerate({"ram_total": "Összesen", "ram_used": "Használt", "ram_swap": "Lapozófájl",
                                    "ram_slots": "Foglalatok"}.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))
        self.ram_mods = QVBoxLayout(); self.ram_mods.setSpacing(4); self.l_ram.addLayout(self.ram_mods)

        _f, _l, g = self._card("Alaplap és BIOS", 1, 1)
        for i, (k, t) in enumerate({"board": "Alaplap", "pc": "Gép", "bios": "BIOS"}.items()):
            self.v[k] = _kv(g, i, t)

        _f, self.l_disk, g = self._card("Tárolók", 2, 0, 2)
        self.v["disk_io"] = _kv(g, 0, "Lemezforgalom", pin=self._kvpin("disk_io"))
        self.disk_box = QVBoxLayout(); self.disk_box.setSpacing(8); self.l_disk.addLayout(self.disk_box)
        self.vol_box = QVBoxLayout(); self.vol_box.setSpacing(8); self.l_disk.addLayout(self.vol_box)
        self._vol_keys = None

        _f, _l, g = self._card(OS_NAME, 3, 0)
        for i, (k, t) in enumerate({"os": "Rendszer", "os_build": "Verzió", "os_inst": "Telepítve", "uptime": "Bekapcsolva",
                                    "procs": "Futó folyamatok", "pcname": "Gép neve", "battery": "Akkumulátor"}.items()):
            self.v[k] = _kv(g, i, t, pin=self._kvpin(k))

        _f, self.l_net, g = self._card("Hálózat és kijelzők", 3, 1)
        self.v["net_rate"] = _kv(g, 0, "Forgalom", pin=self._kvpin("net_rate"))
        self.v["nets"] = _kv(g, 1, "Csatolók")
        self.v["mons"] = _kv(g, 2, "Monitorok")

    def _fill_static(self):
        d = self.static
        if d["cpu"]:
            c = d["cpu"][0]
            self.v["cpu_name"].setText(c.get("name", ""))
            self.v["cpu_cores"].setText(f"{c.get('cores')} mag / {c.get('threads')} szál" + (f" ({len(d['cpu'])} processzor)" if len(d["cpu"]) > 1 else ""))
            l2, l3 = c.get("l2") or 0, c.get("l3") or 0
            self.v["cpu_cache"].setText(f"L2 {l2 // 1024 if l2 >= 1024 else l2} {'MB' if l2 >= 1024 else 'KB'} · L3 {l3 // 1024} MB" if l3 else "—")
            self.v["cpu_socket"].setText(c.get("socket") or "—")
        b = d["board"]
        self.v["board"].setText(f"{b.get('maker', '')} {b.get('model', '')}".strip() or "—")
        self.v["pc"].setText(f"{b.get('pc_maker', '')} {b.get('pc_model', '')}".strip() or "—")
        self.v["bios"].setText(f"{b.get('bios', '')} ({b.get('bios_date', '')}) · {b.get('bios_maker', '')}".strip(" ·"))
        o = d["os"]
        self.v["os"].setText(f"{o.get('name', '')} · {o.get('arch', '')}")
        self.v["os_build"].setText(f"{o.get('version', '')} (build {o.get('build', '')})")
        self.v["os_inst"].setText(o.get("installed") or "—")
        self.v["pcname"].setText(o.get("computer") or "—")
        self.v["ram_total"].setText(human_bytes(sum(m.get("size") or 0 for m in d["ram"])) if d["ram"] else "—")
        self.v["ram_slots"].setText(f"{len(d['ram'])} / {d.get('ram_slots') or '?'} foglalt")
        _clear(self.ram_mods)
        for m in d["ram"]:
            sp = m.get("speed") or m.get("max_speed")
            lab = QLabel(f"<b>{human_bytes(m.get('size'), 0)}</b> {m.get('type', '')} {sp or ''} MT/s · {m.get('maker', '')} "
                         f"{m.get('part', '')} <span style='color:#85858b'>· {m.get('slot', '')}</span>")
            lab.setTextInteractionFlags(Qt.TextSelectableByMouse); self.ram_mods.addWidget(lab)
        _clear(self.disk_box)
        self.disk_temp = {}
        for k in d["disks"]:
            h = k.get("health", "")
            col = "#4cc38a" if h == "Egészséges" else "#e5b454" if h == "Figyelmeztetés" else "#f2777a" if h == "Hibás" else "#a1a1a6"
            lab = QLabel(f"<b>{k.get('name', '')}</b> · {k.get('media', '')} {k.get('bus', '')} · {human_bytes(k.get('size'), 0)} "
                         f"· <span style='color:{col}'>{h}</span>")
            lab.setTextInteractionFlags(Qt.TextSelectableByMouse)
            t = QLabel(""); t.setObjectName("hint")
            r = QHBoxLayout(); r.addWidget(lab, 1); r.addWidget(t); self.disk_box.addLayout(r)
            self.disk_temp[k.get("name", "")] = t
        gp = d["gpu"]
        real = d.get("gpu_real") or gp
        self.v["gpu_vram"].setText(" / ".join(human_bytes(g["vram"], 0) for g in real if g.get("vram")) or "—")
        self.v["gpu_disp"].setText(" · ".join(f"{g['w']}×{g['h']} @ {g['hz']} Hz" for g in gp if g.get("w")) or "—")
        if real and not (self.last and self.last["gpus"]):
            self.v["gpu_name"].setText(" / ".join(g["name"] for g in real))
            self.v["gpu_driver"].setText(" / ".join(f"{g.get('driver', '')} ({g.get('driver_date', '')})" for g in real))
        mons = [f"{m.get('name') or 'Monitor'}" for m in d["monitors"]]
        self.v["mons"].setText(", ".join(mons) or "—")

    def _fill_live(self):
        x, sens = self.last, self.sens or []
        temps = [s for s in sens if s["type"].lower().startswith("temp") and s["value"] is not None]
        # CPU
        cpu_t = next((s["value"] for s in temps if s["kind"] == "cpu" and ("package" in s["name"].lower() or "tctl" in s["name"].lower())),
                     None) or next((s["value"] for s in temps if s["kind"] == "cpu"), None)
        lhm_clock = [s["value"] for s in sens if s["kind"] == "cpu" and s["type"].lower().startswith("clock")
                     and "core" in s["name"].lower() and s["value"]]
        clock = max(lhm_clock) if lhm_clock else x["freq"]
        self.g_cpu.set(x["cpu"], f"{x['cpu']:.0f}%", fmt(clock / 1000 if clock else None, "GHz", 2))
        self.g_ctemp.set(cpu_t or 0, fmt(cpu_t, "°C"), "processzor" if cpu_t else "szenzor kell", temp_color(cpu_t) if cpu_t else "#3f3f43")
        self._m("cpu", "CPU", f"{x['cpu']:.0f}%", load_color(x["cpu"]), "Processzor terhelés")
        self._m("cpu_temp", "CPU hő", fmt(cpu_t, "°C"), temp_color(cpu_t), "Processzor hőmérséklet")
        self._m("cpu_clock", "CPU órajel", fmt(clock / 1000 if clock else None, "GHz", 2), "#ffffff", "Processzor órajel")
        base = x.get("freq_base")
        self.v["cpu_clock"].setText(f"{fmt(clock, 'MHz')} most · alap {fmt(base, 'MHz')}")
        if len(self.core_bars) != len(x["cores"]):
            _clear(self.core_grid); self.core_bars = []
            for i in range(len(x["cores"])):
                lab = QLabel(f"{i}"); lab.setObjectName("hint"); bar = Bar(6)
                self.core_grid.addWidget(lab, i // 2, (i % 2) * 2); self.core_grid.addWidget(bar, i // 2, (i % 2) * 2 + 1)
                self.core_bars.append(bar)
        for bar, v in zip(self.core_bars, x["cores"]):
            bar.set(v)
        # GPU
        g = x["gpus"][0] if x["gpus"] else None
        lhm_gpu_t = next((s["value"] for s in temps if s["kind"] == "gpu"), None)
        if g:
            self.g_gpu.set(g["load"] or 0, fmt(g["load"], "%"), f"{fmt(g['mem_used'] / 1024 if g['mem_used'] else None, 'GB', 1)} VRAM")
            self.g_gtemp.set(g["temp"] or 0, fmt(g["temp"], "°C"), "videókártya", temp_color(g["temp"]))
            others = [r["name"] for r in ((self.static or {}).get("gpu_real") or []) if r["name"] != g["name"]]
            self.v["gpu_name"].setText(g["name"] + (f" (+ {', '.join(others)})" if others else ""))
            self.v["gpu_driver"].setText(f"NVIDIA {g['driver']}")
            self.v["gpu_vram"].setText(f"{fmt(g['mem_used'], 'MB')} / {fmt(g['mem_total'], 'MB')} használt")
            self.v["gpu_clock"].setText(f"{fmt(g['clock'], 'MHz')} / {fmt(g['mem_clock'], 'MHz')}")
            self.v["gpu_power"].setText(f"{fmt(g['power'], 'W', 1)} (korlát {fmt(g['power_limit'], 'W')})")
            self.v["gpu_fan"].setText(f"{fmt(g['fan'], '%')}" + (" (áll – kis terhelésnél normális)" if g["fan"] == 0 else ""))
            self.v["gpu_state"].setText(f"{g['pstate']} (P0 = teljes teljesítmény, P8 = pihen)")
            self._m("gpu", "GPU", fmt(g["load"], "%"), load_color(g["load"] or 0), "Videókártya terhelés")
            self._m("gpu_temp", "GPU hő", fmt(g["temp"], "°C"), temp_color(g["temp"]), "Videókártya hőmérséklet")
            self._m("gpu_vram", "VRAM", fmt(g["mem_used"] / 1024 if g["mem_used"] is not None else None, "GB", 1), "#ffffff",
                    "Videómemória használat")
            self._m("gpu_clock", "GPU órajel", fmt(g["clock"], "MHz"), "#ffffff", "Videókártya órajel")
            self._m("gpu_fan", "GPU vent.", fmt(g["fan"], "%"), "#ededed", "Videókártya ventilátor")
        else:  # AMD / Intel / other: Windows' own GPU counters (+ LibreHardwareMonitor when it runs)
            w = x.get("gpu_win") or []
            main = w[0] if w else None
            real = (self.static or {}).get("gpu_real") or []
            gs = real[0] if real else {}
            gl = main["load"] if main else next((s["value"] for s in sens if s["kind"] == "gpu"
                                                 and s["type"].lower().startswith("load")), None)
            used = main["mem_used"] if main else None
            total = gs.get("vram")
            self.g_gpu.set(gl or 0, fmt(gl, "%"), f"{human_bytes(used)} VRAM" if used else "terhelés")
            self.g_gtemp.set(lhm_gpu_t or 0, fmt(lhm_gpu_t, "°C"), "videókártya" if lhm_gpu_t else "szenzor kell",
                             temp_color(lhm_gpu_t) if lhm_gpu_t else "#3f3f43")
            self.v["gpu_vram"].setText(f"{human_bytes(used)} / {human_bytes(total)} használt" if used is not None and total
                                       else human_bytes(total) if total else "—")
            def lhm(typ, word):
                return next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith(typ)
                             and word in s["name"].lower()), None)
            gc, gm = lhm("clock", "core"), lhm("clock", "memory")
            self.v["gpu_clock"].setText(f"{fmt(gc, 'MHz')} / {fmt(gm, 'MHz')}" if gc else "— (részletes szenzorokkal)")
            gp = next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith("power")), None)
            self.v["gpu_power"].setText(fmt(gp, "W", 1) if gp is not None else "— (részletes szenzorokkal)")
            gf = next((s["value"] for s in sens if s["kind"] == "gpu" and s["type"].lower().startswith("fan")), None)
            self.v["gpu_fan"].setText(fmt(gf, "RPM") if gf is not None else "—")
            self.v["gpu_state"].setText("—")
            self._m("gpu", "GPU", fmt(gl, "%"), load_color(gl or 0), "Videókártya terhelés")
            self._m("gpu_temp", "GPU hő", fmt(lhm_gpu_t, "°C"), temp_color(lhm_gpu_t), "Videókártya hőmérséklet")
            self._m("gpu_vram", "VRAM", human_bytes(used) if used is not None else "—", "#ffffff", "Videómemória használat")
            self._m("gpu_clock", "GPU órajel", fmt(gc, "MHz"), "#ffffff", "Videókártya órajel")
            self._m("gpu_fan", "GPU vent.", fmt(gf, "RPM"), "#ededed", "Videókártya ventilátor")
        # RAM
        self.g_ram.set(x["ram_percent"], human_bytes(x["ram_used"]), f"/ {human_bytes(x['ram_total'])}")
        self.v["ram_used"].setText(f"{human_bytes(x['ram_used'])} · szabad {human_bytes(x['ram_total'] - x['ram_used'])}")
        self.v["ram_swap"].setText(f"{human_bytes(x['swap_used'])} / {human_bytes(x['swap_total'])}")
        used, total = human_bytes(x["ram_used"]), human_bytes(x["ram_total"])
        if used[-2:] == total[-2:]:
            used = used[:-3]                     # "2,1 / 15,5 GB"
        self._m("ram", "RAM", f"{used} / {total}", load_color(x["ram_percent"]), "Memória használat")
        self._m("ram_swap", "Lapozó", human_bytes(x["swap_used"]), "#ffffff", "Lapozófájl")
        # storage
        c = next((v for v in x["vols"] if v["mount"].upper().startswith("C:") or v["mount"] == "/"),
                 x["vols"][0] if x["vols"] else None)
        if c:
            dn = c["mount"][:2] if IS_WIN else c["mount"][:10]  # "C:" / "/" or "/home"
            self.g_disk.caption = f"{dn} meghajtó"
            self.g_disk.set(c["percent"], f"{c['percent']:.0f}%", f"{human_bytes(c['free'], 0)} szabad", load_color(c["percent"]))
            self._m("disk", dn, f"{human_bytes(c['free'], 0)} szabad", load_color(c["percent"]), f"{dn} meghajtó")
        self.v["disk_io"].setText(f"olvasás {human_rate(x['disk_read'])} · írás {human_rate(x['disk_write'])}")
        self._m("disk_io", "Lemez", f"R {human_rate(x['disk_read'])} · W {human_rate(x['disk_write'])}", "#ffffff", "Lemezforgalom")
        keys = [v["mount"] for v in x["vols"]]
        if keys != self._vol_keys:
            self._vol_keys = keys; _clear(self.vol_box); self.vol_rows = []
            for v in x["vols"]:
                r = QHBoxLayout(); lab = QLabel(); lab.setMinimumWidth(300); bar = Bar(8)
                r.addWidget(lab); r.addWidget(bar, 1); self.vol_box.addLayout(r); self.vol_rows.append((lab, bar))
        for (lab, bar), v in zip(self.vol_rows, x["vols"]):
            lab.setText(f"<b>{v['mount']}</b> {v['fs']} · {human_bytes(v['used'])} / {human_bytes(v['total'], 0)} "
                        f"<span style='color:#85858b'>({human_bytes(v['free'], 0)} szabad)</span>")
            bar.set(v["percent"])
        for name, lab in getattr(self, "disk_temp", {}).items():
            t = next((s["value"] for s in temps if s["kind"] == "disk" and (s["hw"] in name or name in s["hw"])), None)
            lab.setText(f"<span style='color:{quiet(temp_color(t))}'>{fmt(t, '°C')}</span>" if t is not None else "")
        # Windows, network
        self.v["uptime"].setText(human_uptime(x["uptime"]))
        self.v["procs"].setText(str(x["procs"]))
        b = x.get("battery")
        self.v["battery"].setText(f"{b['percent']:.0f}% · {'töltőn' if b['plugged'] else 'akkumulátorról'}" if b
                                  else "nincs (asztali gép)")
        self.v["net_rate"].setText(f"↓ {human_rate(x['net_down'])} · ↑ {human_rate(x['net_up'])}")
        self._m("net_rate", "Net", f"↓ {human_rate(x['net_down'])} ↑ {human_rate(x['net_up'])}", "#ffffff", "Hálózati forgalom")
        self._m("uptime", "Bekapcsolva", human_uptime(x["uptime"]), "#ffffff", "Bekapcsolva óta")
        self._m("procs", "Folyamatok", str(x["procs"]), "#ffffff", "Futó folyamatok")
        if b:
            self._m("battery", "Akku", f"{b['percent']:.0f}%", load_color(100 - b["percent"]), "Akkumulátor")
        self.v["nets"].setText("<br>".join(f"{n['name']}: {n['ip']}" + (f" · {n['speed']} Mbit/s" if n["speed"] else "")
                                           for n in x["nets"]) or "—")
        self._fill_sensor_lists(x, temps, sens)
        self._fill_power(x, sens)
        self._render_ov_list()
        if self.ov.get("enabled"):
            self._push_overlay()
        self.logcard.tick(self.metrics, self.mnames)

    def _rows(self, box, items, empty):
        """items: [{id, name, short, text, color, pct or None, extra}]. Rebuilt only when the set of rows changes;
        every row has a pin for the on-screen display."""
        keys = [i["id"] for i in items]
        cache = self._row_cache.setdefault(id(box), {"keys": None, "w": []})
        if keys != cache["keys"]:
            _clear(box); cache["keys"], cache["w"] = keys, []
            from shiboken6 import isValid
            for mid in list(self.pins):  # forget pins of rows that were removed
                self.pins[mid] = [b for b in self.pins[mid] if isValid(b) and b.parent() is not None]
            for it in items:
                line = QHBoxLayout(); line.setSpacing(12); line.setObjectName("keep")      # the pin always stays beside its row
                r = QHBoxLayout(); r.setSpacing(12); line.addLayout(r, 1)
                n = QLabel(it["name"]); n.setMinimumWidth(200); r.addWidget(n)
                if it.get("tip"):
                    n.setToolTip(it["tip"])
                b = None
                if it["pct"] is not None:
                    b = Bar(4); r.addWidget(b, 1)
                else:
                    r.addStretch(1)
                v = QLabel(); v.setMinimumWidth(150); v.setAlignment(Qt.AlignRight | Qt.AlignVCenter); r.addWidget(v, 1)
                line.addWidget(Pin(self, it["id"]))
                box.addLayout(line); cache["w"].append((n, b, v))
            if not items and empty:
                box.addWidget(_hint(empty))
        for it, (n, b, v) in zip(items, cache["w"]):
            if b is not None:
                b.set(it["pct"], it["color"])
            v.setText(f"<b style='color:{quiet(it['color'])}'>{it['text']}</b>" +
                      (f" <span style='color:#85858b'>{it['extra']}</span>" if it.get("extra") else ""))
            if it["id"] not in self.metrics or it["id"].startswith(("t:", "f:", "v:")):
                self._m(it["id"], it["short"], it["text"], it["color"], it["name"])

    @staticmethod
    def _short(kind, hw, name):
        if kind == "cpu":
            return name if name.lower().startswith("cpu") else f"CPU {name}"
        if kind == "gpu":
            return name if name.lower().startswith("gpu") else f"GPU {name}"
        if kind == "disk":
            return f"{(hw.split() or ['Lemez'])[0]} {name.replace('Temperature', '').strip() or 'hő'}".strip()
        return name

    def _toggle_temp_more(self):
        self.temp_more_w.setVisible(not self.temp_more_w.isVisible()); self._temp_more_label()

    def _toggle_fan_more(self):
        self.fan_more_w.setVisible(not self.fan_more_w.isVisible()); self._fan_more_label()

    @staticmethod
    def _caption(b, text):
        if b.property("kheta_src") != text:
            b.setProperty("kheta_src", text); glyph_text(b, text)

    def _fan_more_label(self):
        n = self._fan_more_n
        self.fan_more_btn.setVisible(n > 0)
        self._caption(self.fan_more_btn, "▲  Részletek elrejtése" if self.fan_more_w.isVisible()
                      else f"▼  Álló ventilátorok és feszültségek mutatása ({n})")

    @staticmethod
    def _fan_name(name):
        m = re.match(r"(.*?)(?:system )?fan\s*#?(\d+)?$", name.strip(), re.I)
        low = name.lower()
        if "cpu fan" in low: return "Ventilátor – processzor"
        if "pump" in low: return "Ventilátor – vízpumpa"
        if m and "fan" in low:
            return f"Ventilátor – {'gépház' if 'system' in low else 'egyéb'} {m.group(2) or ''}".strip()
        return name

    def _temp_more_label(self):
        n = self._temp_more_n
        self.temp_more_btn.setVisible(n > 0)
        self._caption(self.temp_more_btn, "▲  Részletek elrejtése" if self.temp_more_w.isVisible()
                      else f"▼  További szenzorok mutatása ({n}): CPU-magok, alaplap, lemezek…")

    @staticmethod
    def _disk_kind(hw):
        u = hw.upper()
        if re.match(r"ST\d|WDC|WD\d|HDD|TOSHIBA|HGST|MQ|DT0", u):
            return "HDD"
        if any(k in u for k in ("SSD", "NVME", "M.2", "SNV", "WDS", "SAMSUNG", "CRUCIAL", "KINGSTON", "SA400", "MZ-")):
            return "SSD"
        return "Lemez"

    @classmethod
    def _friendly(cls, kind, hw, name):
        """(readable name, is it a main value?) – the full sensor name stays in the tooltip."""
        n, low = name, name.lower()
        if kind == "cpu":
            m = re.search(r"core #?(\d+)", low)
            if "package" in low or "tctl" in low:
                return "Processzor (CPU)", True
            if "max" in low:
                return "CPU – legmelegebb mag", False
            if "average" in low:
                return "CPU – átlag", False
            if m:
                return f"CPU – {m.group(1)}. mag", False
            return f"CPU – {n}", False
        if kind == "gpu":
            if "hot spot" in low:
                return "Videókártya (GPU) – hotspot", True
            if "memory" in low:
                return "Videókártya (GPU) – memória", False
            return "Videókártya (GPU)", True
        if kind == "disk":
            model = re.sub(r"\s+", " ", hw).strip()
            first = "composite" in low or low.strip() in ("temperature", "temperature 1", "assembly")
            return f"{cls._disk_kind(hw)} · {model}" + ("" if first else f" ({n.replace('Temperature', 'szenzor').strip()})"), first
        if kind == "board":
            names = {"cpu": "Alaplap – CPU-hőmérséklet", "system": "Alaplap", "vrm mos": "Alaplap – tápellátás (VRM)",
                     "pch": "Alaplap – lapkakészlet (PCH)", "cpu socket": "Alaplap – CPU-foglalat",
                     "m2 #1": "Alaplap – M.2 foglalat"}
            return names.get(low, f"Alaplap – {n}"), low in ("system", "vrm mos", "cpu")
        return f"{hw} · {n}", False

    def _fill_sensor_lists(self, x, temps, sens):
        t_items, more = [], []
        for g in x["gpus"]:
            if g["temp"] is not None:
                t_items.append({"id": "t:nv|" + g["name"], "name": f"Videókártya (GPU) – {re.sub('NVIDIA |GeForce |AMD |Radeon ', '', g['name']).strip()}",
                                "tip": g["name"], "short": "GPU",
                                "text": fmt(g["temp"], "°C"), "color": temp_color(g["temp"]), "pct": min(100, g["temp"]),
                                "extra": ""})
        seen = set()
        order = {"cpu": 0, "gpu": 1, "board": 2, "ram": 3, "disk": 4}
        for s in sorted(temps, key=lambda s: order.get(s["kind"], 5)):
            if s["kind"] == "gpu" and x["gpus"] and "hot spot" not in s["name"].lower() and "memory" not in s["name"].lower():
                continue  # nvidia-smi already shows the GPU core temperature
            key = (s["hw"], s["name"])
            if key in seen:
                continue
            seen.add(key)
            t = s["value"]
            extra = f"max {fmt(s['max'])}" if s["max"] else ""
            label, main = self._friendly(s["kind"], s["hw"], s["name"])
            (t_items if main else more).append({"id": f"t:{s['hw']}|{s['name']}", "name": label, "tip": f"{s['hw']} · {s['name']}",
                            "short": self._short(s["kind"], s["hw"], s["name"]), "text": fmt(t, "°C"),
                            "color": temp_color(t), "pct": max(0, min(100, t)), "extra": extra})
        self._rows(self.temp_box, t_items, "Nincs olvasható hőmérséklet-szenzor.")
        self._rows(self.temp_more, more, "")
        self._temp_more_n = len(more); self._temp_more_label()

        f_items, f_more = [], []
        for s in sens:
            if s["type"].lower().startswith("fan") and s["value"] is not None:
                (f_items if s["value"] > 0 else f_more).append({"id": f"f:{s['hw']}|{s['name']}", "name": self._fan_name(s["name"]),
                                "tip": f"{s['hw']} · {s['name']}", "short": s["name"],
                                "text": fmt(s["value"], "RPM"), "color": "#ededed" if s["value"] > 0 else "#85858b",
                                "pct": min(100, s["value"] / 30), "extra": ""})
        for g in x["gpus"]:
            if g["fan"] is not None:
                f_items.append({"id": "f:nv|" + g["name"], "name": "Ventilátor – videókártya", "tip": g["name"], "short": "GPU vent.",
                                "text": fmt(g["fan"], "%"), "color": "#a1a1a6", "pct": g["fan"], "extra": ""})
        volts = [s for s in sens if s["type"].lower().startswith("volt") and s["kind"] in ("cpu", "board") and s["value"]
                 and rail_ok(s["name"], s["value"])]
        for s in volts[:12]:
            f_more.append({"id": f"v:{s['hw']}|{s['name']}", "name": f"Feszültség – {s['name']}", "tip": f"{s['hw']} · {s['name']}", "short": s["name"],
                            "text": fmt(s["value"], "V", 3), "color": "#ededed", "pct": None, "extra": ""})
        self._rows(self.fan_box, f_items, "A ventilátorok fordulatszámához és a feszültségekhez kapcsold be a részletes "
                                          "szenzorokat (fent, a Hőmérsékletek alatt).")
        self._rows(self.fan_more, f_more, "")
        self._fan_more_n = len(f_more); self._fan_more_label()

    # -- report
    def copy_report(self):
        import re
        lines = ["Kheta Tool – rendszerjelentés", ""]
        for lab in self.v.values():
            lines.append(f"{lab.property('key')}: {lab.text().replace('<br>', '; ')}")
        for title, box in (("Fogyasztás", self.pw_box), ("Hőmérsékletek", self.temp_box), ("További hőmérsékletek", self.temp_more), ("További ventilátorok, feszültségek", self.fan_more),
                           ("Ventilátorok, feszültségek", self.fan_box)):
            lines += ["", title]
            for n, _b, v in self._row_cache.get(id(box), {}).get("w", []):
                lines.append(f"  {n.text()}: {v.text()}")
        text = re.sub(r"<[^>]+>", "", "\n".join(lines))
        QApplication.clipboard().setText(text)
        self.win.status("Rendszerjelentés a vágólapra másolva.")


# ==============================================================================
# pages5.py
# ==============================================================================
# Speedtest page: internet speed (download, upload, ping, jitter, packet loss, ping under load), what the
# connection is good for, the local network picture and a history. Same on Windows and Linux; the measuring code is in
# devices/nettest.py.
import csv
import threading
import time

from PySide6.QtCore import QObject, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (QApplication, QComboBox, QFileDialog, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)


GREEN, YELLOW, RED, DOWN, UP = "#4cc38a", "#e5b454", "#f2777a", "#4c9ffe", "#a1a1a6"
SCALES = (10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000)
LENGTHS = {"Kímélő (legfeljebb 15 MB)": (4, 11_000_000, 4_000_000), "Normál (legfeljebb 40 MB)": (6, 30_000_000, 10_000_000)}
NORMAL = "Normál (legfeljebb 40 MB)"
MAX_HISTORY = 100


def mbit_text(v, unit):
    if v is None:
        return "—"
    if unit == "MB/s":
        v = v / 8
    s = f"{v:.0f}" if v >= 100 else f"{v:.1f}"
    return s.replace(".", ",")


def pct_of(v):
    for sc in SCALES:
        if v <= sc:
            return 100.0 * v / sc
    return 100.0


class _pages5_Bridge(QObject):
    phase = Signal(str)
    sample = Signal(str, float, float)      # kind, seconds, Mbit/s
    done = Signal(dict)
    failed = Signal(str)
    info = Signal(dict)


class Graph(QWidget):
    """Line graph: series = {name: (colour, [(x, y), ...])}; y axis scales to the largest value."""

    def __init__(self, height=130, unit_label=""):
        super().__init__()
        self.series, self.unit = {}, unit_label
        self.setMinimumHeight(height); self.setMinimumWidth(120)

    def set_series(self, series):
        self.series = series; self.update()

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        left, top, bottom = 44, 8, 18
        pts = [pt for _c, data in self.series.values() for pt in data]
        ymax = max([y for _x, y in pts] + [1.0]); xmax = max([x for x, _y in pts] + [1.0])
        for sc in SCALES + (20000,):
            if ymax <= sc:
                ymax = sc; break
        p.setPen(QPen(_QC("#2a2a2c"), 1)); f = QFont(self.font()); f.setPointSizeF(7.5); p.setFont(f)
        for i in range(5):
            y = top + (h - top - bottom) * i / 4
            p.drawLine(QPointF(left, y), QPointF(w - 4, y))
            p.setPen(_QC("#85858b")); p.drawText(QRectF(0, y - 8, left - 6, 16), Qt.AlignRight | Qt.AlignVCenter,
                                                       f"{ymax * (4 - i) / 4:g}".replace(".", ","))
            p.setPen(QPen(_QC("#2a2a2c"), 1))
        for color, data in self.series.values():
            if len(data) < 2:
                continue
            path = QPainterPath()
            for i, (x, y) in enumerate(data):
                px = left + (w - left - 6) * x / xmax; py = top + (h - top - bottom) * (1 - min(y, ymax) / ymax)
                path.moveTo(px, py) if i == 0 else path.lineTo(px, py)
            p.setPen(QPen(_QC(color), 2)); p.setBrush(Qt.NoBrush); p.drawPath(path)
        p.setPen(_QC("#85858b")); p.drawText(QRectF(left, h - 16, w - left, 14), Qt.AlignLeft,
                                                 self.unit)
        p.end()


def _tile(title):
    f = QFrame(); f.setObjectName("tile")
    l = QVBoxLayout(f); l.setContentsMargins(16, 12, 16, 12); l.setSpacing(2)
    t = QLabel(title); t.setObjectName("hint"); l.addWidget(t)
    v = QLabel("—"); v.setStyleSheet("font-size: 24px; font-weight: 600;"); l.addWidget(v)
    s = QLabel(""); s.setObjectName("hint"); s.setWordWrap(True); l.addWidget(s)
    f.value, f.sub = v, s
    f.setMinimumWidth(150)
    return f


def _set_tile(t, text, color="#ffffff", sub=""):
    t.value.setText(text); t.value.setStyleSheet(f"font-size: 24px; font-weight: 600; color: {color};"); t.sub.setText(sub)


def grade_color(g):
    return {"A": GREEN, "B": GREEN, "C": YELLOW, "D": YELLOW, "F": RED}.get(g, "#ffffff")


class SpeedPage(Page):
    def __init__(self, win):
        super().__init__(win, "speed", "Speedtest", "Internetsebesség, ping és a hálózatod minden adata")
        self.pill.hide()
        self.cfg = win.cfg.setdefault("speedtest", {})
        self.unit = self.cfg.get("unit", "Mbit/s")
        self.bridge = _pages5_Bridge()
        self.bridge.phase.connect(self._phase); self.bridge.sample.connect(self._sample)
        self.bridge.done.connect(self._finished); self.bridge.failed.connect(self._failed); self.bridge.info.connect(self._got_info)
        self._stop, self._thread, self.result, self.live = threading.Event(), None, None, {"down": [], "up": []}
        self.net = {}

        # ---- the test
        c, l = card("Internetsebesség mérése")
        top = QHBoxLayout(); top.setSpacing(24)
        self.ring = Ring("Sebesség", 210); self.ring.set(0, "—", self.unit, "#3f3f43"); top.addWidget(self.ring)
        right = QVBoxLayout(); right.setSpacing(12)
        self.phase_lbl = QLabel(no_dot("Készen áll a mérésre.")); self.phase_lbl.setStyleSheet("font-size: 16px; font-weight: 600;")
        self.phase_lbl.setWordWrap(True); right.addWidget(self.phase_lbl)
        self.live_lbl = _hint("Egy kattintás: megméri a letöltést, a feltöltést és a pinget, és elmondja, mire elég a "
                              "kapcsolatod. A mérés a Cloudflare nyilvános mérőszervereit használja, fiók nem kell."); right.addWidget(self.live_lbl)
        self.start_btn = _btn("▶  Mérés indítása", "primary", self.toggle); right.addWidget(self.start_btn, 0, Qt.AlignLeft)
        opt = QHBoxLayout(); opt.setSpacing(8)
        opt.addWidget(QLabel("Mértékegység"))
        self.unit_cb = QComboBox(); self.unit_cb.addItem("Mbit/s (az internetszolgáltatók így adják meg)", "Mbit/s")
        self.unit_cb.addItem("MB/s (ennyi a fájlletöltés sebessége)", "MB/s")
        self.unit_cb.setCurrentIndex(max(0, self.unit_cb.findData(self.unit)))
        self.unit_cb.currentIndexChanged.connect(self._unit_changed); opt.addWidget(self.unit_cb)
        opt.addWidget(QLabel("Mérés"))
        self.len_cb = QComboBox()
        for k in LENGTHS:
            self.len_cb.addItem(k, k)
        self.len_cb.setCurrentIndex(max(0, self.len_cb.findData(NORMAL if self.cfg.get("length") not in LENGTHS else self.cfg["length"])))
        self.len_cb.currentIndexChanged.connect(lambda _i: self._save_cfg()); opt.addWidget(self.len_cb)
        opt.addStretch(1); right.addLayout(opt)
        right.addWidget(_hint("Mobilnetnél vagy korlátos csomagnál válaszd a „Kímélő” mérést. "
                              "Közben ne töltsön semmi más a gépen."))
        right.addStretch(1)
        top.addLayout(right, 1); l.addLayout(top)
        self.graph = Graph(130, "másodperc"); self.graph.hide(); l.addWidget(self.graph)     # shown when a test starts
        self.outer.addWidget(c)

        # ---- numbers
        c, l = card("Eredmények")
        self.res_hint = _hint("A mérés után itt látod az értékeket, és hogy mire elég a kapcsolatod"); l.addWidget(self.res_hint)
        self.res_box = QWidget(); self.res_box.hide(); l.addWidget(self.res_box)
        l = QVBoxLayout(self.res_box); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(12)
        g = QGridLayout(); g.setHorizontalSpacing(12); g.setVerticalSpacing(12)
        self.t_down, self.t_up, self.t_ping = _tile("Letöltés"), _tile("Feltöltés"), _tile("Ping (késés)")
        self.t_jit, self.t_loss, self.t_bloat = _tile("Jitter (ingadozás)"), _tile("Csomagvesztés"), _tile("Ping terhelés alatt (A–F)")
        self.t_dns, self.t_gw, self.t_data = _tile("DNS-keresés"), _tile("Router elérése"), _tile("Elhasznált adat")
        for i, t in enumerate((self.t_down, self.t_up, self.t_ping, self.t_jit, self.t_loss, self.t_bloat,
                               self.t_dns, self.t_gw, self.t_data)):
            g.addWidget(t, i // 3, i % 3); g.setColumnStretch(i % 3, 1)
        l.addLayout(g)
        self.verdict = QLabel(""); self.verdict.setWordWrap(True); self.verdict.setStyleSheet("font-size: 14px; font-weight: 600;")
        l.addWidget(self.verdict)
        r = QHBoxLayout(); r.setSpacing(8)
        r.addWidget(_btn("Eredmény másolása", fn=self.copy_result)); r.addStretch(1); l.addLayout(r)
        self.outer.addWidget(c)

        # ---- what is it good for
        c, l = card("Mire elég a kapcsolatod?")
        self.uses = QVBoxLayout(); self.uses.setSpacing(8); l.addLayout(self.uses)
        self.tips = QVBoxLayout(); self.tips.setSpacing(8); l.addLayout(self.tips)
        self.uses_card = c; c.hide(); self.outer.addWidget(c)

        # ---- the network
        c, l = card("A kapcsolatod adatai")
        self.kv = _pages4_grid(); l.addLayout(self.kv)
        self.v = {}
        for i, key in enumerate(("Hálózat típusa", "Adapter", "Kapcsolati sebesség", "Wi-Fi neve", "Wi-Fi jelerőssége",
                                 "Wi-Fi sáv / szabvány", "Helyi IP-cím", "MAC-cím", "Router (átjáró)", "DNS-kiszolgálók",
                                 "Nyilvános IP-cím", "Internetszolgáltató", "Helyed (a szolgáltató szerint)",
                                 "Mérőszerver", "IPv6")):
            self.v[key] = _kv(self.kv, i, key, "—")
        r = QHBoxLayout(); r.addWidget(_btn("⟳  Hálózati adatok frissítése", fn=self.refresh_net)); r.addStretch(1); l.addLayout(r)
        l.addWidget(_hint("A nyilvános IP-címet és a szolgáltatót a mérőszerver adja vissza; semmi más nem megy ki rólad"))
        self.outer.addWidget(c)

        # ---- history
        c, l = card("Előzmények")
        self.trend = Graph(110, "korábbi mérések (balról jobbra: régebbi → újabb) – kék: letöltés, szürke: feltöltés")
        self.no_hist = _hint("Az első mérés után itt látod, hogyan változik a sebesség"); l.addWidget(self.no_hist)
        l.addWidget(self.trend)
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels([tr(x) for x in ("Mikor", "Letöltés", "Feltöltés", "Ping", "Jitter", "Hálózat")])
        self.table.horizontalHeader().setStretchLastSection(True); self.table.verticalHeader().hide()
        self.table.setEditTriggers(QTableWidget.NoEditTriggers); self.table.setColumnWidth(0, 124)
        for i in range(1, 5):
            self.table.setColumnWidth(i, 80)
        self.table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.table.setSelectionBehavior(QTableWidget.SelectRows); self.table.setShowGrid(False)
        l.addWidget(self.table)
        self.hist_btns = QWidget(); r = QHBoxLayout(self.hist_btns); r.setContentsMargins(0, 0, 0, 0); r.setSpacing(8)
        r.addWidget(_btn("Mentés CSV-fájlba", fn=self.export_csv)); r.addWidget(_btn("Előzmények törlése", fn=self.clear_history))
        r.addStretch(1); l.addWidget(self.hist_btns)
        self.outer.addWidget(c)
        self.outer.addStretch(1)
        self._fill_history()
        self._net_loaded = False

    # ------------------------------------------------------------------ settings
    def _save_cfg(self):
        self.cfg["unit"], self.cfg["length"] = self.unit, self.len_cb.currentData()
        settings_save(self.win.cfg)

    def _unit_changed(self, _i):
        self.unit = self.unit_cb.currentData(); self._save_cfg()
        self.ring.small = self.unit; self.ring.update()
        if self.result:
            self._show_result(self.result, False)
        self._fill_history()

    # ------------------------------------------------------------------ the test
    def toggle(self):
        if self._thread and self._thread.is_alive():
            self._stop.set(); self.start_btn.setEnabled(False); self.phase_lbl.setText("Megállítás…")
            return
        self._stop.clear(); self.live = {"down": [], "up": []}; self.graph.set_series({}); self.graph.show()
        glyph_text(self.start_btn, "■  Megállítás")
        self.ring.set(0, "—", self.unit, DOWN)
        self._thread = threading.Thread(target=self._work, args=LENGTHS[self.len_cb.currentData()], daemon=True)
        self._thread.start()

    def _work(self, ping_n, down_max, up_max):
        b, stop = self.bridge, self._stop.is_set
        try:
            b.phase.emit("Hálózat felmérése…")
            if time.monotonic() - self.net.get("at", -999) < 120 and self.net["inet"]:
                loc, inet = self.net["local"], self.net["inet"]          # the page has just collected them
            else:
                loc = local_info(); inet = internet_info()
                b.info.emit({"local": loc, "inet": inet})
            gw = gateway_ping(loc.get("gateway")); dns = dns_time()
            b.phase.emit("Ping mérése…")
            pg = nettest_ping(ping_n, stop, lambda i, n: b.sample.emit("ping", float(i), float(n)))
            b.phase.emit("Letöltés mérése…")
            dl, dbytes, dload = nettest_download(6, stop, lambda t, v: b.sample.emit("down", t, v), size=down_max)
            b.phase.emit("Feltöltés mérése…")
            ul, ubytes, uload = upload(5, stop, lambda t, v: b.sample.emit("up", t, v), size=up_max)
            grade, extra = bufferbloat(pg["avg"], dload + uload)
            b.done.emit({"ts": time.time(), "down": dl, "up": ul, "ping": pg["avg"], "ping_min": pg["min"],
                         "jitter": pg["jitter"], "loss": pg["loss"], "bloat": grade, "bloat_ms": extra,
                         "loaded": (sum(dload + uload) / len(dload + uload)) if (dload + uload) else None,
                         "dns": dns, "gw": gw, "bytes": dbytes + ubytes, "kind": loc.get("kind", ""),
                         "adapter": loc.get("adapter", ""), "ssid": loc.get("wifi", {}).get("ssid", ""),
                         "server": inet.get("server", ""), "provider": inet.get("provider", ""),
                         "link": loc.get("speed", 0)})
        except Cancelled:
            b.failed.emit("")
        except OSError as e:
            b.failed.emit(str(e) or "A mérés nem sikerült (nincs internetkapcsolat?).")
        except Exception as e:  # noqa: BLE001 - never leave the page stuck
            b.failed.emit(f"A mérés nem sikerült: {e}")

    def _phase(self, text):
        self.phase_lbl.setText(text)

    def _sample(self, kind, t, v):
        if kind == "ping":
            self.live_lbl.setText(f"Ping mérése… {int(t)}/{int(v)} minta"); return
        self.live[kind].append((t, v if self.unit == "Mbit/s" else v / 8))
        color = DOWN if kind == "down" else UP
        self.ring.set(pct_of(v), mbit_text(v, self.unit), self.unit, color)
        self.graph.unit = f"másodperc · {self.unit}"
        self.graph.set_series({"Letöltés": (DOWN, self.live["down"]), "Feltöltés": (UP, self.live["up"])})
        self.live_lbl.setText(("Letöltés" if kind == "down" else "Feltöltés") + f": {mbit_text(v, self.unit)} {self.unit}")

    def _failed(self, msg):
        self.start_btn.setEnabled(True); glyph_text(self.start_btn, "▶  Mérés indítása")
        self.ring.set(0, "—", self.unit, "#3f3f43")
        self.phase_lbl.setText(msg or "A mérést megállítottad.")
        self.live_lbl.setText("Újra elindíthatod." if not msg else msg)

    def _finished(self, r):
        self.start_btn.setEnabled(True); glyph_text(self.start_btn, "▶  Új mérés")
        self.result = r
        self.ring.set(pct_of(r["down"]), mbit_text(r["down"], self.unit), f"letöltés · {self.unit}", DOWN)
        self.phase_lbl.setText("A mérés kész")
        self.live_lbl.setText("")
        hist = self.cfg.setdefault("history", [])
        hist.append({k: r[k] for k in ("ts", "down", "up", "ping", "jitter", "loss", "kind", "server")})
        del hist[:-MAX_HISTORY]
        settings_save(self.win.cfg)
        self._show_result(r, True)
        self._fill_history()
        self.win.status(f"Speedtest: ↓ {mbit_text(r['down'], self.unit)} · ↑ {mbit_text(r['up'], self.unit)} {self.unit} · "
                        f"ping {r['ping']:.0f} ms")

    # ------------------------------------------------------------------ showing results
    def _show_result(self, r, with_uses):
        u = self.unit
        self.res_hint.hide(); self.res_box.show(); self.uses_card.show()
        _set_tile(self.t_down, f"{mbit_text(r['down'], u)} {u}", DOWN)
        _set_tile(self.t_up, f"{mbit_text(r['up'], u)} {u}", UP)
        pc = GREEN if r["ping"] < 30 else YELLOW if r["ping"] < 80 else RED
        _set_tile(self.t_ping, f"{r['ping']:.0f} ms", pc, f"legjobb: {r['ping_min']:.0f} ms")
        jc = GREEN if r["jitter"] < 10 else YELLOW if r["jitter"] < 30 else RED
        _set_tile(self.t_jit, f"{r['jitter']:.1f} ms".replace(".", ","), jc, "Kisebb = egyenletesebb")
        lc = GREEN if r["loss"] == 0 else YELLOW if r["loss"] < 2 else RED
        _set_tile(self.t_loss, f"{r['loss']:.0f}%", lc, "Elveszett kérések")
        if r.get("bloat"):
            _set_tile(self.t_bloat, f"{r['bloat']}", grade_color(r["bloat"]),
                      f"+{r['bloat_ms']:.0f} ms, ha tele a vonal" if r["bloat_ms"] else "Nem lassul be teli vonalon sem")
        else:
            _set_tile(self.t_bloat, "—")
        _set_tile(self.t_dns, "—" if r.get("dns") is None else f"{r['dns']:.0f} ms", "#ffffff", "Weboldal-nevek feloldása")
        _set_tile(self.t_gw, "—" if r.get("gw") is None else f"{r['gw']:.0f} ms", "#ffffff",
                  "A routered válaszideje" if r.get("gw") is not None else "A router nem válaszol erre")
        _set_tile(self.t_data, f"{r['bytes'] / 1e6:.0f} MB", "#ffffff", "ennyi adat ment el a méréssel")
        score = self._score(r)
        self.verdict.setText(f"{score[0]} – {score[1]}"); self.verdict.setStyleSheet(
            f"font-size: 14px; font-weight: 600; color: {score[2]};")
        if with_uses:
            self._fill_uses(r)

    @staticmethod
    def _score(r):
        d, p, j = r["down"], r["ping"], r["jitter"]
        if d >= 100 and p < 40 and j < 15 and r["loss"] < 1:
            return "Kiváló kapcsolat", "bármilyen feladathoz bőven elég.", GREEN
        if d >= 25 and p < 80 and r["loss"] < 2:
            return "Jó kapcsolat", "a mindennapi használathoz, streameléshez és játékhoz is megfelel.", GREEN
        if d >= 5 and p < 150:
            return "Közepes kapcsolat", "böngészéshez és HD videóhoz elég, a nagy feladatoknál lassú lehet.", YELLOW
        return "Gyenge kapcsolat", "érdemes megnézni a lenti tippeket, vagy felhívni a szolgáltatót.", RED

    def _fill_uses(self, r):
        _clear(self.uses); _clear(self.tips)
        d, u, p, j, loss = r["down"], r["up"], r["ping"], r["jitter"], r["loss"]

        def row(ok, title, why):
            mark, col = ("check", GREEN) if ok is True else ("dot", YELLOW) if ok is None else ("close", RED)
            line = QHBoxLayout(); line.setSpacing(8); m = QLabel(); m.setPixmap(nav_icon(mark, col, 36).pixmap(16, 16)); m.setFixedWidth(16)
            line.addWidget(m, 0, Qt.AlignTop)
            lab = QLabel(f"<b>{title}</b>  "
                         f"<span style='color:#a1a1a6'>{tr(why).replace('<', '&lt;')}</span>")
            lab.setWordWrap(True); line.addWidget(lab, 1); self.uses.addLayout(line)

        def lvl(v, good, ok):
            return True if v >= good else None if v >= ok else False
        row(lvl(d, 3, 1), "Weboldalak, közösségi média", "legalább 3 Mbit/s kell")
        row(lvl(d, 8, 4), "HD videó (YouTube, Netflix)", f"8 Mbit/s kell · nálad {d:.0f}")
        row(lvl(d, 30, 15), "4K videó", f"30 Mbit/s kell · nálad {d:.0f}")
        row(True if (d >= 5 and u >= 4 and p < 120 and j < 40) else None if (d >= 3 and u >= 2 and p < 200) else False,
            "Videóhívás (Teams, Meet, Zoom)", f"letöltés ≥ 5, feltöltés ≥ 4 Mbit/s, kis késés · feltöltés {u:.0f}, ping {p:.0f} ms")
        row(True if (p < 40 and j < 15 and loss < 1) else None if (p < 80 and j < 35 and loss < 3) else False,
            "Online játék", f"ping < 40 ms, jitter < 15 ms, nincs csomagvesztés · nálad {p:.0f} ms / {j:.0f} ms")
        row(lvl(u, 10, 5), "Streamelés (Twitch, YouTube Live)", f"10 Mbit/s feltöltés kell · nálad {u:.0f}")
        row(lvl(u, 50, 15), "Felhőmentés, nagy fájlok küldése", f"50+ Mbit/s feltöltés ajánlott · nálad {u:.0f}")
        row(lvl(d, 150, 60), "Több eszköz egyszerre (család)", f"150+ Mbit/s ajánlott · nálad {d:.0f}")
        tips = []
        if r["kind"] == "Wi-Fi" and (d < 100 or j >= 15):
            tips.append("Wi-Fin mérsz: kábellel (Ethernet) általában gyorsabb és stabilabb. Wi-Fin menj közelebb a routerhez.")
        if r.get("link") and r["kind"] != "Wi-Fi" and d < 0.6 * r["link"] and d < 900:
            tips.append(f"A hálózati kártyád {r['link']} Mbit/s-ot tudna, de csak {d:.0f} jön át: ennyit ad az előfizetésed, "
                        "vagy gyenge a kábel / router. Próbálj másik kábelt, és mérj közvetlenül a routerhez dugva.")
        if r.get("bloat") in ("C", "D", "F"):
            tips.append("Teli vonalon nagyon megugrik a késés (bufferbloat): ilyenkor a letöltés közben a játék és a "
                        "videóhívás is akadozik. Ha a routered tudja, kapcsold be az SQM / Smart Queue / QoS funkciót.")
        if loss >= 1:
            tips.append("Csomagvesztés van: gyenge Wi-Fi-jel, rossz kábel vagy túlterhelt vonal okozhatja. Mérj kábelen, és próbáld újra.")
        if j >= 30:
            tips.append("A késés ingadozik (nagy jitter): más is használja a hálózatot, vagy gyenge a Wi-Fi.")
        if r.get("gw") is not None and r["gw"] > (15 if r["kind"] == "Wi-Fi" else 60):
            tips.append(f"Már a router is lassan válaszol ({r['gw']:.0f} ms): a gép és a router közötti szakasz lassít "
                        + ("(Wi-Fi)." if r["kind"] == "Wi-Fi" else "(kábel vagy túlterhelt router)."))
        if r.get("dns") is not None and r["dns"] > 120:
            tips.append("A DNS-kiszolgáló lassú: állíts be gyorsabbat (pl. 1.1.1.1 vagy 8.8.8.8) a hálózati beállításokban.")
        if not tips:
            self.tips.addWidget(_hint("Nincs tipp: a kapcsolatod rendben van."))
        else:
            hd = QLabel("Tippek"); hd.setStyleSheet("font-weight: 600;"); hd.setContentsMargins(0, 8, 0, 0); self.tips.addWidget(hd)
            for t in tips:
                lab = QLabel("• " + tr(t)); lab.setWordWrap(True); self.tips.addWidget(lab)

    # ------------------------------------------------------------------ network facts
    def showEvent(self, e):
        super().showEvent(e)
        if not self._net_loaded:
            self._net_loaded = True; self.refresh_net()

    def refresh_net(self):
        def job():
            self.bridge.info.emit({"local": local_info(), "inet": internet_info(),
                                   "v6": ipv6_available()})
        threading.Thread(target=job, daemon=True).start()

    def _got_info(self, d):
        loc, inet = d.get("local", {}), d.get("inet", {})
        self.net = {"local": loc, "inet": inet, "at": time.monotonic()}
        w = loc.get("wifi", {})
        sp = loc.get("speed") or 0

        def put(k, v):
            if v:
                self.v[k].setText(str(v))
        for k in self.v:
            if k not in ("IPv6",):
                pass
        put("Hálózat típusa", loc.get("kind")); put("Adapter", loc.get("adapter"))
        put("Kapcsolati sebesség", f"{sp} Mbit/s (a kártya / a Wi-Fi sebessége, nem az internet)" if sp else
            (f"{w['rx']} Mbit/s" if w.get("rx") else ""))
        put("Wi-Fi neve", w.get("ssid")); put("Wi-Fi jelerőssége", w.get("signal"))
        put("Wi-Fi sáv / szabvány", " · ".join(x for x in (w.get("band"), w.get("standard"),
                                                           f"{w['channel']}. csatorna" if w.get("channel") else "") if x))
        put("Helyi IP-cím", loc.get("ip")); put("MAC-cím", loc.get("mac")); put("Router (átjáró)", loc.get("gateway"))
        put("DNS-kiszolgálók", ", ".join(loc.get("dns", [])))
        put("Nyilvános IP-cím", inet.get("ip"))
        put("Internetszolgáltató", f"{inet['provider']} (AS{inet['asn']})" if inet.get("provider") else "")
        put("Helyed (a szolgáltató szerint)", ", ".join(x for x in (inet.get("city"), inet.get("region"), inet.get("country")) if x))
        put("Mérőszerver", inet.get("server"))
        if "v6" in d:
            self.v["IPv6"].setText("Igen, elérhető" if d["v6"] else "Nem elérhető")

    # ------------------------------------------------------------------ history
    def _fill_history(self):
        hist = self.cfg.get("history", [])
        rows = list(reversed(hist))[:30]
        self.no_hist.setVisible(not rows); self.table.setVisible(bool(rows)); self.hist_btns.setVisible(bool(rows))
        self.trend.setVisible(len(rows) > 1)          # one measurement is not a line yet
        self.table.setRowCount(len(rows))
        self.table.setFixedHeight(44 + min(max(len(rows), 1), 8) * self.table.verticalHeader().defaultSectionSize())
        for i, h in enumerate(rows):
            vals = (time.strftime("%Y-%m-%d %H:%M", time.localtime(h["ts"])), f"{mbit_text(h['down'], self.unit)} {self.unit}",
                    f"{mbit_text(h['up'], self.unit)} {self.unit}", f"{h['ping']:.0f} ms", f"{h['jitter']:.1f} ms".replace(".", ","), h.get("kind", ""))
            for c, v in enumerate(vals):
                self.table.setItem(i, c, QTableWidgetItem(tr(v)))
        conv = (lambda v: v) if self.unit == "Mbit/s" else (lambda v: v / 8)
        last = hist[-30:]
        self.trend.set_series({"d": (DOWN, [(i, conv(h["down"])) for i, h in enumerate(last)]),
                               "u": (UP, [(i, conv(h["up"])) for i, h in enumerate(last)])})
        self.trend.unit = f"korábbi mérések – kék: letöltés, szürke: feltöltés ({self.unit})"

    def clear_history(self):
        self.cfg["history"] = []; settings_save(self.win.cfg); self._fill_history()
        self.win.status("Az előzmények törölve.")

    def export_csv(self):
        hist = self.cfg.get("history", [])
        if not hist:
            self.win.status("Még nincs mentett mérés.", error=True); return
        p, _ = QFileDialog.getSaveFileName(self, "Előzmények mentése", "kheta-speedtest.csv", "CSV (*.csv)")
        if not p:
            return
        try:
            self._write_csv(p, hist)
        except OSError as e:               # open in Excel, read-only folder, full disk
            self.win.status(f"Nem sikerült menteni: {e.strerror or e}", error=True); return
        self.win.status(f"{len(hist)} mérés elmentve: {p}")

    @staticmethod
    def _write_csv(p, hist):
        with open(p, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["Idő", "Letöltés (Mbit/s)", "Feltöltés (Mbit/s)", "Ping (ms)", "Jitter (ms)", "Csomagvesztés (%)",
                        "Hálózat", "Mérőszerver"])
            for h in hist:
                w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(h["ts"])), f"{h['down']:.2f}".replace(".", ","),
                            f"{h['up']:.2f}".replace(".", ","), f"{h['ping']:.1f}".replace(".", ","),
                            f"{h['jitter']:.1f}".replace(".", ","), f"{h['loss']:.0f}", h.get("kind", ""), h.get("server", "")])

    def copy_result(self):
        r = self.result
        if not r:
            self.win.status("Még nincs eredmény: indíts egy mérést.", error=True); return
        jitter = f"{r['jitter']:.1f}".replace(".", ",")
        QApplication.clipboard().setText(tr(
            f"Speedtest ({time.strftime('%Y-%m-%d %H:%M', time.localtime(r['ts']))}): letöltés {mbit_text(r['down'], self.unit)} {self.unit}, "
            f"feltöltés {mbit_text(r['up'], self.unit)} {self.unit}, ping {r['ping']:.0f} ms, jitter {jitter} ms, "
            f"csomagvesztés {r['loss']:.0f}% ({r.get('kind', '')}, {r.get('provider', '')})"))
        self.win.status("Az eredmény a vágólapra másolva.")


# ==============================================================================
# pages6.py
# ==============================================================================
# Monitor page: every display setting Windows has (and the monitor's own menu over DDC/CI), in three tabs.
# Reading and writing is in devices/display (Windows: Win32 APIs; Linux: xrandr). All slow calls run in worker threads.
import threading
import time

from PySide6.QtCore import QObject, QRectF, QTime, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QFont, QPainter, QPen
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame, QGridLayout, QHBoxLayout, QLabel,
                               QMessageBox, QPushButton, QSlider, QStackedWidget, QTimeEdit, QVBoxLayout, QWidget)


CHIP_CSS = ("QPushButton{background:#232325;border:1px solid #323235;border-radius:8px;padding:8px 12px;color:#ededed;}"
            "QPushButton:hover{border-color:#55555a;}"
            "QPushButton:checked{background:#16283d;border-color:#4c9ffe;}")
TAB_CSS = ("QPushButton{background:transparent;border:none;border-bottom:2px solid transparent;border-radius:0;"
           "padding:8px 16px;color:#a1a1a6;font-size:14px;}QPushButton:hover{color:#ededed;}"
           "QPushButton:checked{color:#ededed;border-bottom:2px solid #4c9ffe;}")
INPUTS = {1: "VGA 1", 2: "VGA 2", 3: "DVI 1", 4: "DVI 2", 5: "Kompozit", 6: "S-Video", 7: "Tuner", 15: "DisplayPort 1",
          16: "DisplayPort 2", 17: "HDMI 1", 18: "HDMI 2", 19: "HDMI 3", 27: "USB-C"}
pages6_PRESETS = {1: "sRGB", 2: "Natív", 3: "4000 K (meleg)", 4: "5000 K", 5: "6500 K (normál)", 6: "7500 K", 7: "8200 K",
           8: "9300 K (hideg)", 9: "10000 K", 10: "11500 K", 11: "Felhasználói"}


class Chips(QWidget):
    """Exclusive choice buttons that re-flow to the available width."""
    chosen = Signal(object)

    def __init__(self, items, current=None):
        super().__init__()
        self.grid = QGridLayout(self); self.grid.setContentsMargins(0, 0, 0, 0); self.grid.setSpacing(8)
        self.btns = []
        for label, value in items:
            b = QPushButton(label); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor); b.setStyleSheet(CHIP_CSS)
            b.setChecked(value == current); b._v = value
            b.clicked.connect(lambda _c=False, bb=b: self._pick(bb))
            self.btns.append(b)
        wide = max([b.sizeHint().width() for b in self.btns] + [60])
        cols = max(1, min(len(self.btns), 4 if wide > 90 else 6))     # responsive.py re-flows the grid on narrow windows
        for i, b in enumerate(self.btns):
            self.grid.addWidget(b, i // cols, i % cols)
        for c in range(cols):
            self.grid.setColumnStretch(c, 1)

    def _pick(self, b):
        for x in self.btns:
            x.setChecked(x is b)
        self.chosen.emit(b._v)


class Layout(QWidget):
    """Little picture of the monitor arrangement; click a monitor to select it."""
    picked = Signal(int)

    def __init__(self):
        super().__init__()
        self.mons, self.sel = [], 0
        self.setMinimumHeight(120); self.setCursor(Qt.PointingHandCursor)

    def set(self, mons, sel):
        self.mons, self.sel = mons, sel; self.update()

    def _rects(self):
        if not self.mons:
            return []
        xs = [m["x"] for m in self.mons]; ys = [m["y"] for m in self.mons]
        x2 = [m["x"] + m["cur"].get("w", 1920) for m in self.mons]; y2 = [m["y"] + m["cur"].get("h", 1080) for m in self.mons]
        x0, y0, w, h = min(xs), min(ys), max(x2) - min(xs), max(y2) - min(ys)
        sc = min((self.width() - 20) / w, (self.height() - 20) / h)
        ox, oy = (self.width() - w * sc) / 2, (self.height() - h * sc) / 2
        return [QRectF(ox + (m["x"] - x0) * sc, oy + (m["y"] - y0) * sc, m["cur"].get("w", 1920) * sc - 3,
                       m["cur"].get("h", 1080) * sc - 3) for m in self.mons]

    def paintEvent(self, _):
        p = QPainter(self); p.setRenderHint(QPainter.Antialiasing)
        f = QFont(self.font()); f.setPointSizeF(10); p.setFont(f)
        for i, r in enumerate(self._rects()):
            p.setPen(QPen(_QC("#4c9ffe" if i == self.sel else "#3f3f43"), 2))
            p.setBrush(_QC("#16283d" if i == self.sel else "#232325")); p.drawRoundedRect(r, 6, 6)
            p.setPen(_QC(theme_hex("#ffffff"))); m = self.mons[i]
            p.drawText(r, Qt.AlignCenter, f"{i + 1}" + (" · fő" if m["primary"] else ""))

    def mousePressEvent(self, e):
        for i, r in enumerate(self._rects()):
            if r.contains(e.position()):
                self.picked.emit(i); return


class _pages6_Bridge(QObject):
    ret = Signal(object, object)


def _switch(title, desc, checked, fn):
    f = QFrame(); l = QHBoxLayout(f); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(12)
    box = QVBoxLayout(); box.setSpacing(1)
    t = QLabel(title); t.setStyleSheet("font-size:14px;font-weight:600;"); t.setWordWrap(True); box.addWidget(t)
    if desc:
        box.addWidget(_hint(no_dot(desc)))
    l.addLayout(box, 1)
    c = QCheckBox(); c.setChecked(bool(checked)); c.toggled.connect(fn); l.addWidget(c, 0, Qt.AlignVCenter)
    f.check = c
    return f


def _title(text, desc=""):
    w = QWidget(); l = QVBoxLayout(w); l.setContentsMargins(0, 0, 0, 0); l.setSpacing(1)
    t = QLabel(text); t.setStyleSheet("font-size:14px;font-weight:600;"); l.addWidget(t)
    if desc:
        l.addWidget(_hint(no_dot(desc)))
    return w


class MonitorPage(Page):
    def __init__(self, win):
        super().__init__(win, "monitor", "Monitor", "A Windows kijelzőbeállításai egy helyen" if IS_WIN
                         else "A Linux képernyő-beállításai egy helyen")
        self.pill.hide()
        self.cfg = win.cfg.setdefault("display", {})
        self.bridge = _pages6_Bridge(); self.bridge.ret.connect(self._ret)
        self.mons, self.sel, self.ctrl, self.topo, self.sysopts = [], 0, {}, "single", {}
        self.profiles, self.cur_profile = [], {}
        self._loaded_at, self._busy, self._undo, self._left = 0.0, False, None, 0
        self._steps, self._filter_lock, self._filter_n = threading.Lock(), threading.Lock(), 0
        self._timers = []
        self._ov = None            # a program profile may force the night filter on / off while it runs

        # confirmation bar (shown after a risky change)
        self.bar = QFrame(); self.bar.setObjectName("card"); self.bar.setStyleSheet("#card{border:1px solid #e5b454;}")
        bl = QHBoxLayout(self.bar); bl.setContentsMargins(16, 12, 16, 12)
        self.bar_lbl = QLabel(""); self.bar_lbl.setWordWrap(True); bl.addWidget(self.bar_lbl, 1)
        bl.addWidget(_btn("Megtartom", "primary", self._keep)); bl.addWidget(_btn("Visszaállítom", fn=self._revert))
        self.bar.hide(); self.outer.addWidget(self.bar)
        self.tick = QTimer(self); self.tick.setInterval(1000); self.tick.timeout.connect(self._tick)

        # monitor chooser + one-line info
        top = QHBoxLayout(); top.setSpacing(8)
        self.chooser = QHBoxLayout(); self.chooser.setSpacing(8); top.addLayout(self.chooser); top.addStretch(1)
        for b in ([_btn("Azonosítás", fn=self.identify)] if "identify" in display_FEATURES else []) + [_btn("⟳  Frissítés", fn=self.refresh)]:
            b.setMinimumWidth(b.fontMetrics().horizontalAdvance(b.text()) + 44); top.addWidget(b)
        self.outer.addLayout(top)
        self.info = QLabel("Monitorok beolvasása…"); self.info.setObjectName("hint"); self.info.setWordWrap(True); self.outer.addWidget(self.info)

        # tabs
        tabs = QHBoxLayout(); tabs.setSpacing(0)
        self.tabbtns = []
        for i, name in enumerate(("Kép", "Felbontás és Hz", "Több monitor")):
            b = QPushButton(name); b.setCheckable(True); b.setCursor(Qt.PointingHandCursor); b.setStyleSheet(TAB_CSS)
            b.clicked.connect(lambda _c=False, n=i: self._tab(n)); tabs.addWidget(b); self.tabbtns.append(b)
        tabs.addStretch(1); self.outer.addLayout(tabs)
        line = QFrame(); line.setFixedHeight(1); line.setStyleSheet("background:#2a2a2c;"); self.outer.addWidget(line)
        self.stack = QStackedWidget(); self.panes = []; self._unbuilt = {}
        for _ in range(3):
            w = QWidget(); l = QVBoxLayout(w); l.setContentsMargins(0, 8, 0, 0); l.setSpacing(16)
            self.stack.addWidget(w); self.panes.append(l)
        self.outer.addWidget(self.stack); self.outer.addStretch(1)
        self._tab(int(self.cfg.get("tab", 0)))
        self.ftimer = QTimer(self); self.ftimer.setInterval(60000); self.ftimer.timeout.connect(self.apply_filter)
        self.ftimer.start(); QTimer.singleShot(4000, self.apply_filter)
        QTimer.singleShot(2500, self.register_hotkeys)
        self.enable_reset((), "A fényerő, a kontraszt, a színek, a felbontás, a frissítés, a méret, a HDR és a többi beállítás "
                              "visszaáll arra, amit a program az első megnyitáskor a monitoron talált. A Kheta éjszakai szűrője kikapcsol.",
                          custom=self.reset_original)

    # ------------------------------------------------------------------ plumbing
    def _ret(self, cb, r):          # a method, not a lambda: an answer that comes after the page was replaced is dropped
        if cb:
            cb(r)

    def run(self, fn, cb=None):
        self._built = None          # something is being changed: the next reading is shown in any case

        def work():
            try:
                r = fn()
            except Exception as e:  # noqa: BLE001 - a display call must never kill the page
                r = e
            self.bridge.ret.emit(cb, r)
        threading.Thread(target=work, daemon=True).start()

    def say(self, text, err=False):
        self.win.status(text, error=err)

    def _tab(self, n):
        for i in range(self.stack.count()):       # only the tab in view decides how wide the page must be
            self.stack.widget(i).setSizePolicy(QSizePolicy.Preferred if i == n else QSizePolicy.Ignored, QSizePolicy.Preferred)
        self._fill(n)
        self.stack.setCurrentIndex(n)
        for i, b in enumerate(self.tabbtns):
            b.setChecked(i == n)
        self.cfg["tab"] = n

    def showEvent(self, e):
        super().showEvent(e)
        if time.monotonic() - self._loaded_at > 8:
            QTimer.singleShot(120, self, lambda: self.isVisible() and self.refresh())    # the page appears first

    def refresh(self, then=None):
        if self._busy:
            return
        self._busy = True

        def read():
            ms = display_monitors()
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max(1, len(ms))) as ex:       # each monitor answers slowly on its own cable
                ctrl = dict(zip([m["dev"] for m in ms], ex.map(lambda m: display_controls(m["dev"]), ms)))
            sysopts = {}
            if "text" in display_FEATURES:
                sysopts["text"] = display_text_scale()
            if "cleartype" in display_FEATURES:
                sysopts["cleartype"] = display_cleartype()
            if "gpu" in display_FEATURES:
                sysopts.update({k: display_gpu_option(v) for k, v in display_GPU_OPTIONS.items()})
            profile = {}
            for m in ms:
                if "profile" in display_FEATURES and m.get("path"):
                    profile[m["dev"]] = display_current_profile(m["path"])
            return ms, ctrl, display_topology(), sysopts, display_color_profiles() if "profile" in display_FEATURES else [], profile

        def done(r):
            self._busy = False
            if isinstance(r, Exception):
                if not self.mons:
                    self.info.setText("")
                self.say(f"A monitorok beolvasása nem sikerült: {r}", True); return
            self.mons, self.ctrl, self.topo, self.sysopts, self.profiles, self.cur_profile = r
            self._snapshot()
            self._loaded_at = time.monotonic()
            self.sel = min(self.sel, max(0, len(self.mons) - 1))
            state = repr((r, self.sel))
            if state != self._built:             # nothing new since the page was built: leave it as it is
                self.rebuild(); self._built = state
            if then:
                then()
        built = getattr(self, "_built", None)
        self.run(read, done)
        self._built = built

    # ------------------------------------------------------------------ original values (reset)
    CTL_KEYS = ("brightness", "contrast", "red", "green", "blue", "sharpness", "preset")

    def _snapshot(self):
        """Remember the monitor's values the first time we ever see them: that is what 'Alaphelyzet' restores."""
        if self.cfg.get("original") or not self.mons:
            return
        mons = {}
        for m in self.mons:
            c, ctl = m["cur"], self.ctrl.get(m["dev"], {})
            mons[m["dev"]] = {"ctl": {k: ctl[k][0] for k in self.CTL_KEYS if k in ctl}, "laptop": "laptop" in ctl,
                              "mode": [c.get("w"), c.get("h"), c.get("hz"), c.get("orient", 0)],
                              "scale": (m.get("scale") or {}).get("cur"),
                              "hdr": (m.get("hdr") or {}).get("enabled"),
                              "sdr": round(m["sdr"] * 80 / 1000) if m.get("sdr") else None}
        self.cfg["original"] = {"mons": mons, "sys": {k: v for k, v in self.sysopts.items()}}
        settings_save(self.win.cfg)

    def reset_original(self):
        orig = self.cfg.get("original")
        if not orig:
            self.say("Még nincs mentett eredeti állapot ehhez a monitorhoz.", True); return
        self.cfg["filter"] = {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False, "from": "21:00",
                              "to": "07:00", "touched": True, "applied": True}
        settings_save(self.win.cfg); self.apply_filter()
        cur = {m["dev"]: m for m in self.mons}

        def work():
            for dev, o in orig["mons"].items():
                m = cur.get(dev)
                if not m:
                    continue
                now = display_controls(dev)       # write only what differs: RGB writes make monitors switch to their 'user' colour mode
                order = [k for k in o["ctl"] if k != "preset"] + (["preset"] if "preset" in o["ctl"] else [])
                for k in order:
                    v = o["ctl"][k]
                    if k in now and now[k][0] == v:
                        continue
                    if k == "preset":
                        time.sleep(0.6)
                    display_set_control(dev, k, v, o.get("laptop", False))
                if "hdr" in display_FEATURES and o.get("hdr") is not None and (m.get("hdr") or {}).get("enabled") != o["hdr"]:
                    display_set_hdr(dev, o["hdr"])
                if "sdr" in display_FEATURES and o.get("sdr") and m.get("sdr"):
                    display_set_sdr_level(dev, o["sdr"])
                if "scale" in display_FEATURES and o.get("scale") and o["scale"] != (m.get("scale") or {}).get("cur"):
                    display_set_scale(dev, o["scale"])
            so = orig.get("sys", {})
            if "text" in display_FEATURES and so.get("text"):
                display_set_text_scale(so["text"])
            if "cleartype" in display_FEATURES and so.get("cleartype") is not None:
                display_set_cleartype(so["cleartype"])
            for k, name in getattr(_ns_display, "GPU_OPTIONS", {}).items():
                if so.get(k) is not None:
                    display_set_gpu_option(name, so[k])
            return True

        def done(_r):
            self.say("A monitor beállításai visszaálltak az eredetire.")
            diff = [(d, o["mode"]) for d, o in orig["mons"].items() if d in cur and
                    [cur[d]["cur"].get("w"), cur[d]["cur"].get("h"), cur[d]["cur"].get("hz"), cur[d]["cur"].get("orient", 0)] != o["mode"]]
            if diff:
                d, md = diff[0]; c0 = dict(cur[d]["cur"])
                self._risky("A felbontás és a frissítés visszaállt az eredetire.", lambda: display_set_mode(d, md[0], md[1], md[2], md[3]),
                            lambda: display_set_mode(d, c0.get("w"), c0.get("h"), c0.get("hz"), c0.get("orient", 0)))
            else:
                self.refresh()
        self.run(work, done)

    # ------------------------------------------------------------------ risky changes with 15 s undo
    def _risky(self, text, do, undo):
        def done(r):
            ok, msg = (r if isinstance(r, tuple) else (bool(r), ""))
            if isinstance(r, Exception) or not ok:
                self.say(msg or "A módosítás nem sikerült.", True); self.refresh(); return
            self._undo, self._left, self._txt = undo, 15, text
            self._show_bar(); self.tick.start()
            self.refresh()
        self.run(do, done)

    def _show_bar(self):
        self.bar_lbl.setText(f"{self._txt} Megtartod? Visszaáll {self._left} mp múlva."); self.bar.show()

    def _tick(self):
        self._left -= 1
        if self._left <= 0:
            self._revert()
        else:
            self._show_bar()

    def _keep(self):
        self.tick.stop(); self.bar.hide(); self._undo = None; self.say("A beállítás megmaradt.")

    def _revert(self):
        self.tick.stop(); self.bar.hide()
        u, self._undo = self._undo, None
        if u:
            self.run(u, lambda _r: (self.say("Visszaállítva az előző állapot."), self.refresh()))

    # ------------------------------------------------------------------ building the page
    def cur(self):
        return self.mons[self.sel] if self.mons else None

    def rebuild(self):
        _clear(self.chooser)
        for i, m in enumerate(self.mons):
            b = QPushButton(f"{i + 1} · {m['label']}" + (" (fő)" if m["primary"] else "")); b.setCheckable(True)
            b.setStyleSheet(CHIP_CSS); b.setChecked(i == self.sel); b.setCursor(Qt.PointingHandCursor)
            b.clicked.connect(lambda _c=False, n=i: self._select(n)); self.chooser.addWidget(b)
        for lay in self.panes:
            _clear(lay)
        for t in self._timers:
            t.stop(); t.deleteLater()
        self._timers = []
        m = self.cur()
        self._unbuilt = {}
        if not m:
            self.info.setText("Nem találtam csatlakoztatott monitort."); return
        c = m["cur"]
        bits = [m["label"], f"{m['inch']:.1f} hüvelyk".replace(".", ",") if m.get("inch") else "", m.get("tech", ""),
                f"{c.get('w', '?')}×{c.get('h', '?')}, {c.get('hz', '?')} Hz", str(m["year"]) if m.get("year") else ""]
        self.info.setText(" · ".join(x for x in bits if x))
        self._unbuilt = {0: self._tab_image, 1: self._tab_mode, 2: self._tab_multi}
        self._fill(self.stack.currentIndex())

    def _fill(self, n):
        """Builds a tab when it is first looked at: all three at once made the window stall."""
        build = self._unbuilt.pop(n, None)
        if build and self.cur():
            build(self.cur()); self.panes[n].addStretch(1)

    def _select(self, n):
        self.sel = n; self.rebuild()

    def _slider_row(self, lay, title, desc, lo, hi, val, fmt, commit):
        box = QVBoxLayout(); box.setSpacing(4); box.addWidget(_title(title, desc))
        row = QHBoxLayout(); s = QSlider(Qt.Horizontal); s.setRange(lo, hi); s.setValue(int(val)); row.addWidget(s, 1)
        lab = QLabel(fmt(val)); lab.setMinimumWidth(64); lab.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        lab.setStyleSheet("font-size:16px;font-weight:600;"); row.addWidget(lab)
        box.addLayout(row); lay.addLayout(box)
        tm = QTimer(self); tm.setSingleShot(True); tm.setInterval(220)
        tm.timeout.connect(lambda: commit(s.value())); self._timers.append(tm)
        s.valueChanged.connect(lambda v: (lab.setText(fmt(v)), tm.start()))
        return s

    # ---------------------------------------------------------------- tab 1: picture
    def _tab_image(self, m):
        L = self.panes[0]; dev = m["dev"]; ctl = self.ctrl.get(dev, {})
        c, l = card("Fényerő és kép")
        if ctl:
            lap = "laptop" in ctl
            sets = (("brightness", "Fényerő", "Mennyire világít a kép.", "%"),
                    ("contrast", "Kontraszt", "A világos és a sötét részek közti különbség.", "%"),
                    ("sharpness", "Élesség", "A kép élessége a monitor saját beállításában.", ""),
                    ("volume", "Hangerő", "A monitor beépített hangszórója (ha van).", "%"))
            for key, name, desc, suf in sets:
                if key in ctl:
                    cur, mx = ctl[key]
                    self._slider_row(l, name, desc, 0, mx, cur, lambda v, s=suf: f"{v}{s}",
                                     lambda v, k=key, d=dev, lp=lap: self.run(lambda: display_set_control(d, k, v, lp)))
            if "preset" in ctl:
                l.addWidget(_title("Színmód (a monitor saját előbeállítása)", "A monitor menüjében lévő színhőmérséklet-előbeállítások."))
                cb = QComboBox(); cur = ctl["preset"][0]
                for k, v in pages6_PRESETS.items():
                    if k <= ctl["preset"][1] or k == cur:
                        cb.addItem(v, k)
                cb.setCurrentIndex(max(0, cb.findData(cur)))
                cb.activated.connect(lambda _i, d=dev, w=cb: self.run(lambda: display_set_control(d, "preset", w.currentData())))
                l.addWidget(cb)
            if all(k in ctl for k in ("red", "green", "blue")):
                l.addWidget(_title("Szín-egyensúly (piros, zöld, kék)", "Ha a kép túl sárgás vagy kékes, itt finomíthatod. Középen (50) a gyári."))
                for key, name in (("red", "Piros"), ("green", "Zöld"), ("blue", "Kék")):
                    cur, mx = ctl[key]
                    self._slider_row(l, name, "", 0, mx, cur, str,
                                     lambda v, k=key, d=dev: self.run(lambda: display_set_control(d, k, v)))
            if "input" in ctl:
                l.addWidget(_title("Bemenet", "Melyik csatlakozóról jöjjön a kép. Csak a monitor által felajánlott bemenetek jelennek meg. A jelet a monitor nem árulja el a gépnek, ezért csak akkor válts, ha tudod, hogy a másik bemeneten van jel."))
                cb = QComboBox(); cur = ctl["input"][0]
                avail = ctl.get("inputs", ((),))[0]
                for k, v in INPUTS.items():
                    if not avail or k in avail:         # only the inputs the monitor itself lists as available
                        cb.addItem(v, k)
                if cb.findData(cur) < 0:
                    cb.addItem(f"Bemenet {cur}", cur)
                cb.setCurrentIndex(cb.findData(cur)); cb._cur = cur
                cb.activated.connect(lambda _i, d=dev, w=cb: self._input(d, w))
                l.addWidget(cb)
        else:
            l.addWidget(_hint("Ez a monitor nem engedi a kábelen át (DDC/CI) a beállítást. Kapcsold be a monitor saját menüjében a „DDC/CI” "
                              "opciót, vagy használd a monitor gombjait."))
        L.addWidget(c)

        if "filter" in display_FEATURES:
            f = self.cfg.setdefault("filter", {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False,
                                               "from": "21:00", "to": "07:00"})
            low = display_filter_min() if IS_WIN else (1900, 30)
            c, l = card("Éjszakai szűrő és színhőmérséklet")
            l.addWidget(_hint("A Kheta saját szűrője minden monitoron: melegebb, kevésbé fárasztó színek este."
                              + (" A Windows saját éjszakai fénye külön működik, a kettő együtt is használható." if IS_WIN else "")))
            l.addWidget(_switch("Szűrő bekapcsolva", "Azonnal érvényesül.", f["on"], lambda on: self._filter("on", on)))
            self._slider_row(l, "Színhőmérséklet", "Balra melegebb (narancsos), jobbra hidegebb (kékesebb).", low[0], 6500, f["kelvin"],
                             lambda v: f"{v} K" if v < 6500 else "Normál", lambda v: self._filter("kelvin", v))
            self._slider_row(l, "Fényerő (szoftveres)", "A képet sötétebbé teszi akkor is, ha a monitor már a legkisebbre van állítva.", low[1], 100,
                             f["dim"], lambda v: f"{v}%", lambda v: self._filter("dim", v))
            self._slider_row(l, "Gamma", "A középtónusok világossága. 1,0 a normál.", 60, 220, f["gamma"],
                             lambda v: f"{v / 100:.2f}".replace(".", ","), lambda v: self._filter("gamma", v))
            l.addWidget(_switch("Automatikus ütemezés", "A szűrő magától be- és kikapcsol a megadott időpontokban.", f["auto"],
                                lambda on: self._filter("auto", on)))
            row = QHBoxLayout(); row.addWidget(QLabel("Ettől")); a = QTimeEdit(QTime.fromString(f["from"], "HH:mm")); row.addWidget(a)
            row.addWidget(QLabel("Eddig")); b = QTimeEdit(QTime.fromString(f["to"], "HH:mm")); row.addWidget(b); row.addStretch(1)
            a.timeChanged.connect(lambda t: self._filter("from", t.toString("HH:mm"))); b.timeChanged.connect(lambda t: self._filter("to", t.toString("HH:mm")))
            l.addLayout(row)
            L.addWidget(c)

        if "hdr" in display_FEATURES:
            c, l = card("HDR és színek")
            h = m.get("hdr")
            if h and h["supported"]:
                l.addWidget(_switch("HDR", "Élénkebb fények és színek HDR-es tartalomnál (filmek, játékok).", h["enabled"],
                                    lambda on, d=dev: self._hdr(d, on)))
                if h["enabled"] and m.get("sdr"):
                    nits = round(m["sdr"] * 80 / 1000)
                    self._slider_row(l, "Hagyományos (SDR) tartalom fényereje", "HDR bekapcsolva ennyire fényes a hagyományos kép.", 80, 480, nits,
                                     lambda v: f"{v} nit", lambda v, d=dev: self.run(lambda: display_set_sdr_level(d, v)))
            else:
                l.addWidget(_hint("Ez a monitor (vagy a kábel / a videókártya) nem támogatja a HDR-t"))
            if "gpu" in display_FEATURES:
                l.addWidget(_switch("Automatikus HDR", "A Windows a régi játékokat is HDR-ré alakítja.", bool(self.sysopts.get("autohdr")),
                                    lambda on: self._gpu("autohdr", on)))
            if m.get("bits_color"):
                l.addWidget(_title("Színmélység", f"{m['bits_color']} bit csatornánként. Ezt a videókártya vezérlője állítja (NVIDIA / AMD / Intel), a Windows csak kijelzi."))
            if self.profiles:
                l.addWidget(_title("Színprofil", "Az ICC-profil, amit a Windows ehhez a monitorhoz használ."))
                cb = QComboBox(); cur = self.cur_profile.get(dev, "")
                for p in self.profiles:
                    cb.addItem(p, p)
                if cur and cb.findData(cur) < 0:
                    cb.insertItem(0, cur, cur)
                cb.setCurrentIndex(max(0, cb.findData(cur)))
                cb.activated.connect(lambda _i, mm=m, w=cb: self._profile(mm, w.currentData()))
                l.addWidget(cb)
            L.addWidget(c)
        if IS_WIN:
            self._hk_card(L)

    def _input(self, dev, cb):
        if QMessageBox.question(self, "Bemenet váltása", f"Átváltod a monitort erre: {cb.currentText()}?\nHa nincs rajta jel, a kép eltűnik.") \
                != QMessageBox.Yes:
            cb.setCurrentIndex(cb.findData(cb._cur)); return
        cb._cur = cb.currentData()
        self.run(lambda: display_set_control(dev, "input", cb.currentData()))

    def _profile(self, m, prof):
        self.run(lambda: display_set_profile(m["path"], prof),
                 lambda ok: self.say("Színprofil beállítva." if ok is True else "A színprofilt nem sikerült beállítani.", ok is not True))

    def _hdr(self, dev, on):
        self.run(lambda: display_set_hdr(dev, on),
                 lambda ok: (self.say(("HDR bekapcsolva." if on else "HDR kikapcsolva.") if ok is True else "A HDR-t nem sikerült átkapcsolni.",
                                      ok is not True), self.refresh()))

    def _gpu(self, key, on):
        self.run(lambda: display_set_gpu_option(display_GPU_OPTIONS[key], on),
                 lambda ok: self.say("Beállítva." if ok is True else "Nem sikerült.", ok is not True))

    def _filter(self, key, value):
        f = self.cfg.setdefault("filter", {}); f[key] = value; f["touched"] = True
        settings_save(self.win.cfg); self.apply_filter(tell=True)

    def apply_filter(self, tell=False):
        f, ov = self.cfg.get("filter"), self._ov
        if "filter" not in display_FEATURES or (ov is None and (not f or not (f.get("touched") or f.get("applied")))):
            return
        if f is None:
            f = self.cfg["filter"] = {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False, "from": "21:00", "to": "07:00"}
        on = f.get("on")
        if ov is not None:
            on = ov
        elif f.get("auto"):
            now = QTime.currentTime(); a = QTime.fromString(f["from"], "HH:mm"); b = QTime.fromString(f["to"], "HH:mm")
            on = (a <= now or now < b) if a > b else (a <= now < b)
        k, g, d = (f["kelvin"], f["gamma"] / 100, f["dim"] / 100) if on else (6500, 1.0, 1.0)
        if not on and not f.get("applied"):
            return
        f["applied"] = bool(on)

        def told(res):
            if isinstance(res, list) and False in res:
                self.say("A szűrőt nem minden monitor engedi beállítani.", True)
            elif isinstance(res, list) and None in res:
                self.say("A Windows ennél melegebb vagy sötétebb képet nem enged, a lehető legerősebb szűrő van beállítva.")
        self._filter_n = n = self._filter_n + 1

        def work():
            with self._filter_lock:              # a newer value came meanwhile: that one stays, not whichever ends last
                return [display_set_color_filter(x["dev"], k, g, d) for x in display_monitors()] if n == self._filter_n else None
        self.run(work, told if tell else None)

    # ---------------------------------------------------------------- all monitors at once, hotkeys, equalising
    def set_all_brightness(self, value=None, delta=None, key="brightness"):
        """Job for every monitor: `value` = absolute percent (plus the monitor's own correction), `delta` = percent step
        from each monitor's own level. Returns the last level set (percent) or None."""
        offs = self.cfg.get("offsets", {})

        def one(m):
            ctl = display_controls(m["dev"], (key,))
            if key not in ctl:
                return None
            cur, mx = ctl[key]
            new = round((value + (offs.get(m["dev"], 0) if key == "brightness" else 0)) * mx / 100) if value is not None else cur + round(delta * mx / 100)
            new = max(0, min(mx, new))
            display_set_control(m["dev"], key, new, "laptop" in ctl)
            return round(new * 100 / max(1, mx))

        def work():
            from concurrent.futures import ThreadPoolExecutor
            with self._steps:                     # two quick presses: the second one steps from where the first one got
                ms = display_monitors()
                with ThreadPoolExecutor(max(1, len(ms))) as ex:
                    got = [x for x in ex.map(one, ms) if x is not None]
            return got[-1] if got else None
        return work

    def register_hotkeys(self):
        if not IS_WIN:
            return
        u, hwnd = ctypes.windll.user32, ctypes.c_void_p(int(self.win.winId()))
        for i in MON_HK:
            u.UnregisterHotKey(hwnd, i)
        h = self.cfg.get("hk") or {}
        if not h.get("on"):
            return
        mod = MON_MODS.get(h.get("mods"), 0x3) | MOD_NOREPEAT
        bad = [i for i, (_k, _d, vk) in MON_HK.items() if not u.RegisterHotKey(hwnd, i, mod, vk)]
        if bad:
            self.say("Néhány gyorsbillentyű foglalt (másik program használja), válassz másik módosítót.", True)

    def on_hotkey(self, hid):
        k, d, _vk = MON_HK[hid]
        if k == "filter":
            f = self.cfg.setdefault("filter", {"on": False, "kelvin": 4500, "gamma": 100, "dim": 100, "auto": False, "from": "21:00", "to": "07:00"})
            new = not f.get("on"); f["auto"] = False; self._filter("on", new)
            self.win.toast_text("Éjszakai szűrő: bekapcsolva" if new else "Éjszakai szűrő: kikapcsolva"); return
        name = "Fényerő" if k == "bright" else "Hangerő"
        self.run(self.set_all_brightness(delta=d, key="brightness" if k == "bright" else "volume"),
                 lambda r: self.win.toast_text(f"{name}: {r}%" if isinstance(r, int) else "A monitor nem engedi a beállítást"))

    def _hk_card(self, L):
        h = self.cfg.setdefault("hk", {"on": False, "mods": "Ctrl+Alt"})
        c, l = card("Gyorsbillentyűk")
        l.addWidget(_hint("A monitort a program ablaka nélkül, bárhonnan állíthatod: Fel / Le nyíl: fényerő (minden monitoron), "
                          "PageUp / PageDown: a monitor hangereje, N: éjszakai szűrő be/ki."))
        l.addWidget(_switch("Gyorsbillentyűk bekapcsolva", "", h.get("on"), self._hk_on))
        cb = QComboBox()
        for k in MON_MODS:
            cb.addItem(k, k)
        cb.setCurrentIndex(max(0, cb.findData(h.get("mods", "Ctrl+Alt"))))
        cb.activated.connect(lambda _i, w=cb: (h.__setitem__("mods", w.currentData()), settings_save(self.win.cfg), self.register_hotkeys()))
        l.addWidget(cb); L.addWidget(c)

    def _hk_on(self, on):
        self.cfg["hk"]["on"] = on; settings_save(self.win.cfg); self.register_hotkeys()

    def _eq_card(self, L):
        have = [(i, m) for i, m in enumerate(self.mons) if "brightness" in self.ctrl.get(m["dev"], {})]
        if len(have) < 2:
            return
        offs = self.cfg.setdefault("offsets", {})
        c, l = card("Fényerő-kiegyenlítés")
        l.addWidget(_hint("Ha két monitor ugyanazon az értéken más fényes, itt korrigálhatod. A korrekció minden olyan fényerő-állításnál érvényesül, "
                          "amit a Kheta Tool az összes monitoron egyszerre végez (az alábbi csúszka, a programprofilok). A gyorsbillentyűk "
                          "mindegyik monitoron a saját szintjéhez képest lépnek."))
        cur, mx = self.ctrl[have[0][1]["dev"]]["brightness"]
        self.cfg.setdefault("master", round(cur * 100 / max(1, mx)))
        self._slider_row(l, "Fényerő minden monitoron", "", 0, 100, self.cfg["master"], lambda v: f"{v}%", self._master)
        for i, m in have:
            self._slider_row(l, f"{i + 1}. monitor korrekciója", "A kisebb szám sötétebbé, a nagyobb világosabbá teszi ezt a monitort.", -30, 30,
                             offs.get(m["dev"], 0), lambda v: f"{v:+d}%", lambda v, d=m["dev"]: self._offset(d, v))
        L.addWidget(c)

    def _master(self, v):
        self.cfg["master"] = v; settings_save(self.win.cfg); self.run(self.set_all_brightness(value=v))

    def _offset(self, dev, v):
        self.cfg.setdefault("offsets", {})[dev] = v; settings_save(self.win.cfg)
        self.run(self.set_all_brightness(value=self.cfg.get("master", 50)))

    # ---------------------------------------------------------------- tab 2: resolution and refresh
    def _tab_mode(self, m):
        L = self.panes[1]; dev = m["dev"]; c = m["cur"]
        if "mode" in display_FEATURES:
            res = sorted({(w, h) for w, h, _ in m["modes"] if w >= 800}, key=lambda t: t[0] * t[1], reverse=True)
            nat = res[0] if res else (c.get("w"), c.get("h"))
            ar = nat[0] / nat[1] if nat[1] else 1.78
            main = [r for r in res if abs(r[0] / r[1] - ar) < 0.03 and r[0] >= 1024][:8]
            card_, l = card("Felbontás")
            l.addWidget(_hint("Minél nagyobb a felbontás, annál élesebb a kép, de annál kisebb a szöveg. A legnagyobb a monitor saját (natív) felbontása."))
            items = [(f"{w} × {h}" + ("  · natív" if (w, h) == nat else ""), (w, h)) for w, h in main]
            ch = Chips(items, (c.get("w"), c.get("h"))); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, w=v[0], h=v[1]))
            rest = [r for r in res if r not in main]
            if rest:
                cb = QComboBox(); cb.addItem("Másik felbontás…", None)
                for w, h in rest:
                    cb.addItem(f"{w} × {h}", (w, h))
                cb.activated.connect(lambda _i, w=cb, d=dev, mm=m: w.currentData() and self._set_mode(d, mm, w=w.currentData()[0], h=w.currentData()[1]))
                l.addWidget(cb)
            L.addWidget(card_)

            card_, l = card("Frissítési frekvencia")
            l.addWidget(_hint("Minél több Hz, annál simább a mozgás (játékhoz és görgetéshez a legnagyobb a legjobb). Nagyobb Hz több áramot fogyaszthat."))
            hzs = sorted({hz for w, h, hz in m["modes"] if (w, h) == (c.get("w"), c.get("h"))}, reverse=True)
            hzs = [x for x in hzs if x + 1 not in hzs]
            ch = Chips([(f"{x} Hz", x) for x in hzs], c.get("hz")); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, hz=v))
            L.addWidget(card_)

        if m.get("scale") and m["scale"]["list"]:
            card_, l = card("Méret (nagyítás)")
            sc = m["scale"]
            l.addWidget(_hint("A szövegek, ikonok és ablakok mérete. Egyes programok csak újraindítás után igazodnak."))
            ch = Chips([(f"{p}%" + ("  · ajánlott" if p == sc["recommended"] else ""), p) for p in sc["list"]], sc["cur"]); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, o=sc["cur"]: self._risky(f"A méret {v}% lett.", lambda: display_set_scale(d, v),
                                                                       lambda: display_set_scale(d, o)))
            L.addWidget(card_)

        if "orient" in display_FEATURES:
            card_, l = card("Tájolás")
            ch = Chips([(n, i) for i, n in display_ORIENT_NAMES.items()], c.get("orient", 0)); l.addWidget(ch)
            ch.chosen.connect(lambda v, d=dev, mm=m: self._set_mode(d, mm, orient=v))
            L.addWidget(card_)

        if "text" in display_FEATURES or "cleartype" in display_FEATURES or "gpu" in display_FEATURES:
            card_, l = card("Szöveg és játékok")
            if self.sysopts.get("text"):
                self._slider_row(l, "Szöveg mérete", "Csak a szöveg nagysága, a többit nem változtatja (Windows: Kisegítő lehetőségek).",
                                 100, 225, self.sysopts["text"], lambda v: f"{v}%",
                                 lambda v: self.run(lambda: display_set_text_scale(v),
                                                    lambda ok: self.say("A szöveg mérete beállítva." if ok is True else "Nem sikerült.", ok is not True)))
            if self.sysopts.get("cleartype") is not None:
                l.addWidget(_switch("ClearType", "A betűk szélének élesítése, olvashatóbb szöveg.", self.sysopts["cleartype"],
                                    lambda on: self.run(lambda: display_set_cleartype(on))))
            if "gpu" in display_FEATURES:
                l.addWidget(_switch("Változó frissítési frekvencia", "A játék és a monitor szinkronban frissít (kevesebb szaggatás), ha a monitor támogatja.",
                                    bool(self.sysopts.get("vrr")), lambda on: self._gpu("vrr", on)))
                l.addWidget(_switch("Optimalizálás ablakos játékokhoz", "Az ablakban futó játékok is a modern, gyorsabb módot használják.",
                                    self.sysopts.get("windowed") is not False, lambda on: self._gpu("windowed", on)))
            L.addWidget(card_)


    def _set_mode(self, dev, m, w=None, h=None, hz=None, orient=None):
        c = dict(m["cur"])
        if w and hz is None:                       # new resolution: keep the refresh rate if offered
            rates = sorted({r for x, y, r in m["modes"] if (x, y) == (w, h)}, reverse=True)
            hz = c.get("hz") if c.get("hz") in rates else (rates[0] if rates else None)
        txt = "A felbontás megváltozott." if w else "A frissítés megváltozott." if hz else "A tájolás megváltozott."
        self._risky(txt, lambda: display_set_mode(dev, w, h, hz, orient),
                    lambda: display_set_mode(dev, c.get("w"), c.get("h"), c.get("hz"), c.get("orient", 0)))

    # ---------------------------------------------------------------- tab 3: several monitors
    def _tab_multi(self, m):
        L = self.panes[2]; dev = m["dev"]
        card_, l = card("Elrendezés")
        lay = Layout(); lay.set(self.mons, self.sel); lay.picked.connect(self._select); l.addWidget(lay)
        l.addWidget(_hint("Kattints egy monitorra a kiválasztásához. A számok a monitorok sorszámai (az „Azonosítás” gomb mutatja a képernyőn)."
                          if len(self.mons) > 1 else "Egy monitor van csatlakoztatva."))
        L.addWidget(card_)
        if len(self.mons) > 1 and "topology" in display_FEATURES:
            card_, l = card("Mit mutassanak a monitorok?")
            ch = Chips([("Kiterjesztés (két külön képernyő)", "extend"), ("Másolás (ugyanaz a kép)", "clone"),
                        ("Csak az 1. monitor", "internal"), ("Csak a 2. monitor", "external")], self.topo)
            l.addWidget(ch)
            snap = self.topo
            ch.chosen.connect(lambda v, o=snap: self._risky("A kijelzők módja megváltozott.", lambda: display_set_topology(v),
                                                            lambda: display_set_topology("extend" if o in ("single", "extend") else o)))
            L.addWidget(card_)
        if len(self.mons) > 1:
            if "primary" in display_FEATURES:
                card_, l = card("Fő monitor")
                l.addWidget(_hint("A tálca és a legtöbb új ablak a fő monitoron jelenik meg"))
                old = next((x["dev"] for x in self.mons if x["primary"]), None)
                ch = Chips([(f"{i + 1} · {x['label']}", x["dev"]) for i, x in enumerate(self.mons)], old); l.addWidget(ch)
                ch.chosen.connect(lambda d, o=old: self._risky("A fő monitor megváltozott.", lambda: display_set_primary(d),
                                                               lambda: display_set_primary(o)))
                L.addWidget(card_)
            if "place" in display_FEATURES and not m["primary"]:
                ref = next((x for x in self.mons if x["primary"]), self.mons[0])
                card_, l = card(f"A(z) {self.sel + 1}. monitor helye")
                l.addWidget(_hint("A fő monitorhoz képest hol legyen ez a monitor"))
                ch = Chips([("Jobbra", "right"), ("Balra", "left"), ("Fölötte", "above"), ("Alatta", "below")], None); l.addWidget(ch)
                old = dict(m)
                ch.chosen.connect(lambda side, d=dev, r=ref, o=old: self._risky(
                    "A monitor helye megváltozott.", lambda: display_place(d, side, r),
                    lambda: display_set_enabled(d, True, o["x"], o["y"]) if "enable" in display_FEATURES else True))
                L.addWidget(card_)
            if "enable" in display_FEATURES:
                card_, l = card("Ez a monitor")
                ox, oy = m["x"], m["y"]
                l.addWidget(_switch("Bekapcsolva", "Kikapcsolva a Windows nem használja, de a kábel marad. Legalább egy monitornak be kell maradnia.", True,
                                    lambda on, d=dev, x=ox, y=oy: on or self._risky("A monitor ki lett kapcsolva.", lambda: display_set_enabled(d, False),
                                                                                    lambda: display_set_enabled(d, True, x, y))))
                L.addWidget(card_)
        self._eq_card(L)
        card_, l = card("A monitor adatai")
        g = QGridLayout(); g.setHorizontalSpacing(20); g.setVerticalSpacing(8)
        rows = [("Típus", m.get("model") or m["name"]), ("Gyártó (kód)", m.get("maker")),
                ("Képátló", f"{m['inch']:.1f} hüvelyk".replace(".", ",") if m.get("inch") else ""),
                ("Fizikai méret", "{} × {} cm".format(*m["size_cm"]) if m.get("size_cm") and all(m["size_cm"]) else ""),
                ("Csatlakozó", m.get("tech")), ("Gyártás éve", m.get("year")), ("Sorozatszám", m.get("serial")),
                ("Színmélység", f"{m['bits_color']} bit" if m.get("bits_color") else ""),
                ("Név a rendszerben", m["dev"])]
        i = 0
        for k, v in rows:
            if v:
                a = QLabel(k); a.setObjectName("hint"); g.addWidget(a, i, 0); b = QLabel(str(v)); b.setTextInteractionFlags(Qt.TextSelectableByMouse)
                g.addWidget(b, i, 1); i += 1
        g.setColumnStretch(1, 1); l.addLayout(g); L.addWidget(card_)

    # ------------------------------------------------------------------ identify
    def identify(self):
        self._labels = []
        for i, m in enumerate(self.mons):
            scr = next((s for s in QApplication.screens() if s.name() == m["dev"]), None)
            lab = QLabel(str(i + 1)); lab.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
            lab.setAlignment(Qt.AlignCenter); lab.setStyleSheet("background:#19191b;color:#ededed;font-size:96px;font-weight:600;")
            lab.resize(200, 200)
            g = scr.geometry() if scr else None
            lab.move(*((g.x() + 40, g.y() + 40) if g else (m["x"] + 40, m["y"] + 40))); lab.show(); self._labels.append(lab)
        QTimer.singleShot(2500, self, lambda: [x.close() for x in self._labels])


# ==============================================================================
# profiles.py  (program profiles, monitor hotkeys, toast)
# ==============================================================================
import http.server
import secrets
import socketserver

from PySide6.QtWidgets import QDialog, QFileDialog, QLineEdit

MON_HK = {0xB0B1: ("bright", 10, 0x26), 0xB0B2: ("bright", -10, 0x28), 0xB0B3: ("vol", 10, 0x21),
          0xB0B4: ("vol", -10, 0x22), 0xB0B5: ("filter", 0, ord("N"))}
MON_MODS = {"Ctrl+Alt": 0x3, "Ctrl+Shift": 0x6, "Alt+Shift": 0x5}


class Toast(QLabel):
    """Small message at the bottom of the screen (hotkey feedback, profile switches); never takes focus or clicks."""
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool | Qt.WindowTransparentForInput
                            | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setStyleSheet("background:#232325;color:#ededed;border:1px solid #3f3f43;border-radius:8px;"
                           "padding:12px 20px;font-size:16px;")
        self._t = QTimer(self); self._t.setSingleShot(True); self._t.timeout.connect(self.hide)

    def show_text(self, text, ms=1600):
        self.setText(text); self.adjustSize()
        g = QApplication.primaryScreen().geometry()
        self.move(g.center().x() - self.width() // 2, g.bottom() - self.height() - 90); self.show(); self._t.start(ms)


def _eq_apply(eq_cfg, gains, enabled):
    if not eq_linked():
        return
    dev = None
    if eq_cfg.get("device_only"):
        try:
            dev = audio_short(headset_mod().names().get("out"))
        except Exception:  # noqa: BLE001
            dev = None
    eq_write(gains, enabled, dev)


class ProfileManager(QObject):
    """Watches the running programs. A profile starts with its program and ends with it: what the profile changed
    goes back to what was saved before. The saved state is kept in the settings (`profile_base`) while a profile is
    active, so even a crash or a restart during a game ends with the right settings."""
    scanned = Signal(object)

    def __init__(self, win):
        super().__init__(win)
        self.win, self.stack, self.active, self._busy, self._first = win, [], None, False, True
        self.scanned.connect(self._on_scan)
        self.timer = QTimer(self); self.timer.setInterval(3000); self.timer.timeout.connect(self._poll)
        QTimer.singleShot(7000, self.timer.start)

    def profiles(self):
        return [p for p in self.win.cfg.get("app_profiles", []) if p.get("on", True) and p.get("exe")]

    def _poll(self):
        if self._busy or not (self.profiles() or self.stack or "profile_base" in self.win.cfg):
            return
        self._busy = True

        def work():
            try:
                names = {(p.info["name"] or "").lower() for p in psutil.process_iter(["name"])}
            except Exception:  # noqa: BLE001
                names = None
            self._busy = False; self.scanned.emit(names)
        threading.Thread(target=work, daemon=True).start()

    def _on_scan(self, names):
        if names is None:
            return
        want = [p for p in self.profiles() if p["exe"].lower() in names]
        keys = [p["exe"].lower() for p in want]
        stack = [k for k in self.stack if k in keys] + [k for k in keys if k not in self.stack]
        first, self._first = self._first, False
        old = self.stack[-1] if self.stack else None
        self.stack = stack
        top = stack[-1] if stack else None
        if top == old and not first:
            return
        if top is None:
            self.restore()
        else:
            self.apply(next(p for p in want if p["exe"].lower() == top))

    def apply(self, p):
        w, cfg = self.win, self.win.cfg
        if self.active and self.active != p["exe"].lower():
            self.restore(quiet=True)
        base = cfg.get("profile_base")
        if base is None:
            base = cfg["profile_base"] = {"keyboard": copy.deepcopy(cfg["keyboard"]), "mouse": copy.deepcopy(cfg["mouse"]),
                                          "orgb": copy.deepcopy(cfg["openrgb"].get("devices", {})),
                                          "strips": copy.deepcopy(cfg.get("strips", [])), "mon": {}, "light": False,
                                          "filter": False, "eq": False}
        settings_save(cfg)
        self.active = p["exe"].lower()
        combo = next((c for c in list(combos_PRESETS) + list(cfg.get("combos", [])) if c.get("name") == p.get("combo")), None)
        if combo:
            base["light"] = True; settings_save(cfg)
            w.apply_combo(combo)
        mp = w.monitor
        if p.get("brightness") is not None or p.get("contrast") is not None:
            def mon():
                offs = cfg.get("display", {}).get("offsets", {})
                for m in display_monitors():
                    ctl = display_controls(m["dev"], ("brightness", "contrast"))
                    for key in ("brightness", "contrast"):
                        val = p.get(key)
                        if val is None or key not in ctl:
                            continue
                        base["mon"].setdefault(m["dev"], {}).setdefault(key, ctl[key][0])
                        settings_save(cfg)
                        new = round((val + (offs.get(m["dev"], 0) if key == "brightness" else 0)) * ctl[key][1] / 100)
                        display_set_control(m["dev"], key, max(0, min(ctl[key][1], new)), "laptop" in ctl)
            mp.run(mon)
        if p.get("filter") in ("on", "off"):
            base["filter"] = True; mp._ov = p["filter"] == "on"; mp.apply_filter()
        if p.get("eq") is not None:
            base["eq"] = True
            eq = cfg["eq"]
            gains = [0] * len(eq["gains"]) if p["eq"] == "off" else eq_PRESETS.get(p["eq"], eq["gains"])
            w.run(_eq_apply, eq, gains, p["eq"] != "off")
        settings_save(cfg)
        w.toast_text(f"Profil: {p.get('name') or p['exe']}")

    def restore(self, quiet=False):
        w, cfg = self.win, self.win.cfg
        base = cfg.pop("profile_base", None)
        self.active = None
        if not base:
            return
        if base.get("light"):
            cfg["keyboard"], cfg["mouse"] = base["keyboard"], base["mouse"]
            cfg["openrgb"]["devices"], cfg["strips"] = base["orgb"], base["strips"]
        settings_save(cfg)
        if base.get("light"):
            w.kb.load(cfg["keyboard"]); w.ms.load(cfg["mouse"])
            w.apply_saved(); w.strips.render(); w.strips.apply_saved(); w.rgb.apply_saved()
        mp = w.monitor
        if base.get("mon"):
            def mon():
                for dev, vals in base["mon"].items():
                    ctl = display_controls(dev, vals)
                    for key, v in vals.items():
                        display_set_control(dev, key, v, "laptop" in ctl)
            mp.run(mon)
        if base.get("filter"):
            mp._ov = None; mp.apply_filter()
        if base.get("eq"):
            w.run(_eq_apply, cfg["eq"], cfg["eq"].get("gains"), cfg["eq"].get("enabled"))
        if not quiet:
            w.toast_text("A mentett beállítások visszaálltak")


class ProfileDialog(QDialog):
    def __init__(self, win, p=None):
        super().__init__(win)
        p = p or {}
        self.setWindowTitle("Programprofil"); self.setMinimumWidth(480)
        lay = QVBoxLayout(self); lay.setSpacing(8)
        lay.addWidget(_title("Név"))
        self.name = QLineEdit(p.get("name", "")); self.name.setPlaceholderText("pl. Játék"); lay.addWidget(self.name)
        lay.addWidget(_title("Program", "Amikor ez a program elindul, a profil érvényesül; amikor kilép, minden visszaáll."))
        row = QHBoxLayout(); self.exe = QComboBox(); self.exe.setEditable(True)
        skip = {"system", "registry", "svchost.exe", "conhost.exe", "dwm.exe", "csrss.exe", "wininit.exe", "services.exe",
                "lsass.exe", "smss.exe", "fontdrvhost.exe", "system idle process", "memory compression", "kheta tool.exe"}
        try:
            names = sorted({(x.info["name"] or "") for x in psutil.process_iter(["name"])} - skip - {""}, key=str.lower)
        except Exception:  # noqa: BLE001
            names = []
        self.exe.addItems(names)
        self.exe.setCurrentText(p.get("exe", ""))
        row.addWidget(self.exe, 1)
        row.addWidget(_btn("Tallózás…", fn=self._browse)); lay.addLayout(row)
        lay.addWidget(_title("Világítás", "Egy mentett vagy beépített kombó kerül az eszközökre (billentyűzet, egér, RGB, szalagok)."))
        self.combo = QComboBox(); self.combo.addItem("Nem változik", None)
        for c in list(combos_PRESETS) + list(win.cfg.get("combos", [])):
            self.combo.addItem(c["name"], c["name"])
        self.combo.setCurrentIndex(max(0, self.combo.findData(p.get("combo")))); lay.addWidget(self.combo)
        self.sl = {}
        for key, title in (("brightness", "Monitor fényereje"), ("contrast", "Monitor kontrasztja")):
            r = QHBoxLayout(); ck = QCheckBox(title); ck.setChecked(p.get(key) is not None); r.addWidget(ck)
            s = QSlider(Qt.Horizontal); s.setRange(0, 100); s.setValue(p.get(key) if p.get(key) is not None else 70); s.setEnabled(ck.isChecked())
            v = QLabel(f"{s.value()}%"); v.setMinimumWidth(44)
            s.valueChanged.connect(lambda x, v=v: v.setText(f"{x}%")); ck.toggled.connect(s.setEnabled)
            r.addWidget(s, 1); r.addWidget(v); lay.addLayout(r); self.sl[key] = (ck, s)
        lay.addWidget(_title("Éjszakai szűrő"))
        self.flt = QComboBox(); self.flt.addItem("Nem változik", None); self.flt.addItem("Bekapcsolva", "on"); self.flt.addItem("Kikapcsolva", "off")
        self.flt.setCurrentIndex(max(0, self.flt.findData(p.get("filter")))); lay.addWidget(self.flt)
        lay.addWidget(_title("Hangszínszabályzó (EQ)"))
        self.eq = QComboBox(); self.eq.addItem("Nem változik", None); self.eq.addItem("Kikapcsolva", "off")
        for n in eq_PRESETS:
            self.eq.addItem(n, n)
        self.eq.setCurrentIndex(max(0, self.eq.findData(p.get("eq")))); lay.addWidget(self.eq)
        bb = QHBoxLayout(); bb.addStretch(1)
        bb.addWidget(_btn("Mégse", fn=self.reject)); bb.addWidget(_btn("Mentés", "primary", self._ok)); lay.addLayout(bb)

    def _browse(self):
        f, _ = QFileDialog.getOpenFileName(self, "Program kiválasztása", "", "Programok (*.exe);;Minden fájl (*)" if IS_WIN else "")
        if f:
            self.exe.setCurrentText(os.path.basename(f))

    def _ok(self):
        if not self.exe.currentText().strip():
            QMessageBox.information(self, "Programprofil", "Add meg a program nevét (pl. game.exe)."); return
        self.accept()

    def result_profile(self, old=None):
        exe = self.exe.currentText().strip()
        d = {"name": self.name.text().strip() or exe, "exe": exe, "on": (old or {}).get("on", True), "combo": self.combo.currentData(),
             "filter": self.flt.currentData(), "eq": self.eq.currentData()}
        for key, (ck, s) in self.sl.items():
            d[key] = s.value() if ck.isChecked() else None
        return d


class ProfilePage(Page):
    def __init__(self, win):
        super().__init__(win, "profiles", "Programprofilok", "Egy programhoz kötött beállítások: indulásakor érvényesülnek, kilépésekor minden visszaáll")
        self.pill.hide()
        c, l = card("Hogyan működik?")
        l.addWidget(_hint("Adj meg egy programot (pl. egy játékot), és hogy ilyenkor mi változzon: a világítás, a monitor fényereje és kontrasztja, "
                          "az éjszakai szűrő, a hangszínszabályzó. Amint a program elindul, ezek érvényesülnek; amikor kilép, minden "
                          "visszaáll arra, ami előtte volt (a mentett beállításra)."))
        self.state = QLabel(""); self.state.setStyleSheet("font-size:14px;font-weight:600;"); l.addWidget(self.state)
        self.outer.addWidget(c)
        self.list = QVBoxLayout(); self.list.setSpacing(12); self.outer.addLayout(self.list)
        r = QHBoxLayout(); r.addWidget(_btn("+  Új profil", "primary", self.add)); r.addStretch(1); self.outer.addLayout(r)
        self.outer.addStretch(1)
        self.enable_reset(("app_profiles",), "Az összes programprofil törlődik.")
        self.render()
        self.tm = QTimer(self); self.tm.setInterval(1500); self.tm.timeout.connect(self._state); self.tm.start()

    def _state(self):
        a = self.win.pmgr.active if hasattr(self.win, "pmgr") else None
        p = next((x for x in self.win.cfg.get("app_profiles", []) if x.get("exe", "").lower() == a), None) if a else None
        self.state.setText(f"Most aktív: {p.get('name') or p['exe']}" if p else "Most nincs aktív profil")

    def summary(self, p):
        bits = []
        if p.get("combo"):
            bits.append(f"Világítás: {p['combo']}")
        if p.get("brightness") is not None:
            bits.append(f"Fényerő: {p['brightness']}%")
        if p.get("contrast") is not None:
            bits.append(f"Kontraszt: {p['contrast']}%")
        if p.get("filter"):
            bits.append("Éjszakai szűrő: bekapcsolva" if p["filter"] == "on" else "Éjszakai szűrő: kikapcsolva")
        if p.get("eq"):
            bits.append("EQ: kikapcsolva" if p["eq"] == "off" else f"EQ: {p['eq']}")
        return " · ".join(bits) or "Nincs változtatás megadva."

    def render(self):
        _clear(self.list)
        lst = self.win.cfg.setdefault("app_profiles", [])
        if not lst:
            c, l = card(); l.addWidget(_hint("Még nincs profil. Kattints az „Új profil” gombra.")); self.list.addWidget(c)
        for i, p in enumerate(lst):
            c, l = card()
            row = QHBoxLayout()
            t = QLabel(f"{p.get('name') or p['exe']}  ·  {p['exe']}"); t.setStyleSheet("font-size:14px;font-weight:600;"); t.setWordWrap(True)
            row.addWidget(t, 1)
            ck = QCheckBox("Bekapcsolva"); ck.setChecked(p.get("on", True)); ck.toggled.connect(lambda on, n=i: self.toggle(n, on)); row.addWidget(ck)
            row.addWidget(_btn("Szerkesztés", fn=lambda _=False, n=i: self.edit(n))); row.addWidget(_btn("Törlés", fn=lambda _=False, n=i: self.delete(n)))
            l.addLayout(row); l.addWidget(_hint(self.summary(p)))
            self.list.addWidget(c)

    def _save(self):
        settings_save(self.win.cfg); self.render()

    def add(self):
        d = ProfileDialog(self.win)
        if d.exec():
            self.win.cfg.setdefault("app_profiles", []).append(d.result_profile()); self._save()

    def edit(self, i):
        old = self.win.cfg["app_profiles"][i]
        d = ProfileDialog(self.win, old)
        if d.exec():
            self.win.cfg["app_profiles"][i] = d.result_profile(old); self._save()

    def delete(self, i):
        if QMessageBox.question(self, "Profil törlése", "Törlöd ezt a profilt?") == QMessageBox.Yes:
            del self.win.cfg["app_profiles"][i]; self._save()

    def toggle(self, i, on):
        self.win.cfg["app_profiles"][i]["on"] = on; settings_save(self.win.cfg)


# ------------------------------------------------------------------ program network use (estimate)
class NetAppsCard(QFrame):
    """Which programs talk to the network right now: programs with an open connection, ordered by their data rate."""
    bridge_sig = Signal(object)

    def __init__(self, win):
        super().__init__()
        self.win, self.prev, self.busy = win, {}, False
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(8)
        t = QLabel("Hálózathasználat programonként"); t.setObjectName("cardTitle"); lay.addWidget(t)
        lay.addWidget(_hint("Azok a programok, amelyeknek most nyitott hálózati kapcsolata van, adatforgalom szerint rendezve. "
                            "Becsült érték: a Windows programonként csak a teljes (hálózati és lemez-) forgalmat adja meg."))
        self.rows = QVBoxLayout(); self.rows.setSpacing(4); lay.addLayout(self.rows)
        self.bridge_sig.connect(self._show)
        self.tm = QTimer(self); self.tm.setInterval(2000); self.tm.timeout.connect(self._poll)

    def showEvent(self, e):
        super().showEvent(e); self.tm.start(); self._poll()

    def hideEvent(self, e):
        super().hideEvent(e); self.tm.stop(); self.prev = {}

    def _poll(self):
        if self.busy:
            return
        self.busy = True

        def work():
            out = []
            try:
                conns = {}
                for c in psutil.net_connections(kind="inet"):
                    if c.pid and c.raddr and c.status == "ESTABLISHED":
                        conns[c.pid] = conns.get(c.pid, 0) + 1
                now = time.time(); cur = {}
                for pid, n in conns.items():
                    try:
                        p = psutil.Process(pid); io = p.io_counters()
                        cur[pid] = (p.name(), io.read_bytes + io.write_bytes + getattr(io, "other_bytes", 0), n)
                    except (psutil.Error, OSError):
                        continue
                dt = now - self.prev.get("t", now)
                for pid, (name, tot, n) in cur.items():
                    old = self.prev.get(pid)
                    rate = (tot - old) / dt if old is not None and dt > 0.5 else 0
                    out.append((name, max(0, rate), n))
                self.prev = {"t": now, **{pid: v[1] for pid, v in cur.items()}}
            except Exception:  # noqa: BLE001
                out = []
            self.busy = False; self.bridge_sig.emit(out)
        threading.Thread(target=work, daemon=True).start()

    def _show(self, rows):
        agg = {}
        for name, rate, n in rows:
            a = agg.setdefault(name, [0, 0]); a[0] += rate; a[1] += n
        top = sorted(agg.items(), key=lambda kv: -kv[1][0])[:8]
        _clear(self.rows)
        for name, (rate, n) in top:
            r = QHBoxLayout(); a = QLabel(name); r.addWidget(a, 1)
            b = QLabel(f"{human_rate(rate)} · {n} kapcsolat"); b.setObjectName("hint"); b.setMinimumWidth(210); b.setAlignment(Qt.AlignRight); r.addWidget(b)
            r.setContentsMargins(0, 0, 0, 0); w = QWidget(); w.setLayout(r); self.rows.addWidget(w)
        if not top:
            self.rows.addWidget(_hint("Most egy program sem használja a hálózatot"))


# ------------------------------------------------------------------ remote view (browser on the same network)
class WebCard(QFrame):
    """Read-only page with the computer's live values for a phone or another computer on the local network.
    Off by default; the address contains a random secret."""
    PAGE = ("<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            "<title>Kheta Tool</title><body style='background:#141415;color:#eee;font:18px system-ui;margin:0;padding:18px'>"
            "<h2 style='margin:0 0 12px'>Kheta Tool</h2><div id=d></div><script>"
            "async function t(){try{const r=await fetch('data');const j=await r.json();let h='';"
            "for(const [k,v] of j){h+='<div style=\"display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #2a2a2c\">"
            "<span style=color:#a1a1a6>'+k+'</span><b>'+v+'</b></div>'}d.innerHTML=h}catch(e){d.textContent='...'}}t();setInterval(t,2000)"
            "</script>")

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.cfg = win.cfg.setdefault("webview", {})
        self.srv, self.data = None, []
        self.asked, self._busy, self.load = -1e9, False, CpuLoad()
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(8)
        t = QLabel("Távoli nézet (böngészőből)"); t.setObjectName("cardTitle"); lay.addWidget(t)
        lay.addWidget(_hint("A gép adatait (terhelés, memória, hőmérséklet, hálózat) egy telefon vagy másik gép böngészője is mutathatja ugyanazon a "
                            "hálózaton. Csak olvasható, alapból ki van kapcsolva, a cím egy véletlen titkot tartalmaz. A Windows tűzfala "
                            "egyszer engedélyt kérhet."))
        self.sw = _switch("Távoli nézet bekapcsolva", "", self.cfg.get("on", False), self._toggle); lay.addWidget(self.sw)
        self.url = QLabel(""); self.url.setTextInteractionFlags(Qt.TextSelectableByMouse); self.url.setWordWrap(True); lay.addWidget(self.url)
        self.tm = QTimer(self); self.tm.setInterval(2000); self.tm.timeout.connect(self._collect)
        if self.cfg.get("on"):
            QTimer.singleShot(3000, self._start)

    def _collect(self):
        if self._busy or time.monotonic() - self.asked > 15:      # nobody has the page open: nothing to measure
            return
        self._busy = True

        def work():
            try:
                io = psutil.net_io_counters(); dio = psutil.disk_io_counters(); now = time.monotonic()
                old, self._last = getattr(self, "_last", None), (now, io.bytes_recv, io.bytes_sent,
                                                                 dio.read_bytes if dio else 0, dio.write_bytes if dio else 0)
                dt = (now - old[0]) if old else 0
                r = [max(0, (x - y) / dt) if dt > 0.3 else 0 for x, y in zip(self._last[1:], old[1:])] if old else [0, 0, 0, 0]
                vm = psutil.virtual_memory()
                cores = self.load.cores()
                rows = [("Processzor", f"{sum(cores) / max(1, len(cores)):.0f}%"), ("Memória", f"{vm.percent:.0f}%  ({human_bytes(vm.total - vm.available)})"),
                        ("Letöltés", human_rate(r[0])), ("Feltöltés", human_rate(r[1])),
                        ("Lemez olvasás / írás", f"{human_rate(r[2])} / {human_rate(r[3])}")]
                g = (nvidia() or [{}])[0]
                if g.get("load") is not None:
                    rows.insert(1, ("Videókártya", f"{g['load']:.0f}%" + (f"  ·  {g['temp']:.0f} °C" if g.get("temp") is not None else "")))
                    if g.get("power") is not None:
                        rows.append(("Videókártya fogyasztás", f"{g['power']:.0f} W"))
                rows.append(("Gép működik", human_uptime(time.time() - psutil.boot_time())))
                self.data = [[tr(k), v] for k, v in rows]
            except Exception:  # noqa: BLE001
                pass
            finally:
                self._busy = False
        threading.Thread(target=work, daemon=True).start()

    def _start(self):
        if self.srv:
            return
        token = self.cfg.setdefault("token", secrets.token_urlsafe(9)); card_ = self
        port = int(self.cfg.get("port", 8765))

        class H(http.server.BaseHTTPRequestHandler):
            timeout = 10          # a client that says nothing must not keep its thread for ever

            def do_GET(self):
                p = self.path.split("?")[0]
                if p.startswith(f"/{token}"):
                    card_.asked = time.monotonic()
                if p == f"/{token}/data":
                    body, ct = json.dumps(card_.data).encode(), "application/json"
                elif p in (f"/{token}", f"/{token}/"):
                    body, ct = card_.PAGE.encode(), "text/html; charset=utf-8"
                    if not p.endswith("/"):
                        self.send_response(301); self.send_header("Location", f"/{token}/"); self.end_headers(); return
                else:
                    self.send_error(404); return
                self.send_response(200); self.send_header("Content-Type", ct); self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store"); self.end_headers(); self.wfile.write(body)

            def log_message(self, *a):
                pass

        class S(socketserver.ThreadingMixIn, http.server.HTTPServer):
            daemon_threads = True
            allow_reuse_address = not IS_WIN      # on Windows "reuse" lets two programs share one port
        try:
            self.srv = S(("0.0.0.0", port), H)
        except OSError as e:
            self.url.setText(f"Nem sikerült elindítani: {e}"); return
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.tm.start(); self._collect()
        import socket
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as so:
                so.connect(("10.255.255.255", 1)); ip = so.getsockname()[0]
        except OSError:
            ip = "…"
        self.url.setText(f"Cím a böngészőben: http://{ip}:{port}/{token}/")

    def _toggle(self, on):
        self.cfg["on"] = on; settings_save(self.win.cfg)
        if on:
            self._start()
        else:
            self.stop()

    def stop(self):
        if self.srv:
            srv, self.srv = self.srv, None
            srv.shutdown(); srv.server_close()          # returns within half a second; the port is free afterwards
        self.tm.stop(); self.url.setText("")


# ==============================================================================
# devices/gear.py
# ==============================================================================
# Extended support: battery, DPI, polling rate, sidetone, colours ... of mice, keyboards, headsets and desk lamps of other
# makers, over their own USB commands. Written from the documented protocols (OpenRazer, Solaar, rivalcfg, HeadsetControl,
# QMK/VIA, litra-rs - see THIRD_PARTY_NOTICES.md); no code was taken from them.
#
# Rules: only exactly recognised products (vendor + product number + the collection meant for commands), nothing is sent
# before the user presses something, and a value that can be read is read back after it was set.
import re
import time

import hid

# product, highest DPI, id of the DPI command, polling type (2 = up to 8000 Hz), ids of polling write / read / battery,
# c = tells charging, v = other DPI store, name
RAZER_MICE = """
0024 6400 FF 1 FF FF FF c- Mamba 2012 (USB)
0025 6400 FF 1 FF FF FF c- Mamba 2012 (2.4 GHz)
002F 6400 FF 1 FF FF - -v Imperator
0032 8200 FF 1 FF FF FF c- Ouroboros
0034 8200 FF 1 FF FF - -- Taipan
0039 6400 FF 1 FF FF - -v Orochi 2013
003E 8200 FF 1 FF FF FF c- Naga Epic Chroma
003F 8200 FF 1 FF FF FF c- Naga Epic Chroma Dock
0040 8200 FF 1 FF FF - -- Naga 2014
0043 10000 FF 1 FF FF - -- DeathAdder Chroma
0044 16000 FF 1 3F FF FF c- Mamba (USB)
0045 16000 FF 1 3F FF FF c- Mamba (2.4 GHz)
0046 16000 FF - - - - -- Mamba TE (USB)
0048 8200 FF 1 FF FF - -- Orochi Chroma
004C 16000 FF - - - - -- Diamondback Chroma
004F 2000 FF 1 FF FF - -- DeathAdder 2000
0050 16000 3F 1 3F 3F - -- Naga Hex V2
0053 16000 FF 1 FF FF - -- Naga Chroma
0054 3500 FF 1 FF FF - -- DeathAdder 3500
0059 16000 3F 1 3F 3F 3F c- Lancehead (USB)
005A 16000 3F 1 3F 3F 3F c- Lancehead (2.4 GHz)
005B 5000 FF 1 FF FF - -- Abyssus V2
005C 16000 3F 1 3F 3F - -- DeathAdder Elite
005E 2000 FF 1 FF FF - -- Abyssus 2000
005F 2000 FF 1 FF FF - -- DeathAdder 2000
0060 16000 3F 1 3F 3F - -- Lancehead TE (USB)
0062 7200 1F 1 1F 1F 1F -- Atheris (2.4 GHz)
0064 16000 3F 1 3F 3F - -- Basilisk
0065 6400 3F 1 3F 3F - -- Basilisk Essential
0067 16000 FF 1 FF FF - -- Naga Trinity
006A 7200 FF 1 FF FF - -- Abyssus Elite D.Va Edition
006B 7200 FF 1 FF FF - -- Abyssus Essential
006C 16000 1F 1 FF FF - -- Mamba Elite
006E 6400 FF 1 FF FF - -- DeathAdder Essential
006F 16000 3F 1 3F 3F 1F c- Lancehead Wireless (2.4 GHz)
0070 16000 3F 1 3F 3F 1F c- Lancehead Wireless (USB)
0071 6400 FF 1 FF FF - -- DeathAdder Essential White Edition
0072 16000 3F 1 3F 3F 3F c- Mamba Wireless (2.4 GHz)
0073 16000 3F 1 3F 3F 3F c- Mamba Wireless (USB)
0077 16000 1F 1 1F 1F 1F c- Pro Click (2.4 GHz)
0078 16000 FF 1 FF FF - -- Viper
007A 20000 FF 1 FF FF FF c- Viper Ultimate (USB)
007B 20000 FF 1 FF FF FF c- Viper Ultimate (2.4 GHz)
007C 20000 3F 1 3F 3F 3F c- DeathAdder V2 Pro (USB)
007D 20000 3F 1 3F 3F 3F c- DeathAdder V2 Pro (2.4 GHz)
0080 16000 1F 1 1F 1F 1F c- Pro Click (USB)
0083 16000 FF 1 FF FF FF -- Basilisk X HyperSpeed
0084 20000 3F 1 3F 3F - -- DeathAdder V2
0085 20000 1F 1 1F 1F - -- Basilisk V2
0086 20000 1F 1 1F FF 1F c- Basilisk Ultimate (USB)
0088 20000 1F 1 1F FF 1F c- Basilisk Ultimate (2.4 GHz)
008A 8500 FF 1 FF FF - -- Viper Mini
008C 8500 3F 1 3F 3F - -- DeathAdder V2 Mini
008D 20000 1F 1 1F 1F - -- Naga Left Handed 2020
008F 20000 1F 1 1F 1F 1F c- Naga Pro (USB)
0090 20000 1F 1 1F 1F 1F c- Naga Pro (2.4 GHz)
0091 20000 FF 2a FF 1F - -- Viper 8K
0094 18000 1F 1 1F 1F 1F -- Orochi V2 (2.4 GHz)
0095 18000 1F 1 1F 1F 1F -- Orochi V2 Bluetooth
0096 18000 1F 1 1F 1F - -- Naga X
0098 6400 FF 1 FF FF - -- DeathAdder Essential 2021
0099 26000 1F 1 1F 1F - -- Basilisk V3
009A 12000 1F 1 1F 1F 1F c- Pro Click Mini (2.4 GHz)
009C 14000 1F 1 1F 1F 1F -- DeathAdder V2 X HyperSpeed
009E 30000 1F 2 1F 1F 1F c- Viper Mini SE (USB)
009F 30000 1F 2 1F 1F 1F c- Viper Mini SE (2.4 GHz)
00A1 8500 1F 1 1F 1F - -- DeathAdder V2 Lite
00A3 8500 FF 1 FF FF - -- Cobra
00A5 30000 1F 1 1F 1F 1F c- Viper V2 Pro (USB)
00A6 30000 1F 1 1F 1F 1F c- Viper V2 Pro (2.4 GHz)
00A7 30000 1F 1 1F 1F 1F c- Naga V2 Pro (USB)
00A8 30000 1F 1 1F 1F 1F c- Naga V2 Pro (2.4 GHz)
00AA 30000 1F 1 1F 1F 1F c- Basilisk V3 Pro (USB)
00AB 30000 1F 1 1F 1F 1F c- Basilisk V3 Pro (2.4 GHz)
00AF 30000 1F 1 1F 1F 1F c- Cobra Pro (USB)
00B0 30000 1F 1 1F 1F 1F c- Cobra Pro (2.4 GHz)
00B2 30000 1F 2 1F 1F - -- DeathAdder V3
00B3 30000 1F 2a FF 1F 1F c- HyperPolling Dongle (2.4 GHz)
00B4 30000 1F 1 1F 1F 1F -- Naga V2 HyperSpeed (2.4 GHz)
00B6 35000 1F 1 1F 1F 1F c- DeathAdder V3 Pro (USB)
00B7 35000 1F 1 1F 1F 1F c- DeathAdder V3 Pro (2.4 GHz)
00B8 30000 1F 1 1F 1F 1F -- Viper V3 HyperSpeed
00B9 18000 1F 1 1F 1F 1F -- Basilisk V3 X HyperSpeed
00BE 45000 1F 2 1F 1F 1F c- DeathAdder V4 Pro (USB)
00BF 45000 1F 2 1F 1F 1F c- DeathAdder V4 Pro (2.4 GHz)
00C0 35000 1F 1 1F 1F 1F c- Viper V3 Pro (USB)
00C1 35000 1F 2 1F 1F 1F c- Viper V3 Pro (2.4 GHz)
00C2 35000 1F 1 1F 1F 1F c- DeathAdder V3 Pro (USB)
00C3 35000 1F 2a FF 1F 1F c- DeathAdder V3 Pro (2.4 GHz)
00C4 26000 1F 1 1F 1F 1F c- DeathAdder V3 HyperSpeed (USB)
00C5 26000 1F 1 1F 1F 1F c- DeathAdder V3 HyperSpeed (2.4 GHz)
00C7 30000 1F 1 1F 1F 1F c- Pro Click V2 Vertical Edition (USB)
00C8 30000 1F 1 1F 1F 1F c- Pro Click V2 Vertical Edition (2.4 GHz)
00CB 35000 1F 1 1F 1F 1F -- Basilisk V3 35K
00CC 35000 1F 1 1F 1F 1F c- Basilisk V3 Pro 35K (USB)
00CD 35000 1F 1 1F 1F 1F c- Basilisk V3 Pro 35K (2.4 GHz)
00D0 30000 1F 1 1F 1F 1F c- Pro Click V2 (USB)
00D1 30000 1F 1 1F 1F 1F c- Pro Click V2 (2.4 GHz)
00D3 18000 1F 1 1F 1F 1F -- Basilisk Mobile (USB)
00D4 18000 1F 1 1F 1F 1F -- Basilisk Mobile (2.4 GHz)
00D6 35000 1F 1 1F 1F 1F c- Basilisk V3 Pro 35K Phantom Green Edition (USB)
00D7 35000 1F 1 1F 1F 1F c- Basilisk V3 Pro 35K Phantom Green Edition (2.4 GHz)
00DA 26000 1F 1 1F 1F 1F c- Cobra HyperSpeed (USB)
00DB 26000 1F 1 1F 1F 1F c- Cobra HyperSpeed (2.4 GHz)
00DE 35000 1F 1 1F 1F 1F c- Viper V3 Pro SE (USB)
00DF 35000 1F 1 1F 1F 1F c- Viper V3 Pro SE (2.4 GHz)
00E0 18000 1F 1 1F 1F 1F -- Orochi V2 2026 (2.4 GHz)
00E5 50000 1F 2 1F 1F 1F c- Viper V4 Pro (USB)
00E6 50000 1F 2 1F 1F 1F c- Viper V4 Pro (2.4 GHz)
"""

STEEL_CORE = bytes.fromhex("0406080b0d0f121416191b1d20222427292b2e30323437393b3e40424547494c4e505355575a5c5e616365686a6c6f717376787a7d7f818486888b8d8f929496999b9da0a2a4a7a9abadb0b2b4b7b9bcbec0c3c5")      # 200, 300, ... 8500 DPI
STEEL_AIR = bytes.fromhex("00020304050607090a0b0c0d0e1011121314161718191a1b1d1e1f20212325262728292a2c2d2e2f30323334353638393a3b3c3e3f40414244454647484a4b4c4d4e5051525354565758595a5c5d5e5f60626364656668696a6b6c6e6f70717274757677787a7b7c7d7e8081828384868788898a8c8d8e8f90929394959698999a9b9c9e9fa0a1a2a4a5a6a7a8aaabacadaeb0b1b2b3b4b5b6b7b8b9babbbcbdbfc0c2c3c4c5c6c7c9cacbcccdcfd0d1d2d3d5d6")      # 100, 200, ... 18000 DPI

STEEL_MICE = (    # name, {product: flag of the radio mode}, interface, DPI, polling rate, colours, brightness, first, save, battery, length
    ("Aerox 3", {0x1836: 0}, 3,
     (["2d"], (200, 8500, 100), "core", 1, "n", 1, ""),
     ("2b", {125: 4, 250: 3, 500: 2, 1000: 1}), [("2101", ""), ("2102000000", ""), ("2104000000000000", "")],
     (["23"], 100, 1), [], "1100", "", 0),
    ("Aerox 3 Wireless", {0x183A: 0, 0x187A: 0, 0x1838: 0x40, 0x1878: 0x40}, 3,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 3, 250: 2, 500: 1, 1000: 0}), [("210100", ""), ("210101", ""), ("210102", "")],
     None, [], "1100", "a", 0),
    ("Aerox 5", {0x1850: 0}, 3,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 4, 250: 3, 500: 2, 1000: 1}), [("2101", ""), ("2102000000", ""), ("2104000000000000", "")],
     (["23"], 100, 1), [], "1100", "", 0),
    ("Aerox 5 Wireless", {0x1854: 0, 0x185E: 0, 0x1862: 0, 0x1852: 0x40, 0x185C: 0x40, 0x1860: 0x40}, 3,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 3, 250: 2, 500: 1, 1000: 0}), [("210100", ""), ("210101", ""), ("210102", "")],
     None, [], "1100", "a", 0),
    ("Aerox 9 Wireless", {0x185A: 0, 0x1876: 0, 0x1858: 0x40, 0x1874: 0x40}, 3,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 3, 250: 2, 500: 1, 1000: 0}), [("210100", ""), ("210101", ""), ("210102", "")],
     None, [], "1100", "a", 0),
    ("Kana v2", {0x137A: 0}, 0,
     (["0301", "0302"], {400: 8, 800: 7, 1200: 6, 1600: 5, 2000: 4, 2400: 3, 3200: 2, 4000: 1}, None, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     (["0501", "0502"], {"off": 1, "low": 2, "medium": 3, "high": 4}, 1), [], "0900", "", 0),
    ("Kinzu v2", {0x1366: 0, 0x1378: 0}, 0,
     (["0301", "0302"], {400: 4, 800: 3, 1600: 2, 3200: 1}, None, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "0900", "", 0),
    ("Prime", {0x182E: 0, 0x182A: 0, 0x1856: 0}, 0,
     (["61"], (50, 18000, 50), 1, 2, "n", 0, ""),
     ("5d", {125: 4, 250: 3, 500: 2, 1000: 1}), [("6201", "000000000000000000000000000000ff")],
     (["5f"], 256, 2), [], "59", "", 0),
    ("Prime Mini", {0x184D: 0}, 3,
     (["2d"], (50, 18000, 50), 1, 2, "n", 0, ""),
     ("2b", {125: 4, 250: 3, 500: 2, 1000: 1}), [("2100", "")],
     None, [], "1100", "", 0),
    ("Prime+", {0x182C: 0}, 0,
     (["61"], (50, 18000, 50), 1, 2, "n", 0, ""),
     ("5d", {125: 4, 250: 3, 500: 2, 1000: 1}), [("6201", "000000000000000000000000000000ff")],
     (["5f"], 256, 2), [], "59", "", 0),
    ("Prime Wireless", {0x1842: 0, 0x184A: 0, 0x1840: 0x40, 0x1848: 0x40}, 3,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 3, 250: 2, 500: 1, 1000: 0}), [("210100", "")],
     None, [], "1100", "a", 0),
    ("Rival 100 / Rival 105", {0x1702: 0, 0x170A: 0, 0x170B: 0, 0x170C: 0, 0x1814: 0}, 0,
     (["0301", "0302"], {250: 8, 500: 7, 1000: 6, 1250: 5, 1500: 4, 1750: 3, 2000: 2, 4000: 1}, None, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [("0500", "")],
     None, ["070001"], "0900", "", 0),
    ("Rival 110 / Rival 106", {0x1729: 0, 0x1816: 0, 0x1810: 0}, 0,
     (["0301", "0302"], (200, 7200, 100), "core", 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [("0500", "")],
     None, ["070001"], "0900", "", 32),
    ("Rival 3", {0x1824: 0, 0x184C: 0}, 3,
     (["0b00"], (200, 8500, 100), "core", 1, "n", 1, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [("050001", "64"), ("050002", "64"), ("050003", "64"), ("050004", "64")],
     None, ["060004"], "0900", "", 0),
    ("Rival 300 / Rival", {0x1384: 0, 0x1392: 0, 0x1710: 0, 0x1712: 0, 0x171C: 0, 0x1394: 0, 0x171A: 0, 0x1716: 0, 0x1714: 0, 0x1718: 0}, 0,
     (["0301", "0302"], (50, 6500, 50), 1, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [("0801", ""), ("0802", "")],
     None, ["070101", "070201"], "0900", "", 0),
    ("Rival 310", {0x1720: 0, 0x171E: 0, 0x1736: 0}, 0,
     (["530001", "530002"], (100, 12000, 100), 0, 1, "one", 0, "0042"),
     ("5400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "5900", "", 0),
    ("Rival 3 Gen 2", {0x1870: 0}, 3,
     (["34"], (200, 8500, 100), "core", 1, "xyxy", 0, ""),
     ("2b", {125: 4, 250: 3, 500: 2, 1000: 1}), [("2101", ""), ("2102000000", ""), ("2104000000000000", "")],
     (["23"], 100, 1), [], "1100", "", 0),
    ("Rival 3 Wireless", {0x1830: 0}, 3,
     (["20"], (100, 18000, 100), "air", 2, "n", 1, ""),
     ("17", {125: 3, 250: 2, 500: 1, 1000: 0}), [],
     None, [], "09", "r", 0),
    ("Rival 3 Wireless Gen 2", {0x1872: 0}, 3,
     (["2c"], (100, 18000, 100), "air", 1, "xxyy", 1, ""),
     ("17", {125: 3, 250: 2, 500: 1, 1000: 0}), [],
     None, [], "09", "r", 0),
    ("Rival 5", {0x183C: 0, 0x183E: 0}, 0,
     (["2d"], (100, 18000, 100), "air", 1, "n", 0, ""),
     ("2b", {125: 4, 250: 3, 500: 2, 1000: 1}), [("210100", ""), ("210200000000", ""), ("210400000000000000", ""), ("210800000000000000000000", ""), ("211000000000000000000000000000", ""), ("212000000000000000000000000000000000", ""), ("214000000000000000000000000000000000000000", ""), ("218000000000000000000000000000000000000000000000", ""), ("210001000000000000000000000000000000000000000000000000", ""), ("210002000000000000000000000000000000000000000000000000000000", "")],
     (["23"], {"100": 100, "75": 50, "50": 25, "25": 12, "0": 0}, 1), [], "1100", "", 0),
    ("Rival 500", {0x170E: 0}, 0,
     (["030001", "030002"], (100, 12000, 100), 0, 1, "one", 0, "0042"),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "0900", "", 0),
    ("Rival 600", {0x1724: 0, 0x172E: 0}, 0,
     (["030001", "030002"], (100, 12000, 100), 0, 1, "one", 0, "0042"),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "0900", "", 0),
    ("Rival 650 Wireless", {0x172B: 0, 0x1726: 0}, 0,
     (["1501", "1502"], (100, 12000, 100), 0, 1, "one", 0, ""),
     ("17", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "09", "r", 0),
    ("Rival 700 / Rival 710", {0x1700: 0, 0x1730: 0}, 0,
     (["030001", "030002"], (100, 12000, 100), 0, 1, "one", 0, "0042"),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "0900", "", 0),
    ("Rival 95 / Rival 100 PC Bang", {0x1706: 0, 0x1707: 0, 0x1704: 0, 0x1708: 0}, 0,
     (["0301", "0302"], {250: 8, 500: 7, 1000: 6, 1250: 5, 1500: 4, 1750: 3, 2000: 2, 4000: 1}, None, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "0900", "", 0),
    ("Sensei 310", {0x1722: 0}, 0,
     (["530001", "530002"], (100, 12000, 100), 0, 1, "one", 0, "0042"),
     ("5400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "5900", "", 0),
    ("Sensei [RAW]", {0x1369: 0, 0x1362: 0, 0x136D: 0, 0x136F: 0, 0x1380: 0, 0x1390: 0}, 0,
     (["0301", "0302"], (90, 5670, 90), 1, 1, "one", 0, ""),
     ("0400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     (["0501"], {"off": 1, "low": 2, "medium": 3, "high": 4}, 1), [], "0900", "", 0),
    ("Sensei TEN", {0x1832: 0, 0x1834: 0}, 0,
     (["5500"], (50, 18000, 50), 1, 2, "flag", 1, ""),
     ("5400", {125: 4, 250: 3, 500: 2, 1000: 1}), [],
     None, [], "5900", "", 0),
)

STEEL_WORDS = {"off": "Kikapcsolva", "low": "Halvány", "medium": "Közepes", "high": "Erős"}


class GearError(RuntimeError):
    pass


NO_ANSWER = "Az eszköz nem válaszol. Kapcsold be, ébreszd fel (mozdítsd meg), majd próbáld újra."


def _iface(d):
    """Number of the USB interface of an entry of hid_list."""
    n = d.get("interface_number")
    if n is None:
        m = re.search(r"[&_]mi_([0-9a-f]{2})", d["path"].decode(errors="replace").lower())
        return int(m.group(1), 16) if m else 0
    return max(0, n)


class _Port:
    """One open collection. Closed again at once: the maker's own program can go on using it."""
    def __init__(self, path):
        self.h = hid.device()
        try:
            self.h.open_path(path)
        except OSError:
            raise GearError("Nem sikerült megnyitni az eszközt. Zárd be a gyári programját, majd próbáld újra." if IS_WIN else
                            "Nincs jog az eszközhöz: húzd ki és dugd vissza (a telepítő udev-szabálya után).") from None

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.h.close()

    def write(self, data, size=0):
        data = bytes(data)
        if self.h.write(list(data.ljust(size, b"\0"))) < 0:
            raise GearError(NO_ANSWER)

    def feature(self, data, size=0):
        if self.h.send_feature_report(list(bytes(data).ljust(size, b"\0"))) < 0:
            raise GearError(NO_ANSWER)

    def read(self, ms=1000, size=128):
        try:
            return bytes(self.h.read(size, ms) or b"")
        except (OSError, ValueError):
            raise GearError(NO_ANSWER) from None

    def drain(self):
        for _i in range(50):
            if not self.read(1):
                return

    def ask(self, data, size=0, ok=None, ms=1000, feature=False):
        """Writes, then reads until an answer comes that ok() accepts (other reports, e.g. key presses, are skipped)."""
        self.drain()
        (self.feature if feature else self.write)(data, size)
        until = time.monotonic() + ms / 1000
        while True:
            left = int((until - time.monotonic()) * 1000)
            r = self.read(max(1, left)) if left > 0 else b""
            if not r:
                raise GearError(NO_ANSWER)
            if ok is None or ok(r):
                return r


def ctl(cid, label, kind, **kw):
    """A setting of a device: kind = range (lo, hi, step, suffix) / choice (options) / switch / color; value None = unknown."""
    return {"id": cid, "label": label, "kind": kind, "value": None, **kw}


def _rates(hz):
    return [(h, f"{h} Hz") for h in sorted(hz)]


def _near(v, values):
    return min(values, key=lambda x: abs(x - v))


class Gear:
    readable = True                 # False: the device cannot tell its settings, they can only be set

    def __init__(self, name, key, kinds, note=""):
        self.name, self.key, self.kinds, self.note = name, key, set(kinds), note
        self.controls, self.battery = [], None          # battery: (percent or None, charging)

    def read(self):
        """Asks the device; fills self.controls and self.battery."""

    def write(self, cid, value):
        """Sets one value. Returns what the device says it is now, or None when it cannot tell."""


# --------------------------------------------------------------------------- Razer mice (90-byte feature report)
def _razer_table():
    out = {}
    for line in RAZER_MICE.strip().split("\n"):
        pid, top, dpi, q, pw, pr, bat, fl, name = line.split(" ", 8)
        out[int(pid, 16)] = {"name": name, "max": int(top), "dpi": int(dpi, 16), "rate": q, "charging": "c" in fl, "store": "v" in fl,
                             **{k: None if v == "-" else int(v, 16) for k, v in (("pw", pw), ("pr", pr), ("bat", bat))}}
    return out


RAZER = _razer_table()
RAZER_RATE1 = {1000: 1, 500: 2, 125: 8}
RAZER_RATE2 = {8000: 1, 4000: 2, 2000: 4, 1000: 8, 500: 0x10, 125: 0x40}


def razer_packet(tid, cls, cmd, size, args=()):
    p = bytearray(91)                                   # [0] is the report number
    p[2], p[6], p[7], p[8] = tid, size, cls, cmd
    p[9:9 + len(args)] = bytes(args)
    for b in p[3:89]:
        p[89] ^= b
    return bytes(p)


class RazerMouse(Gear):
    def __init__(self, pid, devs):
        self.m = RAZER[pid]
        super().__init__(f"Razer {self.m['name']}", f"1532:{pid:04X}", ("mouse",))
        size = [d for d in devs if d.get("feature_len") == 91]
        self.paths = list(dict.fromkeys(d["path"] for d in (size if any("feature_len" in d for d in devs) else devs)))
        self.good = None

    def _ask(self, tid, cls, cmd, size, args=()):
        q, last = razer_packet(tid, cls, cmd, size, args), NO_ANSWER
        for path in [self.good] if self.good else self.paths:
            try:
                with _Port(path) as p:
                    p.feature(q)
                    for wait in (0.02, 0.03, 0.05, 0.1, 0.2, 0.3):
                        time.sleep(wait)
                        r = bytes(p.h.get_feature_report(0, 91))
                        if len(r) < 91 or r[7] != q[7] or r[8] != q[8] or r[1] in (0, 1):
                            continue                    # still busy, or the answer to an earlier question
                        if r[1] == 2:
                            self.good = path
                            return r[9:89]
                        last = "Az egér nem ismeri ezt a beállítást." if r[1] in (3, 5) else NO_ANSWER
                        break
            except (GearError, OSError, ValueError) as e:
                last = str(e) if isinstance(e, GearError) else last
        raise GearError(last)

    def _dpi(self):
        a = self._ask(self.m["dpi"], 4, 0x85, 7, (1 if self.m["store"] else 0,))
        return a[1] << 8 | a[2]

    def _rate(self):
        two = self.m["rate"].startswith("2")
        a = self._ask(self.m["pr"], 0, 0xC0 if two else 0x85, 1)
        for i in ((1, 0) if two else (0,)):
            hz = next((h for h, c in (RAZER_RATE2 if two else RAZER_RATE1).items() if c == a[i]), None)
            if hz:
                return hz
        return None

    def read(self):
        dpi = ctl("dpi", "DPI", "range", lo=100, hi=self.m["max"], step=50 if self.m["max"] < 20000 else 100)
        dpi["value"] = self._dpi()                      # it always works: a failure here is the device being asleep
        self.controls = [dpi]
        if self.m["rate"] != "-" and self.m["pr"] is not None:
            try:
                self.controls.append({**ctl("rate", "Lekérdezés", "choice", options=_rates(
                    RAZER_RATE2 if self.m["rate"][0] == "2" else RAZER_RATE1)), "value": self._rate()})
            except GearError:
                pass
        if self.m["bat"] is not None:
            try:
                pct = round(self._ask(self.m["bat"], 7, 0x80, 2)[1] / 2.55)
                on = bool(self._ask(self.m["bat"], 7, 0x84, 2)[1]) if self.m["charging"] else False
                self.battery = (pct, on)
            except GearError:
                self.battery = None

    def write(self, cid, v):
        if cid == "dpi":
            hi, lo = v >> 8, v & 255
            self._ask(self.m["dpi"], 4, 5, 7, (1, hi, lo, hi, lo))
            return self._dpi()
        if self.m["rate"].startswith("2"):
            self._ask(self.m["pw"], 0, 0x40, 2, (1 if self.m["rate"].endswith("a") else 0, RAZER_RATE2[v]))
        else:
            self._ask(self.m["pw"], 0, 5, 1, (RAZER_RATE1[v],))
        return self._rate()


# --------------------------------------------------------------------------- SteelSeries mice
class SteelMouse(Gear):
    readable = False

    def __init__(self, pid, row, path):
        name, pids, _iface_no, self.dpi, self.rate, self.colors, self.bri, self.pre, self.save, self.bat, self.pad = row
        self.flag, self.path = pids[pid], path
        super().__init__(f"SteelSeries {name}", f"1038:{pid:04X}", ("mouse",),
                         "Ez az egér nem árulja el a mostani beállításait, csak állítani lehet. A DPI minden szintje ezt az egy "
                         "értéket kapja.")
        self.readable = bool(self.bat)                  # only the battery can be asked
        d = self.dpi[1]
        self.controls = [ctl("dpi", "DPI", "choice", options=[(k, f"{k} DPI") for k in d]) if isinstance(d, dict) else
                         ctl("dpi", "DPI", "range", lo=d[0], hi=d[1], step=d[2]),
                         ctl("rate", "Lekérdezés", "choice", options=_rates(self.rate[1]))]
        if self.colors:
            self.controls.append(ctl("color", "Szín", "color"))
        if self.bri:
            b = self.bri[1]
            self.controls.append(ctl("bri", "Fényerő", "choice", options=[(c, STEEL_WORDS.get(t, f"{t} %")) for t, c in b.items()])
                                 if isinstance(b, dict) else ctl("bri", "Fényerő", "range", lo=0, hi=100, step=1, suffix="%"))

    def _pk(self, cmd, data=b""):
        c = bytes.fromhex(cmd)
        out = bytes([0, c[0] | self.flag]) + c[1:] + bytes(data)
        return out.ljust(self.pad + 1, b"\0") if self.pad else out

    def packets(self, cid, v):
        if cid == "dpi":
            cmds, values, table, width, mode, first, suffix = self.dpi
            if isinstance(values, dict):
                n = values[v]
            else:
                i = (v - values[0]) // values[2]
                n = STEEL_CORE[i] if table == "core" else STEEL_AIR[i] if table == "air" else table + i
            n = n.to_bytes(width, "little")
            if mode == "xyxy":
                d = bytes([1, first]) + n + n
            elif mode == "xxyy":
                d = bytes([1, first]) + n.ljust(5 * width, b"\0") * 2
            else:
                d = n if mode == "one" else bytes([1, first]) + n
            out = [self._pk(c, d + bytes.fromhex(suffix)) for c in cmds]
        elif cid == "rate":
            out = [self._pk(self.rate[0], [self.rate[1][v]])]
        elif cid == "color":
            out = [self._pk(c) for c in self.pre] + [self._pk(c, bytes(v) + bytes.fromhex(s)) for c, s in self.colors]
        else:
            cmds, values, width = self.bri
            n = v if isinstance(values, dict) else round(v * values / 100)
            out = [self._pk(c, n.to_bytes(width, "little")) for c in cmds]
        return out + [self._pk(self.save)]

    def write(self, cid, v):
        with _Port(self.path) as p:
            for d in self.packets(cid, v):
                p.write(d)
                time.sleep(0.05)
        return None

    def read(self):
        if not self.bat:
            return
        cmd = "92" if self.bat == "a" else "aa01"
        with _Port(self.path) as p:
            r = p.ask(self._pk(cmd), ok=(lambda r: len(r) > 1 and r[0] in (0x92, 0xD2)) if self.bat == "a" else
                      lambda r: len(r) > 2, ms=700)
        pct, on = (((r[1] & 0x7F) - 1) * 5, bool(r[1] & 0x80)) if self.bat == "a" else (r[0], bool(r[2]))
        if not 0 <= pct <= 100:
            raise GearError(NO_ANSWER)                  # the mouse itself is switched off
        self.battery = (pct, on)


# --------------------------------------------------------------------------- Logitech HID++ 2.0 (mice, keyboards, receivers)
LOGI_RECEIVERS = {0xC52B, 0xC532, 0xC52F, 0xC518, 0xC51A, 0xC51B, 0xC521, 0xC525, 0xC526, 0xC52E, 0xC531, 0xC534, 0xC535, 0xC537,
                  0xC539, 0xC53A, 0xC53D, 0xC53F, 0xC541, 0xC545, 0xC547, 0xC548, 0xC54D}
LOGI_VOLT = ((4186, 100), (4067, 90), (3989, 80), (3922, 70), (3859, 60), (3811, 50), (3778, 40), (3751, 30), (3717, 20), (3671, 10),
             (3646, 5), (3579, 2), (3500, 0))
LOGI_RATE2 = {0: 125, 1: 250, 2: 500, 3: 1000, 4: 2000, 5: 4000, 6: 8000}


def _between(v, table):
    """Percent from a voltage: straight lines between the known points. table: (mV, %) falling."""
    if v >= table[0][0]:
        return table[0][1]
    for (a, pa), (b, pb) in zip(table, table[1:]):
        if v >= b:
            return round(pb + (pa - pb) * (v - b) / (a - b))
    return 0


def _dpi_values(data):
    """The list a Logitech mouse sends: single values, or value, 0xE000 + step, last."""
    n = [data[i] << 8 | data[i + 1] for i in range(0, len(data) - 1, 2)]
    out, i = [], 0
    while i < len(n) and n[i]:
        if n[i] >> 13 == 7 and out and i + 1 < len(n) and n[i] & 0x1FFF:
            out += range(out[-1] + (n[i] & 0x1FFF), n[i + 1] + 1, n[i] & 0x1FFF)
            i += 2
        else:
            out.append(n[i])
            i += 1
    return out


class HidppError(GearError):
    pass


class Logitech(Gear):
    SW = 0x0B                                           # our mark: the answers to other programs carry another one

    def __init__(self, pid, long_path, short_path, kinds, name):
        self.receiver = pid in LOGI_RECEIVERS
        super().__init__(name or ("Logitech vevő" if self.receiver else "Logitech eszköz"), f"046D:{pid:04X}", kinds,
                         "A vevőhöz párosított, bekapcsolt eszközöket mutatja. Ha a gyári program (G HUB, Options+) profilt használ, "
                         "az visszaállíthatja az értékeket." if self.receiver else
                         "Ha a gyári program (G HUB, Options+) profilt használ, az visszaállíthatja az értékeket.")
        self.long, self.short = long_path, short_path
        self.feat, self.dpis, self.lod = {}, {}, {}

    def _talk(self, ports, idx, feature, fn, *data, ms=500):
        q = bytes([0x11, idx, feature, fn | self.SW, *data]).ljust(20, b"\0")
        for p in ports:
            p.drain()
        ports[0].write(q)
        until = time.monotonic() + ms / 1000
        while time.monotonic() < until:
            for p in ports:
                r = p.read(15, 64)
                if len(r) < 6 or r[1] != idx:
                    continue
                if r[0] == 0x11 and r[2] == feature and r[3] == q[3]:
                    return r[4:]
                if r[0] == 0x11 and r[2] == 0xFF and r[3] == feature and r[4] == q[3]:
                    raise HidppError("Az eszköz most nem engedi ezt a beállítást (a gyári program profilja lehet az ok).")
                if r[0] == 0x10 and r[2] == 0x8F and r[3] == feature and r[4] == q[3]:
                    raise HidppError(NO_ANSWER)         # the receiver: nobody there, or switched off
        raise GearError(NO_ANSWER)

    def _ports(self):
        class Both(list):
            def __enter__(s):
                return s

            def __exit__(s, *a):
                for p in s:
                    p.h.close()
        both = Both([_Port(self.long)])
        if self.short and self.short != self.long:
            try:
                both.append(_Port(self.short))
            except GearError:
                pass                                    # only the errors come there: without it an empty place takes longer
        return both

    def _index(self, ports, idx, feature):
        key = (idx, feature)
        if key not in self.feat:
            self.feat[key] = self._talk(ports, idx, 0, 0x00, feature >> 8, feature & 255)[0]
        return self.feat[key]

    def _call(self, ports, idx, feature, fn, *data):
        """Function of a feature, or None when the device does not have it."""
        i = self._index(ports, idx, feature)
        return self._talk(ports, idx, i, fn, *data) if i else None

    def _name(self, ports, idx):
        r = self._call(ports, idx, 0x0005, 0x00)
        n, out = (r[0] if r else 0), b""
        while len(out) < n:
            part = self._call(ports, idx, 0x0005, 0x10, len(out))[:16]
            if not part.strip(b"\0"):
                break
            out += part
        return out[:n].split(b"\0")[0].decode(errors="replace").strip()

    def _battery(self, ports, idx):
        r = self._call(ports, idx, 0x1004, 0x10)
        if r:
            return r[0] or {8: 90, 4: 50, 2: 20, 1: 5}.get(r[1]), r[2] in (1, 2)
        r = self._call(ports, idx, 0x1000, 0x00)
        if r:
            return r[0] or None, r[2] in (1, 2, 4)
        r = self._call(ports, idx, 0x1001, 0x00)
        if r:
            return _between(r[0] << 8 | r[1], LOGI_VOLT), bool(r[2] & 0x80)
        return None

    def _dpi_list(self, ports, idx, feature):
        if feature == 0x2201:
            return _dpi_values(self._call(ports, idx, feature, 0x10, 0)[1:])
        data = b""
        for n in range(16):
            data += self._call(ports, idx, feature, 0x20, 0, 0, n)[3:]
            if data[-2:] == b"\0\0":
                break
        return _dpi_values(data)

    def _dpi(self, ports, idx, feature):
        r = self._call(ports, idx, feature, 0x20 if feature == 0x2201 else 0x50, 0)
        if feature == 0x2201:
            return r[1] << 8 | r[2] or r[3] << 8 | r[4]
        self.lod[idx] = r[9]
        return r[1] << 8 | r[2] or r[3] << 8 | r[4]

    def _rate(self, ports, idx, feature):
        if feature == 0x8060:
            ms = self._call(ports, idx, feature, 0x10)[0]
            return 1000 // ms if ms else None
        return LOGI_RATE2.get(self._call(ports, idx, feature, 0x20)[0])

    def _one(self, ports, idx, label):
        out = []
        for feature in (0x2202, 0x2201):
            try:
                values = self._dpi_list(ports, idx, feature) if self._index(ports, idx, feature) else []
            except HidppError:
                values = []
            if values:
                self.dpis[idx] = (feature, values)
                step = min((b - a for a, b in zip(values, values[1:])), default=1)
                c = ctl(f"{idx}:dpi", label + "DPI", "range", lo=values[0], hi=values[-1], step=max(1, step)) if len(values) > 30 \
                    else ctl(f"{idx}:dpi", label + "DPI", "choice", options=[(v, f"{v} DPI") for v in values])
                c["value"] = self._dpi(ports, idx, feature)
                out.append(c)
                break
        for feature in (0x8061, 0x8060):
            try:
                r = self._call(ports, idx, feature, 0x10 if feature == 0x8061 else 0x00)
                if r:
                    hz = [h for i, h in LOGI_RATE2.items() if (r[0] << 8 | r[1]) >> i & 1] if feature == 0x8061 else \
                        [1000 // (i + 1) for i in range(8) if r[0] >> i & 1]
                    if hz:
                        out.append({**ctl(f"{idx}:rate{feature:X}", label + "Lekérdezés", "choice", options=_rates(hz)),
                                    "value": self._rate(ports, idx, feature)})
                        break
            except HidppError:
                pass
        return out

    def read(self):
        found, self.feat = [], {}
        with self._ports() as ports:
            for idx in range(1, 7) if self.receiver else (0xFF,):
                try:
                    self._talk(ports, idx, 0, 0x10, 0, 0, 0x5A, ms=700)
                except GearError:
                    continue                            # no device in this place, asleep, or too old for these questions
                try:
                    name = self._name(ports, idx) or f"Logitech {idx}"
                    bat = self._battery(ports, idx)
                    found.append((name, bat, self._one(ports, idx, f"{name} · " if self.receiver else "")))
                except HidppError:
                    continue
        if not found:
            raise GearError("Egy párosított eszköz sem válaszolt. Kapcsold be, mozdítsd meg, majd próbáld újra. (A 2010 előtti típusok "
                            "nem tudják ezt.)" if self.receiver else NO_ANSWER)
        self.controls = []
        for name, bat, cs in found:
            if self.receiver:
                self.controls.append({**ctl(f"info:{name}", name, "info"), "value": bat})
            else:
                self.battery = bat
                self.name = name if name.lower().startswith("logitech") else f"Logitech {name}"
            self.controls += cs

    def write(self, cid, v):
        idx, what = cid.split(":")
        idx = int(idx)
        with self._ports() as ports:
            if what == "dpi":
                feature, values = self.dpis[idx]
                v = _near(v, values)
                hi, lo = v >> 8, v & 255
                if feature == 0x2201:
                    self._call(ports, idx, feature, 0x30, 0, hi, lo)
                else:
                    two = self._call(ports, idx, feature, 0x10, 0)[2] & 1          # a separate value for up-down
                    self._call(ports, idx, feature, 0x60, 0, hi, lo, *((hi, lo) if two else (0, 0)), self.lod.get(idx, 0))
                return self._dpi(ports, idx, feature)
            feature = int(what[4:], 16)
            if feature == 0x8060:
                self._call(ports, idx, feature, 0x20, 1000 // v)
            else:
                self._call(ports, idx, feature, 0x30, next(i for i, h in LOGI_RATE2.items() if h == v))
            return self._rate(ports, idx, feature)


# --------------------------------------------------------------------------- Logitech Litra desk lamps
LITRA = {0xC900: ("Litra Glow", 4, 20, 250), 0xC901: ("Litra Beam", 4, 30, 400), 0xB901: ("Litra Beam", 4, 30, 400),
         0xC903: ("Litra Beam LX", 6, 30, 400)}


class Litra(Gear):
    def __init__(self, pid, path):
        name, self.f, self.lo, self.hi = LITRA[pid]
        super().__init__(f"Logitech {name}", f"046D:{pid:04X}", ("lamp",))
        self.path = path

    def _ask(self, p, fn, *d):
        r = p.ask([0x11, 0xFF, self.f, fn, *d], 20, lambda r: r[0] == 0x11 and r[2:4] == bytes([self.f, fn]))
        return r[4:]

    def read(self):
        with _Port(self.path) as p:
            on = bool(self._ask(p, 0x01)[0])
            b, t = self._ask(p, 0x31), self._ask(p, 0x81)
        self.controls = [{**ctl("on", "Bekapcsolva", "switch"), "value": on},
                         {**ctl("bri", "Fényerő", "range", lo=1, hi=100, step=1, suffix="%"),
                          "value": max(1, round(((b[0] << 8 | b[1]) - self.lo) * 100 / (self.hi - self.lo)))},
                         {**ctl("temp", "Színhőmérséklet", "range", lo=2700, hi=6500, step=100, suffix=" K"), "value": t[0] << 8 | t[1]}]

    def write(self, cid, v):
        with _Port(self.path) as p:
            if cid == "on":
                p.write([0x11, 0xFF, self.f, 0x1C, 1 if v else 0], 20)
            else:
                n = self.lo + round(v * (self.hi - self.lo) / 100) if cid == "bri" else v
                p.write([0x11, 0xFF, self.f, 0x4C if cid == "bri" else 0x9C, n >> 8, n & 255], 20)


# --------------------------------------------------------------------------- keyboards with QMK / VIA firmware
VIA_CHANNELS = {3: "Billentyűfény", 2: "Alsó fény", 1: "Háttérfény", 5: "LED-mátrix"}
VIA_PARTS = ((1, "fényerő", 100), (2, "effekt", 0), (3, "sebesség", 100))
VIA_OLD = {(1, 1): 0x09, (1, 2): 0x0A, (2, 1): 0x80, (2, 2): 0x81, (2, 3): 0x82, (2, 4): 0x83}     # protocol 9 and 10


class ViaKeyboard(Gear):
    def __init__(self, vid, pid, path, name):
        super().__init__(name or "QMK / VIA billentyűzet", f"{vid:04X}:{pid:04X}", ("keyboard",),
                         "A billentyűzet saját (QMK/VIA) beállításai; a billentyűzetben maradnak, más gépen is érvényesek.")
        self.path, self.new = path, True

    def _ask(self, p, *q):
        r = p.ask(bytes([0, *q]), 33, lambda r: r[0] == q[0] or r[0] == 0xFF)
        return None if r[0] == 0xFF else r[1:]

    def _get(self, p, ch, part):
        if self.new:
            r = self._ask(p, 8, ch, part)
            return r[2:4] if r and r[0] == ch and r[1] == part else None
        old = VIA_OLD.get((ch, part))
        r = self._ask(p, 8, old) if old else None
        return r[1:3] if r and r[0] == old else None

    def read(self):
        with _Port(self.path) as p:
            r = self._ask(p, 1)
            ver = r[0] << 8 | r[1] if r else 0
            if ver < 9:
                raise GearError("A billentyűzet VIA-változata túl régi, vagy nincs benne a VIA bekapcsolva.")
            self.new, self.controls = ver >= 11, []
            for ch, name in VIA_CHANNELS.items():
                got = []
                for part, label, pct in VIA_PARTS:
                    v = self._get(p, ch, part)
                    if v is not None:
                        got.append({**(ctl(f"{ch}:{part}", f"{name}: {label}", "range", lo=0, hi=100, step=1, suffix="%") if pct else
                                       ctl(f"{ch}:{part}", f"{name}: {label}", "range", lo=0, hi=60, step=1)),
                                    "value": round(v[0] / 2.55) if pct else min(60, v[0])})
                c = self._get(p, ch, 4) if got else None
                if c is not None:
                    got.append({**ctl(f"{ch}:4", f"{name}: szín", "color"),
                                "value": tuple(round(x * 255) for x in colorsys.hsv_to_rgb(c[0] / 255, c[1] / 255, 1))})
                self.controls += got
        if not self.controls:
            raise GearError("Ennek a billentyűzetnek nincs VIA-ból állítható világítása.")

    def write(self, cid, v):
        ch, part = (int(x) for x in cid.split(":"))
        if part == 4:
            h, s, _v = colorsys.rgb_to_hsv(*(x / 255 for x in v))
            d = (round(h * 255), round(s * 255))
        else:
            d = (v if part == 2 else round(v * 2.55),)
        with _Port(self.path) as p:
            self._ask(p, 7, *((ch, part) if self.new else (VIA_OLD[ch, part],)), *d)
            self._ask(p, 9, *((ch,) if self.new else ()))
            r = self._get(p, ch, part)
        return None if r is None or part == 4 else r[0] if part == 2 else round(r[0] / 2.55)


# --------------------------------------------------------------------------- wireless and USB headsets
_LOGI_G = ((4100, 100), (3950, 80), (3850, 60), (3750, 40), (3650, 20), (3500, 10), (3300, 5), (3150, 0))
_NOVA = {"sel": (0xFFC0, 1), "size": 64}
_PRE = {"side": lambda v: [[6, 0x35, 1, 0, round(v * 0x12 / 100)] if v else [6, 0x35]], "save": [[6, 9]], "size": 31}
_N7 = {**_NOVA, "bat": ([0, 0xB0], None, lambda r: None if r[3] == 0 else (min(100, r[2]), r[3] in (1, 2))), "sleep": lambda m: [[0, 0xA3, m]]}
_N7_OLD = {**_N7, "bat": ([0, 0xB0], None, lambda r: None if r[3] == 0 else (min(100, r[2] * 25), r[3] in (1, 2)))}
_N7_SIDE = {"side": lambda v: [[0, 0x39, _step(v, 3)]]}
_N5 = {**_NOVA, "bat": ([0, 0xB0], None, lambda r: None if r[1] == 2 else (min(100, r[3]), r[4] == 1)),
       "side": lambda v: [[0, 0x39, _step(v, 10)]], "sleep": lambda m: [[0, 0xA3, m]], "save": [[0, 9]]}
_LOGI = {"size": 20, "sel": (0xFF43, 0x202)}


def _step(v, top):
    """0-100 % -> 0..top; a little is never "off"."""
    return 0 if v <= 0 else max(1, round(v * top / 100))


def _logi(*d):
    return [0x11, 0xFF, *d]


def _logi_bat(cmd, table):
    def got(r):
        mv = r[4] << 8 | r[5]
        return None if r[2] == 0xFF or mv < table[-1][0] else (_between(mv, table), r[6] == 3)
    return _logi(*cmd), lambda r: r[0] == 0x11 and (r[2] == 0xFF or r[2:4] == bytes(cmd)), got


def _flight_level(r):
    mv = r[3] << 8 | r[4]
    if mv > 0x100B:
        return None, True                               # on the cable it does not tell the level
    if mv <= 3648:
        return min(100, max(0, round(0.00125 * mv))), False
    if mv > 3975:
        return 100, False
    v = 0.00000002547505 * mv ** 4 - 0.0003900299 * mv ** 3 + 2.238321 * mv ** 2 - 5706.256 * mv + 5452299.0
    return min(100, max(0, round(v))), False


def _arctis9_side(v):
    return [[6, 0, 0xC0 + round(v * 61 / 100)]]


# (vendor, {product: name}, how it is spoken to). sel: collection; iface: interface; bat: (question, which answer, meaning)
HEADSETS = (
    (0x1038, {0x12B3: "Arctis 1", 0x12B6: "Arctis 1 Xbox", 0x12D7: "Arctis 7X", 0x12D5: "Arctis 7P"},
     {**_PRE, "sel": (0xFF43, 0x202), "bat": ([6, 0x12], None, lambda r: None if r[2] == 1 else (min(100, r[3]), r[2] == 0xFF)),
      "sleep": lambda m: [[6, 0x53, m]]}),
    (0x1038, {0x1260: "Arctis 7", 0x12AD: "Arctis 7 (2019)", 0x1252: "Arctis Pro", 0x1280: "Arctis Pro GameDAC"},
     {**_PRE, "sel": (0xFF43, 0x202), "bat": ([6, 0x18], None, lambda r: (min(100, r[2]), False)), "sleep": lambda m: [[6, 0x51, m]],
      "light": lambda on: [[6, 0x55, 1, 2 if on else 0]]}),
    (0x1038, {0x220E: "Arctis 7+", 0x2212: "Arctis 7+ PS5", 0x2216: "Arctis 7+ Xbox", 0x2236: "Arctis 7+ Destiny"},
     {**_NOVA, "bat": ([0, 0xB0], None, lambda r: None if r[1] == 1 else (min(100, r[2] * 25), r[3] == 1)), "save": [[0, 9]],
      "side": lambda v: [[0, 0x39, _step(v, 3)]], "sleep": lambda m: [[0, 0xA3, m]]}),
    (0x1038, {0x12C2: "Arctis 9", 0x12C4: "Arctis 9"},
     {"iface": 0, "size": 31, "bat": ([0, 0x20], None, lambda r: None if r[4] == 0xFF else
                                      (min(100, max(0, round((r[3] - 0x64) * 100 / 0x36))), r[4] == 1)),
      "side": _arctis9_side, "sleep": lambda m: [[4, 0, m * 60 >> 8, m * 60 & 255]], "save": [[0x90, 0]]}),
    (0x1038, {0x1290: "Arctis Pro Wireless"},
     {"iface": 0, "size": 31, "online": ([0x41, 0xAA], lambda r: r[0] != 2), "save": [[0x90, 0xAA]],
      "bat": ([0x40, 0xAA], None, lambda r: (min(100, r[0] * 25), False)), "side": lambda v: [[0x39, 0xAA, _step(v, 9)]],
      "sleep": lambda m: [[0x3C, 0xAA, m // 10]]}),
    (0x1038, {0x12E0: "Arctis Nova Pro Wireless", 0x12E5: "Arctis Nova Pro Wireless X"},
     {"iface": 4, "size": 31, "bat": ([6, 0xB0], lambda r: len(r) > 15, lambda r: None if r[15] == 1 else (min(100, round(r[6] * 12.5)), r[15] == 2)),
      "side": lambda v: [[6, 0x39, _step(v, 3)]], "light": lambda on: [[6, 0xBF, 10 if on else 1]], "save": [[6, 9]],
      "sleep": lambda m: [[6, 0xC1, sum(m >= x for x in (1, 3, 8, 13, 23, 45))]]}),
    (0x1038, {0x2290: "Arctis Nova Pro Omni"},
     {**_NOVA, "bat": ([1, 0xB0], lambda r: r[:2] == b"\x01\xb0" and len(r) > 15, lambda r: None if r[15] == 1 else (min(100, r[6]), r[15] == 2)),
      "side": lambda v: [[1, 0x38, 1 if v else 0, _step(v, 10)]]}),
    (0x1038, {0x2232: "Arctis Nova 5", 0x2253: "Arctis Nova 5X"}, {**_N5, "save": [[0, 9], [0, 0x35, 1]]}),
    (0x1038, {0x2269: "Arctis Nova 3P Wireless", 0x226D: "Arctis Nova 3X Wireless"},
     {**_N5, "sleep": lambda m: [[0, 0xA3, max((x for x in (0, 1, 5, 10, 15, 30, 45, 60, 75, 90) if x <= m))]]}),
    (0x1038, {0x2202: "Arctis Nova 7", 0x2206: "Arctis Nova 7X", 0x223A: "Arctis Nova 7 Diablo IV", 0x227A: "Arctis Nova 7 WoW",
              0x22A4: "Arctis Nova 7X"}, {**_N7_OLD, **_N7_SIDE}),
    (0x1038, {0x22A1: "Arctis Nova 7", 0x2258: "Arctis Nova 7X v2", 0x229E: "Arctis Nova 7X v2", 0x22AD: "Arctis Nova 7X v2",
              0x22A9: "Arctis Nova 7 Diablo IV", 0x22A5: "Arctis Nova 7X"}, {**_N7, **_N7_SIDE}),
    (0x1038, {0x227E: "Arctis Nova 7 Gen 2"}, {**_N7, **_N7_SIDE, "save": [[0, 9]]}),
    (0x1038, {0x220A: "Arctis Nova 7P"}, _N7_OLD),
    (0x1038, {0x22A7: "Arctis Nova 7P", 0x2298: "Arctis Nova 7P"}, _N7),
    (0x1038, {0x230A: "Arctis GameBuds"},
     {**_NOVA, "bat": ([0, 0xB0], lambda r: len(r) > 6, lambda r: (lambda x: (min(100, min(x)), False) if x else None)(
         [r[i + 2] for i in (3, 4) if r[i] == 3]))}),
    (0x1038, {0x12EC: "Arctis Nova 3"},
     {"sel": (0xFFC0, 1), "size": 64, "feature": True, "side": lambda v: [[6, 0x39, _step(v, 3)]], "save": [[6, 9]]}),
    (0x0951, {0x16C4: "HyperX Cloud Flight", 0x1723: "HyperX Cloud Flight"},
     {"size": 20, "bat": ([0x21, 0xFF, 5], lambda r: len(r) in (15, 20), _flight_level)}),
    (0x03F0, {0x098D: "HyperX Cloud Alpha Wireless"},
     {"size": 31, "online": ([0x21, 0xBB, 3], lambda r: r[3] != 1), "charging": ([0x21, 0xBB, 0x0C], lambda r: r[3] == 1),
      "bat": ([0x21, 0xBB, 0x0B], lambda r: r[:3] == b"\x21\xbb\x0b", lambda r: (min(100, r[3]), False)),
      "side": lambda v: [[0x21, 0xBB, 0x10, 1], [0x21, 0xBB, 0x11, round(v * 1.28)]] if v else [[0x21, 0xBB, 0x10, 0]],
      "sleep": lambda m: [[0x21, 0xBB, 0x12, m]]}),
    (0x03F0, {0x0696: "HyperX Cloud II Wireless", 0x018B: "HyperX Cloud II Wireless"},
     {"sel": (0xFF90, 0x0303), "size": 52, "charging": ([6, 0xFF, 0xBB, 3], lambda r: r[4] == 1),
      "bat": ([6, 0xFF, 0xBB, 2], lambda r: r[:4] == b"\x06\xff\xbb\x02", lambda r: (min(100, r[7]), False)),
      "sleep": lambda m: [[6, 0xFF, 0xBB, 0x22, m]]}),
    (0x0951, {0x1718: "HyperX Cloud II Wireless"},
     {"size": 62, "wake": 6, "charging": ([6, 0, 2, 0, 0x9A, 0, 0, 0x68, 0x4A, 0x8E, 0x0A, 0, 0, 0, 0xBB, 3], lambda r: r[4] == 1),
      "bat": ([6, 0, 2, 0, 0x9A, 0, 0, 0x68, 0x4A, 0x8E, 0x0A, 0, 0, 0, 0xBB, 2],
              lambda r: r[0] == 0x0B and r[2:4] == b"\xbb\x02", lambda r: (min(100, r[7]), False)),
      "onoff": lambda on: [[6, 0, 2, 0, 0x9A, 0, 0, 0x68, 0x4A, 0x8E, 0x0A, 0, 0, 0, 0xBB, 0x19, 1 if on else 0]],
      "sleep": lambda m: [[6, 0, 2, 0, 0x9A, 0, 0, 0x68, 0x4A, 0x8E, 0x0A, 0, 0, 0, 0xBB, 0x18, min(30, m)]]}),
    (0x03F0, {0x089D: "HyperX Cloud III", 0x03CC: "HyperX Cloud III"},
     {"size": 62, "feature": True, "onoff": lambda on: [[0x20, 0x86, 1 if on else 0]]}),
    (0x03F0, {0x02CC: "HyperX Cloud III S Wireless"},
     {"sel": (0x01C0, 1), "size": 64, "online": ([0x0C, 2, 3, 1, 0, 2], lambda r: r[6] == 2),
      "charging": ([0x0C, 2, 3, 1, 0, 0x48], lambda r: r[6] == 1),
      "bat": ([0x0C, 2, 3, 1, 0, 6], lambda r: r[0] == 0x0C and r[3] == 1 and r[5] == 6, lambda r: None if r[6] > 100 else (r[6], False)),
      "onoff": lambda on: [[0x0C, 2, 3, 0, 0, 0x0D, 1 if on else 0]],
      "sleep": lambda m: [[0x0C, 2, 3, 0, 0, 0x4A, (m * 60 or 0x7AC0) >> 8, (m * 60 or 0x7AC0) & 255]]}),
    (0x046D, {0x0A9B: "Logitech G431", 0x0A9C: "Logitech G432", 0x0A6D: "Logitech G433"}, {**_LOGI, "side": lambda v: [_logi(5, 0x1E, v)]}),
    (0x046D, {0x0A66: "Logitech G533"},
     {**_LOGI, "bat": _logi_bat((7, 1), ((4200, 100), (3850, 50), (3790, 30), (3750, 20), (3680, 5), (3330, 0))),
      "side_sel": (0xFF00, 1), "side_len": 20, "side_feature": lambda v: _logi(4, 0x0E, 0xFF, 5, 1, 4, 0, 200 + round(v * 0.55)),
      "sleep": lambda m: [_logi(7, 0x21, m)]}),
    (0x046D, {0x0AC4: "Logitech G535"},
     {"size": 20, "sel": (0x0C, 1), "bat": _logi_bat((5, 0x0D), ((4175, 100), (3817, 50), (3766, 30), (3730, 20), (3664, 5), (3310, 0))),
      "side": lambda v: [_logi(4, 0x1D, v)], "sleep": lambda m: [_logi(5, 0x2D, max(x for x in (0, 1, 2, 5, 10, 15, 30) if x <= m))]}),
    (0x046D, {0x0A5C: "Logitech G633", 0x0A89: "Logitech G635", 0x0A5B: "Logitech G933", 0x0A87: "Logitech G935", 0x0AB5: "Logitech G733",
              0x0AFE: "Logitech G733", 0x0B1F: "Logitech G733"},
     {**_LOGI, "bat": _logi_bat((8, 0x0A), _LOGI_G), "side": lambda v: [_logi(7, 0x1A, v)],
      "light": lambda on: [_logi(4, 0x3C, z, 2 if on else 0, 0, 0xB6, 0xFF, 0x0F, 0xA0, 0, 0x64) for z in (1, 0)]}),
    (0x046D, {0x0AA7: "Logitech G PRO", 0x0AAA: "Logitech G PRO X", 0x0ABA: "Logitech G PRO X", 0x0AFB: "Logitech G PRO X 2",
              0x0AFC: "Logitech G PRO X 2"},
     {**_LOGI, "bat": _logi_bat((6, 0x0D), ((4150, 100), (3830, 50), (3780, 30), (3740, 20), (3670, 5), (3320, 0))),
      "side": lambda v: [_logi(5, 0x1A, v)], "sleep": lambda m: [_logi(7, 0x21, m)]}),
    (0x1B1C, dict.fromkeys((0x1B1C, 0x1B27, 0x0A14, 0x0A16, 0x0A17, 0x0A1D, 0x0A1A, 0x1B2A, 0x1B23, 0x1B29, 0x0A55, 0x0A51, 0x0A52, 0x0A38,
                            0x0A4F, 0x0A2B, 0x0A75, 0x0A56), "Corsair Void / HS70"),
     {"sel": (0xFFC5, 1), "size": 0, "bat": ([0xC9, 0x64], lambda r: len(r) > 4 and r[0] == 0x64,
                                             lambda r: None if r[4] == 0 else (min(100, r[2] & 0x7F), r[4] in (4, 5))),
      "side_sel": (0xFF00, 1), "side_feature": lambda v: [0xFF, 0x0B, 0, 0xFF, 4, 0x0E, 0xFF, 5, 1, 4, 0, 200 + round(v * 0.55)]}),
    (0x046D, {0x0AAD: "Logitech Zone Wired", 0x0ADE: "Logitech Zone 750"},
     {"size": 20, "feature": True, "side": lambda v: [[0x22, 0xF1, 4, 0, 4, 0x3D, _step(v, 10)]]}),
    (0x046D, {0x0A1F: "Logitech G930"},
     {"sel": (0xFF00, 1), "size": 64, "feature": True, "bat_get": ([0xFF, 9, 0, 0xFD, 0xF4, 0x10, 5, 0xB1, 0xBF, 0xA0, 4],
                                                                 lambda r: (min(100, max(0, round((r[13] - 44) * 100 / 47))), False)),
      "side": lambda v: [[0xFF, 0x0A, 0, 0xFF, 0xF4, 0x10, 5, 0xDA, 0x8F, 0xF2, 1, round(v * 1.28)]]}),
    (0x1E7D, {0x3A37: "ROCCAT Elo 7.1 Air"},
     {"size": 64, "sleep_max": 60, "sleep": lambda m: [[0xA1, 4, 6, 0x54, m * 60 >> 8, m * 60 & 255]],
      "light": lambda on: [[0xFF, 2], [0xFF, 3, 0, 1, 0, 1], [0xFF, 4, 0, 0] + [0xFF if on else 0] * 3, [0xFF, 1]]}),
    (0x1E7D, {0x3A34: "ROCCAT Elo 7.1 USB"},
     {"size": 16, "light": lambda on: [[0xFF, 2], [0xFF, 3, 0, 1], [0xFF, 4, 0, 0, 0xF4] if on else [0xFF, 4], [0xFF, 1]]}),
    (0x17EF, {0xA07D: "Lenovo Wireless VoIP"},
     {"sel": (0xFF07, 0x222), "size": 61, "feature": True, "side": lambda v: [[0x24, 0x0E, 1, _step(v, 5)]],
      "bat": ([0x24, 1], lambda r: len(r) > 7 and r[:2] == b"\x27\x01", lambda r: None if r[2] else (min(100, r[7]), False))}),
    *((v, {p: n}, {"sel": (0xFF90, 1), "size": 64, "bat": ([0x55, 0x65, 1], lambda r: len(r) > 3 and r[:2] == b"\x55\x65" and r[3] == 2,
                                                           lambda r: (min(100, r[2]), False))})
      for v, p, n in ((0x3837, 0x6045, "MCHOSE X9 Wireless"), (0x291D, 0x385D, "MCHOSE V9 Pro Wireless"))),
)
SLEEP_MINUTES = (0, 1, 5, 10, 15, 30, 45, 60, 90)


class Headset(Gear):
    def __init__(self, vid, pid, name, spec, path, side_path):
        maker = "SteelSeries " if vid == 0x1038 else ""
        super().__init__(maker + name, f"{vid:04X}:{pid:04X}", ("headset",))
        self.s, self.path, self.side_path = spec, path, side_path
        self.readable = "bat" in spec or "bat_get" in spec
        if "side" in spec or ("side_feature" in spec and side_path):
            self.controls.append(ctl("side", "Saját hang", "range", lo=0, hi=100, step=1, suffix="%"))
        if "onoff" in spec:
            self.controls.append(ctl("onoff", "Saját hang", "switch"))
        if "sleep" in spec:
            top = 30 if pid in (0x1718, 0x0AC4) else spec.get("sleep_max", 90)
            self.controls.append(ctl("sleep", "Kikapcsolás tétlenül", "choice", options=[
                (m, f"{m} perc" if m else "Soha") for m in SLEEP_MINUTES if m <= top and (pid != 0x1290 or m % 10 == 0)]))
        if "light" in spec:
            self.controls.append(ctl("light", "Fények", "switch"))
        self.note = "A fejhallgató nem árulja el, mire van állítva; az itt beállított érték érvényes." if self.controls else ""

    def read(self):
        s = self.s
        with _Port(self.path) as p:
            if "bat_get" in s:
                p.feature(s["bat_get"][0], s["size"])
                for _i in range(3):
                    time.sleep(0.1)
                    r = bytes(p.h.get_feature_report(0xFF, s["size"]))
                if len(r) < 14 or not r[13]:
                    raise GearError(NO_ANSWER)
                self.battery = s["bat_get"][1](r)
                return
            if "wake" in s and hasattr(p.h, "get_input_report"):
                try:
                    p.h.get_input_report(s["wake"], 64)
                except (OSError, ValueError):
                    pass

            def ask(q, ok=None):
                same = ok or (lambda r: len(r) > 6 and r[:3] == bytes(q[:3]) if len(q) == 3 else len(r) > 0)
                return p.ask(q, s["size"], same, 1500, s.get("feature", False))
            off = OFFLINE
            try:
                if "online" in s and not s["online"][1](ask(s["online"][0])):
                    raise GearError(off)
                r = s["bat"][2](ask(s["bat"][0], s["bat"][1]))
                if r is None:
                    raise GearError(off)
                if "charging" in s:
                    q, yes = s["charging"]
                    r = (r[0], yes(ask(q, lambda x: len(x) > 6 and x[:1] in (bytes(q[:1]), b"\x0b"))))
            except IndexError:
                raise GearError(NO_ANSWER) from None
        self.battery = r

    def write(self, cid, v):
        s = self.s
        if cid == "side" and "side_feature" in s:
            with _Port(self.side_path) as p:
                p.feature(s["side_feature"](v), s.get("side_len", 64))
            return None
        with _Port(self.path) as p:
            for d in s[cid](v) + s.get("save", []):
                (p.feature if s.get("feature") else p.write)(d, s["size"])
                time.sleep(0.03)
        return None


OFFLINE = "A fejhallgató ki van kapcsolva, vagy nincs a vevő közelében."


class SonyInzone(Gear):
    MODELS = {0x0EBF: ("INZONE H5", (0xFF04, 2)), 0x0FA8: ("INZONE H9 II", (0xFF04, 1))}

    def __init__(self, pid, path):
        super().__init__(f"Sony {self.MODELS[pid][0]}", f"054C:{pid:04X}", ("headset",))
        self.path, self.tid = path, 1
        self.controls = [ctl("side", "Saját hang", "range", lo=0, hi=100, step=1, suffix="%")]
        if pid == 0x0FA8:
            self.controls.append(ctl("sleep", "Kikapcsolás tétlenül", "choice", options=[(m, f"{m} perc" if m else "Soha") for m in
                                                                                         (0, 5, 15, 30, 60, 180)]))

    def _ask(self, event, kind, *data):
        self.tid = self.tid % 0xFFFE + 1 if self.tid > 1 else 2
        lo, hi = self.tid & 255, self.tid >> 8
        body = bytes([0x96, 0xC3, 0x41, event, kind, lo, hi, *data])
        q = bytes([2, 12 + len(data), 1, 0, 0xFC, 8 + len(data)]) + body + bytes([sum(body) & 255])
        want = (0x20, 0xA0) if kind == 2 else (0x10, 0xA0)
        with _Port(self.path) as p:
            r = p.ask(q, 64, lambda r: len(r) > 13 and r[0] == 2 and r[2:4] == b"\x04\xff" and r[6:8] == b"\x96\xc3" and
                      r[9] == event and r[10] in want and r[11:13] == bytes([lo, hi]), 1500)
        return r[13:]

    def read(self):
        r = self._ask(4, 1)
        if len(r) < 2 or r[1] > 100:
            raise GearError(OFFLINE)
        self.battery = (r[1], bool(r[0]))
        r = self._ask(0x23, 1)
        if r and r[0] <= 50:
            self.controls[0]["value"] = r[0] * 2

    def write(self, cid, v):
        self._ask(*((0x23, 2, _step(v, 50), 0xFF) if cid == "side" else (0x81, 2, v, v)))


class Jabra(Gear):
    """Jabra headsets, on their own cable or through a Link 380 / 390 dongle."""
    MODELS = {**dict.fromkeys((0x24C7, 0x24C8, 0x24C9, 0x24CA), ("Link 380", 4, 1)), **dict.fromkeys((0x2E50, 0x2E51, 0x2E56, 0x2E57), ("Link 390", 4, 5)),
              **dict.fromkeys((0x2517, 0x2518, 0x2519), ("Evolve2 65 Flex", 8, 1)), **dict.fromkeys((0x2546, 0x2547, 0x2548), ("Evolve3 75", 8, 5))}
    SIDE = (-9, -6, -3, 0, 3, 6)

    def __init__(self, pid, path):
        name, self.to, _usage = self.MODELS[pid]
        super().__init__(f"Jabra {name}", f"0B0E:{pid:04X}", ("headset",))
        self.path, self.seq = path, 0

    def _ask(self, kind, cmd, sub, *data):
        self.seq = (self.seq + 1) & 255
        with _Port(self.path) as p:
            r = p.ask([5, self.to, 0, self.seq, kind << 6 | 6 + len(data), cmd, sub, *data], 64,
                      lambda r: len(r) > 8 and r[0] == 5 and r[4] >> 6 == 3 and r[3] == self.seq, 1500)
        if r[5] == 0xFE:
            raise GearError(OFFLINE if r[6] in (0xF3, 0xF4, 0xF5) else "A fejhallgató nem ismeri ezt a beállítást.")
        return r[7:7 + max(0, (r[4] & 0x3F) - 6)]

    def read(self):
        r = self._ask(1, 0x12, 2)
        if len(r) < 2:
            raise GearError(NO_ANSWER)
        self.battery, self.controls = (min(100, r[1]), bool(r[0] & 1)), []
        for cid, label, sub in (("side", "Saját hang", 0x7C), ("voice", "Beszélő visszajelzés", 0x3A), ("sleep", "Kikapcsolás tétlenül", 0x90)):
            try:
                r = self._ask(1, 0x13, sub)             # only what the headset itself answers to is offered
            except GearError:
                continue
            if cid == "side" and len(r) > 1:
                db = r[1] - 256 if r[1] > 127 else r[1]
                self.controls.append({**ctl(cid, label, "choice", options=[(-99, "Kikapcsolva")] + [(d, f"{d:+d} dB") for d in self.SIDE]),
                                      "value": -99 if r[0] else db})
            elif cid == "voice" and r:
                self.controls.append({**ctl(cid, label, "switch"), "value": bool(r[0])})
            elif cid == "sleep" and r:
                have = sorted({0, 5, 10, 15, 30, 60, 120, r[0] * 5})
                self.controls.append({**ctl(cid, label, "choice", options=[(m, f"{m} perc" if m else "Soha") for m in have]), "value": r[0] * 5})

    def write(self, cid, v):
        self._ask(2, 0x13, *{"side": lambda: (0x7C, 1, 0) if v == -99 else (0x7C, 0, v & 255), "voice": lambda: (0x3A, 1 if v else 0),
                             "sleep": lambda: (0x90, v // 5)}[cid]())


class Virtuoso(Gear):
    MODELS = {0x0A64: "Virtuoso XT", 0x0A62: "Virtuoso XT (USB)", 0x0A3E: "Virtuoso SE", 0x0A3D: "Virtuoso SE (USB)"}

    def __init__(self, pid, path):
        super().__init__(f"Corsair {self.MODELS[pid]}", f"1B1C:{pid:04X}", ("headset",))
        self.path, self.first = path, (8, 9) if pid == 0x0A62 else (9, 8)
        if pid in (0x0A64, 0x0A62):
            self.controls.append(ctl("side", "Saját hang", "range", lo=0, hi=100, step=1, suffix="%"))
        self.controls.append(ctl("sleep", "Kikapcsolás tétlenül", "choice", options=[(m, f"{m} perc" if m else "Soha") for m in SLEEP_MINUTES]))

    def _ask(self, p, to, cmd, *d, ms=1000):
        r = p.ask([2, to, cmd, *d], 64, lambda r: len(r) > 7 and r[0] == 1 and r[1] == (0 if to == 8 else 1) and r[2] == cmd, ms)
        if r[3]:
            raise GearError(NO_ANSWER if cmd == 2 else "A fejhallgató nem ismeri ezt a beállítást.")
        return int.from_bytes(r[4:8], "little")

    def _target(self, p):
        for to in self.first:
            try:
                return to, self._ask(p, to, 2, 0x0F, ms=300)
            except GearError:
                pass
        raise GearError(OFFLINE)

    def read(self):
        with _Port(self.path) as p:
            to, level = self._target(p)
            try:
                on = self._ask(p, to, 2, 0x10) == 1
            except GearError:
                on = False
        self.battery = (min(100, level // 10), on)

    def write(self, cid, v):
        with _Port(self.path) as p:
            to, _level = self._target(p)

            def put(prop, n):
                self._ask(p, to, 1, prop, 0, *n.to_bytes(4, "little"))
            put(3, 2)                                   # it takes changes in the program's mode only
            try:
                put(0x46 if cid == "side" else 0x0D, 1 if v else 0)
                if v:
                    put(*((0x47, v * 10) if cid == "side" else (0x0E, v * 60000)))
            finally:
                put(3, 1)


# --------------------------------------------------------------------------- what is plugged in
def gear_find(infos=None):
    """The devices with extended support among the connected ones. Nothing is sent to them here."""
    by, out = {}, []
    for d in hid_list(0, 0) if infos is None else infos:
        by.setdefault((d["vendor_id"], d["product_id"]), []).append(d)

    def at(devs, sel):
        return next((d["path"] for d in devs if (d["usage_page"], d["usage"]) == sel), None)

    def on(devs, n):
        """Command collection of an interface (None: any): the maker's own page first, never one that carries keys or movement."""
        c = [d for d in devs if n in (None, _iface(d)) and (d["usage_page"], d["usage"]) not in ((1, 2), (1, 6))]
        c.sort(key=lambda d: d["usage_page"] < 0xFF00)
        return c[0]["path"] if c else None
    for (vid, pid), devs in by.items():
        name = next((d.get("product_string") or "" for d in devs if d.get("product_string")), "").strip()
        use = {(d["usage_page"], d["usage"]) for d in devs}
        g = None
        if (vid, pid) in HID_NAMES:                     # the Thor 303 has its own driver, and stops when it is asked much
            continue
        hs = next(((names[pid], spec) for v, names, spec in HEADSETS if v == vid and pid in names), None)
        if hs:
            spec = hs[1]
            path = at(devs, spec["sel"]) if "sel" in spec else on(devs, spec.get("iface"))
            if path:
                g = Headset(vid, pid, hs[0], spec, path, at(devs, spec["side_sel"]) if "side_sel" in spec else None)
        elif vid == 0x054C and pid in SonyInzone.MODELS:
            path = at(devs, SonyInzone.MODELS[pid][1])
            g = SonyInzone(pid, path) if path else None
        elif vid == 0x0B0E and pid in Jabra.MODELS:
            path = at(devs, (0xFF00, Jabra.MODELS[pid][2]))
            g = Jabra(pid, path) if path else None
        elif vid == 0x1B1C and pid in Virtuoso.MODELS:
            path = at(devs, (0xFF42, 1))
            g = Virtuoso(pid, path) if path else None
        elif vid == 0x1532 and pid in RAZER:
            g = RazerMouse(pid, devs)
            g = g if g.paths else None
        elif vid == 0x1038:
            row = next((r for r in STEEL_MICE if pid in r[1]), None)
            path = on(devs, row[2]) if row else None
            g = SteelMouse(pid, row, path) if path else None
        elif vid == 0x046D and pid in LITRA:
            path = at(devs, (0xFF43, 0x202))
            g = Litra(pid, path) if path else None
        elif vid == 0x046D:
            path = at(devs, (0xFF00, 2)) or at(devs, (0xFF43, 0x202))
            kinds = {"mouse", "keyboard"} if pid in LOGI_RECEIVERS else {"mouse"} if (1, 2) in use else {"keyboard"} if (1, 6) in use else None
            g = Logitech(pid, path, at(devs, (0xFF00, 1)), kinds, name) if path and kinds else None
        elif (0xFF60, 0x61) in use and (1, 6) in use:
            g = ViaKeyboard(vid, pid, at(devs, (0xFF60, 0x61)), name)
        if g:
            out.append(g)
    return out


# --------------------------------------------------------------------------- the card on the Mouse / Keyboard / Headset / LED strips page
class GearCard(QFrame):
    """Settings of one device with extended support. Only what the user moves is sent."""
    def __init__(self, win, gear):
        super().__init__()
        self.win, self.gear = win, gear
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 20); lay.setSpacing(12)
        head = QHBoxLayout(); head.setSpacing(12)
        self.title = QLabel(); self.title.setObjectName("cardTitle"); head.addWidget(self.title, 1)
        self.btn = _btn("Beolvasás", fn=self.read); head.addWidget(self.btn); lay.addLayout(head)
        self.battery = QLabel(); lay.addWidget(self.battery)
        self.body = QVBoxLayout(); self.body.setSpacing(12); lay.addLayout(self.body)
        self.note = _hint(""); lay.addWidget(self.note)
        self._todo = {}
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(250); self._timer.timeout.connect(self._send)
        self.render()

    @staticmethod
    def battery_text(b):
        if not b:
            return "nincs adat"
        pct, on = b
        return "töltés alatt" if pct is None and on else "nincs adat" if pct is None else f"{pct} %" + (" · tölt" if on else "")

    def render(self):
        g = self.gear
        self.title.setText(g.name)
        self.btn.setVisible(g.readable); self.btn.setEnabled(True)
        self.battery.setVisible(g.battery is not None)
        if g.battery is not None:
            self.battery.setText(f"Akkumulátor: {self.battery_text(g.battery)}")
        _clear(self.body)
        for c in g.controls:
            self.body.addWidget(self._row(c))
        note = " ".join(tr(x) for x in ("" if g.controls or g.battery else
                                        "A Beolvasás gombbal kérdezi le az eszközt. Addig a program nem küld neki semmit.", g.note) if x)
        self.note.setText(note); self.note.setVisible(bool(note))

    def _row(self, c):
        w = QWidget(); r = QHBoxLayout(w); r.setContentsMargins(0, 0, 0, 0); r.setSpacing(12)
        if c["kind"] == "switch":
            b = QCheckBox(c["label"]); b.setChecked(bool(c["value"])); b.toggled.connect(lambda v: self._set(c, v)); r.addWidget(b)
            r.addStretch(1)
            return w
        lab = QLabel(c["label"]); lab.setMinimumWidth(150); r.addWidget(lab)
        if c["kind"] == "info":
            r.addWidget(QLabel(f"Akkumulátor: {self.battery_text(c['value'])}"), 1)
        elif c["kind"] == "choice":
            cb = QComboBox(); cb.setPlaceholderText("–")
            for v, text in c["options"]:
                cb.addItem(text, v)
            cb.setCurrentIndex(cb.findData(c["value"]) if c["value"] is not None else -1)
            cb.activated.connect(lambda _i: self._set(c, cb.currentData())); r.addWidget(cb); r.addStretch(1)
        elif c["kind"] == "color":
            sw = Swatch("#%02x%02x%02x" % tuple(c["value"] or (139, 92, 255)), 34)

            def pick(h):
                sw.set_color(h); self._set(c, hex_rgb(h))
            sw.changed.connect(pick); r.addWidget(sw); r.addLayout(palette_row(26, pick)); r.addStretch(1)
        else:
            lo, step = c["lo"], c["step"]
            s = QSlider(Qt.Horizontal); s.setRange(0, (c["hi"] - lo) // step)
            box = QSpinBox(); box.setRange(lo, c["hi"]); box.setSingleStep(step); box.setSuffix(c.get("suffix", ""))
            box.setKeyboardTracking(False); box.setFixedWidth(104); box.setProperty("ctl", c["id"])
            v = c["value"] if c["value"] is not None else lo
            s.setValue(round((v - lo) / step)); box.setValue(v)
            if c["value"] is None:
                box.setSpecialValueText("–")                    # not known yet

            def moved(i):
                box.blockSignals(True); box.setValue(lo + i * step); box.blockSignals(False)
                self._set(c, lo + i * step)

            def typed(n):
                n = lo + round((n - lo) / step) * step          # the device knows whole steps only
                s.blockSignals(True); s.setValue((n - lo) // step); s.blockSignals(False)
                box.blockSignals(True); box.setValue(n); box.blockSignals(False)
                self._set(c, n)
            s.valueChanged.connect(moved); box.valueChanged.connect(typed)
            r.addWidget(s, 1); r.addWidget(box)
        return w

    def _set(self, c, v):
        for b in self.findChildren(QSpinBox):
            if b.property("ctl") == c["id"]:
                b.setSpecialValueText("")
        self._todo[c["id"]] = (c, v)
        self._timer.start()

    def _send(self):
        todo, self._todo = self._todo, {}
        g = self.gear
        for cid, (c, v) in todo.items():
            def done(got, c=c, v=v):
                c["value"] = v if got is None else got
                if got is not None and got != v and not self._timer.isActive():
                    self.win.gear_changed(g)            # the device chose another value than asked for: show that
            self.win.run(g.write, cid, v, ok=f"{g.name}: beállítva.", done=done, coalesce=f"gear {g.key} {cid}",
                         fail=lambda: self._timer.isActive() or self.win.gear_changed(g))

    def read(self):
        self.btn.setEnabled(False)
        self.win.run(self.gear.read, ok=f"{self.gear.name}: beolvasva.", done=lambda _r: self.win.gear_changed(self.gear),
                     fail=lambda: self.win.gear_changed(self.gear))


# ==============================================================================
# devices/scan.py
# ==============================================================================
# Device scanner: finds the keyboards and mice on this PC and matches them with a lighting driver.
#
# Every keyboard and mouse gets the general Windows controls (sensitivity, repeat rate, ...). Devices whose
# lighting protocol Kheta Tool knows get full control. A device that is not recognised automatically can be
# added by hand: it is assigned to a driver only if it exposes the vendor HID collection that driver talks to,
# so no command is ever sent to an incompatible device.
from dataclasses import dataclass, field

import hid


# driver id -> description. ids: devices recognised automatically; probe: (usage page, usage or None)
DRIVERS = {
    "genesis_thor303": {"kind": "keyboard", "name": "Genesis Thor 303 protokoll (világítás, 19 effekt)",
                        "ids": keyboard_IDS, "probe": keyboard_PROBE, "module": _ns_keyboard},
    "evision": {"kind": "keyboard", "name": "EVision / Sonix billentyűzet-protokoll (világítás; pl. Trust GXT 864, Redragon, Glorious, Ajazz)",
                "ids": evision_IDS, "probe": (evision_PAGE, None), "module": _ns_keyboard},
    "instant_mouse": {"kind": "mouse", "name": "Instant chipes egér protokoll (világítás + DPI, pl. ISY IGM-4000/4500)",
                      "ids": mouse_IDS, "probe": mouse_PROBE, "module": _ns_mouse},
}
KNOWN_NAMES = {(0x331A, 0x5019): "Genesis Thor 303", (0x331A, 0x500D): "Genesis Thor 303 (fehér)",
               (0x30FA, 0x1040): "ISY IGM-4000"}
KIND_NAMES = {"keyboard": "Billentyűzet", "mouse": "Egér", "other": "Egyéb HID eszköz"}


@dataclass
class Device:
    vid: int
    pid: int
    name: str
    maker: str
    kind: str                       # keyboard / mouse / other
    usages: set = field(default_factory=set)
    driver: str = None              # driver id, or None = general Windows controls only
    manual: bool = False            # driver assigned by hand

    @property
    def key(self):
        return f"{self.vid:04X}:{self.pid:04X}"

    @property
    def title(self):
        return self.name or f"USB eszköz {self.key}"


def key_of(vid, pid):
    return f"{vid:04X}:{pid:04X}"


def parse_key(text):
    """'046D:C52B' -> (0x046D, 0xC52B); raises ValueError."""
    a, b = text.strip().upper().replace(" ", "").split(":")
    vid, pid = int(a, 16), int(b, 16)
    if not (0 < vid <= 0xFFFF and 0 <= pid <= 0xFFFF):
        raise ValueError
    return vid, pid


def compatible(vid, pid, driver):
    """True if the device exposes the HID collection the driver needs (checked before any command is sent)."""
    page, usage = DRIVERS[driver]["probe"]
    return any(d["usage_page"] == page and (usage is None or d["usage"] == usage) for d in hid_list(vid, pid))


def scan(bindings=None, kinds=None):
    """All HID devices grouped by VID:PID, classified and matched with a driver.
    bindings: {'VID:PID': {'driver': id, 'kind': kind}} added by hand. kinds: {'VID:PID': kind} overrides."""
    bindings = bindings or {}
    devs = {}
    for d in hid_list(0, 0):
        vid, pid = d["vendor_id"], d["product_id"]
        if not vid:
            continue
        dev = devs.get((vid, pid))
        if dev is None:
            dev = devs[(vid, pid)] = Device(vid, pid, "", "", "other")
        dev.usages.add((d["usage_page"], d["usage"]))
        name = (d.get("product_string") or "").strip()
        if len(name) > len(dev.name) and name.startswith(dev.name):     # one of the interfaces may answer with a cut name
            dev.name = name
        if not dev.maker and (d.get("manufacturer_string") or "").strip():
            dev.maker = d["manufacturer_string"].strip()
    for (vid, pid), dev in devs.items():
        if (vid, pid) in KNOWN_NAMES and (len(dev.name) < 5 or dev.name.lower() in ("usb device", "gaming keyboard",
                                                                              "gaming mouse", "usb gaming mouse")):
            dev.name = KNOWN_NAMES[(vid, pid)]
        dev.kind = "mouse" if (1, 2) in dev.usages else "keyboard" if (1, 6) in dev.usages else "other"
        for drv_id, drv in DRIVERS.items():
            if (vid, pid) in drv["ids"]:
                dev.driver = drv_id
                dev.kind = drv["kind"]
        if dev.driver is None and dev.kind == "keyboard" and any(u[0] == evision_PAGE for u in dev.usages):
            dev.driver = "evision"          # exposes the EVision vendor page: same protocol, no manual set-up needed
        b = bindings.get(dev.key)
        if b and b.get("driver") in DRIVERS and compatible(vid, pid, b["driver"]):
            dev.driver, dev.kind, dev.manual = b["driver"], DRIVERS[b["driver"]]["kind"], True
        elif b and b.get("kind"):
            dev.kind, dev.manual = b["kind"], True
    order = {"keyboard": 0, "mouse": 1, "other": 2}
    return sorted(devs.values(), key=lambda d: (order[d.kind], d.driver is None, d.title.lower()))


def choose(devices, prefer=None):
    """Pick the keyboard and mouse to control and point the drivers at them.
    prefer: {"keyboard": "VID:PID", ...} chosen by the user when several are connected; otherwise supported first."""
    prefer = prefer or {}
    pick = {}
    for kind in ("keyboard", "mouse"):
        cands = [d for d in devices if d.kind == kind]
        pick[kind] = next((d for d in cands if d.key == prefer.get(kind)), None) or \
            next((d for d in cands if d.driver), cands[0] if cands else None)
    for kind, module in (("keyboard", _ns_keyboard), ("mouse", _ns_mouse)):
        d = pick[kind]
        ok = bool(d and d.driver and DRIVERS[d.driver]["module"] is module)
        module.TARGET = (d.vid, d.pid) if ok else None
        if module is _ns_keyboard:
            module.DRIVER = d.driver if ok else None
    return pick


# ==============================================================================
# devices/tasks.py
# ==============================================================================
# Elevated helper programs without a UAC prompt every time.
#
# The Kheta Tool installer (one elevated step) copies its own sensor reader and OpenRGB into
# "%ProgramFiles%\Kheta Tool Addons" (writable by administrators only) and registers two scheduled tasks for the
# user under "\Kheta Tool\" that start them with highest privileges. Kheta Tool only triggers those tasks; it cannot
# change what they run. Without the tasks the programs are started with the normal Windows prompt.
import os
import subprocess

ADDON_ROOTS = [os.path.join(os.environ.get(v) or d, "Kheta Tool Addons") for v, d in (
    ("ProgramFiles", r"C:\Program Files"), ("ProgramFiles(x86)", r"C:\Program Files (x86)"))]  # x86: setups before 2.17
SENSORS = r"\Kheta Tool\Sensors"
OPENRGB = r"\Kheta Tool\OpenRGB"
_tasks_NOWIN = 0x08000000  # CREATE_NO_WINDOW


def _schtasks(*args):
    if not IS_WIN:
        return False
    try:
        return subprocess.run(["schtasks", *args], capture_output=True, timeout=15, creationflags=_tasks_NOWIN).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def exists(name):
    return _schtasks("/query", "/tn", name)


def tasks_run(name):
    """Starts the task (no prompt). True when the Task Scheduler accepted it."""
    return exists(name) and _schtasks("/run", "/tn", name)


def tasks_end(name):
    """Stops the program the task started (no administrator rights needed)."""
    return _schtasks("/end", "/tn", name)


def addon_path(*parts):
    paths = [os.path.join(root, *parts) for root in ADDON_ROOTS]
    return next((p for p in paths if os.path.exists(p)), paths[0])


# ==============================================================================
# updater.py
# ==============================================================================
# Automatic updates from the GitHub releases of Khetaforlife/kheta-tool.
#
# The newest release is asked from the GitHub API; if it is newer than this build, its installer
# (Kheta-Tool-Setup-x.y.z.exe) is downloaded, checked against the SHA-256 GitHub publishes for the file,
# and kept. It runs silently at the next start of Kheta Tool, before the window opens (/AUTOUPDATE opens the new version).
import os
import subprocess
import sys
import tempfile


REPO = "Khetaforlife/kheta-tool"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
PAGE = f"https://github.com/{REPO}/releases/latest"
LOCAL_BUILD = False      # True in a build with own changes: a release must not replace it, new versions are only announced


def _ver(text):
    try:
        return tuple(int(x) for x in text.lstrip("vV").split("-")[0].split("."))
    except ValueError:
        return (0,)


def updater_check():
    """Returns {'version', 'url', 'sha256', 'notes'} when a newer release exists, else None."""
    rel = get_json(API)
    if rel.get("draft") or rel.get("prerelease") or _ver(rel.get("tag_name", "0")) <= _ver(__version__):
        return None
    if IS_LINUX:  # notify only: the package manager (apt / pacman / AUR helper) does the updating
        return {"version": rel["tag_name"].lstrip("vV"), "url": PAGE, "sha256": None, "notes": rel.get("body", "")}
    for a in rel.get("assets", []):
        if a["name"].lower().endswith(".exe") and "setup" in a["name"].lower():
            digest = a.get("digest") or ""
            return {"version": rel["tag_name"].lstrip("vV"), "url": a["browser_download_url"],
                    "sha256": digest.split(":", 1)[1] if digest.startswith("sha256:") else None,
                    "notes": rel.get("body", "")}
    return None


def can_install():
    """Only the installed (packaged) Windows app updates itself; Linux and source checkouts just get a notice."""
    return IS_WIN and getattr(sys, "frozen", False) and not LOCAL_BUILD


def app_writable():
    """False for an all-users install (Program Files): updating it needs the admin prompt, so it is offered, not forced."""
    try:
        with tempfile.TemporaryFile(dir=os.path.dirname(sys.executable)):
            return True
    except OSError:
        return False


def install_ready(hidden):
    """Called at the start, before the window exists: a version downloaded earlier is installed now and the installer
    opens it. True: this (old) copy has to end. Each download is tried once, so a failed update cannot repeat for ever."""
    import hashlib
    import time as _t
    if not can_install():
        return False
    cfg = settings_load()
    new = cfg.pop("update_ready", None)
    if not new:
        return False
    ok = False
    try:
        if _ver(new["version"]) > _ver(__version__) and new.get("sha256"):
            with open(new["path"], "rb") as f:
                ok = hashlib.sha256(f.read()).hexdigest().lower() == new["sha256"].lower()
    except (OSError, KeyError, TypeError):
        pass                                 # the file was cleaned away: it is downloaded again
    if ok:
        cfg["update_try"] = {"version": new["version"], "time": int(_t.time())}
        cfg["update_restart"] = {"version": new["version"], "hidden": hidden}
    settings_save(cfg)
    if ok:
        try:
            updater_install(new["path"])
        except OSError:
            return False
    return ok


def updater_download(info, progress=None):
    dest = os.path.join(tempfile.gettempdir(), "KhetaTool", f"Kheta-Tool-Setup-{info['version']}.exe")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    return fetch(info["url"], dest, info.get("sha256"), progress, timeout=60)


def updater_install(path):
    """Runs the installer silently; it updates the program and starts the new version."""
    subprocess.Popen([path, "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/CLOSEAPPLICATIONS", "/AUTOUPDATE"],
                     creationflags=0x00000008 | 0x00000200)  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP


# ==============================================================================
# vendorscan.py
# ==============================================================================
# Reads a vendor program that Kheta Tool could not read by itself: the user browses to its program / shortcut / folder,
# Kheta Tool finds the settings files that belong to it (install folder + the usual data folders, same on Windows and
# Linux) and lets the user view and change their values. Every file is backed up once before the first change
# (<file>.kheta-bak) and can be restored. Only plain-text settings files are changed (JSON, INI / conf / properties,
# YAML-like key: value); XML and others are listed read-only (open in the default editor).
# Nothing is run, downloaded or sent anywhere.
import json
import os
import re
import shutil
import subprocess


EDITABLE = {".json": "json", ".ini": "ini", ".cfg": "ini", ".conf": "ini", ".config": "ini", ".properties": "ini",
            ".yaml": "ini", ".yml": "ini", ".toml": "ini", ".settings": "json"}
READONLY = {".xml"}
SKIP_DIRS = {"node_modules", "locales", "locale", "translations", "cache", "code cache", "gpucache", "logs", "log",
             "crashpad", "temp", "tmp", "__pycache__", "platforms", "imageformats", "styles", "qml", "resources", "plugins"}
MAX_FILES, vendorscan_MAX_BYTES, MAX_ENTRIES = 150, 1_000_000, 500


# --------------------------------------------------------------------------- what the user picked
def resolve(path):
    """-> (program or None, install folder). Accepts a program, a shortcut (.lnk / .url / .desktop) or a folder."""
    path = os.path.normpath(os.path.expanduser((path or "").strip().strip('"')))
    low = path.lower()
    if os.path.isdir(path):
        return None, path
    if low.endswith(".lnk") and IS_WIN:
        quoted = path.replace("'", "''")          # an apostrophe in the path must not end the PowerShell string
        try:
            t = subprocess.run(["powershell", "-NoProfile", "-Command",
                                f"(New-Object -ComObject WScript.Shell).CreateShortcut('{quoted}').TargetPath"],
                               capture_output=True, text=True, errors="replace", timeout=10, creationflags=0x08000000).stdout.strip()
            if t and os.path.exists(t):
                path = t
        except (OSError, subprocess.SubprocessError):
            pass
    elif low.endswith(".desktop"):
        try:
            for line in open(path, encoding="utf-8", errors="replace"):
                if line.startswith("Exec="):
                    exe = line[5:].strip().split(" ")[0].strip('"')
                    exe = shutil.which(exe) or exe
                    if os.path.exists(exe):
                        path = exe
                    break
        except OSError:
            pass
    return path, os.path.dirname(os.path.realpath(path))


def names_of(program, folder):
    """Words that identify the program in data folder names (file name, folder name, company)."""
    words = set()
    for s in (os.path.splitext(os.path.basename(program or ""))[0], os.path.basename(folder.rstrip("/\\")),
              os.path.basename(os.path.dirname(folder.rstrip("/\\")))):
        s = s.strip().lower()
        if len(s) >= 4 and s not in ("program files", "program files (x86)", "bin", "usr", "opt", "local", "programs",
                                     "windows", "system32", "applications"):
            words.add(s)
            words.add(re.sub(r"[\s_\-.]+", "", s))
    return {w for w in words if len(w) >= 4}


def data_roots():
    if IS_WIN:
        env = os.environ
        return [p for p in (env.get("APPDATA"), env.get("LOCALAPPDATA"), env.get("PROGRAMDATA"),
                            os.path.join(os.path.expanduser("~"), "Documents")) if p and os.path.isdir(p)]
    h = os.path.expanduser("~")
    return [p for p in (os.path.join(h, ".config"), os.path.join(h, ".local", "share"), h) if os.path.isdir(p)]


def find_files(program, folder, should_stop=lambda: False):
    """Settings files of the program: the install folder (depth <= 3) and data folders whose name matches it."""
    found, seen = [], set()
    words = names_of(program, folder)

    def add(p):
        rp = os.path.realpath(p)
        ext = os.path.splitext(p)[1].lower()
        if rp in seen or ext not in EDITABLE and ext not in READONLY:
            return
        try:
            if os.path.getsize(p) > vendorscan_MAX_BYTES or os.path.getsize(p) == 0:
                return
        except OSError:
            return
        seen.add(rp); found.append(p)

    def walk(root, depth, limit_depth):
        if depth > limit_depth or len(found) >= MAX_FILES or should_stop():
            return
        try:
            entries = list(os.scandir(root))
        except OSError:
            return
        for e in entries:
            if len(found) >= MAX_FILES:
                return
            try:
                if e.is_file(follow_symlinks=False):
                    add(e.path)
                elif e.is_dir(follow_symlinks=False) and e.name.lower() not in SKIP_DIRS:
                    walk(e.path, depth + 1, limit_depth)
            except OSError:
                continue
    if folder and os.path.isdir(folder) and not _too_broad(folder):
        walk(folder, 0, 3)
    for root in data_roots():
        try:
            subs = [e for e in os.scandir(root) if e.is_dir(follow_symlinks=False)]
        except OSError:
            continue
        for e in subs:
            n = e.name.lower().lstrip(".")
            if any(w in n or w in re.sub(r"[\s_\-.]+", "", n) for w in words):
                walk(e.path, 0, 3)
    return sorted(found, key=lambda p: (EDITABLE.get(os.path.splitext(p)[1].lower()) is None, len(p)))


def _too_broad(folder):
    """Never crawl a whole drive / Program Files / home folder because a shortcut pointed at it."""
    f = os.path.normcase(os.path.realpath(folder)).rstrip("\\/")
    broad = {os.path.normcase(os.path.realpath(p)).rstrip("\\/") for p in
             (os.path.expanduser("~"), os.environ.get("ProgramFiles", ""), os.environ.get("ProgramFiles(x86)", ""),
              os.environ.get("SystemRoot", ""), "/", "/usr", "/usr/bin", "/opt", "/bin", "/usr/local/bin") if p}
    return f in broad or len(f) <= 3


def vendorscan_running(program):
    """True when a process with this program's name is running (it could overwrite changes)."""
    stem = os.path.basename(program or "").lower()
    if not stem:
        return False
    try:
        import psutil
        return any((p.info["name"] or "").lower() == stem for p in psutil.process_iter(["name"]))
    except Exception:  # noqa: BLE001
        return False


# --------------------------------------------------------------------------- reading / writing
def kind_of(path):
    ext = os.path.splitext(path)[1].lower()
    return EDITABLE.get(ext) or ("xml" if ext in READONLY else None)


def _vendorscan_read(path):
    raw = open(path, "rb").read()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        encs = ("utf-16",)
    else:   # only a file that already has a BOM gets one back
        encs = ("utf-8-sig" if raw[:3] == b"\xef\xbb\xbf" else "utf-8", "cp1250", "latin-1")
    for enc in encs:
        try:
            return raw.decode(enc), enc
        except (UnicodeDecodeError, UnicodeError):
            continue
    return raw.decode("latin-1", "replace"), "latin-1"


def _flat(obj, prefix, out):
    if len(out) >= MAX_ENTRIES:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            _flat(v, prefix + [k], out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            _flat(v, prefix + [i], out)
    else:
        out.append((tuple(prefix), obj))


def _label(path):
    s = ""
    for p in path:
        s += f"[{p}]" if isinstance(p, int) else (("." if s else "") + str(p))
    return s


_LINE = re.compile(r"^(\s*)([^\s#;/\[=:][^=:]*?)(\s*[=:]\s*)(.*?)(\s*)$")


def vendorscan_load(path):
    """-> (kind, entries, note). entries: [(id, label, value-as-text)]; id is what save() needs."""
    kind = kind_of(path)
    text, _enc = _vendorscan_read(path)
    if kind == "json":
        try:
            data = json.loads(text)
        except ValueError as e:
            return kind, [], f"Nem érvényes JSON ({e}) – nem módosítható itt."
        flat = []
        _flat(data, [], flat)
        note = f"Csak az első {MAX_ENTRIES} érték látszik." if len(flat) >= MAX_ENTRIES else ""
        return kind, [(p, _label(p), json.dumps(v, ensure_ascii=False) if v is None or isinstance(v, bool)
                       else str(v)) for p, v in flat], note
    if kind == "ini":
        out, sec = [], ""
        for i, line in enumerate(text.splitlines()):
            s = line.strip()
            if not s or s.startswith(("#", ";", "//")):
                continue
            if s.startswith("[") and s.endswith("]"):
                sec = s[1:-1]; continue
            m = _LINE.match(line)
            if m and len(out) < MAX_ENTRIES:
                out.append((i, (f"[{sec}] " if sec else "") + m.group(2).strip(), m.group(4)))
        return kind, out, ""
    return kind, [], "Ez a fájltípus csak olvasható itt – megnyithatod az alapértelmezett szerkesztőben."


def _convert(old, new):
    """Text typed by the user -> JSON value of the same type as the old one (raises ValueError)."""
    new = new.strip()
    if isinstance(old, bool):
        if new.lower() in ("true", "1", "yes", "igen", "on"):
            return True
        if new.lower() in ("false", "0", "no", "nem", "off"):
            return False
        raise ValueError("igaz/hamis érték kell (true / false)")
    try:
        if isinstance(old, int):
            return int(new)
        if isinstance(old, float):
            return float(new.replace(",", "."))
    except ValueError:
        raise ValueError(f"„{new}” nem szám") from None
    if old is None:
        try:
            return json.loads(new)
        except ValueError:
            return new
    return new


def backup_path(path):
    return path + ".kheta-bak"


def vendorscan_save(path, changes):
    """changes: {id: new text}. Backs the file up once, writes atomically. Raises ValueError (bad value) or OSError."""
    kind = kind_of(path)
    text, enc = _vendorscan_read(path)
    if kind == "json":
        data = json.loads(text)
        for p, newtxt in changes.items():
            cur = data
            for k in p[:-1]:
                cur = cur[k]
            cur[p[-1]] = _convert(cur[p[-1]], newtxt)
        m = re.search(r"\n([ \t]+)\S", text)
        indent = m.group(1) if m else None
        out = json.dumps(data, ensure_ascii=False, indent=indent) if indent is not None or "\n" in text.strip() \
            else json.dumps(data, ensure_ascii=False, separators=(",", ":") if ", " not in text[:300] else None)
        if text.endswith("\n"):
            out += "\n"
    elif kind == "ini":
        lines = text.splitlines(keepends=True)
        for i, newtxt in changes.items():
            body = lines[i].rstrip("\r\n")
            ending = lines[i][len(body):]
            m = _LINE.match(body)
            if not m:
                raise ValueError(f"A(z) {i + 1}. sor már nem olvasható – olvasd be újra a fájlt.")
            if "\n" in newtxt:
                raise ValueError("Az érték nem lehet több soros.")
            lines[i] = f"{m.group(1)}{m.group(2)}{m.group(3)}{newtxt}{ending}"
        out = "".join(lines)
    else:
        raise ValueError("Ez a fájltípus nem módosítható itt.")
    if not os.path.exists(backup_path(path)):
        shutil.copy2(path, backup_path(path))
    tmp = path + ".kheta-tmp"
    with open(tmp, "w", encoding=enc, newline="") as f:
        f.write(out)
    os.replace(tmp, path)


def restore(path):
    if not os.path.exists(backup_path(path)):
        raise OSError("Nincs mentés ehhez a fájlhoz.")
    shutil.copy2(backup_path(path), path)


# ==============================================================================
# vendorapp.py
# ==============================================================================
# Vendor software launcher: for a device Kheta Tool cannot fully control, the user can store its own vendor
# program (path to an .exe / shortcut) or its download page (web link); a button then opens it from Kheta Tool.
# Kheta Tool only opens what the user entered - it never downloads or runs anything by itself.
import os

from PySide6.QtCore import Qt, QThreadPool, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (QComboBox, QDialog, QFileDialog, QHBoxLayout, QLabel, QLineEdit, QMessageBox, QPushButton,
                               QTableWidget, QTableWidgetItem, QVBoxLayout)


def get(cfg, key):
    return (cfg.get("vendor_apps") or {}).get(key)


def is_url(t):
    return t.lower().startswith(("http://", "https://"))


def vendorapp_check(target):
    """None if usable, otherwise a Hungarian error text."""
    t = (target or "").strip().strip('"')
    if not t:
        return "Adj meg egy programot vagy egy weboldal címét."
    if is_url(t):
        return None
    if IS_LINUX:
        t = os.path.expanduser(t)
        if not os.path.isabs(t):
            return "A program teljes elérési útját add meg (pl. /usr/bin/program), vagy egy https:// linket."
        if not os.path.exists(t):
            return "Ez a fájl nem létezik."
        if not (os.access(t, os.X_OK) or t.lower().endswith((".desktop", ".appimage"))):
            return "Csak futtatható programot, .desktop indítót, AppImage-et vagy https:// linket adhatsz meg."
        return None
    if not os.path.isabs(t):
        return "A program teljes elérési útját add meg (pl. C:\\Program Files\\…\\program.exe), vagy egy https:// linket."
    if not os.path.exists(t):
        return "Ez a fájl nem létezik."
    if os.path.splitext(t)[1].lower() not in (".exe", ".lnk", ".url"):
        return "Csak .exe programot, parancsikont (.lnk / .url) vagy https:// linket adhatsz meg."
    return None


def open_target(target):
    """Opens the stored program or page. Returns None, or an error text."""
    t = (target or "").strip().strip('"')
    err = vendorapp_check(t)
    if err:
        return err
    if is_url(t):
        return None if QDesktopServices.openUrl(QUrl(t)) else "A weboldal nem nyílt meg."
    if os.path.isdir(os.path.expanduser(t)):
        return None if QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.expanduser(t))) else "A mappa nem nyílt meg."
    try:
        if IS_LINUX:  # the user's own choice, same as double-clicking it
            import subprocess
            t = os.path.expanduser(t)
            cmd = [t] if os.access(t, os.X_OK) and not t.endswith(".desktop") else ["gio", "launch", t] \
                if t.endswith(".desktop") else ["xdg-open", t]
            subprocess.Popen(cmd, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        else:
            os.startfile(t)  # noqa: S606 - same as double-clicking it
    except OSError as e:
        return f"A program nem indult el: {e.strerror or e}"
    return None


class VendorDialog(QDialog):
    def __init__(self, parent, cfg, key, title):
        super().__init__(parent)
        self.cfg, self.key = cfg, key
        self.setWindowTitle(f"Gyári program – {title}")
        self.setMinimumWidth(560)
        lay = QVBoxLayout(self); lay.setSpacing(12)
        h = QLabel("Ha a Kheta Tool ezt az eszközt nem tudja teljesen vezérelni, itt megadhatod a gyártó saját programját "
                   "vagy a letöltési oldalát. Utána egy gombbal megnyithatod innen. A Kheta Tool csak azt nyitja meg, "
                   "amit itt megadsz; magától semmit nem tölt le és nem futtat.")
        h.setWordWrap(True); h.setObjectName("hint"); lay.addWidget(h)
        r = QHBoxLayout()
        self.edit = QLineEdit((get(cfg, key) or {}).get("target", ""))
        self.edit.setPlaceholderText("C:\\Program Files\\Gyártó\\program.exe   vagy   https://gyarto.hu/letoltes")
        r.addWidget(self.edit, 1)
        b = QPushButton("Tallózás…"); b.setObjectName("ghost"); b.clicked.connect(self._browse); r.addWidget(b)
        b2 = QPushButton("Mappa…"); b2.setObjectName("ghost"); b2.clicked.connect(self._browse_dir); r.addWidget(b2)
        lay.addLayout(r)
        r = QHBoxLayout()
        self.read_btn = QPushButton("Beolvasás és módosítás a Kheta Toolban…"); self.read_btn.setObjectName("primary")
        self.read_btn.setCursor(Qt.PointingHandCursor); self.read_btn.clicked.connect(self._read)
        r.addWidget(self.read_btn); r.addStretch(1); lay.addLayout(r)
        h2 = QLabel("A beolvasás megkeresi a program beállítás-fájljait (a telepítési mappájában és a szokásos adatmappákban), "
                    "és itt át tudod írni az értékeket – a Kheta Tool minden fájlról előbb biztonsági mentést készít, "
                    "amit bármikor visszaállíthatsz. Csak szöveges beállítás-fájlokat (JSON, INI, conf, YAML) lehet így "
                    "módosítani; ami zárt formátumban tárol, azt a program saját felületén kell állítani.")
        h2.setWordWrap(True); h2.setObjectName("hint"); lay.addWidget(h2)
        self.err = QLabel(""); self.err.setStyleSheet("color:#f2777a;"); self.err.setWordWrap(True); lay.addWidget(self.err)
        btns = QHBoxLayout()
        if get(cfg, key):
            d = QPushButton("Törlés"); d.setObjectName("ghost"); d.clicked.connect(self._delete); btns.addWidget(d)
        btns.addStretch(1)
        c = QPushButton("Mégse"); c.setObjectName("ghost"); c.clicked.connect(self.reject); btns.addWidget(c)
        ok = QPushButton("Mentés"); ok.setObjectName("primary"); ok.setCursor(Qt.PointingHandCursor); ok.clicked.connect(self._save)
        btns.addWidget(ok); lay.addLayout(btns)

    def _start_dir(self):
        cur = self.edit.text().strip().strip('"')
        if cur and not is_url(cur) and os.path.exists(os.path.dirname(cur)):
            return os.path.dirname(cur)
        return os.environ.get("ProgramFiles", "C:\\") if IS_WIN else "/usr/share"

    def _browse(self):
        filt = ("Programok (*.exe *.lnk *.url);;Minden fájl (*)" if IS_WIN else
                "Programok és indítók (*.desktop *.AppImage *.appimage);;Minden fájl (*)")
        p, _ = QFileDialog.getOpenFileName(self, "Gyári program kiválasztása", self._start_dir(), filt)
        if p:
            self.edit.setText(os.path.normpath(p))

    def _browse_dir(self):
        p = QFileDialog.getExistingDirectory(self, "A program mappájának kiválasztása", self._start_dir())
        if p:
            self.edit.setText(os.path.normpath(p))

    def _read(self):
        t = self.edit.text().strip().strip('"')
        if not t or is_url(t) or not os.path.exists(os.path.expanduser(t)):
            self.err.setText("Előbb tallózd be a programot (vagy a mappáját) – weboldalt nem lehet beolvasni."); return
        self.err.setText("")
        VendorEditor(self, t).exec()

    def _save(self):
        t = self.edit.text().strip().strip('"')
        err = vendorapp_check(t) if not os.path.isdir(os.path.expanduser(t)) else None   # a folder is fine (it is only read)
        if err:
            self.err.setText(err); return
        self.cfg.setdefault("vendor_apps", {})[self.key] = {"target": t}
        settings_save(self.cfg); self.accept()

    def _delete(self):
        self.cfg.get("vendor_apps", {}).pop(self.key, None)
        settings_save(self.cfg); self.accept()


class VendorEditor(QDialog):
    """Lists the settings files of a vendor program and edits their values (see vendorscan.py)."""

    def __init__(self, parent, target):
        super().__init__(parent)
        self.setWindowTitle("Gyári program beolvasása"); self.resize(820, 560); self.setMinimumSize(420, 360)
        self.program, self.folder = resolve(target)
        self.files, self.entries, self.path, self.changes = [], [], None, {}
        lay = QVBoxLayout(self); lay.setSpacing(8)
        self.info = QLabel("Beolvasás…"); self.info.setWordWrap(True); self.info.setObjectName("hint"); lay.addWidget(self.info)
        self.warn = QLabel(""); self.warn.setWordWrap(True); self.warn.setStyleSheet("color:#e5b454;"); lay.addWidget(self.warn)
        self.combo = QComboBox(); self.combo.currentIndexChanged.connect(self._open_file); lay.addWidget(self.combo)
        self.find = QLineEdit(); self.find.setPlaceholderText("Keresés az értékek között…"); self.find.textChanged.connect(self._fill)
        lay.addWidget(self.find)
        self.table = QTableWidget(0, 2); self.table.setHorizontalHeaderLabels(["Beállítás", "Érték"])
        self.table.horizontalHeader().setStretchLastSection(True); self.table.setColumnWidth(0, 260)
        self.table.verticalHeader().hide(); self.table.itemChanged.connect(self._edited)
        lay.addWidget(self.table, 1)
        self.err = QLabel(""); self.err.setWordWrap(True); self.err.setStyleSheet("color:#f2777a;"); lay.addWidget(self.err)
        def btn(txt, fn, name="ghost"):
            b = QPushButton(txt); b.setObjectName(name); b.setCursor(Qt.PointingHandCursor); b.clicked.connect(fn)
            b.setMinimumWidth(b.fontMetrics().horizontalAdvance(txt) + 46)    # never clip the caption
            return b
        r = QHBoxLayout()
        self.save_btn = btn("Módosítások mentése", self._save, "primary"); self.save_btn.setEnabled(False); r.addWidget(self.save_btn)
        self.rest_btn = btn("Eredeti visszaállítása", self._restore); r.addWidget(self.rest_btn); r.addStretch(1)
        lay.addLayout(r)
        r = QHBoxLayout()
        for txt, fn in (("Fájl megnyitása", self._open_in_editor), ("Mappa megnyitása", self._open_folder),
                        ("Program megnyitása", self._launch)):
            r.addWidget(btn(txt, fn))
        r.addStretch(1); r.addWidget(btn("Bezárás", self.close))
        lay.addLayout(r)
        j = Job(find_files, self.program, self.folder); j.signals.done.connect(self._scanned)
        j.signals.failed.connect(lambda m: self.info.setText(f"A beolvasás nem sikerült: {m}"))
        QThreadPool.globalInstance().start(j)
        if self.program and vendorscan_running(self.program):
            self.warn.setText("A program most fut. Zárd be mentés előtt, különben kilépéskor felülírhatja a módosításokat.")

    def _scanned(self, files):
        self.files = files
        name = os.path.basename(self.program or self.folder)
        if not files:
            self.info.setText(f"„{name}”: nem találtam módosítható beállítás-fájlt (JSON, INI, conf, YAML, XML). "
                              "A program valószínűleg zárt formátumban tárolja a beállításait – ezt csak a saját felületén "
                              "lehet állítani; a „Program megnyitása” gombbal indíthatod innen.")
            return
        ed = sum(1 for f in files if kind_of(f) in ("json", "ini"))
        self.info.setText(f"„{name}”: {len(files)} beállítás-fájl, ebből {ed} módosítható itt. Kattints egy értékre és írd át, "
                          "aztán „Módosítások mentése”.")
        self.combo.blockSignals(True)
        for f in files:
            self.combo.addItem(f"{'' if kind_of(f) in ('json', 'ini') else '[csak olvasható] '}{f}", f)
        self.combo.blockSignals(False)
        self._open_file(0)

    def _open_file(self, i):
        if self.changes and QMessageBox.question(self, "Nem mentett módosítás", "Eldobod a nem mentett módosításokat?") != QMessageBox.Yes:
            self.combo.blockSignals(True); self.combo.setCurrentIndex(self.combo.findData(self.path)); self.combo.blockSignals(False)
            return
        self.path = self.combo.itemData(i)
        if not self.path:
            return
        self.changes = {}; self.err.setText(""); self.save_btn.setEnabled(False)
        try:
            kind, self.entries, note = vendorscan_load(self.path)
        except OSError as e:
            self.entries, kind, note = [], None, f"Nem olvasható: {e.strerror or e}"
        self.editable = kind in ("json", "ini")
        self.err.setText(note)
        self.rest_btn.setEnabled(os.path.exists(backup_path(self.path)))
        self._fill()

    def _fill(self):
        q = self.find.text().strip().lower()
        rows = [e for e in self.entries if not q or q in e[1].lower() or q in e[2].lower()]
        self.table.blockSignals(True); self.table.setRowCount(len(rows))
        for r, (eid, label, value) in enumerate(rows):
            k = QTableWidgetItem(label); k.setFlags(Qt.ItemIsEnabled); k.setToolTip(label)
            v = QTableWidgetItem(self.changes.get(eid, value)); v.setData(Qt.UserRole, eid)
            v.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | (Qt.ItemIsEditable if self.editable else Qt.NoItemFlags))
            self.table.setItem(r, 0, k); self.table.setItem(r, 1, v)
        self.table.blockSignals(False)

    def _edited(self, item):
        if item.column() != 1:
            return
        eid = item.data(Qt.UserRole)
        orig = next((e[2] for e in self.entries if e[0] == eid), None)
        if item.text() == orig:
            self.changes.pop(eid, None)
        else:
            self.changes[eid] = item.text()
        self.save_btn.setEnabled(bool(self.changes))

    def _save(self):
        try:
            vendorscan_save(self.path, self.changes)
        except ValueError as e:
            self.err.setText(f"Hibás érték: {e}"); return
        except PermissionError:
            self.err.setText("Nincs jogosultság a fájl írásához. Indítsd a Kheta Toolt rendszergazdaként, vagy módosítsd "
                             "a program saját felületén."); return
        except OSError as e:
            self.err.setText(f"Nem sikerült menteni: {e.strerror or e}"); return
        n = len(self.changes); self.changes = {}
        self._open_file(self.combo.currentIndex())
        self.err.setText(f"{n} módosítás elmentve (az eredeti mentése: {os.path.basename(backup_path(self.path))}).")
        self.err.setStyleSheet("color:#4cc38a;")

    def _restore(self):
        if QMessageBox.question(self, "Visszaállítás", "Visszaállítod a fájl eredeti tartalmát (a Kheta Tool első módosítása "
                                "előtti állapotot)?") != QMessageBox.Yes:
            return
        try:
            restore(self.path)
        except OSError as e:
            self.err.setText(f"Nem sikerült: {e.strerror or e}"); return
        self.changes = {}; self._open_file(self.combo.currentIndex()); self.err.setText("Az eredeti tartalom visszaállítva.")

    def _open_in_editor(self):
        if self.path:
            QDesktopServices.openUrl(QUrl.fromLocalFile(self.path))

    def _open_folder(self):
        QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(self.path) if self.path else self.folder))

    def _launch(self):
        err = open_target(self.program) if self.program else "Mappát adtál meg – programot nem lehet indítani."
        if err:
            self.err.setText(err)


# ==============================================================================
# winsys  (devices/winsys_win.py on Windows, devices/winsys_linux.py on Linux)
# ==============================================================================
if IS_WIN:
    # General Windows input settings that work with every keyboard and mouse (no vendor protocol needed).
    #
    # All values are written with SPIF_UPDATEINIFILE | SPIF_SENDCHANGE, exactly like the Windows Settings app,
    # so they persist and apply to every program immediately.
    import ctypes
    from ctypes import wintypes

    _winsys_user32 = ctypes.windll.user32
    _winsys_SPI = _winsys_user32.SystemParametersInfoW
    _winsys_SPI.argtypes = [wintypes.UINT, wintypes.UINT, ctypes.c_void_p, wintypes.UINT]
    _winsys_SPI.restype = wintypes.BOOL
    _winsys_PERSIST = 0x01 | 0x02

    winsys_SPI_GETMOUSE, winsys_SPI_SETMOUSE = 0x0003, 0x0004
    winsys_SPI_GETKEYBOARDSPEED, winsys_SPI_SETKEYBOARDSPEED = 0x000A, 0x000B
    winsys_SPI_GETKEYBOARDDELAY, winsys_SPI_SETKEYBOARDDELAY = 0x0016, 0x0017
    winsys_SPI_GETWHEELSCROLLLINES, winsys_SPI_SETWHEELSCROLLLINES = 0x0068, 0x0069
    winsys_SPI_GETMOUSESPEED, winsys_SPI_SETMOUSESPEED = 0x0070, 0x0071


    class winsys_WinSysError(RuntimeError):
        pass


    def _winsys_get_uint(action):
        v = wintypes.UINT()
        if not _winsys_SPI(action, 0, ctypes.byref(v), 0):
            raise winsys_WinSysError("A Windows beállítás nem olvasható.")
        return v.value


    def _winsys_set(action, ui_param=0, pv=None):
        if not _winsys_SPI(action, ui_param, pv, _winsys_PERSIST):
            raise winsys_WinSysError("A Windows nem fogadta el a beállítást.")


    # --- mouse -------------------------------------------------------------
    def winsys_mouse_settings():
        acc = (ctypes.c_int * 3)()
        _winsys_SPI(winsys_SPI_GETMOUSE, 0, acc, 0)
        return {"speed": _winsys_get_uint(winsys_SPI_GETMOUSESPEED),            # 1..20 (Windows default 10)
                "precision": bool(acc[2]),                        # "Enhance pointer precision"
                "wheel": _winsys_get_uint(winsys_SPI_GETWHEELSCROLLLINES),      # lines per notch
                "double_click": _winsys_user32.GetDoubleClickTime(),     # ms
                "swap": bool(_winsys_user32.GetSystemMetrics(23))}       # SM_SWAPBUTTON


    def winsys_set_mouse_speed(v):
        _winsys_set(winsys_SPI_SETMOUSESPEED, 0, ctypes.c_void_p(max(1, min(20, int(v)))))


    def winsys_set_precision(on):
        acc = (ctypes.c_int * 3)(6, 10, 1) if on else (ctypes.c_int * 3)(0, 0, 0)  # Windows' own values
        _winsys_set(winsys_SPI_SETMOUSE, 0, acc)


    def winsys_set_wheel_lines(n):
        _winsys_set(winsys_SPI_SETWHEELSCROLLLINES, max(1, min(100, int(n))), None)


    def winsys_set_double_click(ms):
        if not _winsys_user32.SetDoubleClickTime(max(200, min(900, int(ms)))):
            raise winsys_WinSysError("A Windows nem fogadta el a dupla kattintás sebességét.")
        # store it like the Control Panel does so it survives a restart
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Mouse", 0, winreg.KEY_SET_VALUE) as k:
            winreg.SetValueEx(k, "DoubleClickSpeed", 0, winreg.REG_SZ, str(max(200, min(900, int(ms)))))


    def winsys_set_swap_buttons(on):
        _winsys_user32.SwapMouseButton(bool(on))
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Mouse", 0, winreg.KEY_SET_VALUE) as k:
            winreg.SetValueEx(k, "SwapMouseButtons", 0, winreg.REG_SZ, "1" if on else "0")


    # --- keyboard ----------------------------------------------------------
    def winsys_keyboard_settings():
        return {"delay": _winsys_get_uint(winsys_SPI_GETKEYBOARDDELAY),   # 0..3 (250..1000 ms)
                "rate": _winsys_get_uint(winsys_SPI_GETKEYBOARDSPEED)}    # 0..31 (~2.5..30 characters/s)


    def winsys_set_keyboard_delay(v):
        _winsys_set(winsys_SPI_SETKEYBOARDDELAY, max(0, min(3, int(v))), None)


    def winsys_set_keyboard_rate(v):
        _winsys_set(winsys_SPI_SETKEYBOARDSPEED, max(0, min(31, int(v))), None)
else:
    # General pointer and typing settings on Linux that work with every keyboard and mouse (no vendor protocol).
    #
    # The desktop owns these settings, so they are written where the desktop reads them:
    #   * GNOME, Budgie, Cinnamon, Pantheon, COSMIC ... (GSettings `...desktop.peripherals`)  - pointer speed, acceleration,
    #     left-handed, double-click time, key repeat delay / rate;
    #   * any X11 session without those schemas: key repeat through `xset r rate`.
    # Where a setting does not exist (mouse wheel lines, KDE and Xfce pointer settings) the value is None / the call raises
    # WinSysError with an explanation, and the page hides or explains the control. The names and the scales (speed 1..20,
    # repeat delay 0..3, repeat rate 0..31) match winsys_win, so the pages are shared.
    import re


    class winsys_WinSysError(RuntimeError):
        pass


    _winsys_SCHEMAS = ("org.gnome.desktop.peripherals", "org.cinnamon.desktop.peripherals")
    _winsys_found = {}
    winsys_DELAYS_MS = [250, 500, 750, 1000]


    def _winsys_schema_base():
        if "base" not in _winsys_found:
            _winsys_found["base"] = None
            rc, out = plat_run(["gsettings", "list-schemas"], timeout=6)
            if rc == 0:
                have = set(out.split())
                for b in _winsys_SCHEMAS:
                    if f"{b}.mouse" in have and f"{b}.keyboard" in have:
                        _winsys_found["base"] = b
                        break
        return _winsys_found["base"]


    def _winsys_get(schema, key):
        rc, out = plat_run(["gsettings", "get", schema, key], timeout=6)
        if rc != 0:
            raise winsys_WinSysError("A beállítás nem olvasható (gsettings).")
        out = out.strip()
        if out.startswith("uint32 "):
            out = out[7:]
        return out


    def _winsys_set(schema, key, value):
        rc, _ = plat_run(["gsettings", "set", schema, key, str(value)], timeout=6)
        if rc != 0:
            raise winsys_WinSysError("Az asztali környezet nem fogadta el a beállítást.")


    def _winsys_need_gs():
        b = _winsys_schema_base()
        if not b:
            raise winsys_WinSysError("Ez az asztali környezet nem GNOME-kompatibilis (GSettings): állítsd a rendszerbeállításokban "
                              "(KDE: Rendszerbeállítások → Egér / Billentyűzet).")
        return b


    # --- mouse -------------------------------------------------------------
    def winsys_mouse_settings():
        s = _winsys_need_gs() + ".mouse"
        speed = float(_winsys_get(s, "speed"))                       # -1.0 .. 1.0
        return {"speed": max(1, min(20, round(speed * 9.5 + 10.5))),
                "precision": _winsys_get(s, "accel-profile").strip("'") != "flat",
                "wheel": None,                                # the desktop has no "lines per notch" setting
                "double_click": int(_winsys_get(s, "double-click")),
                "swap": _winsys_get(s, "left-handed") == "true"}


    def winsys_set_mouse_speed(v):
        _winsys_set(_winsys_need_gs() + ".mouse", "speed", round((max(1, min(20, int(v))) - 10.5) / 9.5, 3))


    def winsys_set_precision(on):
        _winsys_set(_winsys_need_gs() + ".mouse", "accel-profile", "adaptive" if on else "flat")


    def winsys_set_wheel_lines(_n):
        raise winsys_WinSysError("A görgetés soronkénti beállítása Linuxon nem létezik.")


    def winsys_set_double_click(ms):
        _winsys_set(_winsys_need_gs() + ".mouse", "double-click", max(200, min(900, int(ms))))


    def winsys_set_swap_buttons(on):
        _winsys_set(_winsys_need_gs() + ".mouse", "left-handed", "true" if on else "false")


    # --- keyboard ----------------------------------------------------------
    def _winsys_xset_rate():
        """(delay ms, rate per second) from `xset q`, or None."""
        rc, out = plat_run(["xset", "q"], timeout=4)
        m = re.search(r"auto repeat delay:\s*(\d+)\s+repeat rate:\s*(\d+)", out or "")
        return (int(m.group(1)), int(m.group(2))) if rc == 0 and m else None


    def winsys_keyboard_settings():
        b = _winsys_schema_base()
        if b:
            k = b + ".keyboard"
            delay = int(_winsys_get(k, "delay"))
            interval = max(1, int(_winsys_get(k, "repeat-interval")))
            cps = 1000.0 / interval
        else:
            xr = _winsys_xset_rate()
            if not xr:
                raise winsys_WinSysError("A billentyű-ismétlés itt nem olvasható (nincs GSettings, nincs X11 xset).")
            delay, cps = xr[0], float(xr[1])
        d_idx = min(range(4), key=lambda i: abs(winsys_DELAYS_MS[i] - delay))
        return {"delay": d_idx, "rate": max(0, min(31, round((cps - 2.5) * 31 / 27.5)))}


    def _winsys_cps(rate):
        return 2.5 + max(0, min(31, int(rate))) * 27.5 / 31


    def winsys_set_keyboard_delay(v):
        ms = winsys_DELAYS_MS[max(0, min(3, int(v)))]
        if _winsys_schema_base():
            _winsys_set(_winsys_schema_base() + ".keyboard", "delay", ms)
        else:
            xr = _winsys_xset_rate() or (500, 30)
            _winsys_xset(ms, xr[1])


    def winsys_set_keyboard_rate(v):
        cps = _winsys_cps(v)
        if _winsys_schema_base():
            _winsys_set(_winsys_schema_base() + ".keyboard", "repeat-interval", max(1, round(1000 / cps)))
        else:
            xr = _winsys_xset_rate() or (500, 30)
            _winsys_xset(xr[0], round(cps))


    def _winsys_xset(delay, rate):
        rc, _ = plat_run(["xset", "r", "rate", str(delay), str(rate)], timeout=4)
        if rc != 0:
            raise winsys_WinSysError("Az X11 nem fogadta el a billentyű-ismétlést (xset).")


# ==============================================================================
# main.py
# ==============================================================================
import sys
import time


def selftest(path):
    """`Kheta Tool.exe --selftest out.txt`: scans the devices inside the packaged exe (no UI, no writes)."""
    lines = []
    try:
        devs = scan()
        pick = choose(devs)
        for d in devs:
            lines.append(f"{d.key} {d.kind:8s} {d.title!r} driver={d.driver}")
        for kind in ("keyboard", "mouse"):
            d = pick.get(kind)
            lines.append(f"{kind}: {d.title if d else None} ({'full' if d and d.driver else 'basic' if d else 'none'})")
        lines.append(f"audio: {headset_names()} {headset_get_state()}")
        try:
            lines.append(f"desktop settings: {winsys_mouse_settings()} {winsys_keyboard_settings()}")
        except Exception as e:  # noqa: BLE001 - e.g. a Linux desktop without GSettings
            lines.append(f"desktop settings unavailable: {e}")
        lines.append(f"openrgb installed={openrgb_installed()} running={openrgb_running_()}  eq installed={eq_installed()}")
        lines.append(f"strips ble={ble_available()}  pc={summary()}")
        live(); time.sleep(0.5); lv = live()
        lines.append(f"system cpu={lv['cpu']:.0f}% clock={lv['freq']} ram={lv['ram_percent']}% gpus={lv['gpus']} "
                     f"lhm={lhm_exe() is not None}/{lhm_running()}")
        try:
            lines.append(f"macros ok: {macros_parse_combo('ctrl+c')}")
        except ValueError as e:
            lines.append(f"macros: key names unavailable ({e}) {getattr(_ns_macros, 'unavailable_reason', lambda: None)()}")
        lines.append(f"update check (https): {updater_check()!r}")
    except Exception as e:  # noqa: BLE001
        import traceback
        lines.append("ERROR " + repr(e))
        lines.append(traceback.format_exc())
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--selftest":
        selftest(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] in ("--setup-input", "--remove-input"):
        sys.exit(cli(sys.argv[1]))
    elif len(sys.argv) == 2 and sys.argv[1] in ("--version", "-V"):
        print(f"Kheta Tool {__version__}")
    else:
        main()
