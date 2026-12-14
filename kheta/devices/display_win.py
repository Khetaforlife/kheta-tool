"""Windows display settings through the official Win32 APIs (ctypes, no extra packages):
  modes / orientation / position     EnumDisplaySettingsEx, ChangeDisplaySettingsEx
  topology (extend, clone, ...)      SetDisplayConfig
  names, HDR, bit depth, SDR level   QueryDisplayConfig + DisplayConfigGet/SetDeviceInfo
  scaling (100-500 %)                DisplayConfig DPI-scale info (the call Windows Settings itself uses)
  brightness, contrast, RGB, ...     DDC/CI through dxva2 (monitors that allow it) or WMI for laptop panels
  night filter, gamma                SetDeviceGammaRamp
  text size, ClearType, VRR, auto HDR   per-user registry values + SystemParametersInfo
Every function returns plain dicts / values and never raises for a missing feature (None / False instead)."""
import ctypes
import math
import os
import re
import subprocess
import winreg
from ctypes import wintypes as W

user32, gdi32 = ctypes.windll.user32, ctypes.windll.gdi32
dxva2 = ctypes.windll.dxva2
NO_WINDOW = 0x08000000
IS_SUPPORTED = True
FEATURES = {"mode", "orient", "scale", "hdr", "sdr", "ddc", "filter", "topology", "primary", "place", "enable", "text",
            "cleartype", "gpu", "profile", "identify"}


class DEVMODE(ctypes.Structure):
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


class DISPLAY_DEVICE(ctypes.Structure):
    _fields_ = [("cb", W.DWORD), ("DeviceName", ctypes.c_wchar * 32), ("DeviceString", ctypes.c_wchar * 128),
                ("StateFlags", W.DWORD), ("DeviceID", ctypes.c_wchar * 128), ("DeviceKey", ctypes.c_wchar * 128)]


class LUID(ctypes.Structure):
    _fields_ = [("Low", W.DWORD), ("High", ctypes.c_long)]


class HDR(ctypes.Structure):
    _fields_ = [("type", W.DWORD), ("size", W.DWORD), ("adapter", LUID), ("id", W.UINT)]


class SRC_NAME(ctypes.Structure):
    _fields_ = [("h", HDR), ("name", ctypes.c_wchar * 32)]


class TGT_NAME(ctypes.Structure):
    _fields_ = [("h", HDR), ("flags", W.UINT), ("tech", W.DWORD), ("mfg", W.WORD), ("prod", W.WORD),
                ("conn", W.UINT), ("friendly", ctypes.c_wchar * 64), ("path", ctypes.c_wchar * 128)]


class ADV_COLOR(ctypes.Structure):
    _fields_ = [("h", HDR), ("value", W.UINT), ("encoding", W.DWORD), ("bits", W.UINT)]


class SET_ADV(ctypes.Structure):
    _fields_ = [("h", HDR), ("value", W.UINT)]


class SDR_WHITE(ctypes.Structure):
    _fields_ = [("h", HDR), ("level", W.ULONG), ("final", ctypes.c_ubyte)]


class DPI_GET(ctypes.Structure):
    _fields_ = [("h", HDR), ("min", ctypes.c_int), ("cur", ctypes.c_int), ("max", ctypes.c_int)]


class DPI_SET(ctypes.Structure):
    _fields_ = [("h", HDR), ("rel", ctypes.c_int)]


class RECT(ctypes.Structure):
    _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]


class MONITORINFOEX(ctypes.Structure):
    _fields_ = [("cb", W.DWORD), ("rc", RECT), ("work", RECT), ("flags", W.DWORD), ("dev", ctypes.c_wchar * 32)]


class PHYS(ctypes.Structure):
    _pack_ = 1
    _fields_ = [("h", W.HANDLE), ("desc", ctypes.c_wchar * 128)]


class PATH(ctypes.Structure):          # DISPLAYCONFIG_PATH_INFO (72 bytes)
    _fields_ = [("sAdapter", LUID), ("sId", W.UINT), ("sModeIdx", W.UINT), ("sFlags", W.UINT),
                ("tAdapter", LUID), ("tId", W.UINT), ("tModeIdx", W.UINT), ("tTech", W.UINT), ("tRot", W.UINT),
                ("tScaling", W.UINT), ("tRateN", W.UINT), ("tRateD", W.UINT), ("tOrder", W.UINT),
                ("tAvail", W.BOOL), ("tFlags", W.UINT), ("flags", W.UINT)]


