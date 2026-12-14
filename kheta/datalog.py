"""Continuous data log: the values of the System page (load, temperatures, power, fans, ...) written to a plain
text file, one line per sample, with critical values called out. Same code on Windows and Linux.

File: <folder>/kheta-YYYY-MM-DD.txt  (a new file every day; files older than `keep_days` are deleted; a file that
grows past 40 MB is continued in kheta-YYYY-MM-DD-2.txt ...). Default folder: the program's data folder
(Windows %LOCALAPPDATA%\\Kheta Tool\\logs, Linux ~/.local/share/kheta-tool/logs).

Line format:
  2026-12-14 17:02:03  CPU 23% | CPU hő 65 °C | GPU 13 % | Gép 122 W
  2026-12-14 17:02:05  !!! KRITIKUS  CPU hő 96 °C (határ 90 °C) | CPU 99% | ...
  2026-12-14 17:02:05  >>> KRITIKUS KEZDET: CPU hő 96 °C (határ 90 °C)
  2026-12-14 17:02:19  <<< RENDBEN: CPU hő 71 °C (kritikus volt 14 mp-ig, csúcs 97 °C)
Temperatures are critical at once; loads (CPU, memory) when they stay above the limit for 3 samples in a row, so a
short spike does not raise an alarm.
"""
import glob
import os
import re
import time

from . import plat

DEFAULTS = {
    "enabled": False,
    "interval": 5,            # seconds between lines
    "dir": "",                # empty = the default folder
    "items": ["cpu", "cpu_temp", "gpu", "gpu_temp", "ram", "pw_wall", "pw_dc", "pw_energy"],
    "all": False,             # log every measured value instead of the chosen ones
    "keep_days": 14,
    "limits": {"cpu_temp": 90, "gpu_temp": 85, "temp": 90, "cpu": 98, "ram": 95, "pw_wall": 0},   # 0 = no limit
}
INTERVALS = {1: "1 mp", 2: "2 mp", 5: "5 mp", 10: "10 mp", 30: "30 mp", 60: "1 perc", 300: "5 perc"}
LIMIT_NAMES = {"cpu_temp": ("Processzor hőmérséklete", "°C"), "gpu_temp": ("Videókártya hőmérséklete", "°C"),
               "temp": ("Többi hőmérséklet (alaplap, lemez, ...)", "°C"), "cpu": ("Processzor terhelése", "%"),
               "ram": ("Memória használata", "%"), "pw_wall": ("Fogyasztás a konnektorból (0 = nincs határ)", "W")}
SUSTAINED = 3
MAX_BYTES = 40 * 1024 * 1024
_NUM = re.compile(r"-?\d+(?:[.,]\d+)?")


def cfg_of(cfg):
    o = dict(DEFAULTS); o.update(cfg.get("datalog") or {})
    o["limits"] = {**DEFAULTS["limits"], **(o.get("limits") or {})}
    if o.get("keep_days") == 30:        # the old default (2.6.0) -> 14 days
        o["keep_days"] = 14
    return o


def default_dir():
    return os.path.join(plat.data_dir(), "logs")


def number(text):
    m = _NUM.search(re.sub(r"<[^>]+>", "", text or ""))
    return float(m.group(0).replace(",", ".")) if m else None


def limit_for(mid, limits):
    """(key, limit) of the critical limit that applies to a value id, or None."""
    if mid in ("cpu_temp", "gpu_temp", "cpu", "ram", "pw_wall"):
        key = mid
    elif mid.startswith("t:"):
        key = "temp"
    else:
        return None
    lim = limits.get(key) or 0
    return (key, lim) if lim > 0 else None


