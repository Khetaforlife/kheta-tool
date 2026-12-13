# Kheta Tool

Egyetlen, letisztult Windows-alkalmazás a billentyűzet, az egér és a fejhallgató beállításához:
világítás, effektek, DPI, érzékenység, hang és mikrofon – gyártói programok nélkül.

*A single, clean Windows app for keyboard, mouse and headset settings (lighting, DPI, sensitivity, audio).
The UI is Hungarian.*

## Mit tud?

Indításkor a Kheta Tool **automatikusan felismeri** a gépre csatlakoztatott perifériákat
(és figyeli, ha valamit be- vagy kihúzol), majd minden eszközhöz a lehető legtöbb beállítást adja:

| Eszköz | Teljes támogatás (felismert típus) | Alap támogatás (bármilyen eszköz) |
|---|---|---|
| Billentyűzet | 19 világítási effekt, egyéni szín, fényerő, sebesség | Billentyűismétlés késleltetése és sebessége |
| Egér | 12 világítási mód, szín, fényerő, 6 DPI-szint mentése az egérbe | Mutatósebesség, pontosítás, görgetés, dupla kattintás, gombcsere |
| Fejhallgató / hang | – | Hangerő, némítás, mikrofon-érzékenység, élő jelszint, erős némítás, kimenet/bemenet választás |

További funkciók:

- **Szinkron:** egy szín vagy kész kombó egyszerre minden támogatott eszközre, saját kombók mentése.
- **Élő animált előnézet** minden eszközről (a billentyűzet úgy világít a képen, ahogy a valóságban).
- **Eszközök oldal:** mit ismert fel, milyen szintű a támogatás; **kézi hozzáadás**, ha valamit nem ismert fel.
- A mentett világítás induláskor és az eszköz újracsatlakoztatásakor automatikusan visszaáll.
- Opcionális indítás a Windows-zal (a telepítőben).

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

## Telepítés

Töltsd le a `Kheta-Tool-Setup-x.y.z.exe` fájlt a [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) oldalról, és futtasd. Rendszergazdai jog nem kell.
Eltávolítás: Gépházban az Alkalmazások között, vagy a Vezérlőpultban.

> A telepítő nincs digitálisan aláírva, ezért a Windows SmartScreen figyelmeztethet:
> **További információ → Futtatás mindenképp.**

## Fordítás forrásból

Szükséges: Windows 10/11, Python 3.9+ (`py` indító), [Inno Setup 6](https://jrsoftware.org/isinfo.php)
(`winget install JRSoftware.InnoSetup`).

```powershell
.\build.ps1
```

Eredmény: `dist\Kheta Tool\` (programmappa) és `dist\Kheta Tool Setup 2.0.0.exe` (telepítő).
Futtatás fordítás nélkül: `py -m pip install -r requirements.txt`, majd `py main.py`.

## Felépítés

```
main.py                 indítás (+ --selftest kimenet.txt: eszközök szkennelése felület nélkül)
kheta/app.py            felület (PySide6)
kheta/preview.py        animált élő előnézetek
kheta/combos.py         egységes szín és kombók
kheta/devices/scan.py   eszközfelismerés, vezérlők listája, kézi hozzárendelés ellenőrzése
kheta/devices/keyboard.py  Genesis Thor 303 protokoll
kheta/devices/mouse.py     Instant chipes egér protokoll (világítás, DPI)
kheta/devices/headset.py   hang és mikrofon (Windows Core Audio, bármely eszköz)
kheta/devices/winsys.py    Windows egér- és billentyűzetbeállítások
installer/              Inno Setup szkript és verzióadatok
```

Új eszköz támogatásához egy új modul kell a `kheta/devices/` mappába, és egy bejegyzés a
`scan.DRIVERS` listába (azonosítók + a szükséges HID-csatorna).

## Licenc

MIT – lásd `LICENSE`.

## Köszönet és jogi megjegyzés

- Az Instant chipes egér protokollja az open-isy4500-customizer projekt leírásán alapul
  (MIT licenc, Copyright (c) 2026 Buho Corps Systems) – lásd `THIRD_PARTY_NOTICES.md`.
- A Genesis Thor 303 protokollját a hivatalos szoftver vizsgálatával, a kompatibilitás érdekében fejtettük vissza.
  A Kheta Tool nem tartalmaz gyártói szoftvert vagy kódot.
- A Kheta Tool független projekt, nem kapcsolódik a Genesis, ISY, Instant vagy Trust márkákhoz.
  A használat saját felelősségre történik.