MODE_T = ctypes.c_ubyte * 64
DM_POSITION, DM_ORIENT, DM_BITS, DM_W, DM_H, DM_FREQ = 0x20, 0x80, 0x40000, 0x80000, 0x100000, 0x400000
CDS_UPDATEREGISTRY, CDS_NORESET, CDS_SET_PRIMARY, CDS_TEST = 1, 0x10000000, 0x10, 2
DISP_CHANGE_OK = 0
ORIENT_NAMES = {0: "Fekvő", 1: "Álló", 2: "Fekvő, fordított", 3: "Álló, fordított"}
DPI_LIST = (100, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500)
TOPO = {"extend": 0x4, "clone": 0x2, "internal": 0x1, "external": 0x8}

user32.EnumDisplaySettingsExW.argtypes = [W.LPCWSTR, W.DWORD, ctypes.POINTER(DEVMODE), W.DWORD]
user32.ChangeDisplaySettingsExW.argtypes = [W.LPCWSTR, ctypes.POINTER(DEVMODE), W.HWND, W.DWORD, W.LPVOID]
user32.EnumDisplayDevicesW.argtypes = [W.LPCWSTR, W.DWORD, ctypes.POINTER(DISPLAY_DEVICE), W.DWORD]
user32.GetMonitorInfoW.argtypes = [W.HMONITOR, ctypes.POINTER(MONITORINFOEX)]


P = ctypes.POINTER
dxva2.GetNumberOfPhysicalMonitorsFromHMONITOR.argtypes = [W.HMONITOR, P(W.DWORD)]
dxva2.GetPhysicalMonitorsFromHMONITOR.argtypes = [W.HMONITOR, W.DWORD, P(PHYS)]
dxva2.DestroyPhysicalMonitors.argtypes = [W.DWORD, P(PHYS)]
dxva2.GetVCPFeatureAndVCPFeatureReply.argtypes = [W.HANDLE, ctypes.c_ubyte, P(W.DWORD), P(W.DWORD), P(W.DWORD)]
dxva2.SetVCPFeature.argtypes = [W.HANDLE, ctypes.c_ubyte, W.DWORD]
user32.EnumDisplayMonitors.argtypes = [W.HDC, P(RECT), ctypes.c_void_p, W.LPARAM]
gdi32.CreateDCW.argtypes = [W.LPCWSTR, W.LPCWSTR, W.LPCWSTR, ctypes.c_void_p]
gdi32.CreateDCW.restype = ctypes.c_void_p
gdi32.SetDeviceGammaRamp.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
gdi32.DeleteDC.argtypes = [ctypes.c_void_p]


def _dm(dev, idx=-1):
    m = DEVMODE(); m.dmSize = ctypes.sizeof(DEVMODE)
    ok = user32.EnumDisplaySettingsExW(dev, idx, ctypes.byref(m), 0)
    return m if ok else None


# ------------------------------------------------------------------ DisplayConfig plumbing
def _paths():
    np_, nm = W.UINT(), W.UINT()
    if ctypes.windll.user32.GetDisplayConfigBufferSizes(2, ctypes.byref(np_), ctypes.byref(nm)) != 0:
        return []
    paths, modes = (PATH * np_.value)(), (MODE_T * max(1, nm.value))()
    if ctypes.windll.user32.QueryDisplayConfig(2, ctypes.byref(np_), paths, ctypes.byref(nm), modes, None) != 0:
        return []
    return list(paths)[:np_.value]


def _info(struct, typ, adapter, ident):
    struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ, ctypes.sizeof(struct), adapter, ident
    return ctypes.windll.user32.DisplayConfigGetDeviceInfo(ctypes.byref(struct)) == 0


def _set_info(struct, typ, adapter, ident):
    struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ, ctypes.sizeof(struct), adapter, ident
    return ctypes.windll.user32.DisplayConfigSetDeviceInfo(ctypes.byref(struct)) == 0


def _gdi_for_path(p):
    s = SRC_NAME()
    return s.name if _info(s, 1, p.sAdapter, p.sId) else ""


def _path_for(dev):
    for p in _paths():
        if _gdi_for_path(p).lower() == dev.lower():
            return p
    return None


