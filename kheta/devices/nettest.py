"""Internet speed test and network facts (same code on Windows and Linux, standard library + psutil only).

Measures against Cloudflare's public speed-test servers (speed.cloudflare.com): ping / jitter / packet loss, download,
upload and the ping while the line is loaded ("bufferbloat"). Only what the test itself needs is sent: random bytes
for the upload, nothing about the user. Also collects the local network picture (adapter, Wi-Fi, gateway, DNS, public
address, provider) from the operating system."""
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

HOST = "speed.cloudflare.com"
_CTX = ssl.create_default_context()
_NOWIN = 0x08000000 if os.name == "nt" else 0


class Cancelled(Exception):
    pass


def _conn(timeout=8):
    return http.client.HTTPSConnection(HOST, timeout=timeout, context=_CTX)


# --------------------------------------------------------------------------- latency
def _rtt(conn):
    t = time.perf_counter()
    conn.request("GET", "/__down?bytes=0", headers={"Connection": "keep-alive"})
    conn.getresponse().read()
    return (time.perf_counter() - t) * 1000


def ping(count=20, stop=lambda: False, progress=None):
    """-> dict(min, avg, jitter, loss) in ms / percent. Uses one kept-alive connection (no TLS cost in the numbers)."""
    c, samples, lost = None, [], 0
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
        time.sleep(0.05)
    if not samples:
        raise OSError("Nincs internetkapcsolat (a mérőszerver nem érhető el).")
    jit = statistics.mean(abs(a - b) for a, b in zip(samples, samples[1:])) if len(samples) > 1 else 0.0
    return {"min": min(samples), "avg": statistics.mean(samples), "jitter": jit, "loss": 100.0 * lost / count}


class _Meter:
    """Counts bytes from several threads; speed() looks at the steady part of the test (the ramp-up is ignored)."""

    def __init__(self):
        self.lock, self.total, self.t0, self.points = threading.Lock(), 0, time.perf_counter(), []

    def add(self, n):
        with self.lock:
            self.total += n

    def sample(self):
        t = time.perf_counter() - self.t0
        with self.lock:
            self.points.append((t, self.total))
        return t

    def mbit(self, window=1.0):
        """Mbit/s over the last `window` seconds."""
        if len(self.points) < 2:
            return 0.0
        t1, b1 = self.points[-1]
        for t0, b0 in reversed(self.points):
            if t1 - t0 >= window:
                break
        return (b1 - b0) * 8 / 1e6 / max(1e-6, t1 - t0)

    def final(self):
        """Mbit/s of the steady state: everything after the first 25 % of the time (min. 1 s)."""
        if len(self.points) < 3:
            return self.mbit(10)
        t_end = self.points[-1][0]
        cut = max(1.0, t_end * 0.25)
        pts = [p for p in self.points if p[0] >= cut] or self.points
        (t0, b0), (t1, b1) = pts[0], pts[-1]
        return (b1 - b0) * 8 / 1e6 / max(1e-6, t1 - t0)


def _run(workers, seconds, stop, on_sample, meter, loaded_ping=None):
    deadline = time.perf_counter() + seconds
    done = threading.Event()
    threads = [threading.Thread(target=w, args=(done, meter), daemon=True) for w in workers]
    for t in threads:
        t.start()
    loaded = []
    lp = None
    if loaded_ping:
        def pinger():
            c = None
            while not done.is_set():
                try:
                    c = c or _conn(4)
                    loaded.append(_rtt(c))
                except (OSError, http.client.HTTPException):
                    c = None
                time.sleep(0.25)
        lp = threading.Thread(target=pinger, daemon=True); lp.start()
    try:
        while time.perf_counter() < deadline:
            if stop():
                raise Cancelled()
            time.sleep(0.2)
            t = meter.sample()
            if on_sample:
                on_sample(t, meter.mbit(1.0))
    finally:
        done.set()
    return loaded


def download(seconds=10, streams=4, stop=lambda: False, on_sample=None, loaded_ping=True):
    """-> (Mbit/s, bytes, loaded-ping samples)."""
    meter = _Meter()

    def worker(done, m):
        while not done.is_set():
            try:
                c = _conn(10)
                c.request("GET", "/__down?bytes=50000000")
                r = c.getresponse()
                while not done.is_set():
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    m.add(len(chunk))
                c.close()
            except (OSError, http.client.HTTPException):
                time.sleep(0.3)
    loaded = _run([worker] * streams, seconds, stop, on_sample, meter, loaded_ping)
    return meter.final(), meter.total, loaded


def upload(seconds=8, streams=3, stop=lambda: False, on_sample=None, loaded_ping=True):
    """-> (Mbit/s, bytes, loaded-ping samples)."""
    meter = _Meter()
    block = os.urandom(65536)

    def worker(done, m):
        while not done.is_set():
            try:
                c = _conn(10)
                size = 25_000_000
                c.putrequest("POST", "/__up"); c.putheader("Content-Length", str(size))
                c.putheader("Content-Type", "application/octet-stream"); c.endheaders()
                sent = 0
                while sent < size and not done.is_set():
                    c.send(block); sent += len(block); m.add(len(block))
                if sent >= size:
                    c.getresponse().read()
                c.close()
            except (OSError, http.client.HTTPException):
                time.sleep(0.3)
    loaded = _run([worker] * streams, seconds, stop, on_sample, meter, loaded_ping)
    return meter.final(), meter.total, loaded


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
def _out(cmd, timeout=6):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, creationflags=_NOWIN,
                              errors="replace").stdout or ""
    except (OSError, subprocess.SubprocessError):
        return ""


def _default_route():
    """-> (interface name or '', gateway ip or '')."""
    if os.name == "nt":
        out = _out(["route", "print", "-4", "0.0.0.0"])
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
    out = _out(["ip", "route", "show", "default"])
    m = re.search(r"default via (\S+) dev (\S+)", out)
    return (m.group(2), m.group(1)) if m else ("", "")


def _wifi(iface):
    """Wi-Fi details of the active connection, {} when it is not Wi-Fi."""
    info = {}
    if os.name == "nt":
        out = _out(["netsh", "wlan", "show", "interfaces"])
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
        out = _out(["nmcli", "-t", "-f", "ACTIVE,SSID,SIGNAL,RATE,CHAN,FREQ", "dev", "wifi"])
        for line in out.splitlines():
            p = line.replace("\\:", "\0").split(":")
            if p and p[0] == "yes" and len(p) >= 4:
                info = {"ssid": p[1].replace("\0", ":"), "signal": p[2] + "%", "rx": p[3], "channel": p[4] if len(p) > 4 else "",
                        "band": p[5] if len(p) > 5 else ""}
                break
    return {k: v for k, v in info.items() if v}


def _dns_servers():
    if os.name == "nt":
        out = _out(["powershell", "-NoProfile", "-Command",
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


def gateway_ping(gw, count=5):
    """Average ping of the router in ms (TCP connect to port 80/443/53, no admin rights or ping command needed);
    None if it does not answer on any of them."""
    if not gw:
        return None
    for port in (80, 443, 53, 8080):
        res = []
        for _ in range(count):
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
