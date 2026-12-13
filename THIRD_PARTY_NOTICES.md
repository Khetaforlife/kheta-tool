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

## Programs downloaded on request (not bundled)

| Program | License | Source | How Kheta Tool uses it |
|---|---|---|---|
| OpenRGB 1.1 | GPL-2.0 | https://openrgb.org (codeberg.org/OpenRGB) | Downloaded (SHA-256 checked) into %LOCALAPPDATA%\Kheta Tool\OpenRGB when the user asks; controlled through its SDK network protocol by Kheta Tool's own client |
| Equalizer APO 1.4.2 | GPL-2.0 | https://sourceforge.net/projects/equalizerapo | Installer downloaded (SHA-256 checked) and started when the user asks; Kheta Tool writes an include file into its config folder |

## Libraries bundled in the installer

| Library | License |
|---|---|
| Qt 6 / PySide6 | LGPL-3.0 |
| hidapi (Python binding and C library) | BSD-3-Clause / GPL-3.0 / HIDAPI license (choice) |
| pycaw | MIT |
| comtypes | MIT |
| Python runtime | PSF License |
| PyInstaller bootloader | GPL-2.0 with bootloader exception |