def _edid(device_path):
    """Raw EDID bytes for a monitorDevicePath like \\\\?\\DISPLAY#DELA0A5#5&1234&0&UID4352#{guid}."""
    try:
        parts = device_path.split("#")
        key = rf"SYSTEM\CurrentControlSet\Enum\DISPLAY\{parts[1]}\{parts[2]}\Device Parameters"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key) as k:
            return bytes(winreg.QueryValueEx(k, "EDID")[0])
    except OSError:
        return b""


def _parse_edid(e):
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


_MAKERS = {"DEL": "Dell", "DLL": "Dell", "GSM": "LG", "LGD": "LG", "SAM": "Samsung", "SEC": "Samsung", "AUS": "ASUS",
           "ACI": "ASUS", "ACR": "Acer", "BNQ": "BenQ", "MSI": "MSI", "GBT": "Gigabyte", "AOC": "AOC", "PHL": "Philips",
           "HWP": "HP", "HPN": "HP", "LEN": "Lenovo", "VSC": "ViewSonic", "IVM": "Iiyama", "NEC": "NEC", "EIZ": "EIZO",
           "SNY": "Sony", "PAN": "Panasonic", "TOS": "Toshiba", "MEI": "Panasonic", "APP": "Apple", "HSD": "Hannspree",
           "CMN": "Innolux (laptop)", "BOE": "BOE (laptop)", "LGD": "LG (laptop)", "AUO": "AUO (laptop)",
           "SHP": "Sharp", "XMI": "Xiaomi", "HKC": "HKC", "KOS": "KDS", "MAX": "Maxdata", "FUS": "Fujitsu"}
_TECH = {0: "VGA", 1: "S-Video", 2: "Composite", 3: "Component", 4: "DVI", 5: "HDMI", 6: "LVDS", 8: "D-Sub", 9: "SDI",
         10: "DisplayPort", 11: "DisplayPort", 12: "UDI", 13: "UDI", 14: "SDTV dongle", 15: "Miracast",
         16: "Indirect (vezetéknélküli)", 17: "Indirect (kábeles)", 0x80000000: "Belső panel"}


# ------------------------------------------------------------------ reading
def monitors():
    """All attached monitors with everything we can read. Slow-ish (tens of ms), call from a worker thread."""
    out, i = [], 0
    while True:
        d = DISPLAY_DEVICE(); d.cb = ctypes.sizeof(d)
        if not user32.EnumDisplayDevicesW(None, i, ctypes.byref(d), 0):
            break
        i += 1
        if not (d.StateFlags & 1):          # not attached to the desktop
            continue
        out.append(_one(d))
    return out


def _one(d):
    dev = d.DeviceName
    m = _dm(dev)
    cur = {"w": m.dmPelsWidth, "h": m.dmPelsHeight, "hz": m.dmDisplayFrequency, "bits": m.dmBitsPerPel,
           "orient": m.dmDisplayOrientation} if m else {}
    pos = (m.dmPositionX, m.dmPositionY) if m else (0, 0)
    native = _dm(dev, -1)
    modes, seen, k = [], set(), 0
    while True:
        mm = _dm(dev, k)
        if not mm:
            break
        k += 1
        key = (mm.dmPelsWidth, mm.dmPelsHeight, mm.dmDisplayFrequency)
        if key not in seen and mm.dmBitsPerPel >= 32:
            seen.add(key); modes.append(key)
    info = {"dev": dev, "primary": bool(d.StateFlags & 4), "x": pos[0], "y": pos[1], "cur": cur,
            "modes": sorted(modes, reverse=True), "name": "", "maker": "", "model": "", "inch": None, "serial": "",
            "year": None, "tech": "", "hdr": None, "bits_color": None, "scale": None, "sdr": None}
    mon = ctypes.windll.user32
    p = _path_for(dev)
    if p:
        t = TGT_NAME()
        if _info(t, 2, p.tAdapter, p.tId):
            info["name"] = t.friendly or ""
            info["tech"] = _TECH.get(t.tech & 0xFFFFFFFF, "")
            e = _parse_edid(_edid(t.path)); info["edid"] = e
            info["model"] = e.get("model", ""); info["inch"] = e.get("inch"); info["serial"] = e.get("serial", "")
            info["maker"] = e.get("maker_id", ""); info["year"] = e.get("year"); info["size_cm"] = (e.get("w_cm"), e.get("h_cm"))
            info["path"] = t.path
        a = ADV_COLOR()
        if _info(a, 9, p.tAdapter, p.tId):
            info["hdr"] = {"supported": bool(a.value & 1), "enabled": bool(a.value & 2),
                           "forced_off": bool(a.value & 8)}
            info["bits_color"] = a.bits or None
        s = SDR_WHITE()
        if info["hdr"] and info["hdr"]["enabled"] and _info(s, 11, p.tAdapter, p.tId):
            info["sdr"] = s.level
        g = DPI_GET()
        if _info_raw(g, 0xFFFFFFFD, p.sAdapter, p.sId):
            rec = abs(g.min)
            info["scale"] = {"list": [x for x in DPI_LIST[rec + g.min:rec + g.max + 1]] if rec + g.max < len(DPI_LIST) else [],
                             "cur": DPI_LIST[rec + g.cur] if 0 <= rec + g.cur < len(DPI_LIST) else None,
                             "recommended": DPI_LIST[rec] if rec < len(DPI_LIST) else None}
    if not info["name"]:
        dd = DISPLAY_DEVICE(); dd.cb = ctypes.sizeof(dd)
        if user32.EnumDisplayDevicesW(dev, 0, ctypes.byref(dd), 0):
            info["name"] = dd.DeviceString
    nm = (info["model"] or info["name"] or "").strip()
    if nm.lower() in ("", "generic pnp monitor", "generic monitor", "default monitor", "pnp monitor"):
        nm = "Monitor"
    brand = _MAKERS.get(info["maker"], "")
    if brand and not nm.lower().startswith(brand.lower()):
        nm = f"{brand} {nm}"
    info["label"] = nm
    return info


