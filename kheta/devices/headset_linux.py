"""Headset / audio control on Linux: volume, mute, microphone, default device, level meters.

Talks to the sound server through `pactl` / `parec` (pulseaudio-utils, or libpulse on Arch). That works the same on
PipeWire (pipewire-pulse) and on PulseAudio, so it covers every current desktop. The public functions are the same
as in headset_win, so the pages do not care which system they run on.

Device ids are the server's sink / source names (e.g. "alsa_output.usb-..."). The controlled output and input are
the selected ones, by default the server's default devices.
"""
import json
import os
import subprocess
import threading
import time

from .. import plat

_cfg = {"out": None, "in": None, "hard_mute": None}
_lock = threading.Lock()
_saved_vol = {}  # source name -> volume before a "hard mute" (restored when unmuted)


class HeadsetError(RuntimeError):
    pass


def configure(out_id=None, in_id=None, hard_mute=None):
    with _lock:
        _cfg.update({"out": out_id, "in": in_id, "hard_mute": hard_mute})


def current_ids():
    return dict(_cfg)


def _env():
    env = dict(os.environ)
    sock = "/mnt/wslg/PulseServer"  # WSLg (Windows Subsystem for Linux) has no per-user runtime dir socket
    if "PULSE_SERVER" not in env and os.path.exists(sock) and not os.path.exists(f"/run/user/{os.getuid()}/pulse/native"):
        env["PULSE_SERVER"] = f"unix:{sock}"
    return env


def _pactl(*args, timeout=6):
    rc, out = plat.run(["pactl", *args], timeout=timeout, env=_env())
    return rc, out


def _json(what):
    rc, out = _pactl("--format=json", "list", what)
    if rc != 0:
        raise HeadsetError("A hangszerver nem érhető el (pactl). Telepítsd a pulseaudio-utils csomagot, és ellenőrizd, "
                           "hogy fut a PipeWire vagy a PulseAudio.")
    try:
        return json.loads(out)
    except ValueError:
        return []


def _default(kind):
    rc, out = _pactl("get-default-sink" if kind == "out" else "get-default-source")
    return out.strip() if rc == 0 and out.strip() else None


EQ_SINK = "effect_input.kheta_eq"  # the equalizer's virtual output (eq_linux): not a real device


def real_output():
    """Name of the real output that is controlled / that the equalizer plays into."""
    d = _target("out")
    return d["name"] if d else None


def _devices(kind):
    """[{name, desc, mute, volume (0..100 or None), state}] of sinks ('out') or real sources ('in')."""
    items = []
    for d in _json("sinks" if kind == "out" else "sources"):
        name = d.get("name", "")
        if name in (EQ_SINK, EQ_SINK + ".monitor"):
            continue
        if kind == "in" and (d.get("monitor_of_sink") not in (None, "n/a") or name.endswith(".monitor")):
            continue  # "monitor of ..." sources are loop-backs of outputs, not microphones
        vols = [v.get("value_percent", "0%") for v in (d.get("volume") or {}).values()]
        vol = None
        if vols:
            try:
                vol = max(int(str(v).rstrip("%")) for v in vols)
            except ValueError:
                vol = None
        items.append({"name": name, "desc": d.get("description") or name, "mute": bool(d.get("mute")),
                      "volume": vol, "state": d.get("state", "")})
    return items


def _target(kind):
    devs = _devices(kind)
    want = _cfg[kind]
    for d in devs:
        if want and d["name"] == want:
            return d
    default = _default(kind)
    if kind == "out" and default == EQ_SINK:  # the equalizer is the default: look through it to the real output
        from . import eq_linux
        default = eq_linux.real_target() or default
    for d in devs:
        if d["name"] == default:
            return d
    return devs[0] if devs else None


def is_connected():
    try:
        return _target("out") is not None or _target("in") is not None
    except HeadsetError:
        return False


def names():
    out, mic = _target("out"), _target("in")
    return {"out": out["desc"] if out else None, "in": mic["desc"] if mic else None}


def hard_mute_for(_name):
    """On Linux the server's own mute works for every microphone; 'hard mute' (volume to 0 as well) is opt-in."""
    return bool(_cfg["hard_mute"])


def mic_muted():
    m = _target("in")
    return bool(m and m["mute"])


def get_state():
    out = {}
    spk = _target("out")
    if spk is not None:
        out["speaker"] = {"volume": spk["volume"] or 0, "mute": spk["mute"]}
    mic = _target("in")
    if mic is not None:
        out["mic"] = {"mute": mic["mute"], "name": mic["desc"], "hard": hard_mute_for(mic["desc"]),
                      "volume": mic["volume"]}
    return out


def set_volume(kind, percent):
    d = _target("out" if kind == "speaker" else "in")
    if d is None:
        raise HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")
    cmd = "set-sink-volume" if kind == "speaker" else "set-source-volume"
    rc, _ = _pactl(cmd, d["name"], f"{max(0, min(100, int(percent)))}%")
    if rc != 0:
        raise HeadsetError("A hangszerver nem fogadta el a hangerőt.")