class DataLog:
    def __init__(self, cfg):
        self.cfg = cfg                 # the live dict (cfg_of(...)), replaced by configure()
        self.path = None
        self._last = 0.0
        self._streak = {}              # id -> consecutive samples above the limit
        self._crit = {}                # id -> (start time, peak value) while critical
        self.error = None
        self.lines = 0
        self._pruned = None

    def configure(self, cfg):
        self.cfg = cfg
        self._last = 0.0

    # -- file handling
    def folder(self):
        return self.cfg.get("dir") or default_dir()

    def _file(self, now):
        base = os.path.join(self.folder(), time.strftime("kheta-%Y-%m-%d", time.localtime(now)))
        n = 1
        while True:
            p = base + ("" if n == 1 else f"-{n}") + ".txt"
            if not os.path.exists(p) or os.path.getsize(p) < MAX_BYTES:
                return p
            n += 1

    def _prune(self, now):
        """Deletes only the daily files whose date (in the file name) is more than `keep_days` days old."""
        keep = int(self.cfg.get("keep_days") or 0)
        if keep <= 0:
            return
        limit = time.strftime("%Y-%m-%d", time.localtime(now - keep * 86400))
        for p in glob.glob(os.path.join(self.folder(), "kheta-*.txt")):
            m = re.match(r"kheta-(\d{4}-\d{2}-\d{2})(?:-\d+)?\.txt$", os.path.basename(p))
            if m and m.group(1) < limit:
                try:
                    os.remove(p)
                except OSError:
                    pass

    def _write(self, now, lines, header):
        path = self._file(now)
        new = not os.path.exists(path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a", encoding="utf-8") as f:
            if new:
                f.write(header)
            f.write("\n".join(lines) + "\n")
        self.path = path
        day = time.strftime("%Y-%m-%d", time.localtime(now))
        if day != self._pruned:            # once a day (and at the first write after start-up)
            self._pruned = day
            self._prune(now)

    def _header(self, names, now):
        from . import __version__
        lim = ", ".join(f"{LIMIT_NAMES[k][0]} ≥ {v} {LIMIT_NAMES[k][1]}" for k, v in self.cfg["limits"].items() if v)
        return (f"# Kheta Tool {__version__} adatnapló – {plat.OS_NAME} – {time.strftime('%Y-%m-%d', time.localtime(now))}\n"
                f"# Mintavétel: {self.cfg.get('interval', 5)} mp. Kritikus határok: {lim or 'nincs'}.\n"
                f"# '!!!' kezdetű sor = kritikus érték; '>>>' / '<<<' = a kritikus állapot kezdete / vége.\n"
                f"# Értékek: {', '.join(names)}\n")

    # -- sampling
    def due(self, now=None):
        return self.cfg.get("enabled") and (now or time.time()) - self._last >= max(1, int(self.cfg.get("interval", 5))) - 0.2

    def sample(self, metrics, names, now=None):
        """metrics: {id: (short, text, colour)}; names: {id: long name}. Writes one line when it is time.
        Returns the list of critical items that just started: [(id, text)] (for a notification), or None."""
        now = now or time.time()
        if not self.due(now):
            return None
        self._last = now
        want = list(metrics) if self.cfg.get("all") else [m for m in self.cfg.get("items", []) if m in metrics]
        limits = self.cfg["limits"]
        # the limits also watch values that are not in the line (a hot sensor must never be missed)
        watch = set(want) | {m for m in metrics if limit_for(m, limits)}
        started, events, bad = [], [], {}
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now))
        for mid in sorted(watch):
            lf = limit_for(mid, limits)
            v = number(metrics[mid][1]) if mid in metrics else None
            if not lf or v is None:
                self._streak.pop(mid, None)
                continue
            key, lim = lf
            over = v >= lim
            self._streak[mid] = self._streak.get(mid, 0) + 1 if over else 0
            need = SUSTAINED if key in ("cpu", "ram") else 1
            unit = LIMIT_NAMES[key][1]
            label = names.get(mid) or metrics[mid][0]
            if over and self._streak[mid] >= need:
                bad[mid] = f"{label} {metrics[mid][1]} (határ {lim} {unit})"
                if mid not in self._crit:
                    self._crit[mid] = [now, v]
                    started.append((mid, bad[mid]))
                    events.append(f"{ts}  >>> KRITIKUS KEZDET: {bad[mid]}")
                self._crit[mid][1] = max(self._crit[mid][1], v)
            elif mid in self._crit and not over:
                t0, peak = self._crit.pop(mid)
                events.append(f"{ts}  <<< RENDBEN: {label} {metrics[mid][1]} (kritikus volt {int(now - t0)} mp-ig, "
                              f"csúcs {peak:g} {unit})")
        parts = [f"{metrics[m][0]} {_plain(metrics[m][1])}" for m in want if m in metrics]
        if bad:
            line = f"{ts}  !!! KRITIKUS  " + "; ".join(bad.values()) + (" | " + " | ".join(parts) if parts else "")
        else:
            line = f"{ts}  " + " | ".join(parts)
        try:
            self._write(now, events + [line], self._header([metrics[m][0] for m in want if m in metrics], now))
            self.lines += 1
            self.error = None
        except OSError as e:
            self.error = e.strerror or str(e)
        return started


def _plain(t):
    return re.sub(r"<[^>]+>", "", t or "").replace("\n", " ")
