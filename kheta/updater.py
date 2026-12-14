"""Automatic updates from the GitHub releases of Khetaforlife/kheta-tool.

The newest release is asked from the GitHub API; if it is newer than this build, its installer
(Kheta-Tool-Setup-x.y.z.exe) is downloaded, checked against the SHA-256 GitHub publishes for the file,
and run silently. The installer closes Kheta Tool, updates it and starts it again (/AUTOUPDATE).
"""
import os
import subprocess
import sys
import tempfile

from . import __version__, plat
from .netutil import fetch, get_json

REPO = "Khetaforlife/kheta-tool"
API = f"https://api.github.com/repos/{REPO}/releases/latest"
PAGE = f"https://github.com/{REPO}/releases/latest"


def _ver(text):
    try:
        return tuple(int(x) for x in text.lstrip("vV").split("-")[0].split("."))
    except ValueError:
        return (0,)


def check():
    """Returns {'version', 'url', 'sha256', 'notes'} when a newer release exists, else None."""
    rel = get_json(API)
    if rel.get("draft") or rel.get("prerelease") or _ver(rel.get("tag_name", "0")) <= _ver(__version__):
        return None
    if plat.IS_LINUX:  # notify only: the package manager (apt / pacman / AUR helper) does the updating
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
    return plat.IS_WIN and getattr(sys, "frozen", False)


def download(info, progress=None):
    dest = os.path.join(tempfile.gettempdir(), "KhetaTool", f"Kheta-Tool-Setup-{info['version']}.exe")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    return fetch(info["url"], dest, info.get("sha256"), progress, timeout=60)


def install(path):
    """Runs the installer silently; it closes this app, updates it and starts the new version."""
    subprocess.Popen([path, "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/CLOSEAPPLICATIONS", "/AUTOUPDATE"],
                     creationflags=0x00000008 | 0x00000200)  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
