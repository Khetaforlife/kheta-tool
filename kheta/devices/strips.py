"""LED strips and smart lights over WiFi and Bluetooth (the ones normally driven by a phone app).

Discovery (all local, no cloud account):
  WiFi  WLED (mDNS _wled._tcp), Magic Home / Zengge (UDP 48899), Govee (LAN API, UDP 4001/4002 - "LAN control"
        must be on in the Govee app), Yeelight (SSDP 1982 - "LAN control" on in the Yeelight app)
  BT    ELK-BLEDOM / duoCo / Lotus Lantern (service FFF0), Triones / Happy Lighting / LEDBLE (FFD5/FFD9)
Devices that are found but not recognised can be added by hand with one of these protocols.
"""
import asyncio
import json
import socket
import struct
import threading
import time
import urllib.request
from dataclasses import asdict, dataclass

PROTOCOLS = {
    "wled": "WLED (WiFi)",
    "magichome": "Magic Home / Zengge (WiFi)",
    "govee": "Govee LAN (WiFi)",
    "yeelight": "Yeelight (WiFi)",
    "ble_elk": "ELK-BLEDOM / duoCo / Lotus Lantern (Bluetooth)",
    "ble_triones": "Triones / Happy Lighting (Bluetooth)",
}
BLE_NAMES = {"ble_elk": ("ELK-", "BLEDOM", "MELK", "ELK_", "DUOCO", "LEDNETWF"),
             "ble_triones": ("TRIONES", "LEDBLE", "QHM-", "HAPPY", "DREAM")}
ELK_CHAR = "0000fff3-0000-1000-8000-00805f9b34fb"
TRIONES_CHAR = "0000ffd9-0000-1000-8000-00805f9b34fb"


@dataclass
class Strip:
    proto: str          # key of PROTOCOLS, or None = found but unknown (needs manual protocol)
    address: str        # IP address or Bluetooth address
    name: str
    model: str = ""

    @property
    def id(self):
        return f"{self.proto}:{self.address}"

    @property
    def kind(self):
        return "Bluetooth" if (self.proto or "").startswith("ble") or ":" in self.address else "WiFi"

    def to_dict(self):
        return asdict(self)


# --------------------------------------------------------------------------- WiFi discovery
def _udp(timeout):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    s.settimeout(timeout)
    return s


def _collect(s, until, fn):
    while time.time() < until:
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
        _collect(s, time.time() + t, got)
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
        _collect(rx, time.time() + t, got)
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
        _collect(s, time.time() + t, got)
    finally:
        s.close()


def _mdns_query(name):
    q = struct.pack(">HHHHHH", 0, 0, 1, 0, 0, 0)
    for part in name.split("."):
        q += bytes([len(part)]) + part.encode()
    return q + b"\0" + struct.pack(">HH", 12, 0x8001)  # PTR, class IN with "unicast response" bit


def _wled(found, t):
    s = _udp(0.5)
    ips = set()
    try:
        s.sendto(_mdns_query("_wled._tcp.local"), ("224.0.0.251", 5353))
        _collect(s, time.time() + t, lambda data, ip: ips.add(ip) if b"_wled" in data else None)
    finally:
        s.close()
    for ip in ips:
        name = "WLED"
        try:
            with urllib.request.urlopen(f"http://{ip}/json/info", timeout=2) as r:
                name = json.loads(r.read()).get("name") or name
        except OSError:
            pass
        found.append(Strip("wled", ip, name, "WLED"))


def discover_wifi(t=2.5):
    found = []
    threads = [threading.Thread(target=f, args=(found, t), daemon=True) for f in (_magichome, _govee, _yeelight, _wled)]
    for th in threads:
        th.start()
    for th in threads:
        th.join(t + 4)
    uniq = {}
    for s in found:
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


def discover_ble(t=6.0):
    """Returns (recognised strips, other named Bluetooth devices that could be added by hand)."""
    from bleak import BleakScanner

    async def scan():
        return await BleakScanner.discover(timeout=t, return_adv=True)
    try:
        res = asyncio.run(scan())
    except Exception as e:  # noqa: BLE001 - BleakError, OSError, WinRT errors: Bluetooth off or missing
        raise RuntimeError("A Bluetooth nem érhető el: kapcsold be a Windows Bluetooth-beállításaiban "
                           "(vagy ennek a gépnek nincs Bluetooth-adaptere).") from e
    strips, other = [], []
    for addr, (dev, adv) in res.items():
        name = (adv.local_name or dev.name or "").strip()
        uuids = " ".join(adv.service_uuids or []).lower()
        up = name.upper()
        proto = None
        if "0000fff0" in uuids or any(up.startswith(p) for p in BLE_NAMES["ble_elk"]):
            proto = "ble_elk"
        elif "0000ffd5" in uuids or "0000ffd0" in uuids or any(up.startswith(p) for p in BLE_NAMES["ble_triones"]):
            proto = "ble_triones"
        if proto:
            strips.append(Strip(proto, addr, name or "Bluetooth LED", ""))
        elif name:
            other.append(Strip(None, addr, name, ""))
    return strips, sorted(other, key=lambda s: s.name.lower())


# --------------------------------------------------------------------------- control
def _magichome_send(ip, payload):
    payload = bytes(payload)
    payload += bytes([sum(payload) & 0xFF])
    with socket.create_connection((ip, 5577), timeout=3) as c:
        c.sendall(payload)


def _ble_write(address, char, packets):
    from bleak import BleakClient

    async def go():
        async with BleakClient(address, timeout=12) as c:
            for p in packets:
                await c.write_gatt_char(char, bytes(p), response=False)
                await asyncio.sleep(0.05)
    asyncio.run(go())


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
    elif p == "ble_triones":
        k = bri / 100
        pk = [[0xCC, 0x23 if on else 0x24, 0x33]]
        if on:
            pk.append([0x56, round(r * k), round(g * k), round(b * k), 0x00, 0xF0, 0xAA])
        _ble_write(a, TRIONES_CHAR, pk)
    else:
        raise RuntimeError("Ismeretlen protokoll – add hozzá kézzel egy protokollal.")


def ping(strip):
    """Quick reachability check for WiFi strips (Bluetooth ones are checked when used)."""
    if isinstance(strip, dict):
        strip = Strip(**strip)
    port = {"wled": 80, "magichome": 5577, "yeelight": 55443}.get(strip.proto)
    if not port:
        return True
    host = strip.address
    if host.count(":") == 1:  # "ip:port" given by hand
        host, port = host.split(":")[0], int(host.split(":")[1])
    try:
        socket.create_connection((host, port), timeout=1.5).close()
        return True
    except OSError:
        return False