def _info_raw(struct, typ, adapter, ident):
    struct.h.type, struct.h.size, struct.h.adapter, struct.h.id = typ & 0xFFFFFFFF, ctypes.sizeof(struct), adapter, ident
    return ctypes.windll.user32.DisplayConfigGetDeviceInfo(ctypes.byref(struct)) == 0


def topology():
    """'extend' | 'clone' | 'single' by comparing positions of the attached monitors."""
    ms = []
    i = 0
    while True:
        d = DISPLAY_DEVICE(); d.cb = ctypes.sizeof(d)
        if not user32.EnumDisplayDevicesW(None, i, ctypes.byref(d), 0):
            break
        i += 1
        if d.StateFlags & 1:
            m = _dm(d.DeviceName)
            if m:
                ms.append((m.dmPositionX, m.dmPositionY))
    if len(ms) <= 1:
        return "single"
    return "clone" if len(set(ms)) == 1 else "extend"


# ------------------------------------------------------------------ mode changes
def _apply(dev, m, flags):
    r = user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, flags, None)
    return r == DISP_CHANGE_OK, r


def set_mode(dev, w=None, h=None, hz=None, orient=None):
    """Change resolution / refresh rate / orientation. Returns (ok, message)."""
    m = _dm(dev)
    if not m:
        return False, "A monitor nem olvasható."
    cw, ch = m.dmPelsWidth, m.dmPelsHeight
    if orient is not None and (orient % 2) != (m.dmDisplayOrientation % 2):
        cw, ch = ch, cw                       # a quarter turn swaps width and height
        if w is None and h is None:
            w, h = cw, ch
    if orient is not None:
        m.dmDisplayOrientation = orient; m.dmFields |= DM_ORIENT
    if w and h:
        m.dmPelsWidth, m.dmPelsHeight = w, h; m.dmFields |= DM_W | DM_H
    if hz:
        m.dmDisplayFrequency = hz; m.dmFields |= DM_FREQ
    ok, r = _apply(dev, m, CDS_TEST)
    if not ok:
        return False, "Ezt a monitor vagy a videókártya nem támogatja ebben a kombinációban."
    ok, r = _apply(dev, m, CDS_UPDATEREGISTRY)
    return ok, "" if ok else f"A Windows elutasította (kód: {r})."


def set_enabled(dev, on, x=0, y=0):
    """Switch a single monitor off (detach) or on again."""
    m = _dm(dev, -1 if not on else -2) if on else _dm(dev)
    if not on:
        m = DEVMODE(); m.dmSize = ctypes.sizeof(DEVMODE)
        m.dmFields = DM_POSITION | DM_W | DM_H; m.dmPelsWidth = m.dmPelsHeight = 0
    else:
        m = _dm(dev, -2) or _dm(dev)
        if not m:
            return False
        m.dmPositionX, m.dmPositionY = x, y; m.dmFields |= DM_POSITION
    r1 = user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, CDS_UPDATEREGISTRY | CDS_NORESET, None)
    r2 = user32.ChangeDisplaySettingsExW(None, None, None, 0, None)
    return r1 == 0 and r2 == 0