def set_mute(kind, mute):
    d = _target("out" if kind == "speaker" else "in")
    if d is None:
        raise HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")
    if kind == "mic":
        with _lock:
            _cfg["in"] = d["name"]
        if hard_mute_for(d["desc"]):
            if mute and d["volume"]:
                _saved_vol[d["name"]] = d["volume"]
                _pactl("set-source-volume", d["name"], "0%")
            elif not mute:
                _pactl("set-source-volume", d["name"], f"{_saved_vol.pop(d['name'], d['volume'] or 100)}%")
    cmd = "set-sink-mute" if kind == "speaker" else "set-source-mute"
    rc, _ = _pactl(cmd, d["name"], "1" if mute else "0")
    if rc != 0:
        raise HeadsetError("A hangszerver nem hajtotta végre a némítást.")
    now = _target("out" if kind == "speaker" else "in")
    if now and now["mute"] != bool(mute):
        raise HeadsetError("A hangszerver nem hajtotta végre a némítást.")


def list_devices(kind):
    """[(id, name)] of the available outputs ('out') or inputs ('in'), and the id of the controlled one."""
    devs = _devices(kind)
    cur = _target(kind)
    return [(d["name"], d["desc"]) for d in devs], cur["name"] if cur else None


def set_default(kind, device_id):
    """Make a device the default and move the playing streams / recordings to it."""
    rc, _ = _pactl("set-default-sink" if kind == "out" else "set-default-source", device_id)
    if rc != 0:
        raise HeadsetError("A hangszerver nem fogadta el az eszközt.")
    rc, out = _pactl("list", "short", "sink-inputs" if kind == "out" else "source-outputs")
    for line in out.splitlines() if rc == 0 else []:
        idx = line.split("\t", 1)[0]
        if idx.isdigit():
            _pactl("move-sink-input" if kind == "out" else "move-source-output", idx, device_id)
    with _lock:
        _cfg[kind] = device_id


# --------------------------------------------------------------------------- level meters (parec)
class _Peak:
    """Reads a device's audio through `parec` (small mono stream, thrown away) and keeps the latest peak 0..1."""

    def __init__(self, device):
        self.device = device
        self.peak, self.polled, self.proc = 0.0, time.monotonic(), None
        self.stop_flag = threading.Event()
        self.thread = threading.Thread(target=self._run, name="kheta-peak", daemon=True)
        self.thread.start()

    def _run(self):
        try:
            self.proc = subprocess.Popen(
                ["parec", f"--device={self.device}", "--format=s16le", "--rate=8000", "--channels=1",
                 "--latency-msec=40", "--client-name=Kheta Tool level", "--stream-name=level"],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=_env())
        except OSError:
            return
        import array
        while not self.stop_flag.is_set():
            data = self.proc.stdout.read(640)  # 40 ms
            if not data:
                break
            a = array.array("h", data[: len(data) // 2 * 2])
            self.peak = max(abs(v) for v in a) / 32768.0 if a else 0.0
            if time.monotonic() - self.polled > 3.0:  # nobody asked for a while: stop recording
                break
        self.close()

    def close(self):
        self.stop_flag.set()
        p, self.proc = self.proc, None
        if p:
            try:
                p.terminate(); p.wait(1)
            except (OSError, subprocess.SubprocessError):
                pass

    @property
    def alive(self):
        return self.thread.is_alive() and not self.stop_flag.is_set()

    def level(self):
        self.polled = time.monotonic()
        return self.peak


_peaks = {}


def _peak_for(device):
    p = _peaks.get(device)
    if p is None or not p.alive:
        for k in [k for k, v in _peaks.items() if not v.alive]:
            _peaks.pop(k, None)
        p = _peaks[device] = _Peak(device)
    return p.level()


def mic_peak():
    d = _target("in")
    return _peak_for(d["name"]) if d else 0.0


def speaker_peak():
    """Current output level 0..1 (what is being played): the sink's monitor source."""
    d = _target("out")
    return _peak_for(d["name"] + ".monitor") if d else 0.0


class MicMonitor:
    """Keeps the microphone open while the headset page is visible, so the level shows even when no program uses
    the microphone. The audio is read and thrown away, nothing is stored."""

    def __init__(self):
        self.capture = self.dev = None
        self._p = None

    def start(self):
        self.stop()
        d = _target("in")
        if d is None:
            return False
        self.dev, self._p = d["name"], _Peak(d["name"])
        self.capture = self._p
        return True

    def level(self):
        if self._p is None or not self._p.alive:
            self.stop()
            return 0.0
        return self._p.level()

    def stop(self):
        if self._p is not None:
            self._p.close()
        self._p = self.capture = self.dev = None
