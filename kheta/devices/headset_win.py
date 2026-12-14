"""Headset / audio control for any Windows audio device (volume, mute, microphone, default device).

The controlled devices are the selected output and input (by default the Windows default devices).

Microphone mute: most microphones obey the Windows endpoint mute. Some headsets report hardware mute to
Windows and then ignore it (measured on the Trust GXT Headset 145F:030B: the input level did not change when
muted, and per-application mute does not reach Discord either). For those the microphone is "hard muted":
the endpoint is disabled, like "Disable" in the Windows Sound panel, which always silences it (verified with
Discord). Known devices get hard mute automatically; it can also be switched on per user setting.
"""
import ctypes
import threading
from ctypes import POINTER

import comtypes
from comtypes import CLSCTX_ALL
from pycaw.constants import EDataFlow, ERole
from pycaw.pycaw import AudioUtilities, IAudioMeterInformation

STATE_ACTIVE, STATE_DISABLED = 1, 2
IGNORES_MUTE = ("Trust GXT Headset",)  # microphones that ignore Windows mute -> hard mute
ROLES = [ERole.eConsole, ERole.eMultimedia, ERole.eCommunications]
_local = threading.local()
_cfg = {"out": None, "in": None, "hard_mute": None}  # device ids (None = Windows default), hard mute (None = auto)
_lock = threading.Lock()
_gen = [0]  # bumped when the controlled devices change: every thread then refreshes its endpoint cache


class HeadsetError(RuntimeError):
    pass


def configure(out_id=None, in_id=None, hard_mute=None):
    with _lock:
        _cfg.update({"out": out_id, "in": in_id, "hard_mute": hard_mute})
        _gen[0] += 1


def current_ids():
    return dict(_cfg)


def _ensure_com():
    # COM objects are per thread: initialise once per thread and keep a per-thread endpoint cache.
    if not getattr(_local, "com", False):
        try:
            comtypes.CoInitialize()
        except OSError:
            pass
        _local.com = True


def _device(dev_id):
    """(AudioDevice, state) for an id, or (None, None) if it is not present."""
    if not dev_id:
        return None, None
    try:
        imm = AudioUtilities.GetDeviceEnumerator().GetDevice(dev_id)
        state = imm.GetState()
        if state not in (STATE_ACTIVE, STATE_DISABLED):
            return None, None
        return AudioUtilities.CreateDevice(imm), state
    except comtypes.COMError:
        return None, None


def _default_id(flow):
    try:
        return AudioUtilities.GetDeviceEnumerator().GetDefaultAudioEndpoint(flow.value, ERole.eConsole.value).GetId()
    except comtypes.COMError:
        return None


def _target(kind):
    """(AudioDevice, state) of the controlled output ('out') or input ('in'), in any state."""
    _ensure_com()
    dev, state = _device(_cfg[kind])
    if dev is None:
        dev, state = _device(_default_id(EDataFlow.eRender if kind == "out" else EDataFlow.eCapture))
    return dev, state


def _endpoints(refresh=False):
    """Active (speaker, microphone) devices, cached per thread."""
    _ensure_com()
    if refresh or getattr(_local, "eps_gen", -1) != _gen[0]:
        spk, s1 = _target("out")
        mic, s2 = _target("in")
        _local.eps = (spk if s1 == STATE_ACTIVE else None, mic if s2 == STATE_ACTIVE else None)
        _local.eps_gen = _gen[0]
    return _local.eps


def is_connected():
    return _target("out")[0] is not None or _target("in")[0] is not None


def names():
    out, _ = _target("out")
    mic, _ = _target("in")
    return {"out": out.FriendlyName if out else None, "in": mic.FriendlyName if mic else None}


def hard_mute_for(name):
    if _cfg["hard_mute"] is not None:
        return bool(_cfg["hard_mute"])
    return any(n in (name or "") for n in IGNORES_MUTE)


