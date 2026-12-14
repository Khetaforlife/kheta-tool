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
| Fejhallgató / hang | – | Hangerő, némítás, mikrofon-érzékenység, élő jelszint, erős némítás, kimenet/bemenet választás, **10 sávos EQ** |
| **Minden más márka (OpenRGB)** | Effektek, színek, **billentyűnkénti / LED-enkénti színezés**, ha az eszköz tudja | – |

Újdonságok a 2.1-ben:

- **Minden márka világítása:** a beépített OpenRGB-kapcsolattal több mint 500 eszköz (Logitech, Razer, Corsair,
  SteelSeries, HyperX, Redragon, ASUS, MSI…) világítása állítható, fejhallgatóké is. Ha az eszköz billentyűnként
  színezhető, a program billentyűzet-térképet rajzol, és gombonként festhetsz. Az OpenRGB-t egy kattintással
  letölti (ellenőrzött fájl) és ablak nélkül futtatja; kézi kapcsolat is megadható.
- **Makrók és gombkiosztás** bármilyen billentyűzethez és egérhez: billentyűkombináció, szöveg, felvett sorozat,
  médiavezérlés, program indítása vagy a gomb letiltása – a billentyűkre, a középső és az oldalsó egérgombokra.
- **Hangszínszabályzó (EQ):** 10 sáv, előbeállítások (Basszus, Játék, Zene, Beszéd, Mozi) az ingyenes
  Equalizer APO-n keresztül. **A telepítő alapból feltelepíti és összekapcsolja** (egy Windows-jóváhagyás, a
  saját varázslójában jelöld be a fejhallgatódat, utána újraindítás).
- **Fejhallgató fénye:** a szkennelés eldönti, hogy a fejhallgatód világítása vezérelhető-e; ha igen, a színét és
  az effektjét közvetlenül a Fejhallgató oldalon állíthatod (az élő kép is követi).
- **LED-szalagok WiFi-n és Bluetooth-on (2.2):** a telefonos appos szalagokat és lámpákat a Kheta Tool megkeresi és
  rácsatlakozik, fiók nélkül: WLED, Magic Home / Zengge, Govee (LAN), Yeelight, ELK-BLEDOM / duoCo / Lotus Lantern,
  Triones / Happy Lighting. Ha a keresés nem találja, IP- vagy Bluetooth-címmel kézzel is hozzáadható.
- **Gépház RGB (2.2):** felismeri az alaplapot és a fényrendszerét (ASUS Aura, MSI Mystic Light, Gigabyte RGB Fusion,
  ASRock Polychrome), a telepített / futó gyári RGB-programokat és drivereket (Armoury Crate, MSI Center, iCUE, NZXT
  CAM, SignalRGB…) és a PawnIO drivert; a ventilátorok, szalagok, memória és videókártya fénye az OpenRGB-n át
  állítható (alaplap / memória: OpenRGB rendszergazdaként, egy gombnyomással).
- **Rendszer menü (2.3):** minden gépen beolvassa és élőben mutatja a processzort (típus, magonkénti terhelés,
  valódi órajel), a videókártyát (NVIDIA, AMD, Intel: terhelés, videómemória; NVIDIA-nál hőmérséklet, ventilátor,
  fogyasztás, órajel is), a memóriát (modulonként), a lemezeket (állapot, foglaltság, forgalom), az alaplapot és a
  BIOS-t, a Windowst, a hálózatot, a monitorokat és az akkumulátort. A CPU-, alaplap-, memória- és lemezhőmérséklethez,
  a ventilátorokhoz és a feszültségekhez egy gombbal bekapcsolható a LibreHardwareMonitor (kérésre letöltve).
- **Fogyasztásmérő (2.4):** alkatrészenként (processzor, videókártya, memória, tárolók, ventilátorok, alaplap) és
  összesen is mutatja a gép fogyasztását wattban, a konnektorból felvett teljesítményt (tápegység-hatásfokkal), a
  csúcsot, valamint a mérés óta elhasznált energiát kWh-ban és forintban (az áram ára beállítható). A processzort és a
  videókártyát a gép szenzorai mérik, a többi alkatrésznél a szokásos fogyasztás szerepel – ez „becsült” jelölést kap.
- **Képernyő-kijelző játék közben (2.4):** a Rendszer oldal bármelyik értéke (terhelés, hőmérsékletek, órajelek,
  ventilátorok, feszültségek, fogyasztás, hálózat …) egy kattintással kitehető a képernyő sarkába, kicsiben, a játék
  fölé. Személyre szabható: sorrend, sarok, monitor, méret, háttér átlátszósága, címkék, színek, egy sorban vagy
  egymás alatt, frissítési idő, ki/be gyorsbillentyű (alapból Ctrl+Shift+O). Átlátszó, nem vesz el kattintást.
  Ablakos és keret nélküli teljes képernyős játékokban látszik; kizárólagos teljes képernyős módban a Windows nem
  enged más ablakot a játék fölé.