def set_topology(kind):
    f = TOPO.get(kind)
    if not f:
        return False
    return ctypes.windll.user32.SetDisplayConfig(0, None, 0, None, f | 0x80) == 0


def set_primary(dev):
    """Make `dev` the main monitor: it moves to (0,0), every other monitor shifts by the same amount."""
    ms = monitors()
    me = next((x for x in ms if x["dev"] == dev), None)
    if not me:
        return False
    dx, dy = me["x"], me["y"]
    for x in ms:
        mm = _dm(x["dev"])
        if not mm:
            continue
        mm.dmPositionX, mm.dmPositionY = x["x"] - dx, x["y"] - dy; mm.dmFields |= DM_POSITION
        fl = CDS_UPDATEREGISTRY | CDS_NORESET | (CDS_SET_PRIMARY if x["dev"] == dev else 0)
        user32.ChangeDisplaySettingsExW(x["dev"], ctypes.byref(mm), None, fl, None)
    return user32.ChangeDisplaySettingsExW(None, None, None, 0, None) == 0


def place(dev, side, ref):
    """Put monitor `dev` to the left / right / above / below monitor `ref` (dict from monitors())."""
    m = _dm(dev); r = ref["cur"]
    if not m or not r:
        return False
    w, h = m.dmPelsWidth, m.dmPelsHeight
    x, y = {"right": (ref["x"] + r["w"], ref["y"]), "left": (ref["x"] - w, ref["y"]),
            "above": (ref["x"], ref["y"] - h), "below": (ref["x"], ref["y"] + r["h"])}[side]
    m.dmPositionX, m.dmPositionY = x, y; m.dmFields |= DM_POSITION
    user32.ChangeDisplaySettingsExW(dev, ctypes.byref(m), None, CDS_UPDATEREGISTRY | CDS_NORESET, None)
    return user32.ChangeDisplaySettingsExW(None, None, None, 0, None) == 0


# ------------------------------------------------------------------ HDR, scaling
def set_hdr(dev, on):
    p = _path_for(dev)
    if not p:
        return False
    s = SET_ADV(); s.value = 1 if on else 0
    return _set_info(s, 10, p.tAdapter, p.tId)


def set_sdr_level(dev, nits):
    p = _path_for(dev)
    if not p:
        return False
    s = SDR_WHITE(); s.level = int(max(80, min(480, nits)) * 1000 / 80); s.final = 1
    return _set_info(s, 0xFFFFFFEE, p.tAdapter, p.tId)


def set_scale(dev, percent):
    p = _path_for(dev)
    if not p:
        return False
    g = DPI_GET()
    if not _info_raw(g, 0xFFFFFFFD, p.sAdapter, p.sId) or percent not in DPI_LIST:
        return False
    rec = abs(g.min)
    s = DPI_SET(); s.rel = DPI_LIST.index(percent) - rec
    return _set_info(s, 0xFFFFFFFC, p.sAdapter, p.sId)


# ------------------------------------------------------------------ DDC/CI (monitor's own menu) and laptop panels
class _Phys:
    """Physical monitor handle for one GDI device name (closed on exit)."""
    def __init__(self, dev):
        self.dev, self.hs = dev, []

    def __enter__(self):
        found = []
        CB = ctypes.WINFUNCTYPE(W.BOOL, W.HMONITOR, W.HDC, ctypes.POINTER(RECT), W.LPARAM)

        def cb(hm, _dc, _r, _l):
            mi = MONITORINFOEX(); mi.cb = ctypes.sizeof(mi)
            if user32.GetMonitorInfoW(hm, ctypes.byref(mi)) and mi.dev.lower() == self.dev.lower():
                found.append(hm)
            return True
        user32.EnumDisplayMonitors(None, None, CB(cb), 0)
        for hm in found:
            n = W.DWORD()
            if dxva2.GetNumberOfPhysicalMonitorsFromHMONITOR(hm, ctypes.byref(n)) and n.value:
                arr = (PHYS * n.value)()
                if dxva2.GetPhysicalMonitorsFromHMONITOR(hm, n.value, arr):
                    self.hs = list(arr)
        return self

    def __exit__(self, *a):
        if self.hs:
            arr = (PHYS * len(self.hs))(*self.hs)
            dxva2.DestroyPhysicalMonitors(len(self.hs), arr)

    @property
    def h(self):
        return self.hs[0].h if self.hs else None

    def vcp(self, code):
        """(current, maximum) for a VCP code or None."""
        if not self.hs:
            return None
        cur, mx, typ = W.DWORD(), W.DWORD(), W.DWORD()
        if dxva2.GetVCPFeatureAndVCPFeatureReply(self.h, code, ctypes.byref(typ), ctypes.byref(cur),
                                                 ctypes.byref(mx)):
            return cur.value, mx.value
        return None

    def set_vcp(self, code, v):
        return bool(self.hs) and bool(dxva2.SetVCPFeature(self.h, code, W.DWORD(int(v))))


