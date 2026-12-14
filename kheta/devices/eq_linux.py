"""System-wide equalizer on Linux through PipeWire's own filter-chain module (no extra program to install).

PipeWire is the sound server of every current Debian / Ubuntu / Mint / Arch desktop. A drop-in file
  ~/.config/pipewire/pipewire.conf.d/kheta-eq.conf
loads a "Kheta Tool EQ" virtual output (10 biquad bands: low shelf, 8 peaking, high shelf, plus a pre-gain that
keeps boosted bands from clipping). While the EQ is on, that virtual output is the default sound output and plays
into the real one (the headset / speakers); when it is off, the previous default output is restored. Band gains are
changed live (pw-cli), so dragging a slider is heard at once and needs no restart. Only the very first set-up
restarts the user's PipeWire services (about a second of silence).
The public names and meanings are the same as in eq_win, so the equalizer card is shared.
"""
import json
import os
import re
import shutil
import time

from .. import plat

BANDS = [31, 62, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]
PRESETS = {
    "Sík": [0] * 10,
    "Basszus": [7, 6, 4, 2, 0, 0, 0, 0, 0, 0],
    "Játék (lépések)": [-2, -1, 0, 0, 1, 3, 5, 5, 3, 1],
    "Zene": [4, 3, 1, 0, -1, 0, 1, 3, 4, 4],
    "Beszéd": [-4, -3, -1, 0, 2, 4, 4, 3, 1, 0],
    "Mozi": [5, 4, 2, 0, 0, 1, 2, 3, 3, 2],
}
SINK = "effect_input.kheta_eq"
CONF_NAME = "kheta-eq.conf"
CONF_VERSION = 2  # bump when the generated file changes: link() is then offered again

# Texts that differ from Windows (the equalizer card shows them)
TEXT_NOT_INSTALLED = ("A hangszínszabályzóhoz a PipeWire hangszerver kell (a mai Debian, Ubuntu, Mint és Arch asztalok "
                      "alapból ezt használják). Telepítsd: Debian/Ubuntu: sudo apt install pipewire pipewire-pulse "
                      "wireplumber – Arch: sudo pacman -S pipewire pipewire-pulse wireplumber.")
TEXT_NOT_LINKED = ("A PipeWire megvan. Egyszeri összekapcsolás kell: a Kheta Tool beír egy kis beállításfájlt a saját "
                   "mappádba, és újraindítja a hangszervert (egy másodpercnyi csend). Nem kell hozzá rendszergazdai jog.")
TEXT_LINKED = ("Az EQ a PipeWire beépített szűrőláncán keresztül működik. Bekapcsolva a „Kheta Tool EQ” lesz az "
               "alapértelmezett kimenet, és az a kiválasztott hangeszközre játszik; kikapcsolva az eredeti kimenet "
               "áll vissza.")
ACTION_INSTALL = "Telepítési útmutató"
SELECTOR_TEXT = "Kimenetek megnyitása"


def _state_path():
    return os.path.join(plat.config_dir(), "eq_state.json")


