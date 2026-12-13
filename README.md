<p align="center">
  <b>🇭🇺 <a href="#magyar">Magyar</a></b> &nbsp;·&nbsp; <b>🇬🇧 <a href="#english">English</a></b>
</p>

# Kheta Tool

[![Release](https://img.shields.io/github/v/release/Khetaforlife/kheta-tool?label=letöltés%20/%20download)](https://github.com/Khetaforlife/kheta-tool/releases/latest)
![Windows 10/11](https://img.shields.io/badge/Windows-10%20%2F%2011-0078D4)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

---

<a id="magyar"></a>

## 🇭🇺 Magyar

### Mire jó?

A Kheta Tool **egyetlen, letisztult Windows-program a billentyűzet, az egér és a fejhallgató beállításához**.
Három külön gyártói program helyett egy helyen állíthatod a világítást, az effekteket, a DPI-t, az érzékenységet,
a hangerőt és a mikrofont – reklámok, fiókok és háttérben futó szolgáltatások nélkül.

Indításkor **automatikusan felismeri** a gépre csatlakoztatott perifériákat (és figyeli, ha valamit be- vagy
kihúzol), majd minden eszközhöz a lehető legtöbb beállítást adja. Ha valamit nem ismer fel, **kézzel is
hozzáadhatod**.

### Kinek szól?

- Akinek elege van abból, hogy minden perifériához külön, lassú gyártói program kell.
- Akinek a gyártói program már nem elérhető, nem működik, vagy csak angolul/kínaiul tud.
- Aki egy kattintással szeretné ugyanarra a színre állítani a billentyűzetet és az egeret.

### Mit tud?

| Eszköz | Teljes támogatás (felismert típus) | Alap támogatás (bármilyen eszköz) |
|---|---|---|
| Billentyűzet | 19 világítási effekt, egyéni szín, fényerő, sebesség | Billentyűismétlés késleltetése és sebessége |
| Egér | 12 világítási mód, szín, fényerő, 6 DPI-szint mentése az egérbe | Mutatósebesség, pontosítás, görgetés, dupla kattintás, gombcsere |
| Fejhallgató / hang | – | Hangerő, némítás, mikrofon-érzékenység, élő jelszint, erős némítás, kimenet/bemenet választás |

További funkciók:

- **Szinkron:** egy szín vagy kész kombó egyszerre minden támogatott eszközre, saját kombók mentése.
- **Élő animált előnézet** minden eszközről (a billentyűzet úgy világít a képen, ahogy a valóságban).
- **Eszközök oldal:** mit ismert fel, milyen szintű a támogatás; **kézi hozzáadás**, ha valamit nem ismert fel.
- Mindenhol a **felismert eszköz valódi neve** jelenik meg.
- A mentett világítás induláskor és az eszköz újracsatlakoztatásakor automatikusan visszaáll.
- Opcionális indítás a Windows-zal (a telepítőben).
- Gyors és takarékos: kb. 1 mp alatt indul, minimalizálva nem animál.

### Teljes támogatású eszközök

| Eszköz | USB azonosító | Vezérlő |
|---|---|---|
| Genesis Thor 303 (fekete és fehér) | 331A:5019, 331A:500D | Genesis Thor 303 protokoll |
| ISY IGM-4000 (Instant chip) | 30FA:1040 | Instant chipes egér protokoll |

Minden más billentyűzet, egér és hangeszköz **alap támogatást** kap. Ha az eszközöd egy támogatott típus
átnevezett változata (ugyanaz a chip más márkanév alatt), az **Eszközök → Eszköz hozzáadása kézzel** menüben
hozzárendelheted a vezérlőhöz. A program csak akkor rendeli hozzá, ha az eszköz tényleg rendelkezik a vezérlő
által használt HID-csatornával – egy nem kompatibilis eszközre soha nem küld parancsot.

### Mikrofon némítása

Néhány fejhallgató (pl. Trust GXT) figyelmen kívül hagyja a Windows némítását. Ezeknél az **erős némítás**
a Windowsban letiltja a mikrofont, így a Discord és a játékok biztosan nem hallanak. Az ismert ilyen eszközöknél
ez automatikusan be van kapcsolva, máshol a Fejhallgató oldalon kapcsolható.

### Telepítés

1. Töltsd le a `Kheta-Tool-Setup-x.y.z.exe` fájlt a [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) oldalról.
2. Futtasd – rendszergazdai jog nem kell.
3. Indítsd el a Kheta Toolt: első indításkor az **Eszközök** oldal mutatja, mit ismert fel.

Eltávolítás: Gépház → Alkalmazások, vagy Vezérlőpult.

> A telepítő nincs digitálisan aláírva, ezért a Windows SmartScreen figyelmeztethet:
> **További információ → Futtatás mindenképp.**

### Fejlesztés

**Fejlesztő:** [Khetaforlife](https://github.com/Khetaforlife)

Python 3 + PySide6 (Qt) felület, `hidapi` az USB-s világításvezérléshez, Windows Core Audio (`pycaw`, `comtypes`)
a hanghoz; a telepítő PyInstallerrel és Inno Setuppal készül.

Fordítás forrásból – szükséges: Windows 10/11, Python 3.9+ (`py` indító),
[Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`):

```powershell
.\build.ps1
```

Eredmény: `dist\Kheta Tool\` (programmappa) és `dist\Kheta Tool Setup 2.0.0.exe` (telepítő).
Futtatás fordítás nélkül: `py -m pip install -r requirements.txt`, majd `py main.py`.

Új eszköz támogatásához egy új modul kell a `kheta/devices/` mappába, és egy bejegyzés a `scan.DRIVERS`
listába (azonosítók + a szükséges HID-csatorna). Hibát vagy új eszközt az **Issues** fülön jelezhetsz.

---

<a id="english"></a>

## 🇬🇧 English

### What is it for?

Kheta Tool is **one clean Windows app for your keyboard, mouse and headset settings**. Instead of three separate
vendor programs, you control lighting, effects, DPI, sensitivity, volume and microphone in one place – no ads,
no accounts, no background services.

On start it **automatically detects** the connected peripherals (and notices when you plug or unplug something),
then offers every setting it can for each device. If a device is not recognised, you can **add it manually**.

*The user interface is in Hungarian.*

### Who is it for?

- Anyone tired of needing a separate, slow vendor app for every peripheral.
- Anyone whose vendor software is no longer available, broken, or not in their language.
- Anyone who wants the keyboard and mouse on the same colour with one click.

### Features

| Device | Full support (recognised model) | Basic support (any device) |
|---|---|---|
| Keyboard | 19 lighting effects, custom colour, brightness, speed | Key repeat delay and rate |
| Mouse | 12 lighting modes, colour, brightness, 6 DPI levels saved to the mouse | Pointer speed, precision, scrolling, double-click, button swap |
| Headset / audio | – | Volume, mute, mic sensitivity, live level meter, hard mute, output/input selection |

Also:

- **Sync:** one colour or a ready-made combo on all supported devices at once; save your own combos.
- **Live animated preview** of every device (the keyboard lights up on screen just like the real one).
- **Devices page:** what was detected and its support level; **manual add** for unrecognised devices.
- The **real name of the detected device** is shown everywhere.
- Saved lighting is restored automatically at start-up and when a device is re-plugged.
- Optional start with Windows (in the installer).
- Fast and light: starts in about 1 s, animations stop when minimised.

### Fully supported devices

| Device | USB ID | Driver |
|---|---|---|
| Genesis Thor 303 (black and white) | 331A:5019, 331A:500D | Genesis Thor 303 protocol |
| ISY IGM-4000 (Instant chip) | 30FA:1040 | Instant-chip mouse protocol |

Every other keyboard, mouse and audio device gets **basic support**. If your device is a rebranded version of a
supported model (same chip, different brand), assign it under **Eszközök → Eszköz hozzáadása kézzel**
(Devices → Add device manually). The app only binds the driver if the device really exposes the HID channel that
driver uses – it never sends commands to an incompatible device.

### Microphone mute

Some headsets (e.g. Trust GXT) ignore the Windows mute. For these, **hard mute** disables the microphone in Windows,
so Discord and games really cannot hear you. It is switched on automatically for known devices of this kind and can
be toggled on the Headset page for others.

### Installation

1. Download `Kheta-Tool-Setup-x.y.z.exe` from the [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) page.
2. Run it – no administrator rights needed.
3. Start Kheta Tool: on first start the **Devices** page shows what was detected.

Uninstall: Settings → Apps, or Control Panel.

> The installer is not code-signed, so Windows SmartScreen may warn you: **More info → Run anyway.**

### Development

**Developer:** [Khetaforlife](https://github.com/Khetaforlife)

Python 3 + PySide6 (Qt) UI, `hidapi` for USB lighting control, Windows Core Audio (`pycaw`, `comtypes`) for sound;
the installer is built with PyInstaller and Inno Setup.

Build from source – requires Windows 10/11, Python 3.9+ (`py` launcher),
[Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`):

```powershell
.\build.ps1
```

Output: `dist\Kheta Tool\` (program folder) and `dist\Kheta Tool Setup 2.0.0.exe` (installer).
Run without building: `py -m pip install -r requirements.txt`, then `py main.py`.

To support a new device, add a module to `kheta/devices/` and an entry to `scan.DRIVERS` (IDs + the required HID
channel). Report bugs or request devices on the **Issues** tab.

---

## Projekt felépítése / Project layout

```
main.py                    indítás / entry point (+ --selftest out.txt: headless device scan)
kheta/app.py               felület / UI (PySide6)
kheta/preview.py           animált előnézetek / animated previews
kheta/combos.py            egységes szín és kombók / unified colour and combos
kheta/devices/scan.py      eszközfelismerés, kézi hozzárendelés / detection, manual binding
kheta/devices/keyboard.py  Genesis Thor 303 protokoll / protocol
kheta/devices/mouse.py     Instant chipes egér / Instant-chip mouse (lighting, DPI)
kheta/devices/headset.py   hang és mikrofon / audio and microphone (Windows Core Audio)
kheta/devices/winsys.py    Windows egér- és billentyűzetbeállítások / Windows mouse & keyboard settings
installer/                 Inno Setup szkript / script
```

## Licenc / License

MIT – lásd / see [`LICENSE`](LICENSE).

## Köszönet és jogi megjegyzés / Credits and legal

- Az Instant chipes egér protokollja az open-isy4500-customizer projekt leírásán alapul (MIT, Copyright (c) 2026
  Buho Corps Systems). / The Instant-chip mouse protocol is based on the documentation of open-isy4500-customizer
  (MIT, Copyright (c) 2026 Buho Corps Systems). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- A Genesis Thor 303 protokollját a kompatibilitás érdekében a hivatalos szoftver vizsgálatával fejtettük vissza; a
  Kheta Tool nem tartalmaz gyártói szoftvert vagy kódot. / The Genesis Thor 303 protocol was reverse-engineered for
  interoperability; Kheta Tool contains no vendor software or code.
- A Kheta Tool független projekt, nem kapcsolódik a Genesis, ISY, Instant vagy Trust márkákhoz; használat saját
  felelősségre. / Kheta Tool is an independent project, not affiliated with Genesis, ISY, Instant or Trust; use at
  your own risk.
