import sys
import time


def selftest(path):
    """`Kheta Tool.exe --selftest out.txt`: scans the devices inside the packaged exe (no UI, no writes)."""
    lines = []
    try:
        from kheta.devices import headset, scan, winsys
        devs = scan.scan()
        pick = scan.choose(devs)
        for d in devs:
            lines.append(f"{d.key} {d.kind:8s} {d.title!r} driver={d.driver}")
        for kind in ("keyboard", "mouse"):
            d = pick.get(kind)
            lines.append(f"{kind}: {d.title if d else None} ({'full' if d and d.driver else 'basic' if d else 'none'})")
        lines.append(f"audio: {headset.names()} {headset.get_state()}")
        try:
            lines.append(f"desktop settings: {winsys.mouse_settings()} {winsys.keyboard_settings()}")
        except Exception as e:  # noqa: BLE001 - e.g. a Linux desktop without GSettings
            lines.append(f"desktop settings unavailable: {e}")
        from kheta import macros, updater
        from kheta.devices import eq, openrgb
        lines.append(f"openrgb installed={openrgb.installed()} running={openrgb.running()}  eq installed={eq.installed()}")
        from kheta.devices import pcrgb, strips
        lines.append(f"strips ble={strips.ble_available()}  pc={pcrgb.summary()}")
        from kheta.devices import sysinfo
        sysinfo.live(); time.sleep(0.5); lv = sysinfo.live()
        lines.append(f"system cpu={lv['cpu']:.0f}% clock={lv['freq']} ram={lv['ram_percent']}% gpus={lv['gpus']} "
                     f"lhm={sysinfo.lhm_exe() is not None}/{sysinfo.lhm_running()}")
        try:
            lines.append(f"macros ok: {macros.parse_combo('ctrl+c')}")
        except ValueError as e:
            lines.append(f"macros: key names unavailable ({e}) {getattr(macros, 'unavailable_reason', lambda: None)()}")
        lines.append(f"update check (https): {updater.check()!r}")
    except Exception as e:  # noqa: BLE001
        import traceback
        lines.append("ERROR " + repr(e))
        lines.append(traceback.format_exc())
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--selftest":
        selftest(sys.argv[2])
    elif len(sys.argv) == 2 and sys.argv[1] in ("--setup-input", "--remove-input"):
        from kheta import inputsetup
        sys.exit(inputsetup.cli(sys.argv[1]))
    elif len(sys.argv) == 2 and sys.argv[1] in ("--version", "-V"):
        from kheta import __version__
        print(f"Kheta Tool {__version__}")
    else:
        from kheta.app import main
        main()
