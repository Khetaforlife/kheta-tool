# Third-party notices

## open-isy4500-customizer

The mouse lighting / DPI protocol in `kheta/devices/mouse.py` follows the documentation of
open-isy4500-customizer.

```
MIT License

Copyright (c) 2026 Buho Corps Systems

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Separate programs

Equalizer APO's official, unmodified installer is included in the Kheta Tool installer (optional EQ step) under
GPL-2.0; its complete source code is available at https://sourceforge.net/projects/equalizerapo/files/1.4.2/.
OpenRGB, LibreHardwareMonitor and PawnIO are not included in the installer file. The setup downloads them
automatically from their official releases (each SHA-256 checked) and installs OpenRGB and LibreHardwareMonitor
unmodified into %ProgramFiles%\Kheta Tool Addons; the same download is also available later from inside the app. LibreHardwareMonitor 0.9.6 (MPL-2.0,
https://github.com/LibreHardwareMonitor/LibreHardwareMonitor) is read through its own local web server (127.0.0.1).

| Program | License | Source | How Kheta Tool uses it |
|---|---|---|---|
| OpenRGB 1.1 | GPL-2.0 | https://openrgb.org (codeberg.org/OpenRGB) | Downloaded (SHA-256 checked) by the setup into %ProgramFiles%\Kheta Tool Addons\OpenRGB, or into %LOCALAPPDATA%\Kheta Tool\OpenRGB when the user asks; controlled through its SDK network protocol by Kheta Tool's own client |
| LibreHardwareMonitor 0.9.6 | MPL-2.0 | https://github.com/LibreHardwareMonitor/LibreHardwareMonitor | Downloaded (SHA-256 checked) into %LOCALAPPDATA%\Kheta Tool\LibreHardwareMonitor by the setup (into %ProgramFiles%\Kheta Tool Addons) or on request; started with its local web server for the sensor readings |
| PawnIO 2.2.0 | see https://pawnio.eu | https://github.com/namazso/PawnIO.Setup | Official signed installer downloaded (SHA-256 checked) by the setup and run with "-install" in the single elevated step |
| Equalizer APO 1.4.2 | GPL-2.0 | https://sourceforge.net/projects/equalizerapo | Official installer (SHA-256 checked at build time) bundled and run by the optional EQ step of the setup, or downloaded from inside the app; Kheta Tool writes an include file into its config folder |

## Libraries bundled in the installer

| Library | License |
|---|---|
| Qt 6 / PySide6 | LGPL-3.0 |
| hidapi (Python binding and C library) | BSD-3-Clause / GPL-3.0 / HIDAPI license (choice) |
| pycaw | MIT |
| comtypes | MIT |
| bleak (Bluetooth LE) and the winrt-* projection packages | MIT |
| psutil | BSD-3-Clause |
| Python runtime | PSF License |
| PyInstaller bootloader | GPL-2.0 with bootloader exception |

## Linux packages (.deb, Arch)

The Linux packages contain only Kheta Tool's own code (MIT), the launcher, a `.desktop` file, icons and two udev rule
files. Nothing else is bundled: the libraries and programs below are installed from the distribution's repositories
(as package dependencies or recommendations) and are used through their public interfaces.

| Component | License | How Kheta Tool uses it on Linux |
|---|---|---|
| Qt 6 / PySide6 | LGPL-3.0 | User interface (distribution package `python3-pyside6.*` / `pyside6`) |
| hidapi (`python3-hid` / `python-hidapi`) | BSD-3-Clause / GPL-3.0 / HIDAPI license (choice) | USB HID access for the supported keyboard and mouse |
| psutil | BSD-3-Clause | System load, memory, disks, network |
| python-evdev | BSD-3-Clause | Optional: reading input events and a virtual keyboard (macros, hotkey) |
| bleak | MIT | Optional: Bluetooth LE strips |
| PipeWire / WirePlumber | MIT | Sound control through `pactl` / `pw-cli` / `pw-dump`; the equalizer is PipeWire's own `filter-chain` module configured by a drop-in file Kheta Tool writes into the user's `~/.config/pipewire/pipewire.conf.d` |
| OpenRGB | GPL-2.0 | Optional, installed by the user from the distribution / openrgb.org; Kheta Tool starts the installed `openrgb --server` and talks to it through its SDK network protocol |
| lm-sensors, pciutils, usbutils, xdotool, wtype, polkit | various (GPL / MIT) | Optional helpers: sensor chip set-up, hardware names, typing text macros, one-click permission set-up |

---

## Linuxos csomagok (.deb, Arch) – magyarul

A Linuxos csomagok csak a Kheta Tool saját kódját (MIT), az indítót, egy `.desktop` fájlt, ikonokat és két udev-szabályfájlt
tartalmazzák. Más nem csomagolt bele: a fenti könyvtárakat és programokat a disztribúció tárolóiból kell telepíteni (függőségként
vagy ajánlottként), és a nyilvános felületükön át használja őket a program.