VCP = {"brightness": 0x10, "contrast": 0x12, "red": 0x16, "green": 0x18, "blue": 0x1A, "sharpness": 0x87,
       "volume": 0x62, "input": 0x60, "preset": 0x14}


def _wmi_ps(script):
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script], capture_output=True,
                           text=True, timeout=15, creationflags=NO_WINDOW)
        return r.stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def _input_list(p):
    """Inputs the monitor itself lists in its DDC/CI capabilities string, e.g. 60(01 0F 11) -> (1, 15, 17); () if unknown."""
    try:
        n = W.DWORD()
        dxva2.GetCapabilitiesStringLength.argtypes = [W.HANDLE, P(W.DWORD)]
        dxva2.CapabilitiesRequestAndCapabilitiesReply.argtypes = [W.HANDLE, ctypes.c_char_p, W.DWORD]
        if not p.hs or not dxva2.GetCapabilitiesStringLength(p.hs[0].h, ctypes.byref(n)) or n.value < 4:
            return ()
        buf = ctypes.create_string_buffer(n.value + 1)
        if not dxva2.CapabilitiesRequestAndCapabilitiesReply(p.hs[0].h, buf, n.value):
            return ()
        m = re.search(r"\b60\(([0-9A-Fa-f ]+)\)", buf.value.decode("latin-1"))
        return tuple(int(x, 16) for x in m.group(1).split()) if m else ()
    except (OSError, ValueError):
        return ()


def controls(dev):
    """What the monitor itself lets us change: {name: (current, max)}; 'laptop' key when it is the built-in panel."""
    out = {}
    with _Phys(dev) as p:
        for k, code in VCP.items():
            v = p.vcp(code)
            if v and v[1] > 0:
                out[k] = v
        if "input" in out:
            out["inputs"] = (_input_list(p),)
    if "brightness" not in out:
        v = _wmi_ps("(Get-CimInstance -Namespace root/wmi -ClassName WmiMonitorBrightness | Select -First 1)"
                    ".CurrentBrightness")
        if v.isdigit():
            out["brightness"] = (int(v), 100); out["laptop"] = (1, 1)
    return out


def set_control(dev, name, value, laptop=False):
    if laptop and name == "brightness":
        _wmi_ps(f"(Get-CimInstance -Namespace root/wmi -ClassName WmiMonitorBrightnessMethods | Select -First 1)"
                f" | Invoke-CimMethod -MethodName WmiSetBrightness -Arguments @{{Timeout=1;Brightness={int(value)}}}")
        return True
    with _Phys(dev) as p:
        return p.set_vcp(VCP[name], value)


# ------------------------------------------------------------------ night filter / colour temperature (gamma ramp)
def _kelvin_rgb(k):
    if k >= 6500:
        return (1.0, 1.0, 1.0)
    t = k / 100.0
    r = 255 if t <= 66 else max(0, min(255, 329.698727446 * ((t - 60) ** -0.1332047592)))
    g = (99.4708025861 * math.log(t) - 161.1195681661) if t <= 66 else 288.1221695283 * ((t - 60) ** -0.0755148492)
    b = 255 if t >= 66 else (0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307)
    return tuple(max(0.0, min(255.0, c)) / 255.0 for c in (r, g, b))


