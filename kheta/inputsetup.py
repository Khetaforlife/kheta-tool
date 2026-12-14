"""Linux: gives the logged-in user access to the keyboard / mouse event devices that macros and the on-screen
display's hotkey need. Opt-in, because it lets every program of that user read key presses (the same access the
`input` group gives, and what an X11 session allows anyway).

  kheta-tool --setup-input     installs /etc/udev/rules.d/71-kheta-tool-input.rules  (asks for the password via pkexec)
  kheta-tool --remove-input    removes it again
"""
import os
import shutil
import subprocess

RULE_NAME = "71-kheta-tool-input.rules"
RULE_PATH = "/etc/udev/rules.d/" + RULE_NAME
MODULES_PATH = "/etc/modules-load.d/kheta-tool.conf"
RULE = (
    "# Kheta Tool: macros and the on-screen display hotkey read the keyboard / mouse event devices and write a\n"
    "# virtual keyboard (uinput). 'uaccess' gives the user who is logged in at the machine access, nobody else.\n"
    'SUBSYSTEM=="input", KERNEL=="event*", ENV{ID_INPUT_KEYBOARD}=="1", TAG+="uaccess"\n'
    'SUBSYSTEM=="input", KERNEL=="event*", ENV{ID_INPUT_MOUSE}=="1", TAG+="uaccess"\n'
    'KERNEL=="uinput", SUBSYSTEM=="misc", TAG+="uaccess", OPTIONS+="static_node=uinput"\n'
)


def enabled():
    return os.path.exists(RULE_PATH)


def _pkexec(script):
    if not shutil.which("pkexec"):
        raise RuntimeError("A pkexec nem található (polkit csomag). Futtasd ezt rendszergazdaként: kheta-tool --setup-input")
    r = subprocess.run(["pkexec", "sh", "-c", script], capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise RuntimeError("A jogosultság megadása nem sikerült (megszakítottad a jelszókérést?).")


def enable():
    script = (f"printf '%s' '{RULE}' > {RULE_PATH} && echo uinput > {MODULES_PATH} && modprobe uinput; "
              "udevadm control --reload-rules && udevadm trigger --subsystem-match=input --subsystem-match=misc; true")
    _pkexec(script)


def disable():
    _pkexec(f"rm -f {RULE_PATH} {MODULES_PATH}; udevadm control --reload-rules; true")


def cli(arg):
    """Used by `kheta-tool --setup-input / --remove-input` (root: writes directly, otherwise via pkexec)."""
    try:
        if os.geteuid() == 0:
            if arg == "--setup-input":
                with open(RULE_PATH, "w", encoding="utf-8") as f:
                    f.write(RULE)
                with open(MODULES_PATH, "w", encoding="utf-8") as f:
                    f.write("uinput\n")
                subprocess.run(["modprobe", "uinput"])
                subprocess.run(["udevadm", "control", "--reload-rules"])
                subprocess.run(["udevadm", "trigger", "--subsystem-match=input", "--subsystem-match=misc"])
            else:
                for p in (RULE_PATH, MODULES_PATH):
                    if os.path.exists(p):
                        os.remove(p)
                subprocess.run(["udevadm", "control", "--reload-rules"])
        else:
            (enable if arg == "--setup-input" else disable)()
    except RuntimeError as e:
        print(e)
        return 1
    print("Kész. Jelentkezz ki és be újra (vagy indítsd újra a gépet), hogy a változás érvényesüljön.")
    return 0
