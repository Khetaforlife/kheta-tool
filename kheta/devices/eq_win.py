"""System-wide equalizer through Equalizer APO (https://sourceforge.net/projects/equalizerapo, GPL-2.0).

Windows has no built-in EQ, so Kheta Tool writes a small include file for Equalizer APO:
  <APO>\\config\\config.txt  gets one line  "Include: kheta_eq.txt"   (one-time, needs admin -> UAC prompt)
  <APO>\\config\\kheta_eq.txt  is made writable for the user, so later changes need no admin rights.
Equalizer APO reloads the files by itself, so every change is heard immediately.
"""
import ctypes
import os
import tempfile
import winreg

BANDS = [31, 62, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
PRESETS = {
    "Sík": [0] * 10,
    "Basszus": [7, 6, 4, 2, 0, 0, 0, 0, 0, 0],
    "Játék (lépések)": [-2, -1, 0, 0, 1, 3, 5, 5, 3, 1],
    "Zene": [4, 3, 1, 0, -1, 0, 1, 3, 4, 4],
    "Beszéd": [-4, -3, -1, 0, 2, 4, 4, 3, 1, 0],
    "Mozi": [5, 4, 2, 0, 0, 1, 2, 3, 3, 2],
}
INCLUDE = "kheta_eq.txt"
DOWNLOAD_URL = "https://downloads.sourceforge.net/project/equalizerapo/1.4.2/EqualizerAPO-x64-1.4.2.exe"
DOWNLOAD_SHA256 = "7403be7427bbe1936a40dded082829b6e217fc4f5990fee5cba501f0ae055afa"


def install_path():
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


def installed():
    return install_path() is not None


def _cfg_dir():
    p = install_path()
    return os.path.join(p, "config") if p else None


def linked():
    """True when config.txt includes our file and the file is writable (setup done)."""
    d = _cfg_dir()
    if not d:
        return False
    try:
        with open(os.path.join(d, "config.txt"), encoding="utf-8", errors="replace") as f:
            if not any(line.strip().lower() == f"include: {INCLUDE}" for line in f):
                return False
        with open(os.path.join(d, INCLUDE), "a", encoding="utf-8"):
            return True
    except OSError:
        return False


def _runas(exe, args, wait=True):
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


def link():
    """One-time setup (UAC): adds our include line and lets the current user write our file."""
    d = _cfg_dir()
    if not d:
        raise RuntimeError("Az Equalizer APO nincs telepítve.")
    cfg, inc = os.path.join(d, "config.txt"), os.path.join(d, INCLUDE)
    user = os.environ.get("USERNAME", "")
    ps = (f"$c='{cfg}'; $i='{inc}'; if (-not (Test-Path $i)) {{ Set-Content -LiteralPath $i -Value '# Kheta Tool EQ' -Encoding UTF8 }}; "
          f"if (-not (Select-String -LiteralPath $c -SimpleMatch 'Include: {INCLUDE}' -Quiet)) "
          f"{{ Add-Content -LiteralPath $c -Value \"`r`nInclude: {INCLUDE}\" -Encoding UTF8 }}; "
          f"icacls $i /grant \"{user}:(M)\" | Out-Null")
    code = _runas("powershell.exe", f'-NoProfile -ExecutionPolicy Bypass -Command "{ps}"')
    if code is None:
        raise RuntimeError("A beállítást megszakítottad (rendszergazdai jóváhagyás kellett volna).")
    if not linked():
        raise RuntimeError("Nem sikerült összekapcsolni az Equalizer APO-val.")


def write(gains, enabled=True, device=None):
    """Writes the EQ. gains: 10 values in dB (-12..12). device: output name to limit the EQ to (None = all)."""
    d = _cfg_dir()
    lines = ["# Kheta Tool EQ - ezt a fajlt a Kheta Tool irja"]
    if enabled and any(gains):
        if device:
            lines.append(f"Device: {device}")
        lines.append(f"Preamp: {-max(0, max(gains)):.1f} dB")  # avoid clipping when bands are boosted
        lines.append("GraphicEQ: " + "; ".join(f"{f} {g:.1f}" for f, g in zip(BANDS, gains)))
        if device:
            lines.append("Device: all")
    with open(os.path.join(d, INCLUDE), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def download_and_install(progress=None):
    """Downloads the official Equalizer APO 1.4.2 installer (SHA-256 checked) and starts it (UAC)."""
    from ..netutil import fetch
    dest = os.path.join(tempfile.gettempdir(), "KhetaTool", "EqualizerAPO-x64-1.4.2.exe")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    fetch(DOWNLOAD_URL, dest, DOWNLOAD_SHA256, progress)
    code = _runas(dest, "")
    if code is None:
        raise RuntimeError("A telepítést megszakítottad.")
    return code


def open_configurator():
    p = install_path()
    exe = os.path.join(p, "DeviceSelector.exe") if p else None
    if exe and os.path.exists(exe):
        _runas(exe, "", wait=False)
        return True
    return False