def _vol(kind):
    for attempt in (False, True):  # retry once with a fresh lookup (device may have been re-plugged)
        spk, mic = _endpoints(refresh=attempt)
        d = spk if kind == "speaker" else mic
        if d is not None:
            try:
                return d.EndpointVolume
            except comtypes.COMError:
                continue
    raise HeadsetError("Nem találom a hangeszközt." if kind == "speaker" else "Nem találom a mikrofont.")


def mic_muted():
    mic, state = _target("in")
    if mic is None:
        return False
    if state == STATE_DISABLED:
        return True
    try:
        return bool(mic.EndpointVolume.GetMute())
    except comtypes.COMError:
        return False


def get_state():
    _endpoints(refresh=True)
    out = {}
    try:
        v = _vol("speaker")
        out["speaker"] = {"volume": round(v.GetMasterVolumeLevelScalar() * 100), "mute": bool(v.GetMute())}
    except HeadsetError:
        pass
    mic, state = _target("in")
    if mic is not None:
        m = {"mute": state == STATE_DISABLED, "name": mic.FriendlyName, "hard": hard_mute_for(mic.FriendlyName),
             "volume": None}
        if state == STATE_ACTIVE:
            try:
                ev = mic.EndpointVolume
                m["volume"] = round(ev.GetMasterVolumeLevelScalar() * 100)
                m["mute"] = m["mute"] or bool(ev.GetMute())
            except comtypes.COMError:
                pass
        out["mic"] = m
    return out


def set_volume(kind, percent):
    _vol(kind).SetMasterVolumeLevelScalar(max(0, min(100, percent)) / 100.0, None)


def _set_visible(dev_id, visible):
    from pycaw.api.policyconfig import IPolicyConfig
    from pycaw.utils import CLSID_CPolicyConfigClient
    pc = comtypes.CoCreateInstance(CLSID_CPolicyConfigClient, IPolicyConfig, CLSCTX_ALL)
    pc.SetEndpointVisibility(dev_id, 1 if visible else 0)


def set_mute(kind, mute):
    if kind != "mic":
        v = _vol(kind)
        v.SetMute(1 if mute else 0, None)
        if bool(v.GetMute()) != bool(mute):
            raise HeadsetError("A Windows nem hajtotta végre a némítást.")
        return
    mic, state = _target("in")
    if mic is None:
        raise HeadsetError("Nem találom a mikrofont.")
    with _lock:
        _cfg["in"] = mic.id  # remember it: a disabled microphone is no longer the Windows default
        _gen[0] += 1
    if state == STATE_DISABLED and not mute:
        _set_visible(mic.id, True)
    elif mute and hard_mute_for(mic.FriendlyName):
        if state != STATE_DISABLED:
            _set_visible(mic.id, False)
    if state == STATE_ACTIVE or not mute:
        dev, st = _device(mic.id)
        if st == STATE_ACTIVE and not (mute and hard_mute_for(mic.FriendlyName)):
            ev = dev.EndpointVolume
            ev.SetMute(1 if mute else 0, None)
    _endpoints(refresh=True)
    if mic_muted() != bool(mute):
        raise HeadsetError("A Windows nem hajtotta végre a mikrofon némítását.")


def _activate(dev, iface):
    """Activate a COM interface on an endpoint. QueryInterface takes its own reference: ctypes.cast would make a
    second Python wrapper of the same pointer and release it twice (access violation)."""
    return dev._dev.Activate(iface._iid_, CLSCTX_ALL, None).QueryInterface(iface)


def _peak(dev):
    """Peak level 0..1 of an endpoint; the meter interface is cached per thread and device."""
    cache = getattr(_local, "meters", None)
    if cache is None:
        cache = _local.meters = {}
    m = cache.get(dev.id)
    if m is None:
        m = cache[dev.id] = _activate(dev, IAudioMeterInformation)
    try:
        return float(m.GetPeakValue())
    except comtypes.COMError:
        cache.pop(dev.id, None)
        raise


