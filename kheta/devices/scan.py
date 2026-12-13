"""Device scanner: finds the keyboards and mice on this PC and matches them with a lighting driver.

Every keyboard and mouse gets the general Windows controls (sensitivity, repeat rate, ...). Devices whose
lighting protocol Kheta Tool knows get full control. A device that is not recognised automatically can be
added by hand: it is assigned to a driver only if it exposes the vendor HID collection that driver talks to,
so no command is ever sent to an incompatible device.
"""
from dataclasses import dataclass, field

import hid

from . import keyboard, mouse

# driver id -> description. ids: devices recognised automatically; probe: (usage page, usage or None)
DRIVERS = {
    "genesis_thor303": {"kind": "keyboard", "name": "Genesis Thor 303 protokoll (világítás, 19 effekt)",
                        "ids": keyboard.IDS, "probe": keyboard.PROBE, "module": keyboard},
    "instant_mouse": {"kind": "mouse", "name": "Instant chipes egér protokoll (világítás + DPI, pl. ISY IGM-4000/4500)",
                      "ids": mouse.IDS, "probe": mouse.PROBE, "module": mouse},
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
    return any(d["usage_page"] == page and (usage is None or d["usage"] == usage) for d in hid.enumerate(vid, pid))


def scan(bindings=None, kinds=None):
    """All HID devices grouped by VID:PID, classified and matched with a driver.
    bindings: {'VID:PID': {'driver': id, 'kind': kind}} added by hand. kinds: {'VID:PID': kind} overrides."""
    bindings = bindings or {}
    devs = {}
    for d in hid.enumerate(0, 0):
        vid, pid = d["vendor_id"], d["product_id"]
        if not vid:
            continue
        dev = devs.get((vid, pid))
        if dev is None:
            dev = devs[(vid, pid)] = Device(vid, pid, "", "", "other")
        dev.usages.add((d["usage_page"], d["usage"]))
        if not dev.name and (d.get("product_string") or "").strip():
            dev.name = d["product_string"].strip()
        if not dev.maker and (d.get("manufacturer_string") or "").strip():
            dev.maker = d["manufacturer_string"].strip()
    for (vid, pid), dev in devs.items():
        if (vid, pid) in KNOWN_NAMES and (not dev.name or dev.name.lower() in ("usb device", "gaming keyboard",
                                                                              "gaming mouse", "usb gaming mouse")):
            dev.name = KNOWN_NAMES[(vid, pid)]
        dev.kind = "mouse" if (1, 2) in dev.usages else "keyboard" if (1, 6) in dev.usages else "other"
        for drv_id, drv in DRIVERS.items():
            if (vid, pid) in drv["ids"]:
                dev.driver = drv_id
                dev.kind = drv["kind"]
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
    for kind, module in (("keyboard", keyboard), ("mouse", mouse)):
        d = pick[kind]
        module.TARGET = (d.vid, d.pid) if d and d.driver and DRIVERS[d.driver]["module"] is module else None
    return pick
