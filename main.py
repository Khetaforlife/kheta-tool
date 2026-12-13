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
        lines.append(f"windows: {winsys.mouse_settings()} {winsys.keyboard_settings()}")
        from kheta import macros, updater
        from kheta.devices import eq, openrgb
        lines.append(f"openrgb installed={openrgb.installed()} running={openrgb.running()}  eq installed={eq.installed()}")
        from kheta.devices import pcrgb, strips
        lines.append(f"strips ble={strips.ble_available()}  pc={pcrgb.summary()}")
        from kheta.devices import sysinfo
        sysinfo.live(); time.sleep(0.5); lv = sysinfo.live()
        lines.append(f"system cpu={lv['cpu']:.0f}% clock={lv['freq']} ram={lv['ram_percent']}% gpus={lv['gpus']} "
                     f"lhm={sysinfo.lhm_exe() is not None}/{sysinfo.lhm_running()}")
        lines.append(f"macros ok: {macros.parse_combo('ctrl+c')}")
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
    else:
        from kheta.app import main
        main()