def set_color_filter(dev, kelvin=6500, gamma=1.0, dim=1.0):
    """Warm the picture (kelvin 1900-6500), set gamma (0.5-2.5) and software dimming (0.3-1). 6500/1.0/1.0 = off."""
    dc = gdi32.CreateDCW("DISPLAY", dev, None, None)
    if not dc:
        return False
    try:
        rgb = _kelvin_rgb(kelvin)
        ramp = (ctypes.c_ushort * 768)()
        for c in range(3):
            for i in range(256):
                v = ((i / 255.0) ** (1.0 / gamma)) * rgb[c] * dim
                ramp[c * 256 + i] = int(max(0.0, min(1.0, v)) * 65535)
        return bool(gdi32.SetDeviceGammaRamp(dc, ctypes.byref(ramp)))
    finally:
        gdi32.DeleteDC(dc)


# ------------------------------------------------------------------ system-wide display options
_GPU = r"Software\Microsoft\DirectX\UserGpuPreferences"
_GPU_VAL = "DirectXUserGlobalSettings"


def _gpu_flags():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _GPU) as k:
            s = winreg.QueryValueEx(k, _GPU_VAL)[0]
    except OSError:
        s = ""
    return dict(x.split("=", 1) for x in s.split(";") if "=" in x)


def gpu_option(name):
    v = _gpu_flags().get(name)
    return None if v is None else v == "1"


def set_gpu_option(name, on):
    f = _gpu_flags(); f[name] = "1" if on else "0"
    try:
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, _GPU) as k:
            winreg.SetValueEx(k, _GPU_VAL, 0, winreg.REG_SZ, "".join(f"{a}={b};" for a, b in f.items()))
        return True
    except OSError:
        return False


GPU_OPTIONS = {"vrr": "VRROptimizeEnable", "autohdr": "AutoHDREnable", "windowed": "SwapEffectUpgradeEnable"}


def text_scale():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Accessibility") as k:
            return int(winreg.QueryValueEx(k, "TextScaleFactor")[0])
    except OSError:
        return 100


def set_text_scale(pct):
    try:
        with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Accessibility") as k:
            winreg.SetValueEx(k, "TextScaleFactor", 0, winreg.REG_DWORD, int(pct))
        user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "WindowMetrics", 2, 2000, None)   # WM_SETTINGCHANGE
        user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "TextScaleFactor", 2, 2000, None)
        return True
    except OSError:
        return False


def cleartype():
    v = W.BOOL()
    return bool(user32.SystemParametersInfoW(0x1048, 0, ctypes.byref(v), 0)) and bool(v.value)   # SPI_GETCLEARTYPE


def set_cleartype(on):
    return bool(user32.SystemParametersInfoW(0x1049, 0, ctypes.c_void_p(1 if on else 0), 3))     # SPI_SETCLEARTYPE


# ------------------------------------------------------------------ colour profiles
_ICC_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), r"System32\spool\drivers\color")


def color_profiles():
    try:
        return sorted(f for f in os.listdir(_ICC_DIR) if f.lower().endswith((".icm", ".icc")))
    except OSError:
        return []


def current_profile(dev_path):
    try:
        mscms = ctypes.windll.mscms
        buf = ctypes.create_unicode_buffer(520)
        n = W.DWORD(ctypes.sizeof(buf))
        if mscms.WcsGetDefaultColorProfile(1, dev_path, 0, 0, 0, n, buf) and buf.value:   # 1 = current user, CPT_ICC=0
            return os.path.basename(buf.value)
    except (OSError, AttributeError):
        pass
    return ""


def set_profile(dev_path, profile):
    try:
        mscms = ctypes.windll.mscms
        ok = mscms.WcsAssociateColorProfileWithDevice(1, profile, dev_path)
        if ok:
            mscms.WcsSetDefaultColorProfile(1, dev_path, 0, 0, 0, profile)
        return bool(ok)
    except (OSError, AttributeError):
        return False


# ------------------------------------------------------------------ Windows' own pages
WINDOWS_PAGES = {
    "nightlight": "ms-settings:nightlight", "hdr": "ms-settings:display-hdr", "advanced": "ms-settings:display-advanced",
    "graphics": "ms-settings:display-advancedgraphics", "display": "ms-settings:display",
    "brightness": "ms-settings:display",
}


def open_windows_page(key):
    try:
        os.startfile(WINDOWS_PAGES[key])
        return True
    except OSError:
        return False


def run_tool(name):
    """Colour calibration (dccw) or ClearType text tuner (cttune)."""
    try:
        subprocess.Popen([name + ".exe"], creationflags=NO_WINDOW)
        return True
    except OSError:
        return False
