"""Elevated helper programs without a UAC prompt every time.

The Kheta Tool installer (one elevated step) copies LibreHardwareMonitor and OpenRGB into
"%ProgramFiles%\\Kheta Tool Addons" (writable by administrators only) and registers two scheduled tasks for the
user under "\\Kheta Tool\\" that start them with highest privileges. Kheta Tool only triggers those tasks; it cannot
change what they run. Without the tasks the programs are started with the normal Windows prompt."""
import os
import subprocess

ADDON_ROOT = os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"), "Kheta Tool Addons")
SENSORS = r"\Kheta Tool\Sensors"
OPENRGB = r"\Kheta Tool\OpenRGB"
_NOWIN = 0x08000000  # CREATE_NO_WINDOW


def _schtasks(*args):
    try:
        return subprocess.run(["schtasks", *args], capture_output=True, timeout=15, creationflags=_NOWIN).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def exists(name):
    return _schtasks("/query", "/tn", name)


def run(name):
    """Starts the task (no prompt). True when the Task Scheduler accepted it."""
    return exists(name) and _schtasks("/run", "/tn", name)


def addon_path(*parts):
    return os.path.join(ADDON_ROOT, *parts)