def _state():
    try:
        with open(_state_path(), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _save_state(st):
    os.makedirs(plat.config_dir(), exist_ok=True)
    with open(_state_path(), "w", encoding="utf-8") as f:
        json.dump(st, f)


def conf_path():
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.expanduser("~/.config")
    return os.path.join(base, "pipewire", "pipewire.conf.d", CONF_NAME)


def _module_file():
    import glob
    for pat in ("/usr/lib*/pipewire-0.3/libpipewire-module-filter-chain.so",
                "/usr/lib/*/pipewire-0.3/libpipewire-module-filter-chain.so"):
        hits = glob.glob(pat)
        if hits:
            return hits[0]
    return None


def install_path():
    return _module_file()


def installed():
    return bool(shutil.which("pw-cli") and shutil.which("pactl") and _module_file())


def _sink_present():
    rc, out = plat.run(["pactl", "list", "short", "sinks"], timeout=5)
    return rc == 0 and any(l.split("\t")[1:2] == [SINK] for l in out.splitlines())


_linked_cache = [0.0, False]


def linked():
    """True when our drop-in (current version) exists and PipeWire has loaded the virtual output."""
    now = time.monotonic()
    if now - _linked_cache[0] < 2.0:
        return _linked_cache[1]
    ok = False
    try:
        with open(conf_path(), encoding="utf-8") as f:
            ok = f"# kheta-eq-version {CONF_VERSION}" in f.read() and _sink_present()
    except OSError:
        pass
    _linked_cache[:] = [now, ok]
    return ok


# --------------------------------------------------------------------------- configuration file
def _db_to_mult(db):
    return 10 ** (db / 20.0)


def _conf(target, gains):
    nodes, links = [], []
    labels = ["bq_lowshelf"] + ["bq_peaking"] * 8 + ["bq_highshelf"]
    nodes.append('          { type = builtin name = preamp label = linear control = { "Mult" = %.4f "Add" = 0.0 } }'
                 % _db_to_mult(-max(0.0, max(gains))))
    prev = "preamp"
    for i, (f, lab, g) in enumerate(zip(BANDS, labels, gains), 1):
        nodes.append('          { type = builtin name = eq_band_%d label = %s control = { "Freq" = %d "Q" = 1.0 "Gain" = %.2f } }'
                     % (i, lab, f, g))
        links.append('          { output = "%s:Out" input = "eq_band_%d:In" }' % (prev, i))
        prev = f"eq_band_{i}"
    tgt = f'        target.object = "{target}"\n' if target else ""
    return f"""# kheta-eq-version {CONF_VERSION}
# Written by Kheta Tool (Equalizer). Safe to delete: the EQ is then simply gone.
context.modules = [
  {{ name = libpipewire-module-filter-chain
    args = {{
      node.description = "Kheta Tool EQ"
      media.name = "Kheta Tool EQ"
      filter.graph = {{
        nodes = [
{chr(10).join(nodes)}
        ]
        links = [
{chr(10).join(links)}
        ]
        inputs = [ "preamp:In" ]
        outputs = [ "eq_band_10:Out" ]
      }}
      audio.channels = 2
      audio.position = [ FL FR ]
      capture.props = {{
        node.name = "{SINK}"
        media.class = Audio/Sink
      }}
      playback.props = {{
        node.name = "effect_output.kheta_eq"
        node.passive = true
{tgt}      }}
    }}
  }}
]
"""


def _write_conf(target, gains):
    """The drop-in always holds the current sound, so the EQ is the same after a restart or reboot."""
    path = conf_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(_conf(target, gains or [0.0] * 10))


def _restart_audio():
    if not shutil.which("systemctl"):
        raise RuntimeError("Indítsd újra a hangszervert (vagy jelentkezz ki és be), hogy az EQ betöltődjön.")
    rc, _ = plat.run(["systemctl", "--user", "restart", "pipewire.service", "pipewire-pulse.service", "wireplumber.service"],
                     timeout=30)
    if rc != 0:
        raise RuntimeError("A PipeWire nem indult újra (systemctl --user). Jelentkezz ki és be újra.")
    for _ in range(40):
        time.sleep(0.25)
        if _sink_present():
            return
    raise RuntimeError("A Kheta Tool EQ kimenet nem jelent meg a PipeWire újraindítása után. Nézd meg: "
                       "journalctl --user -u pipewire")


def _real_output():
    """Node name of the output the EQ plays into: the user's selected / default one, never our own."""
    from . import headset_linux
    return headset_linux.real_output()


def link():
    """One-time (and whenever the target output changes): writes the drop-in and restarts the user's audio services."""
    if not installed():
        raise RuntimeError(TEXT_NOT_INSTALLED)
    st = _state()
    target = _real_output()
    _write_conf(target, st.get("gains") if st.get("on") else None)
    st["target"] = target
    _save_state(st)
    _linked_cache[0] = 0.0
    _restart_audio()
    _linked_cache[0] = 0.0


# --------------------------------------------------------------------------- live control
_node_id = [None]


def _find_node():
    rc, out = plat.run(["pw-dump"], timeout=8)
    if rc != 0:
        return None
    try:
        for o in json.loads(out):
            if o.get("type") == "PipeWire:Interface:Node" and \
                    (o.get("info", {}).get("props", {}).get("node.name") == SINK):
                return o["id"]
    except ValueError:
        pass
    return None


def _set_params(gains):
    for attempt in (0, 1):
        if _node_id[0] is None:
            _node_id[0] = _find_node()
        if _node_id[0] is None:
            return False
        params = ['"preamp:Mult"', "%.4f" % _db_to_mult(-max(0.0, max(gains)))]
        for i, g in enumerate(gains, 1):
            params += [f'"eq_band_{i}:Gain"', "%.2f" % g]
        rc, _ = plat.run(["pw-cli", "s", str(_node_id[0]), "Props", "{ params = [ %s ] }" % " ".join(params)], timeout=6)
        if rc == 0:
            return True
        _node_id[0] = None  # the daemon was restarted: the node has a new id
    return False


def _default_sink():
    rc, out = plat.run(["pactl", "get-default-sink"], timeout=4)
    return out.strip() if rc == 0 else ""


def _route(on, st):
    cur = _default_sink()
    if on and cur != SINK:
        st["previous"] = cur
        plat.run(["pactl", "set-default-sink", SINK], timeout=4)
        rc, out = plat.run(["pactl", "list", "short", "sink-inputs"], timeout=4)
        for line in out.splitlines() if rc == 0 else []:
            idx = line.split("\t", 1)[0]
            if idx.isdigit():
                plat.run(["pactl", "move-sink-input", idx, SINK], timeout=4)
    elif not on and cur == SINK:
        prev = st.get("previous") or st.get("target")
        if prev:
            plat.run(["pactl", "set-default-sink", prev], timeout=4)
            rc, out = plat.run(["pactl", "list", "short", "sink-inputs"], timeout=4)
            for line in out.splitlines() if rc == 0 else []:
                idx = line.split("\t", 1)[0]
                if idx.isdigit():
                    plat.run(["pactl", "move-sink-input", idx, prev], timeout=4)


def write(gains, enabled=True, device=None):
    """Applies the EQ. gains: 10 values in dB (-12..12). device: truthy = play into the selected output only (always
    the case on Linux: the EQ plays into exactly one real output)."""
    gains = [float(g) for g in gains]
    on = bool(enabled and any(gains))
    st = _state()
    st["gains"], st["on"] = gains, on
    target = _real_output()
    if on and target and st.get("target") != target and linked():
        _save_state(st)
        link()  # the output changed: the module needs the new target
        st = _state()
    if not _set_params(gains if on else [0.0] * 10):
        raise OSError("A hangszerver nem érhető el (pw-cli).")
    _route(on, st)
    try:
        _write_conf(st.get("target") or target, gains if on else None)
    except OSError:
        pass
    _save_state(st)


def real_target():
    """Node name of the output behind the EQ (headset_linux uses it while our virtual output is the default)."""
    st = _state()
    return st.get("previous") if st.get("previous") and st["previous"] != SINK else st.get("target")


def download_and_install(progress=None):
    raise RuntimeError(TEXT_NOT_INSTALLED)


def open_configurator():
    for cmd in (["pavucontrol"], ["gnome-control-center", "sound"], ["kcmshell6", "kcm_pulseaudio"],
                ["systemsettings", "kcm_pulseaudio"], ["cinnamon-settings", "sound"], ["xfce4-settings-manager"]):
        if shutil.which(cmd[0]):
            import subprocess
            subprocess.Popen(cmd, start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
    return False