def mic_peak():
    _, mic = _endpoints()
    if mic is None:
        return 0.0
    try:
        return _peak(mic)
    except comtypes.COMError:
        _endpoints(refresh=True)
        return 0.0


def speaker_peak():
    """Current output level 0..1 (what is being played)."""
    spk, _ = _endpoints()
    if spk is None:
        return 0.0
    try:
        return _peak(spk)
    except comtypes.COMError:
        _endpoints(refresh=True)
        return 0.0


class _IAudioCaptureClient(comtypes.IUnknown):
    from ctypes import c_ubyte, c_uint32, c_uint64
    from ctypes.wintypes import DWORD
    _iid_ = comtypes.GUID("{C8ADBD64-E71E-48a0-A4DE-185C395CD317}")
    _methods_ = (
        comtypes.COMMETHOD([], comtypes.HRESULT, "GetBuffer",
                           (["out"], POINTER(POINTER(c_ubyte)), "ppData"), (["out"], POINTER(c_uint32), "pNumFrames"),
                           (["out"], POINTER(DWORD), "pdwFlags"), (["out"], POINTER(c_uint64), "pu64DevicePosition"),
                           (["out"], POINTER(c_uint64), "pu64QPCPosition")),
        comtypes.COMMETHOD([], comtypes.HRESULT, "ReleaseBuffer", (["in"], c_uint32, "NumFramesRead")),
        comtypes.COMMETHOD([], comtypes.HRESULT, "GetNextPacketSize", (["out"], POINTER(c_uint32), "pNumFrames")),
    )


class MicMonitor:
    """Keeps the microphone open (audio is read and thrown away, nothing is stored) so the Windows level meter
    works even when no other program is using the microphone. Used only while the headset page is visible."""

    def __init__(self):
        self.client = self.capture = self.dev = None

    def start(self):
        from pycaw.api.audioclient import IAudioClient
        self.stop()
        _, mic = _endpoints(refresh=True)
        if mic is None:
            return False
        client = _activate(mic, IAudioClient)
        fmt = client.GetMixFormat()
        try:
            client.Initialize(0, 0, 2_000_000, 0, fmt, None)  # shared mode, 200 ms buffer
        finally:
            ctypes.windll.ole32.CoTaskMemFree(fmt)
        cap = client.GetService(_IAudioCaptureClient._iid_).QueryInterface(_IAudioCaptureClient)
        client.Start()
        self.client, self.capture, self.dev = client, cap, mic
        return True

    def level(self):
        """Drain captured audio and return the current input peak 0..1."""
        if self.capture is None:
            return 0.0
        try:
            n = self.capture.GetNextPacketSize()
            while n:
                _data, frames, _f, _p, _q = self.capture.GetBuffer()
                self.capture.ReleaseBuffer(frames)
                n = self.capture.GetNextPacketSize()
            return _peak(self.dev)
        except comtypes.COMError:  # device unplugged or disabled (muted)
            self.stop()
            return 0.0

    def stop(self):
        if self.client is not None:
            try:
                self.client.Stop()
            except comtypes.COMError:
                pass
        self.client = self.capture = self.dev = None


def list_devices(kind):
    """[(id, name)] of active output ('out') or input ('in') devices, and the id of the controlled one."""
    _ensure_com()
    flow = EDataFlow.eRender if kind == "out" else EDataFlow.eCapture
    en = AudioUtilities.GetDeviceEnumerator()
    coll = en.EnumAudioEndpoints(flow.value, STATE_ACTIVE)
    out = []
    for i in range(coll.GetCount()):
        d = AudioUtilities.CreateDevice(coll.Item(i))
        if d:
            out.append((d.id, d.FriendlyName or "Ismeretlen eszköz"))
    cur, _ = _target(kind)
    return out, cur.id if cur else None


def set_default(kind, device_id):
    """Make a device the Windows default (all roles) and the one this app controls."""
    AudioUtilities.SetDefaultDevice(device_id, roles=ROLES)
    with _lock:
        _cfg[kind] = device_id
        _gen[0] += 1
