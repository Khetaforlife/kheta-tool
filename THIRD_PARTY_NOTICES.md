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

## Protocol references (2.18)

These projects document how the devices talk. Kheta Tool's code for them is its own: only facts (command bytes, product
numbers) were taken, no code. Nothing of these projects is included in the program.

| Project | License | Source | Used for |
|---|---|---|---|
| OpenRazer | GPL-2.0 | https://github.com/openrazer/openrazer | Razer mice |
| Solaar | GPL-2.0 | https://github.com/pwr-Solaar/Solaar | Logitech HID++ |
| libratbag | MIT | https://github.com/libratbag/libratbag | Logitech and SteelSeries mice |
| rivalcfg | WTFPL | https://github.com/flozz/rivalcfg | SteelSeries mice |
| HeadsetControl | GPL-3.0 | https://github.com/Sapd/HeadsetControl | headsets |
| VIA app | GPL-3.0 | https://github.com/the-via/app | QMK / VIA keyboards |
| litra-rs | MIT | https://github.com/timrogers/litra-rs | Logitech Litra lamps |
| LIFX public protocol | see project | https://github.com/LIFX/public-protocol | LIFX |
| pywizlight | MIT | https://github.com/sbidy/pywizlight | WiZ |
| python-kasa | GPL-3.0 | https://github.com/python-kasa/python-kasa | TP-Link Kasa |
| aionanoleaf | LGPL-3.0 | https://github.com/milanmeu/aionanoleaf | Nanoleaf |
| xled | MIT | https://github.com/scrool/xled | Twinkly |
| python-elgato | see project | https://github.com/frenck/python-elgato | Elgato |
| lednetwf_ble, zengge_lednetwf | MIT / see project | https://github.com/8none1/lednetwf_ble | LEDnetWF |
| govee_ble_lights | MIT | https://github.com/Beshelmek/govee_ble_lights | Govee Bluetooth |
| Govee-Reverse-Engineering | see project | https://github.com/egold555/Govee-Reverse-Engineering | Govee Bluetooth |
| UniLED | MIT | https://github.com/monty68/uniled | SP LED / BanlanX |
| SP110E | MIT | https://github.com/roslovets/SP110E | SP110E |
| bj_led | MIT | https://github.com/8none1/bj_led | BJ_LED |
| LEDDMX-00 | see project | https://github.com/user154lt/LEDDMX-00 | LEDDMX |
| idealLED | MIT | https://github.com/8none1/idealLED | iDeal LED |
| Playbulb | MIT | https://github.com/Phhere/Playbulb | Playbulb |
| hello_fairy_ble | see project | https://github.com/nzrutman/hello_fairy_ble | Hello Fairy |
| ble-led-protocols | MIT | https://github.com/Rocciadura/ble-led-protocols | Bluetooth strips |

## Separate programs

Equalizer APO's official, unmodified installer is included in the Kheta Tool installer (optional EQ step) under
GPL-2.0; its complete source code is available at https://sourceforge.net/projects/equalizerapo/files/1.4.2/.
The Windows setup also contains OpenRGB 1.1 (GPL-2.0), the libraries of LibreHardwareMonitor 0.9.6 (MPL-2.0) and the
PawnIO 2.2.0 setup (GPL-2.0), all unmodified official builds checked by their SHA-256 (from the OpenRGB folder
Microsoft's optional `dxcompiler.dll` and `dxil.dll` are left out, it does not need them). They are separate programs /
libraries and keep their own licenses; the license texts are in the `licenses` folder of the installed program
(`installer/licenses` in this repository). Complete source code: OpenRGB https://codeberg.org/OpenRGB/OpenRGB (tag
`release_1.1`), LibreHardwareMonitor https://github.com/LibreHardwareMonitor/LibreHardwareMonitor (tag `v0.9.6`), PawnIO
https://github.com/namazso/PawnIO and https://github.com/namazso/PawnIO.Setup (tag `2.2.0`).
Kheta Tool's own sensor reader (`installer/KhetaSensors.cs`, MIT) uses LibreHardwareMonitorLib as a library.

| Program | License | Source | How Kheta Tool uses it |
|---|---|---|---|
| OpenRGB 1.1 | GPL-2.0 | https://codeberg.org/OpenRGB/OpenRGB | Bundled, installed into %ProgramFiles%\Kheta Tool Addons\OpenRGB; runs as its own process only while it finds a device, controlled through its SDK network protocol by Kheta Tool's own client |
| LibreHardwareMonitorLib 0.9.6 | MPL-2.0 | https://github.com/LibreHardwareMonitor/LibreHardwareMonitor | Bundled library, used by Kheta Tool's own sensor reader (KhetaSensors.exe) |
| DiskInfoToolkit, RAMSPDToolkit, BlackSharp.Core | MPL-2.0 | https://github.com/Blacktempel | Bundled libraries LibreHardwareMonitorLib needs |
| HidSharp | Apache-2.0 | https://github.com/IntergatedCircuits/HidSharp | Bundled library LibreHardwareMonitorLib needs |
| System.Buffers, System.Memory, System.Numerics.Vectors, System.Runtime.CompilerServices.Unsafe | MIT | https://github.com/dotnet | Bundled libraries LibreHardwareMonitorLib needs |
| PawnIO 2.2.0 | GPL-2.0 | https://github.com/namazso/PawnIO | Official signed installer, bundled and run with "-install" in the single elevated step |
| Equalizer APO 1.4.2 | GPL-2.0 | https://sourceforge.net/projects/equalizerapo | Official installer (SHA-256 checked at build time) bundled and run by the optional EQ step of the setup, or downloaded from inside the app; Kheta Tool writes an include file into its config folder |

## Libraries bundled in the installer

| Library | License |
|---|---|
| Qt 6 / PySide6 | LGPL-3.0 |
| SDL 3.4.22 (`SDL3.dll`, controllers; official build, unmodified) | zlib |
| SDL_GameControllerDB (`gamecontrollerdb.txt`, the Windows and Linux lines) | zlib |
| RetroArch joypad autoconfig (converted layouts and names in `gamecontrollerdb.txt`), (c) The RetroArch team | MIT |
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
| SDL 3 (`libsdl3-0` / `sdl3`) | zlib | Optional: game controllers |
| SDL_GameControllerDB | zlib | Button layouts of controllers; a copy of its Windows and Linux lines is part of the package |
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
