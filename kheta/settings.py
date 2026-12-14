import json
import os
from pathlib import Path

DIR = Path(os.environ.get("APPDATA", Path.home())) / "Kheta Tool"
FILE = DIR / "settings.json"

DEFAULTS = {
    "keyboard": {"effect": 16, "brightness": 4, "speed": 2, "color_index": 7, "rgb": "#7c5cff"},
    "mouse": {"mode": "static", "speed": 2, "brightness": 7, "direction": 0, "color": "#7c5cff"},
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
}


def load():
    data = json.loads(json.dumps(DEFAULTS))
    try:
        stored = json.loads(FILE.read_text(encoding="utf-8"))
        for k, v in stored.items():
            if isinstance(v, dict) and isinstance(data.get(k), dict):
                data[k].update(v)
            else:
                data[k] = v
    except (OSError, ValueError):
        pass
    m = data["mouse"]
    if "colors" in m:  # older versions stored one colour per DPI level
        m.setdefault("color", (m.pop("colors") or [DEFAULTS["mouse"]["color"]])[0])
    return data


def save(data):
    DIR.mkdir(parents=True, exist_ok=True)
    FILE.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