- **Teljes támogatás, ahol lehet (2.3):** szkennelés után a Kheta Tool minden utat bekapcsol – ha egy eszközhöz nincs
  saját vezérlő, de az OpenRGB ismeri, a világítása közvetlenül az eszköz saját oldalán állítható; az Eszközök oldal
  eszközönként kiírja, mi működik és miért.
- **Kombók mindenre (2.2):** a kombók és a Szinkron a fejhallgatót, a gépházat és a LED-szalagokat is átállítják –
  eszközönként bejelölhető, melyik vegyen részt.
- **Több eszköz:** ha több billentyűzet vagy egér van csatlakoztatva, kiválaszthatod, melyiket állítod.
- **Automatikus frissítés:** a program magától letölti (ellenőrzőkóddal) és telepíti az új verziót.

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

Ezen felül az **RGB eszközök** oldalon minden olyan eszköz világítása állítható, amelyet az
[OpenRGB támogat](https://openrgb.org/devices.html).

Minden más billentyűzet, egér és hangeszköz **alap támogatást** kap. Ha az eszközöd egy támogatott típus
átnevezett változata (ugyanaz a chip más márkanév alatt), az **Eszközök → Eszköz hozzáadása kézzel** menüben
hozzárendelheted a vezérlőhöz. A program csak akkor rendeli hozzá, ha az eszköz tényleg rendelkezik a vezérlő
által használt HID-csatornával – egy nem kompatibilis eszközre soha nem küld parancsot.

### Mikrofon némítása

Néhány fejhallgató (pl. Trust GXT) figyelmen kívül hagyja a Windows némítását. Ezeknél az **erős némítás**
a Windowsban letiltja a mikrofont, így a Discord és a játékok biztosan nem hallanak. Az ismert ilyen eszközöknél
ez automatikusan be van kapcsolva, máshol a Fejhallgató oldalon kapcsolható.

### Mit nem tud?

- Olyan eszköz világítását, amelyet sem a Kheta Tool, sem az OpenRGB nem ismer (a gyártó vezérlése titkos, és még
  senki nem fejtette vissza) – ezeknél csak az alap beállítások érhetők el.
- Olyan fejhallgató-fényt, amelyet a gyártó sem tett vezérelhetővé (pl. Trust GXT 490 Fayzo: a fénye gyárilag fix,
  a Trust saját programjában sincs fénybeállítás) – ezt a Kheta Tool őszintén „nem vezérelhető”-ként jelzi.
- A Genesis Thor 303 billentyűnkénti színezését (a saját protokollja ezt nem tette elérhetővé).
- A makrók csak addig működnek, amíg a Kheta Tool fut (a tálcán is); egyes játékok csalásvédelme tilthatja őket.
- Felhős (csak internetes) vezérlésű szalagokat (pl. Tuya / Smart Life alapúak helyi kulcs nélkül); a Bluetooth-os
  szalagoknál a Szivárvány effekt helyett állandó szín állítható.
- Csak Windows 10/11; a felület magyar nyelvű.

### Telepítés

1. Töltsd le a `Kheta-Tool-Setup-x.y.z.exe` fájlt a [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) oldalról.
2. Futtasd. A telepítő magától letölti és feltelepíti az összes kiegészítőt (semmit nem kell bejelölni):
   - **OpenRGB** (21 MB) – minden márka RGB-eszközeihez,
   - **LibreHardwareMonitor** (6,6 MB) – részletes hőmérsékletek és ventilátorok a Rendszer menüben,
   - **PawnIO driver** (3,4 MB) – CPU-hőmérséklethez és az alaplap / memória fényéhez,
   - **Equalizer APO** (a telepítőben van) – a hangszínszabályzóhoz.

   Minden letöltést ellenőrzőkóddal (SHA-256) vizsgál, csak a hivatalos forrásokból. Az egészhez a Windows **egyszer**
   kér rendszergazdai jóváhagyást. Az OpenRGB és a LibreHardwareMonitor a `C:\Program Files\Kheta Tool Addons`
   mappába kerül (ezt csak rendszergazda módosíthatja), és egy-egy ütemezett feladat (`\Kheta Tool\`) indítja őket
   rendszergazdaként, így később nem kér minden indításkor jóváhagyást. Ami már fent van, azt nem tölti le újra.
   Ha egy letöltés nem sikerül, a Kheta Tool attól még települ, és a hiányzó részt később a programból egy
   kattintással letöltheted. Eltávolításkor a kiegészítők mappája és a feladatok is törlődnek (a PawnIO és az
   Equalizer APO rendszerösszetevőként marad, külön távolítható el).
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
| Headset / audio | – | Volume, mute, mic sensitivity, live level meter, hard mute, output/input selection, **10-band EQ** |
| **Every other brand (OpenRGB)** | Effects, colours, **per-key / per-LED colouring** when the device supports it | – |

New in 2.1:

- **Lighting for every brand:** the built-in OpenRGB bridge controls 500+ devices (Logitech, Razer, Corsair,
  SteelSeries, HyperX, Redragon, ASUS, MSI…), headsets included. Devices with per-key lighting get a keyboard map
  you can paint key by key. OpenRGB is downloaded with one click (checksum-verified) and runs hidden; a manual
  connection can be set too.
- **Macros and button remapping** for any keyboard and mouse: key combos, text, recorded sequences, media keys,
  launching programs, or disabling a key – on keys and on the middle/side mouse buttons.
- **Equalizer:** 10 bands with presets (Bass, Gaming, Music, Voice, Movie) through the free Equalizer APO. **The
  installer sets it up by default** (one Windows approval; tick your headset in its own wizard, then restart).
- **Headset light:** the scan decides whether your headset's lighting can be controlled; if so, its colour and
  effect are set right on the Headset page (the live picture follows).
- **WiFi and Bluetooth LED strips (2.2):** strips and lamps normally driven by a phone app are found and connected
  without any account: WLED, Magic Home / Zengge, Govee (LAN), Yeelight, ELK-BLEDOM / duoCo / Lotus Lantern,
  Triones / Happy Lighting. If the search misses one, add it by IP or Bluetooth address.
- **PC case RGB (2.2):** detects the motherboard and its lighting system (ASUS Aura, MSI Mystic Light, Gigabyte RGB
  Fusion, ASRock Polychrome), installed / running vendor RGB programs and drivers (Armoury Crate, MSI Center, iCUE,
  NZXT CAM, SignalRGB…) and the PawnIO driver; fans, strips, RAM and GPU lighting through OpenRGB (motherboard / RAM:
  OpenRGB as administrator, one click).
- **System page (2.3):** on every PC it reads and shows live the CPU (model, per-core load, real clock), the GPU
  (NVIDIA, AMD, Intel: load, video memory; on NVIDIA also temperature, fan, power, clocks), RAM (per module), disks
  (health, usage, traffic), motherboard and BIOS, Windows, network, monitors and battery. CPU, motherboard, RAM and
  disk temperatures, fans and voltages come from LibreHardwareMonitor, switched on with one click (downloaded on request).
- **Power meter (2.4):** shows the PC's power draw per part (CPU, video card, memory, drives, fans, motherboard) and
  in total, the power taken from the wall (with the power supply's efficiency), the peak, and the energy used since
  measuring started in kWh and in forints (electricity price can be set). CPU and video card are measured by the PC's
  own sensors; the other parts show their typical draw, marked "becsült" (estimated).
- **On-screen display while gaming (2.4):** any value of the System page (load, temperatures, clocks, fans, voltages,
  power, network …) can be pinned with one click to a small display in a corner of the screen, above the game.
  Customisable: order, corner, monitor, size, background opacity, labels, colours, one row or a column, refresh rate,
  on/off hotkey (Ctrl+Shift+O by default). It is transparent and never takes clicks. It shows above windowed and
  borderless fullscreen games; in exclusive fullscreen Windows does not let any window above the game.
- **Full support wherever possible (2.3):** after the scan every route is switched on – a device without an own driver
  that OpenRGB knows gets its lighting controls right on its own page; the Devices page says per device what works
  and why.
- **Combos for everything (2.2):** combos and Sync also set the headset, the case and the LED strips – choose per
  device which ones take part.
- **Several devices:** if more than one keyboard or mouse is connected, choose which one to control.
- **Automatic updates:** new versions are downloaded (checksum-verified) and installed automatically.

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

On top of that, the **RGB eszközök** (RGB devices) page controls every device
[supported by OpenRGB](https://openrgb.org/devices.html).

Every other keyboard, mouse and audio device gets **basic support**. If your device is a rebranded version of a
supported model (same chip, different brand), assign it under **Eszközök → Eszköz hozzáadása kézzel**
(Devices → Add device manually). The app only binds the driver if the device really exposes the HID channel that
driver uses – it never sends commands to an incompatible device.

### Microphone mute

Some headsets (e.g. Trust GXT) ignore the Windows mute. For these, **hard mute** disables the microphone in Windows,
so Discord and games really cannot hear you. It is switched on automatically for known devices of this kind and can
be toggled on the Headset page for others.

### Limitations

- Lighting of devices that neither Kheta Tool nor OpenRGB knows (closed vendor protocol nobody has reverse-engineered
  yet) – those get the basic settings only.
- Headset lights the vendor itself made fixed (e.g. Trust GXT 490 Fayzo: its light is fixed in hardware, the Trust
  software has no lighting setting either) – Kheta Tool honestly shows these as "not controllable".
- Per-key colouring of the Genesis Thor 303 (its own protocol does not expose it).
- Macros work while Kheta Tool is running (also in the tray); some games' anti-cheat may forbid macros.
- Cloud-only strips (e.g. Tuya / Smart Life without a local key); Bluetooth strips get a steady colour instead of
  the Rainbow effect.
- Windows 10/11 only; the UI is in Hungarian.

### Installation

1. Download `Kheta-Tool-Setup-x.y.z.exe` from the [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) page.
2. Run it. The installer downloads and installs every add-on by itself (nothing to tick):
   - **OpenRGB** (21 MB) – RGB devices of every brand,
   - **LibreHardwareMonitor** (6.6 MB) – detailed temperatures and fans on the System page,
   - **PawnIO driver** (3.4 MB) – CPU temperature and motherboard / RAM lighting,
   - **Equalizer APO** (bundled) – for the equalizer.

   Every download comes from its official source and is checked with SHA-256. Windows asks for administrator approval
   **once** for all of it. OpenRGB and LibreHardwareMonitor go to `C:\Program Files\Kheta Tool Addons` (only
   administrators can change it) and one scheduled task each (`\Kheta Tool\`) starts them as administrator, so they do
   not ask for approval on every start. What is already installed is not downloaded again. If a download fails, Kheta
   Tool still installs and you can fetch the missing part later from the app with one click. Uninstalling removes the
   add-on folder and the tasks too (PawnIO and Equalizer APO stay as system components and can be removed separately).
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
kheta/devices/openrgb.py   OpenRGB SDK kliens / client (minden márka / every brand, per-key)
kheta/devices/eq.py        EQ az Equalizer APO-n át / equalizer via Equalizer APO
kheta/macros.py            makrók, gombkiosztás / macros, remapping (low-level hooks + SendInput)
kheta/updater.py           automatikus frissítés / auto-update (GitHub releases, SHA-256)
kheta/pages2.py            RGB, Makrók, EQ felület / UI
kheta/pages3.py            LED-szalagok, gépház, kombók mindenre / LED strips, PC case, combos for everything
kheta/devices/strips.py    WiFi / Bluetooth szalagok / strips (WLED, Magic Home, Govee, Yeelight, ELK, Triones)
kheta/pages4.py            Rendszer oldal, fogyasztásmérő / System page, power meter
kheta/monitor.py           fogyasztás-modell, képernyő-kijelző / power model, on-screen display (overlay)
kheta/devices/tasks.py     kiegészítők indítása jóváhagyás nélkül / starting add-ons without a prompt (scheduled tasks)
kheta/devices/sysinfo.py   gép adatai, hőmérsékletek / PC info, temperatures (CIM, psutil, nvidia-smi, PDH, LHM)
kheta/devices/pcrgb.py     gépház RGB felismerés / PC case RGB detection (board, RGB software, PawnIO)
installer/                 Inno Setup szkript / script
```

## Licenc / License

MIT – lásd / see [`LICENSE`](LICENSE).

## Köszönet és jogi megjegyzés / Credits and legal

- Az Instant chipes egér protokollja az open-isy4500-customizer projekt leírásán alapul (MIT, Copyright (c) 2026
  Buho Corps Systems). / The Instant-chip mouse protocol is based on the documentation of open-isy4500-customizer
  (MIT, Copyright (c) 2026 Buho Corps Systems). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Az OpenRGB (openrgb.org, GPL-2.0) és az Equalizer APO (GPL-2.0, forráskód:
  https://sourceforge.net/projects/equalizerapo) külön programok. Az OpenRGB-t a Kheta Tool kérésre tölti le; az
  Equalizer APO változatlan, hivatalos telepítője a Kheta Tool telepítőjében van, és csak a választható EQ lépés
  futtatja. Mindkettőt a nyilvános felületükön keresztül vezérli. / OpenRGB and Equalizer APO (GPL-2.0, source:
  https://sourceforge.net/projects/equalizerapo) are separate programs. OpenRGB is downloaded on request; the
  unmodified official Equalizer APO installer ships inside the Kheta Tool installer and only runs in the optional
  EQ step. Both are controlled through their public interfaces.
- A Genesis Thor 303 protokollját a kompatibilitás érdekében a hivatalos szoftver vizsgálatával fejtettük vissza; a
  Kheta Tool nem tartalmaz gyártói szoftvert vagy kódot. / The Genesis Thor 303 protocol was reverse-engineered for
  interoperability; Kheta Tool contains no vendor software or code.
- A Kheta Tool független projekt, nem kapcsolódik a Genesis, ISY, Instant vagy Trust márkákhoz; használat saját
  felelősségre. / Kheta Tool is an independent project, not affiliated with Genesis, ISY, Instant or Trust; use at
  your own risk.
