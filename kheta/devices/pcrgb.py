"""PC case RGB (motherboard headers, fans, RAM, GPU, case controllers): what is in this PC and what drives it.

The lighting itself goes through OpenRGB (it knows ASUS Aura, MSI Mystic Light, Gigabyte RGB Fusion, ASRock
Polychrome, Corsair, NZXT, Lian Li, Thermaltake, G.Skill/Kingston/Corsair RAM, GPUs ...). Motherboard and RAM
lighting sits on the SMBus, which needs the PawnIO driver and OpenRGB running as administrator.
This module finds: the motherboard, the RGB software/drivers installed or running (they can fight over the
devices - close them while Kheta Tool/OpenRGB controls the lighting) and whether PawnIO is installed.
"""
import subprocess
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


def motherboard():
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\BIOS") as k:
            maker = winreg.QueryValueEx(k, "BaseBoardManufacturer")[0].strip()
            model = winreg.QueryValueEx(k, "BaseBoardProduct")[0].strip()
    except OSError:
        return None, None, None
    rgb = next((v for key, v in RGB_BOARD_MAKERS.items() if key in maker.lower()), None)
    return maker, model, rgb


def _processes():
    try:
        out = subprocess.run(["tasklist", "/fo", "csv", "/nh"], capture_output=True, text=True, timeout=8,
                             creationflags=0x08000000).stdout
    except (OSError, subprocess.SubprocessError):
        return set()
    return {line.split('","')[0].strip('"').lower().removesuffix(".exe") for line in out.splitlines() if line}


def _installed_names():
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
    procs, inst = _processes(), _installed_names()
    found = []
    for name, (pnames, words) in SOFTWARE.items():
        running = any(p in procs for p in pnames)
        installed = any(w in n for w in words for n in inst)
        if running or installed:
            found.append((name, running, installed))
    return found


def pawnio_installed():
    """PawnIO: the signed driver OpenRGB 1.x uses for motherboard / RAM (SMBus) lighting."""
    for path in (r"SYSTEM\CurrentControlSet\Services\PawnIO", r"SOFTWARE\PawnIO"):
        try:
            winreg.CloseKey(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, path))
            return True
        except OSError:
            pass
    return False


PAWNIO_PAGE = "https://pawnio.eu/"


def summary():
    maker, model, rgb = motherboard()
    return {"board": f"{maker} {model}".strip() if maker else None, "board_rgb": rgb,
            "software": rgb_software(), "pawnio": pawnio_installed()}
