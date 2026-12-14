"""PC case RGB (motherboard headers, fans, RAM, GPU, case controllers): what is in this PC and what drives it.

The lighting itself goes through OpenRGB (it knows ASUS Aura, MSI Mystic Light, Gigabyte RGB Fusion, ASRock
Polychrome, Corsair, NZXT, Lian Li, Thermaltake, G.Skill/Kingston/Corsair RAM, GPUs ...). Motherboard and RAM
lighting sits on the SMBus, which needs the PawnIO driver and OpenRGB running as administrator.
This module finds: the motherboard, the RGB software/drivers installed or running (they can fight over the
devices - close them while Kheta Tool/OpenRGB controls the lighting) and whether PawnIO is installed.
"""
import glob
import os
import subprocess

from .. import plat

if plat.IS_WIN:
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
    if plat.IS_LINUX:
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
    if plat.IS_LINUX:
        import psutil
        out = set()
        for p in psutil.process_iter(["name"]):
            n = (p.info.get("name") or "").lower()
            if n:
                out.add(n)
        return out
    try:
        out = subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True, text=True, timeout=8,
                             creationflags=0x08000000).stdout
    except (OSError, subprocess.SubprocessError):
        return set()
    return {line.split('","')[0].strip('"').lower().removesuffix(".exe") for line in out.splitlines() if line}


def _installed_names():
    if plat.IS_LINUX:  # installed packages of the two supported families, as lower-case names
        fam = plat.distro_family()
        rc, out = plat.run(["pacman", "-Qq"] if fam == "arch" else ["dpkg-query", "-W", "-f=${Package}\\n"], timeout=15)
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
    if plat.IS_LINUX:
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
    if plat.IS_LINUX:
        devs = glob.glob("/dev/i2c-*")
        return bool(devs) and any(os.access(d, os.R_OK | os.W_OK) for d in devs)
    for path in (r"SYSTEM\CurrentControlSet\Services\PawnIO", r"SOFTWARE\PawnIO"):
        try:
            winreg.CloseKey(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path))
            return True
        except OSError:
            pass
    return False


PAWNIO_PAGE = "https://pawnio.eu/" if plat.IS_WIN else "https://openrgb.org/udev.html"


def summary():
    maker, model, rgb = motherboard()
    return {"board": f"{maker} {model}".strip() if maker else None, "board_rgb": rgb,
            "software": rgb_software(), "pawnio": pawnio_installed()}
