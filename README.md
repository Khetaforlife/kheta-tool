<p align="center">
  <b>🇭🇺 <a href="#magyar">Magyar</a></b> &nbsp;·&nbsp; <b>🇬🇧 <a href="#english">English</a></b>
</p>

# Kheta Tool

[![Release](https://img.shields.io/github/v/release/Khetaforlife/kheta-tool?label=letöltés%20/%20download)](https://github.com/Khetaforlife/kheta-tool/releases/latest)
![Windows 10/11](https://img.shields.io/badge/Windows-10%20%2F%2011-0078D4)
![Linux: Debian / Arch](https://img.shields.io/badge/Linux-Debian%20%7C%20Arch-FCC624)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

---

<a id="magyar"></a>

## 🇭🇺 Magyar

### Képek

<!-- screenshots:start -->
<p align="center">
  <img src="docs/screenshots/01-monitor.png" width="49%" alt="Monitor: felbontás, Hz, fényerő, HDR">
  <img src="docs/screenshots/08-system.png" width="49%" alt="Rendszer: hőmérséklet, terhelés, fogyasztás">
  <img src="docs/screenshots/11-controller.png" width="49%" alt="Kontroller: gombok, karok, rezgés, egér mód">
  <img src="docs/screenshots/10-combos.png" width="49%" alt="Szinkron: kész kombók">
  <img src="docs/screenshots/12-ball.png" width="49%" alt="Élő fény: zenére lüktető gömb">
  <img src="docs/screenshots/07-macros.png" width="49%" alt="Makrók: gyors ötletek">
  <img src="docs/screenshots/02-keyboard.png" width="49%" alt="Billentyűzet: effektek élő előnézettel">
  <img src="docs/screenshots/09-speedtest.png" width="49%" alt="Speedtest: internetsebesség és hálózati adatok">
  <img src="docs/screenshots/04-headset.png" width="49%" alt="Fejhallgató: hang, mikrofon, equalizer">
  <img src="docs/screenshots/03-mouse.png" width="49%" alt="Egér: világítás, DPI, érzékenység">
</p>
<!-- screenshots:end -->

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
  saját varázslójában jelöld be a fejhallgatódat; gép-újraindítás nem kell, a telepítő a hangszolgáltatást magától újraindítja).
- **Fejhallgató fénye:** a szkennelés eldönti, hogy a fejhallgatód világítása vezérelhető-e; ha igen, a színét és
  az effektjét közvetlenül a Fejhallgató oldalon állíthatod (az élő kép is követi).
- **LED-szalagok WiFi-n és Bluetooth-on (2.2):** a telefonos appos szalagokat és lámpákat a Kheta Tool megkeresi és
  rácsatlakozik, fiók nélkül: WLED, Magic Home / Zengge, Govee (LAN), Yeelight, ELK-BLEDOM / duoCo / Lotus Lantern,
  Triones / Happy Lighting, iLink. A 2.18 óta Philips Hue, LIFX, WiZ, TP-Link Kasa, Nanoleaf, Twinkly, Elgato, Shelly,
  Tasmota, LEDnetWF, Govee (Bluetooth), SP LED / BanlanX, SP110E, BJ_LED, LEDDMX, iDeal LED, Playbulb és Hello Fairy is. Ha a keresés nem találja, IP- vagy Bluetooth-címmel kézzel is hozzáadható.
- **Gépház RGB (2.2):** felismeri az alaplapot és a fényrendszerét (ASUS Aura, MSI Mystic Light, Gigabyte RGB Fusion,
  ASRock Polychrome), a telepített / futó gyári RGB-programokat és drivereket (Armoury Crate, MSI Center, iCUE, NZXT
  CAM, SignalRGB…) és a PawnIO drivert; a ventilátorok, szalagok, memória és videókártya fénye az OpenRGB-n át
  állítható (alaplap / memória: OpenRGB rendszergazdaként, egy gombnyomással).
- **Rendszer menü (2.3):** minden gépen beolvassa és élőben mutatja a processzort (típus, magonkénti terhelés,
  valódi órajel), a videókártyát (NVIDIA, AMD, Intel: terhelés, videómemória; NVIDIA-nál hőmérséklet, ventilátor,
  fogyasztás, órajel is), a memóriát (modulonként), a lemezeket (állapot, foglaltság, forgalom), az alaplapot és a
  BIOS-t, a Windowst, a hálózatot, a monitorokat és az akkumulátort. A CPU-, alaplap-, memória- és lemezhőmérséklethez,
  a ventilátorokhoz és a feszültségekhez a telepítővel felkerülő szenzormérő kell.
- **Fogyasztásmérő (2.4):** alkatrészenként (processzor, videókártya, memória, tárolók, ventilátorok, alaplap) és
  összesen is mutatja a gép fogyasztását wattban, a konnektorból felvett teljesítményt (tápegység-hatásfokkal), a
  csúcsot, valamint a mérés óta elhasznált energiát kWh-ban és forintban (az áram ára beállítható). A processzort és a
  videókártyát a gép szenzorai mérik, a többi alkatrésznél a szokásos fogyasztás szerepel – ez „becsült” jelölést kap.
- **Hibás vagy foglalt meghajtó nem állítja meg (2.25.4):** ha egy pendrive vagy lemez nem válaszol, a program ablaka, a képernyő-kijelző és a
  CPU hőmérséklete tovább működik. A meghajtókat külön szálak kérdezik, a beépített szenzormérőben is.
- **Megbízhatóbb monitor-visszaállítás (2.25.3):** a „Visszaállítom” több egymás utáni módosítást is együtt von vissza, akkor is, ha
  visszaszámlálás közben zárod be a programot, és szól, ha nem sikerült. A „Csak az 1. monitor” módból a programban is van visszaút. A hálózati és
  Bluetooth-hibák szövege érthető, és a Szinkron oldal kevesebb processzoridőt használ.
- **Élő fény (2.21.0):** a fények a zenére mozognak: egér, kontroller, LED-szalag, lámpa, OpenRGB-eszközök és más márkák színezhető
  egerei, billentyűzetei. A Szinkron oldalon kapcsolható, alapból ki van kapcsolva. A billentyűzet minden színt a saját memóriájába ír,
  ezért ott a saját lüktető effektje megy, a zene tempójához igazított sebességgel. Csendben és beszédnél
  folyamatosan világítanak. Kikapcsoláskor a beállított fények jönnek vissza. A hangot csak méri, nem tárolja.
- **Élő fény színei és lüktető gömb (2.22.0):** három színmód van: szivárvány, egy szín együtt váltva, vagy egy állandó szín. Az utóbbi
  kettőnél minden eszköz ugyanazt a színt mutatja. A közös szín új számnál vagy négy percenként vált, mert a billentyűzet minden változást
  eltárol. Zene módban egy ikon nyitja meg a teljes képernyős gömböt, amely az ütemre, a fények színével lüktet (Esc: bezárás). A gömbben a szám borítója, alatta a címe, az előadója és az ideje látszik (2.23.0). Testreszabható (2.24.0): nyolc forma, 1–5 darab, méret, lüktetés, rázkódás és ötféle háttér, saját kép is. A szám alatt vezérlők vannak, az idősávra kattintva tekerhető, és színes, mozgatható óra is bekapcsolható (2.25.0). A Ctrl nyitja a testreszabást.
- **Zenelejátszók (2.22.0):** az Élő fény kártya mutatja és vezérli, ami a Spotifyban vagy a böngészőben (YouTube, SoundCloud) szól.
  Bejelentkezés nem kell hozzá, a rendszer saját médiavezérlését használja. Linuxon a `playerctl` csomag kell.
- **Merülésjelzés (2.21.0):** szól, ha az egér, a billentyűzet, a fejhallgató, a kontroller, egy Bluetooth-eszköz vagy a laptop merül. A
  töltöttségek az Eszközök oldalon látszanak, a határ állítható.
- **FPS és ping a képernyő-kijelzőn (2.21.0):** külön bekapcsolható értékek. Az FPS csak Windowson van, és a telepítő kiegészítői kellenek
  hozzá. A ping az internetkapcsolaté, nem a játék szerveréé.
- **Pontosabb feltöltésmérés (2.20.7):** a Speedtest azt számolja, ami tényleg megérkezett, a mérőszerver feldolgozási ideje nélkül. Az adatkeret maradt legfeljebb 40 MB, fele letöltés, fele feltöltés.
- **Pontos ping a Speedtestben (2.20.6):** a ping, az ingadozás és a router válaszideje már nem tartalmazza a mérőszerver számolási idejét és a program saját késését.
- **EVision billentyűzetek (2.20.5):** a program kivárja a lassabban válaszoló billentyűzeteket (például Trust GXT 864), több küldési módot is kipróbál, és hiba esetén kiírja a típust és az elakadt lépést.
- **Hibás kar jelzése, egyszerűbb Kontroller oldal (2.20.4):** a karok ellenőrzése azt is kiírja, ha egy kar messze a középtől áll meg. A gombok betanítása kikerült a programból. A Smaragd és a Mentazöld kombónál az ISY egér DPI-fénye türkiz.
- **Kiválasztott kombó kerete, ISY egér DPI-fénye (2.20.1):** a Szinkron oldalon kék keret jelöli a használt kombót. Az ISY IGM-4000 egér csíkján lévő DPI-jelzőfény a választott színhez legközelebbi színre vált, a kurzor sebessége közben nem változik. Az Egér oldalon kikapcsolható.
- **Kontroller oldal, átrendezhető menü (2.20.0):** a program ismeri az Xbox, PlayStation, Nintendo, Steam, 8BitDo, Flydigi, GameSir és több mint ezer más kontrollert (SDL 3). Élőben mutatja a gombokat és a karokat, megméri a karok elmászását, kipróbálja a rezgést, és állítja a fényüket, a kombókkal együtt is. Az Egér móddal a kontroller mozgatja az egeret. A bal oldali menüpontok húzással átrendezhetők, a menü üres részére jobb gombbal kattintva pedig elrejthetők és visszahozhatók. A fejhallgató képe minden oldalon a közös világítást követi.
- **iLink lámpák és EVision billentyűzetek javítása (2.20.0):** az iLink lámpán a színek is működnek, a program megvárja, míg a lámpa átúszik az új színre. A Trust GXT 864-hez hasonló EVision billentyűzeteket akkor is felismeri, ha egérként is bejelentkeznek, és az újabb típusoknál az aktív profilba írja a világítást.
- **Rendezett kombók, gyorsabb Monitor oldal (2.19.2):** a Szinkron oldalon az 53 kész kombó csoportokban van, a hasonló színek egymás mellett; a saját kombóid külön csoportot kapnak. A program indításonként egyszer olvassa be a monitorokat, utána a Monitor oldal azonnal megjelenik. Két effekt, amely a tesztelt eszközökön nem működött (Prismo, Star Trek), kikerült a listákból.
- **Színek, mint a képernyőn, és több kombó (2.19.1):** a billentyűzet és az egér kevert színeit a program a LED-ekhez igazítja, így a narancs nem sárgás, a rózsaszín nem lila, a halvány színek nem fehérek. A Billentyűzet és az Egér oldalon csúszkákkal finomíthatod.
- **Élő sebességmérés, több ötlet és kombó (2.19.0):** a Speedtest az indítástól a végéig folyamatosan mutatja, mennyit mér, gyors vonalon is. A Makrók oldalon 36 gyors ötlet közül választhatsz (Linuxon 25), és annyi látszik, amennyi görgetés nélkül kitölti az ablakot. A Szinkron oldalon kész kombók vannak játékhoz, munkához, estére, évszakokhoz. A Billentyűzet és az Egér oldalon elég rávinni az egeret egy effektre: megmondja, mit csinál, és az előnézet meg is mutatja. Ctrl, Shift vagy Alt mellé tett makró Windowson már pontosan a beállított billentyűket küldi.
- **Minden funkció végigpróbálva (2.18.1):** a Monitor oldal négyszer gyorsabban olvassa be a monitorokat, a fényerő-gyorsbillentyű a másodperc törtrésze alatt lép, és a fülek csak megnyitáskor épülnek fel. Az éjszakai szűrő erős fokozata is működik: a Windows által engedett legerősebb képet állítja be, és szól, ha elérted a határt. A távoli nézet a valódi processzorterhelést mutatja, a Speedtest a választott mértékegységben másol, és a lehetetlen feszültségértékek kimaradnak.
- **Letisztult felület (2.16):** semleges sötét és világos téma egyetlen kék kiemeléssel, egységes vonalas ikonok, új egyszínű logó; sárga és piros csak figyelmeztetésnél jelenik meg. A menüben kis LED-pont mutatja, milyen színre van állítva a billentyűzet, az egér és a többi világító eszköz.
- **Gyorsabb (2.16.1):** a program ablaka hamarabb jelenik meg, az oldalak akadás nélkül váltanak, és a háttérben kevesebb processzoridőt használ (az NVIDIA-kártyát külön program indítása nélkül olvassa).
- **Egyetlen futó példány és kisebb terhelés (2.16.6):** ha a program már fut, a második indítás csak előrehozza az ablakát; az animált előnézetek nagyjából feleannyi processzoridőt használnak; keskeny ablakban a színválasztók egy sorban maradnak.
- **Nem némul el a billentyűzet (2.16.7):** Windowson az eszközlista a Windows nyilvántartásából jön, a program nem kérdezgeti hozzá az eszközöket; a Genesis Thor 303 az ismételt névkérdésektől elhallgathatott. A memória mindenhol GB-ban látszik.
- **Nem hízik a memóriája (2.16.9):** Windowson a videókártya mérése minden leolvasásnál memóriát hagyott lefoglalva, bekapcsolt mérésnél napi kb. fél GB-ot; ez megszűnt. Egy sikertelen leolvasás már nem állítja le a mérést, a képernyő-kijelzőt és a naplót. Egységes ikonok és rendezettebb Egér oldal (2.16.8).
- **Pontosabb és könnyebb sebességmérés (2.16.10):** a Speedtest nem indít segédprogramokat, a hálózati adatokat egyszer gyűjti össze, gyors vonalon is a valódi sebességet méri, és a terhelés alatti pingbe nem számít bele a kapcsolódás ideje. Két mérés közül választhatsz: Kímélő (legfeljebb 15 MB) és Normál (legfeljebb 40 MB).
- **Színtisztítás az egérhez (2.16.10):** ha az egéren a narancs sárgának, a zöld türkiznek vagy a lila fehérnek látszik, az Egér oldalon egy csúszkával javítható. Alapból ki van kapcsolva.
- **Átláthatóbb LED-szalag-keresés (2.16.10):** a közeli Bluetooth-eszközök közül elöl vannak azok, amelyek szalagok lehetnek; a tévék, telefonok és a távoli névtelen eszközök összecsukva.
- **Beépített szenzormérő, minden egy telepítőben (2.17.0):** a hőmérsékleteket, ventilátorokat és feszültségeket a Kheta Tool saját, ablak nélküli mérője olvassa, nem kell hozzá külön program a tálcán, és a processzort is kevésbé terheli. Az OpenRGB csak akkor fut, ha talál hozzá való eszközt; új eszköznél magától újra keres. A telepítő mindent tartalmaz, telepítés közben semmit nem tölt le.
- **Mozgatható kijelző (2.14):** a képernyő-kijelzőt egérrel bármikor oda húzhatod, ahová akarod; a helyét megjegyzi. Jobb klikkel zárolhatod (akkor a bal klikk átmegy rajta; feloldás újabb jobb klikkel, Linuxon a tálcaikon menüjéből) és gyorsan állíthatod a méretét, hátterét, helyét, elrendezését.
- **Képernyő-kijelző játék közben (2.4):** a Rendszer oldal bármelyik értéke (terhelés, hőmérsékletek, órajelek,
  ventilátorok, feszültségek, fogyasztás, hálózat …) egy kattintással kitehető a képernyő sarkába, kicsiben, a játék
  fölé. Személyre szabható: sorrend, sarok, monitor, méret, háttér átlátszósága, címkék, színek, egy sorban vagy
  egymás alatt, frissítési idő, ki/be gyorsbillentyű (alapból Ctrl+Shift+O). Félig átlátszó.
  Ablakos és keret nélküli teljes képernyős játékokban látszik; kizárólagos teljes képernyős módban a Windows nem
  enged más ablakot a játék fölé.
- **Teljes támogatás, ahol lehet (2.3):** szkennelés után a Kheta Tool minden utat bekapcsol – ha egy eszközhöz nincs
  saját vezérlő, de az OpenRGB ismeri, a világítása közvetlenül az eszköz saját oldalán állítható; az Eszközök oldal
  eszközönként kiírja, mi működik és miért.
- **Kombók mindenre (2.2):** a kombók és a Szinkron a fejhallgatót, a gépházat és a LED-szalagokat is átállítják –
  eszközönként bejelölhető, melyik vegyen részt.
- **Több eszköz:** ha több billentyűzet vagy egér van csatlakoztatva, kiválaszthatod, melyiket állítod.
- **Automatikus frissítés:** a program 10 percenként megnézi, van-e új verzió, és a háttérben letölti (ellenőrzőkóddal). Futás közben nem indul újra: a következő indításkor már az új verzió nyílik meg. A telepítőt csak egyszer, az elején kell használni.

További funkciók:

- **Szinkron:** egy szín vagy kész kombó egyszerre minden támogatott eszközre, saját kombók mentése.
- **Élő animált előnézet** minden eszközről (a billentyűzet úgy világít a képen, ahogy a valóságban).
- **Eszközök oldal:** mit ismert fel, milyen szintű a támogatás; **kézi hozzáadás**, ha valamit nem ismert fel.
- Mindenhol a **felismert eszköz valódi neve** jelenik meg.
- A mentett világítás induláskor és az eszköz újracsatlakoztatásakor automatikusan visszaáll.
- Opcionális indítás a Windows-zal (a telepítőben).
- Gyors és takarékos: kb. 1 mp alatt indul, minimalizálva nem animál.

- **Adatnapló szövegfájlba (Windows és Linux):** a Rendszer oldalon bekapcsolható, hogy a program folyamatosan, soronként egy mintával fájlba írja a kiválasztott értékeket (fogyasztás, terhelés, hőmérsékletek, ventilátorok…). Naponta új fájl készül, a régieket törli. A kritikus értéket (állítható határok) kiemeli a fájlban (`!!! KRITIKUS`, kezdet/vége jelzéssel), és üzenetet is küld. Az ablak bezárása után a tálcán tovább naplóz.
- **Reszponzív felület:** az ablak 420 px szélességig összehúzható; a kártyák, rácsok és a hangszínszabályzó átrendeződnek, a bal oldali sáv ikonosra szűkül, vízszintes görgetés nélkül.

- **LED-szalagok – minden közeli eszköz:** a szalagkeresés a felismert szalagokat mutatja, de külön kártyán minden Bluetooth-eszköz és a WiFi-hálózat minden eszköze is listázható; bármelyik kézzel hozzáadható, a protokollt automatikusan kitalálja (vagy kiválaszthatod).
- **Gyári program beolvasása:** a kézzel megadott gyári programot (vagy mappáját) a fájlkezelőből tallózhatod; a Kheta Tool megkeresi a szöveges beállításfájljait (JSON, INI, conf, YAML), és itt átírhatod az értékeket – előtte biztonsági mentés, visszaállítással.
- **Kevesebb memória:** a program rendszeresen visszaadja a felesleges memóriát (tálcán futva pár MB). **Új oldalsáv-sorrend.**
- **Monitor oldal (2.9–2.10):** a rendszer kijelzőbeállításai egy helyen, három fülön. *Kép:* fényerő, kontraszt, élesség, hangerő, színmód és RGB-egyensúly a monitor saját menüjéből (DDC/CI), bemenetválasztás a monitor által felsorolt bemenetek közül, Kheta éjszakai szűrő ütemezéssel, HDR + SDR-fényerő, színprofil. *Felbontás és Hz:* felbontás, frissítési frekvencia, méretezés, tájolás, szövegméret, ClearType, VRR. *Több monitor:* elrendezés-kép, kiterjesztés / tükrözés / csak az egyik, fő monitor, elhelyezés, monitoronkénti ki/be, EDID-adatok. A kockázatos módosításokat 15 másodperc alatt megerősítheted, különben magától visszaáll.
- **Speedtest oldal (2.9):** letöltés, feltöltés, ping, jitter, csomagvesztés, terheléses késleltetés (bufferbloat), DNS- és átjáró-idő, „mire elég” kártya, hálózati adatok, előzmények CSV-exporttal.
- **↺ Alaphelyzet gomb minden oldalon (2.10):** egy kattintással (megerősítés után) az oldal beállításai visszaállnak az eredetire; a Monitor oldal a legelső látott értékeket állítja vissza. Újraindítás nélkül, a futó programban történik.
- **Telepítő (2.8–2.10):** tájékoztató oldal a kiegészítőkről (OpenRGB, LibreHardwareMonitor, PawnIO), régi verzió takarítása, és semmilyen gép-újraindítást nem kér.
- **Magyar és angol nyelv, világos és sötét téma (2.12.0):** a telepítő elején kiválasztod a nyelvet, és a program azon indul; a bal alsó sarokban bármikor átváltható (a program újratölti magát). A téma is ott állítható: sötét vagy világos, minden oldalon és grafikonon, kivéve a képernyő-kijelzőt (az mindig sötét marad, hogy játék felett is olvasható legyen).
- **Programprofilok (2.13.0):** egy programhoz (pl. egy játékhoz) megadhatod, hogy induláskor mi változzon: a világítás, a monitor fényereje és kontrasztja, az éjszakai szűrő, a hangszínszabályzó. Kilépéskor minden visszaáll a mentett beállításra, még összeomlás vagy újraindítás után is.
- **Monitor gyorsbillentyűk és fényerő-kiegyenlítés (2.13.0):** fényerő, a monitor hangereje és az éjszakai szűrő bárhonnan állítható; több monitornál monitoronkénti korrekcióval egyformára hozható a fényerő.
- **Hálózathasználat programonként és távoli nézet (2.13.0):** látod, melyik program használja a hálózatot; a gép adatait telefon böngészőjében is megnézheted (alapból kikapcsolva, titkos címmel).
- **Minden beállítás megmarad (2.11.0):** a program kilépéskor, kijelentkezéskor és 45 másodpercenként elmenti az összes beállítást, az ablak méretét, helyét, a teljes képernyős állapotot és a megnyitott oldalt, indításkor pedig azonnal betölti őket. A mentés megszakadás-biztos (egy áramszünet sem rontja el), és van biztonsági másolat is.
- **Frissítés-figyelés (2.10.9):** a program 30 percenként megnézi a GitHubot, és ha új verzió van, értesít (tálcaüzenet, vagy kérdés a megnyitott ablakban – naponta egyszer verziónként), a „Frissítés” gomb pedig végig látszik. A Kheta Server 3 óránként néz, és a `kheta-server update` paranccsal telepít.
- **EVision/Sonix billentyűzetek (2.10.8):** a Trust GXT 864 (Cada TKL) és a vele azonos protokollú billentyűzetek (Redragon, Glorious, Ajazz, Tecware és mások) automatikusan felismerődnek, és a Billentyűzet oldalon állítható a szín, a fényerő, a sebesség és az effekt. Az eszköz felismerése a gyártói HID-oldalról (0xFF1C) történik, külön beállítás nem kell. Valódi GXT 864-en még tesztelésre vár. Javítva: a kiválasztott billentyűzet/egér azonosítója mostantól tényleg érvényesül.
- **Szelíd sebességmérés (2.10.7):** a Speedtest egyetlen kapcsolaton fut, legfeljebb 30 MB letöltést és 10 MB feltöltést használ, legfeljebb 6 pinget küld, a router ellenőrzése is ritkább – a router és az adatforgalom alig érzi, Wi-Fin sem akad el. Ha a mérőszerver túl sok kérést jelez (429), a mérés érthető üzenettel megáll.
- **Szövegnagyítás (2.10.6):** Ctrl + egérgörgővel (vagy Ctrl +, Ctrl -, Ctrl 0) a program szövege 10 % és 500 % között nagyítható, az alap 100 %; csak a szöveg változik, az ablak és az elrendezés nem. Az érték megmarad. Az egérgörgő 2.10.5 óta nem állít át véletlenül csúszkát, számmezőt vagy legördülőt.
- **Takarékosabb (2.10.4):** a láthatatlan újrarajzolások és az állandó elrendezés-számolás kikerült, így a legtöbb oldal nyitva is gyakorlatilag 0 % processzort használ; a teljes program egyetlen forrásfájl (`kheta_tool.py`).

### Teljes támogatású eszközök

| Eszköz | USB azonosító | Vezérlő |
|---|---|---|
| Genesis Thor 303 (fekete és fehér) | 331A:5019, 331A:500D | Genesis Thor 303 protokoll |
| ISY IGM-4000 (Instant chip) | 30FA:1040 | Instant chipes egér protokoll |

### Bővített támogatású eszközök (2.18)

Ezeknél az eszköz **saját beállításai** jelennek meg az Egér, a Billentyűzet, a Fejhallgató vagy a LED-szalagok oldalon.
Modellenként eltér, hogy ezekből mi állítható; a program csak azt mutatja, amit az eszköz tud.

| Eszközök | Mit lehet |
|---|---|
| Razer egerek (109 USB-azonosító: Viper, DeathAdder, Basilisk, Naga, Cobra, Orochi…) | akkumulátor, DPI, lekérdezési gyakoriság |
| Logitech egerek, billentyűzetek és vevők (HID++) | akkumulátor, DPI, lekérdezési gyakoriság |
| SteelSeries egerek (28 család: Rival, Sensei, Aerox, Prime, Kana, Kinzu) | DPI, lekérdezési gyakoriság, szín, akkumulátor |
| QMK / VIA billentyűzetek (Keychron, GMMK, NuPhy és mások, ha a VIA be van kapcsolva bennük) | fényerő, effekt, sebesség, szín |
| Fejhallgatók: SteelSeries Arctis, Logitech G, Corsair Void / HS70 / Virtuoso, HyperX Cloud, ROCCAT Elo, Sony INZONE, Jabra, Lenovo, MCHOSE | akkumulátor, saját hang visszahallgatása, kikapcsolás tétlenül, fény |
| Logitech Litra Glow / Beam lámpák | be / ki, fényerő, színhőmérséklet |

**Mennyire van kipróbálva?** Ezeket az eszközöket a nyilvános leírásaik alapján építettem be, és szimulált eszközökkel ellenőriztem;
valódi példányon még nem próbáltam őket. A program csak pontosan felismert modellnek küld bármit, és csak akkor, ha megnyomsz valamit.
Ha nálad valami nem jól működik, írd meg az [Issues](https://github.com/Khetaforlife/kheta-tool/issues) oldalon.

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
- Windows 10/11 és Linux (Debian- és Arch-család) – más rendszeren nem fut; a felület magyar vagy angol.

### Telepítés

1. Töltsd le a `Kheta-Tool-Setup-x.y.z.exe` fájlt a [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) oldalról.
2. Futtasd. A telepítő az összes kiegészítőt tartalmazza és felteszi (nem tölt le semmit, semmit nem kell bejelölni):
   - **Szenzormérő** – hőmérsékletek, ventilátorok és feszültségek a Rendszer menüben (a LibreHardwareMonitor könyvtárával),
   - **OpenRGB** – minden márka RGB-eszközeihez,
   - **PawnIO driver** – CPU-hőmérséklethez és az alaplap / memória fényéhez,
   - **Equalizer APO** – a hangszínszabályzóhoz.

   Az egészhez a Windows **egyszer** kér rendszergazdai jóváhagyást. A szenzormérő és az OpenRGB a
   `C:\Program Files\Kheta Tool Addons` mappába kerül (ezt csak rendszergazda módosíthatja), és egy-egy ütemezett
   feladat (`\Kheta Tool\`) indítja őket rendszergazdaként, így később nem kér minden indításkor jóváhagyást.
   Eltávolításkor a kiegészítők mappája és a feladatok is törlődnek (a PawnIO és az Equalizer APO
   rendszerösszetevőként marad, külön távolítható el). Ha a program magától frissül, a kiegészítőkhöz nem nyúl: a
   2.17 előtti változatokról egyszer kézzel is futtasd le az új telepítőt, hogy a beépített mérő kerüljön fel.
3. Indítsd el a Kheta Toolt: első indításkor az **Eszközök** oldal mutatja, mit ismert fel.

Eltávolítás: Gépház → Alkalmazások, vagy Vezérlőpult.

> A telepítő nincs digitálisan aláírva, ezért a Windows SmartScreen figyelmeztethet:
> **További információ → Futtatás mindenképp.**

### Telepítés Linuxon (Debian, Ubuntu, Mint, Arch)

A Kheta Tool 2.5-től Linuxon is fut, ugyanazzal a felülettel. A csomagok a [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest)
oldalon vannak.

| Rendszer | Csomag | Telepítés |
|---|---|---|
| Debian 12+, Ubuntu 24.04+, Linux Mint 22+, Pop!_OS | `kheta-tool_x.y.z_all.deb` | `sudo apt install ./kheta-tool_x.y.z_all.deb` |
| Arch, Manjaro, EndeavourOS | `kheta-tool-x.y.z-1-any.pkg.tar.zst` | `sudo pacman -U kheta-tool-x.y.z-1-any.pkg.tar.zst` |

Forrásból Archon: `packaging/linux/build_arch.sh` (makepkg), Debian-alapon: `packaging/linux/build_deb.sh`.
Az Arch-os `packaging/linux/PKGBUILD` AUR-kompatibilis, de az AUR-ba még nem töltöttem fel.

**Hogyan működik Linuxon?** (ugyanaz a felület, de a rendszerhez igazított háttérrel)

- **Hang, mikrofon:** `pactl` (PulseAudio / PipeWire) – hangerő, némítás, eszközváltás, jelszintmérő.
- **Hangszínszabályzó (EQ):** a PipeWire beépített szűrőlánca, külön program nélkül. Egyszeri összekapcsolás kell
  (a Kheta Tool beír egy beállításfájlt a saját `~/.config/pipewire/pipewire.conf.d` mappádba, és újraindítja a
  hangszervert); rendszergazdai jog nem kell. Bekapcsolva a „Kheta Tool EQ” az alapértelmezett kimenet.
- **Hőmérséklet, ventilátor, feszültség, teljesítmény:** közvetlenül a kernelből (`hwmon`, RAPL, `amdgpu`,
  `nvidia-smi`) – nincs LibreHardwareMonitor és PawnIO. Az alaplap chipjéhez kellhet a `lm-sensors`
  (`sudo sensors-detect`); a CPU-fogyasztás olvasásához a Rendszer oldalon egy gombbal megadhatod a jogot.
- **Egér- és billentyűzetbeállítások:** GNOME / Cinnamon / Budgie / COSMIC alatt (GSettings), más X11-es
  környezetben a billentyű-ismétlés (`xset`). KDE-n és Xfce-n a rendszerbeállításokban állítható; a Kheta Tool ezt
  jelzi, és nem tesz úgy, mintha működne. A görgetés soronkénti beállítása Linuxon nem létezik.
- **Makrók, gombkiosztás, a képernyő-kijelző gyorsbillentyűje:** az `evdev` / `uinput` rétegen át, így X11 és Wayland
  alatt is működnek. Ehhez a bemeneti eszközök olvasása kell; ezt **te kapcsolod be**, a Makrók oldalon egy gombbal
  (vagy `kheta-tool --setup-input`; visszavonás: `kheta-tool --remove-input`). Ez egy udev-szabály, ami a
  bejelentkezett felhasználónak olvasási jogot ad a billentyűzet- és egéreseményekre – tehát az ő bármely programja
  láthatja a leütéseket (az `input` csoporttal és az X11-gyel megegyezően), ezért nincs alapból bekapcsolva.
- **Világítás:** a támogatott billentyűzet és egér a `hidraw` udev-szabályon át (a csomag telepíti). Minden más márkához
  az **OpenRGB** kell: Archon `sudo pacman -S openrgb`, Debian-alapon az [openrgb.org](https://openrgb.org)
  hivatalos `.deb` csomagja (a Debian 13 tárolójában nincs). Linuxon a csomagkezelő telepíti, nem a Kheta Tool tölti le.
- **Képernyő-kijelző:** X11 alatt (és XWayland ablakokra) a játék felett marad; tiszta Waylanden a kompozitor dönt,
  ezért ott a játékot keret nélküli ablakos módban érdemes futtatni.
- **Frissítés:** a Kheta Tool jelzi, ha új kiadás van, de nem telepíti magát – a csomagot te telepíted.
- **Indítás bejelentkezéskor:** a bal alsó kapcsolóval (`~/.config/autostart`).

**Linux állapota – őszintén.** A Linuxos változatot Debian 13 és Arch alatt, WSL-ben teszteltem: a teljes felület
megnyílik, a hang (valódi hangszerveren), a rendszeradatok, a csomagok telepítése és a PipeWire-os EQ (valódi PipeWire-ral)
működik, a makrómotor döntési logikáját szimulált eseményekkel ellenőriztem. **Valódi billentyűzettel, egérrel és
fejhallgatóval Linuxon még nem próbáltam**, ezért az eszközvezérlés (HID), a makrók valódi bemeneti eszközökön, az
OpenRGB és a Wayland-es működés ott még kipróbálatlan. Hibát az **Issues** fülön jelezz.

### Fejlesztés

**Fejlesztő:** [Khetaforlife](https://github.com/Khetaforlife)

Python 3 + PySide6 (Qt) felület, `hidapi` az USB-s világításvezérléshez, Windows Core Audio (`pycaw`, `comtypes`)
a hanghoz Windowson, `pactl` / PipeWire Linuxon; a Windowsos telepítő PyInstallerrel és Inno Setuppal, a Linuxos csomagok
`dpkg-deb`-bel és `makepkg`-gel készülnek. A teljes program egyetlen fájl (`kheta_tool.py`), a platformfüggő részek `if IS_WIN: … else: …` blokkokban vannak.

Fordítás forrásból – szükséges: Windows 10/11, Python 3.9+ (`py` indító),
[Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`):

```powershell
.\build.ps1
```

Eredmény: `dist\Kheta Tool\` (programmappa) és `dist\Kheta Tool Setup 2.0.0.exe` (telepítő).
Futtatás fordítás nélkül: `py -m pip install -r requirements.txt`, majd `py kheta_tool.py`.

Új eszköz támogatásához egy új eszközosztály (mint a `keyboard`/`mouse` rész) kell a `kheta_tool.py`-ba, és egy bejegyzés a `DRIVERS`
listába (azonosítók + a szükséges HID-csatorna). Hibát vagy új eszközt az **Issues** fülön jelezhetsz.

---

<a id="english"></a>

## 🇬🇧 English

### Screenshots

<!-- screenshots:start -->
<p align="center">
  <img src="docs/screenshots/01-monitor.png" width="49%" alt="Monitor: resolution, Hz, brightness, HDR">
  <img src="docs/screenshots/08-system.png" width="49%" alt="System: temperatures, load, power">
  <img src="docs/screenshots/11-controller.png" width="49%" alt="Controller: buttons, sticks, vibration, mouse mode">
  <img src="docs/screenshots/10-combos.png" width="49%" alt="Sync: ready-made combos">
  <img src="docs/screenshots/12-ball.png" width="49%" alt="Live light: ball pulsing to the music">
  <img src="docs/screenshots/07-macros.png" width="49%" alt="Macros: quick ideas">
  <img src="docs/screenshots/02-keyboard.png" width="49%" alt="Keyboard: effects with a live preview">
  <img src="docs/screenshots/09-speedtest.png" width="49%" alt="Speedtest: internet speed and network details">
  <img src="docs/screenshots/04-headset.png" width="49%" alt="Headset: sound, microphone, equalizer">
  <img src="docs/screenshots/03-mouse.png" width="49%" alt="Mouse: lighting, DPI, sensitivity">
</p>
<!-- screenshots:end -->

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
  you can paint key by key. OpenRGB comes with the installer and runs hidden; a manual
  connection can be set too.
- **Macros and button remapping** for any keyboard and mouse: key combos, text, recorded sequences, media keys,
  launching programs, or disabling a key – on keys and on the middle/side mouse buttons.
- **Equalizer:** 10 bands with presets (Bass, Gaming, Music, Voice, Movie) through the free Equalizer APO. **The
  installer sets it up by default** (one Windows approval; tick your headset in its own wizard; no PC restart is needed, the installer restarts the audio service itself).
- **Headset light:** the scan decides whether your headset's lighting can be controlled; if so, its colour and
  effect are set right on the Headset page (the live picture follows).
- **WiFi and Bluetooth LED strips (2.2):** strips and lamps normally driven by a phone app are found and connected
  without any account: WLED, Magic Home / Zengge, Govee (LAN), Yeelight, ELK-BLEDOM / duoCo / Lotus Lantern,
  Triones / Happy Lighting, iLink. Since 2.18 also Philips Hue, LIFX, WiZ, TP-Link Kasa, Nanoleaf, Twinkly, Elgato, Shelly,
  Tasmota, LEDnetWF, Govee (Bluetooth), SP LED / BanlanX, SP110E, BJ_LED, LEDDMX, iDeal LED, Playbulb and Hello Fairy. If the search misses one, add it by IP or Bluetooth address.
- **PC case RGB (2.2):** detects the motherboard and its lighting system (ASUS Aura, MSI Mystic Light, Gigabyte RGB
  Fusion, ASRock Polychrome), installed / running vendor RGB programs and drivers (Armoury Crate, MSI Center, iCUE,
  NZXT CAM, SignalRGB…) and the PawnIO driver; fans, strips, RAM and GPU lighting through OpenRGB (motherboard / RAM:
  OpenRGB as administrator, one click).
- **System page (2.3):** on every PC it reads and shows live the CPU (model, per-core load, real clock), the GPU
  (NVIDIA, AMD, Intel: load, video memory; on NVIDIA also temperature, fan, power, clocks), RAM (per module), disks
  (health, usage, traffic), motherboard and BIOS, Windows, network, monitors and battery. CPU, motherboard, RAM and
  disk temperatures, fans and voltages come from the sensor reader the installer sets up.
- **Power meter (2.4):** shows the PC's power draw per part (CPU, video card, memory, drives, fans, motherboard) and
  in total, the power taken from the wall (with the power supply's efficiency), the peak, and the energy used since
  measuring started in kWh and in forints (electricity price can be set). CPU and video card are measured by the PC's
  own sensors; the other parts show their typical draw, marked "becsült" (estimated).
- **A failing or busy drive no longer stops it (2.25.4):** when a USB stick or disk does not answer, the window, the on-screen display and the
  CPU temperature go on working. Every drive is asked on a thread of its own, in the built-in sensor reader too.
- **More reliable monitor revert (2.25.3):** "Revert" takes back several changes made one after the other, also when you close the program
  during the countdown, and it tells you when it did not work. There is a way back from "Only monitor 1" inside the program too. Network and
  Bluetooth errors are readable, and the Sync page uses less processor time.
- **Live light (2.21.0):** the lights move to the music: mouse, controller, LED strip, lamp, OpenRGB devices and colour mice and keyboards
  of other makers. Switched on the Sync page, off by default. The keyboard writes every colour into its own memory, so its own pulsing
  effect runs there, as fast as the tempo of the music. In silence and with speech the lights stay lit. When it is turned off, the lights you set come back. The sound is only measured, not stored.
- **Live light colours and pulsing ball (2.22.0):** three colour modes: rainbow, one colour changing together, or one steady colour. With
  the last two every device shows the same colour. The common colour changes with a new song or every four minutes, because the keyboard
  stores every change. In music mode an icon opens a ball on the whole screen that pulses to the beat in the colour of the lights (Esc closes it). The ball shows the cover of the song, with its title, performer and time below (2.23.0). It can be customised (2.24.0): eight shapes, 1–5 of them, size, pulse, shake and five backgrounds, own picture too. There are controls below the song, a click on the time line seeks, and a coloured, movable clock can be switched on (2.25.0). Ctrl opens the settings.
- **Music players (2.22.0):** the Live light card shows and controls what plays in Spotify or in the browser (YouTube, SoundCloud). No
  sign-in is needed, it uses the media control of the system. On Linux it needs the `playerctl` package.
- **Low battery warning (2.21.0):** tells you when the mouse, keyboard, headset, controller, a Bluetooth device or the laptop runs low. The
  charges are on the Devices page, the limit can be set.
- **FPS and ping on the on-screen display (2.21.0):** optional values. FPS is for Windows only and needs the add-ons of the setup. The ping
  is that of the internet connection, not of the game server.
- **More accurate upload test (2.20.7):** Speedtest counts what really arrived, without the processing time of the test server. The data limit is still 40 MB, half download and half upload.
- **Accurate ping in Speedtest (2.20.6):** ping, jitter and the router's response time no longer include the computing time of the test server or the program's own delay.
- **EVision keyboards (2.20.5):** the program waits for keyboards that answer slowly (such as the Trust GXT 864), tries more than one way of sending, and on an error shows the model and the step that failed.
- **Faulty sticks are reported, simpler Controller page (2.20.4):** the stick check also tells when a stick comes to rest far from the middle. Teaching the buttons was removed from the program. With the Emerald and Mint green combos the DPI light of the ISY mouse is turquoise.
- **Frame on the combo in use, DPI light of the ISY mouse (2.20.1):** a blue frame marks the combo in use on the Sync page. The DPI light on the strip of the ISY IGM-4000 mouse changes to the colour nearest to the chosen one, and the pointer speed stays the same. It can be turned off on the Mouse page.
- **Controller page, menu in your own order (2.20.0):** the program knows Xbox, PlayStation, Nintendo, Steam, 8BitDo, Flydigi, GameSir and more than a thousand other controllers (SDL 3). It shows the buttons and sticks live, measures stick drift, tries the vibration and sets their light, together with the combos too. In mouse mode the controller moves the pointer. Menu items can be dragged into any order, and hidden or brought back with a right click on the empty part of the menu. The headset picture follows the common lighting on every page.
- **iLink lamps and EVision keyboards fixed (2.20.0):** colours work on iLink lamps too: the program waits until the lamp has faded to the new colour. EVision keyboards like the Trust GXT 864 are recognised even when they also report a mouse, and on newer models the lighting is written to the active profile.
- **Combos in groups, faster Monitor page (2.19.2):** the 53 ready-made combos of the Sync page are in groups, with similar colours next to each other; your own combos get a group of their own. The program reads the monitors once per start, and after that the Monitor page appears at once. Two effects that did not work on the tested devices (Prismo, Star Trek) are no longer listed.
- **Colours as on the screen, and more combos (2.19.1):** mixed colours of the keyboard and the mouse are fitted to their LEDs, so orange is not yellowish, pink not violet and pale colours not white. Sliders on the Keyboard and Mouse pages fine-tune them.
- **Live speed test, more ideas and combos (2.19.0):** the speed test shows what it measures from start to finish, on fast lines too. The Macros page offers 36 quick ideas (25 on Linux) and shows as many as fill the window without scrolling. The Sync page has ready-made combos for games, work, evenings and the seasons. On the Keyboard and Mouse pages just point at an effect: it tells what it does and the preview shows it. On Windows a macro triggered with Ctrl, Shift or Alt now sends exactly the keys you set.
- **Every function tried one by one (2.18.1):** the Monitor page reads the monitors four times faster, the brightness hotkey steps in a fraction of a second, and tabs are built only when opened. The strong end of the night filter works too: it sets the strongest picture Windows allows and tells you when you have reached the limit. The remote view shows the real processor load, the speed test copies its result in the chosen unit, and impossible voltage readings are left out.
- **Calmer interface (2.16):** neutral dark and light themes with a single blue accent, one set of line icons, a new flat logo; yellow and red appear only as warnings. A small LED dot in the menu shows the colour your keyboard, mouse and other lit devices are set to.
- **Faster (2.16.1):** the window appears sooner, pages switch without freezing, and less processor time is used in the background (NVIDIA cards are read without starting a separate program).
- **One running copy and less load (2.16.6):** if the program is already running, a second start only brings its window forward; the animated previews use about half the processor time; colour palettes stay in one row in a narrow window.
- **The keyboard no longer goes silent (2.16.7):** on Windows the device list comes from Windows itself, the devices are not questioned for it again and again; repeated name requests could silence the Genesis Thor 303. Memory is shown in GB everywhere.
- **Memory use no longer grows (2.16.9):** on Windows every reading of the graphics card left memory behind, about half a GB a day with measuring on; this is fixed. A failed reading no longer stops the measuring, the on-screen display and the log. Uniform icons and a tidier Mouse page (2.16.8).
- **More exact and lighter speed test (2.16.10):** the speed test starts no helper programs, collects the network details once, measures the real speed on fast lines too, and connecting no longer counts as ping under load. Two tests to choose from: Gentle (at most 15 MB) and Normal (at most 40 MB).
- **Colour purity for the mouse (2.16.10):** if orange looks yellow, green looks turquoise or violet looks white on the mouse, a slider on the Mouse page corrects it. Off by default.
- **Clearer LED strip search (2.16.10):** nearby Bluetooth devices that may be strips come first; TVs, phones and distant nameless devices are folded away.
- **Built-in sensor reader, everything in one installer (2.17.0):** temperatures, fans and voltages are read by Kheta Tool's own windowless reader, so no separate program sits in the tray, and it uses less processor time. OpenRGB runs only when it finds a device for it, and searches again by itself when a new device appears. The installer contains everything and downloads nothing during the installation.
- **Movable display (2.14):** drag the on-screen display anywhere with the mouse at any time; the place is remembered. Right-click locks it (left clicks then pass through; right-click again to unlock, on Linux from the tray icon menu) and sets size, background, position and layout quickly.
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
- **Automatic updates:** the program looks for a new version every 10 minutes and downloads it in the background (checksum-verified). It never restarts while running: the next start opens the new version. The installer is needed only once, at the beginning.

Also:

- **Sync:** one colour or a ready-made combo on all supported devices at once; save your own combos.
- **Live animated preview** of every device (the keyboard lights up on screen just like the real one).
- **Devices page:** what was detected and its support level; **manual add** for unrecognised devices.
- The **real name of the detected device** is shown everywhere.
- Saved lighting is restored automatically at start-up and when a device is re-plugged.
- Optional start with Windows (in the installer).
- Fast and light: starts in about 1 s, animations stop when minimised.

- **Data log to a text file (Windows and Linux):** on the System page you can switch on continuous logging of the values you choose (power, load, temperatures, fans…), one line per sample. A new file is made every day and old ones are deleted. Critical values (adjustable limits) are flagged in the file (`!!! KRITIKUS`, with start/end markers) and a notification is shown. Logging continues from the tray after the window is closed.
- **Responsive UI:** the window can be shrunk down to 420 px wide; cards, grids and the equalizer re-flow and the side bar collapses to icons, with no horizontal scrolling.

- **LED strips – every nearby device:** strip search shows recognised strips, and a separate card lists every Bluetooth device and every device on the WiFi network; any of them can be added by hand, the protocol is guessed automatically (or you pick it).
- **Reading a vendor program:** browse to a manually added vendor program (or its folder) in the file manager; Kheta Tool finds its plain-text settings files (JSON, INI, conf, YAML) and lets you edit the values – with a backup first and a restore button.
- **Lower memory use:** free memory is handed back regularly (a few MB when running in the tray). **New side bar order.**
- **Monitor page (2.9–2.10):** the system's display settings in one place, in three tabs. *Picture:* brightness, contrast, sharpness, volume, colour mode and RGB balance from the monitor's own menu (DDC/CI), input selection among the inputs the monitor lists, a Kheta night filter with schedule, HDR + SDR brightness, colour profile. *Resolution and Hz:* resolution, refresh rate, scaling, orientation, text size, ClearType, VRR. *Multiple monitors:* layout picture, extend / duplicate / only one, main monitor, placement, per-monitor on/off, EDID details. Risky changes ask for confirmation within 15 seconds and revert on their own otherwise.
- **Speedtest page (2.9):** download, upload, ping, jitter, packet loss, loaded latency (bufferbloat), DNS and gateway time, a "what is it good for" card, network details, history with CSV export.
- **↺ Reset button on every page (2.10):** one click (after a confirmation) puts the page's settings back to the original; the Monitor page restores the very first values it saw. It happens inside the running program, no restart.
- **Installer (2.8–2.10):** an information page about the add-ons (OpenRGB, LibreHardwareMonitor, PawnIO), old-version clean-up, and it never asks for a PC restart.
- **Hungarian and English, light and dark theme (2.12.0):** you pick the language at the start of the installer and the program starts in it; the lower left corner switches it any time (the program reloads itself). The theme is set there too: dark or light, on every page and graph except the on-screen display (it always stays dark so it reads well over a game).
- **Program profiles (2.13.0):** for a program (e.g. a game) choose what changes when it starts: the lighting, the monitor brightness and contrast, the night filter, the equalizer. When it quits everything goes back to the saved settings, even after a crash or a restart.
- **Monitor hotkeys and brightness balance (2.13.0):** brightness, the monitor's volume and the night filter can be changed from anywhere; with several monitors a per-monitor correction evens out the brightness.
- **Network use by program and remote view (2.13.0):** see which program uses the network; view the computer's data in a phone's browser (off by default, secret address).
- **Everything is remembered (2.11.0):** the program saves all settings, the window size, position, maximised state and the open page on exit, on sign-out and every 45 seconds, and loads them at once on start. Saving is crash-safe (a power cut cannot damage it) and a backup copy is kept.
- **Update watch (2.10.9):** the program looks at GitHub every 30 minutes and announces a new version (tray message, or a question in the open window – once a day per version); the update button stays visible. Kheta Server checks every 3 hours and installs with `kheta-server update`.
- **EVision/Sonix keyboards (2.10.8):** the Trust GXT 864 (Cada TKL) and keyboards with the same protocol (Redragon, Glorious, Ajazz, Tecware and others) are recognised automatically, and the Keyboard page sets colour, brightness, speed and effect. Detection uses the vendor HID page (0xFF1C), no set-up needed. Still awaiting a test on a real GXT 864. Fixed: the chosen keyboard / mouse is now really the one that is controlled.
- **Gentle speed test (2.10.7):** the speed test runs on one connection, uses at most 30 MB of download and 10 MB of upload, sends at most 6 pings and checks the router less often – the router and your data barely notice it, Wi-Fi included. If the test server says too many requests (429) the test stops with a clear message.
- **Text zoom (2.10.6):** Ctrl + mouse wheel (or Ctrl +, Ctrl -, Ctrl 0) zooms the program's text between 10 % and 500 %, default 100 %; only the text changes, not the window or layout. The value is remembered. Since 2.10.5 the wheel no longer changes a slider, spin box or drop-down by accident.
- **Leaner (2.10.4):** invisible redraws and the constant layout recalculation are gone, so most pages use practically 0 % CPU even when open; the whole program is one source file (`kheta_tool.py`).

### Fully supported devices

| Device | USB ID | Driver |
|---|---|---|
| Genesis Thor 303 (black and white) | 331A:5019, 331A:500D | Genesis Thor 303 protocol |
| ISY IGM-4000 (Instant chip) | 30FA:1040 | Instant-chip mouse protocol |

### Devices with extended support (2.18)

The device's **own settings** appear on the Mouse, Keyboard, Headset or LED strips page. What can be set differs by model;
the program shows only what the device can do.

| Devices | What you can do |
|---|---|
| Razer mice (109 USB IDs: Viper, DeathAdder, Basilisk, Naga, Cobra, Orochi…) | battery, DPI, polling rate |
| Logitech mice, keyboards and receivers (HID++) | battery, DPI, polling rate |
| SteelSeries mice (28 families: Rival, Sensei, Aerox, Prime, Kana, Kinzu) | DPI, polling rate, colour, battery |
| QMK / VIA keyboards (Keychron, GMMK, NuPhy and others with VIA enabled) | brightness, effect, speed, colour |
| Headsets: SteelSeries Arctis, Logitech G, Corsair Void / HS70 / Virtuoso, HyperX Cloud, ROCCAT Elo, Sony INZONE, Jabra, Lenovo, MCHOSE | battery, sidetone, turning off when idle, light |
| Logitech Litra Glow / Beam lamps | on / off, brightness, colour temperature |

**How well is this tested?** These devices were added from their public descriptions and checked with simulated devices;
they have not been tried on real ones yet. The program sends something only to an exactly recognised model, and only when you press something.
If something does not work for you, please report it on the [Issues](https://github.com/Khetaforlife/kheta-tool/issues) page.

On top of that, the **RGB devices** page controls every device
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
- Windows 10/11 and Linux (Debian and Arch families) only; the UI is in Hungarian or English.

### Installation

1. Download `Kheta-Tool-Setup-x.y.z.exe` from the [**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) page.
2. Run it. The installer contains and installs every add-on (it downloads nothing, nothing to tick):
   - **Sensor reader** – temperatures, fans and voltages on the System page (with the LibreHardwareMonitor library),
   - **OpenRGB** – RGB devices of every brand,
   - **PawnIO driver** – CPU temperature and motherboard / RAM lighting,
   - **Equalizer APO** – for the equalizer.

   Windows asks for administrator approval **once** for all of it. The sensor reader and OpenRGB go to
   `C:\Program Files\Kheta Tool Addons` (only administrators can change it) and one scheduled task each
   (`\Kheta Tool\`) starts them as administrator, so they do not ask at every start. Uninstalling removes the add-on
   folder and the tasks too (PawnIO and Equalizer APO stay as system components and can be removed separately). An
   automatic update does not touch the add-ons: coming from a version before 2.17, run the new installer once by hand
   to get the built-in reader.
3. Start Kheta Tool: on first start the **Devices** page shows what was detected.

Uninstall: Settings → Apps, or Control Panel.

> The installer is not code-signed, so Windows SmartScreen may warn you: **More info → Run anyway.**

### Installation on Linux (Debian, Ubuntu, Mint, Arch)

From 2.5 Kheta Tool also runs on Linux with the same interface. The packages are on the
[**Releases**](https://github.com/Khetaforlife/kheta-tool/releases/latest) page.

| System | Package | Install |
|---|---|---|
| Debian 12+, Ubuntu 24.04+, Linux Mint 22+, Pop!_OS | `kheta-tool_x.y.z_all.deb` | `sudo apt install ./kheta-tool_x.y.z_all.deb` |
| Arch, Manjaro, EndeavourOS | `kheta-tool-x.y.z-1-any.pkg.tar.zst` | `sudo pacman -U kheta-tool-x.y.z-1-any.pkg.tar.zst` |

From source on Arch: `packaging/linux/build_arch.sh` (makepkg); on Debian-based systems: `packaging/linux/build_deb.sh`.
`packaging/linux/PKGBUILD` is AUR-compatible but has not been uploaded to the AUR yet.

**How it works on Linux** (same interface, back end adapted to the system)

- **Sound, microphone:** `pactl` (PulseAudio / PipeWire) – volume, mute, device switching, level meters.
- **Equalizer (EQ):** PipeWire's built-in filter chain, no extra program. A one-time link is needed (Kheta Tool writes a
  config file into your own `~/.config/pipewire/pipewire.conf.d` and restarts the sound server); no administrator rights.
  While on, "Kheta Tool EQ" is the default output.
- **Temperatures, fans, voltages, power:** straight from the kernel (`hwmon`, RAPL, `amdgpu`, `nvidia-smi`) – no
  LibreHardwareMonitor or PawnIO. Motherboard chips may need `lm-sensors` (`sudo sensors-detect`); reading CPU power
  needs a permission you can grant with one button on the System page.
- **Mouse and keyboard settings:** on GNOME / Cinnamon / Budgie / COSMIC (GSettings); on other X11 desktops the key
  repeat (`xset`). On KDE and Xfce they are set in the system settings; Kheta Tool says so instead of pretending. A
  "wheel lines per notch" setting does not exist on Linux.
- **Macros, button remapping, the on-screen display hotkey:** through `evdev` / `uinput`, so they work on X11 and Wayland.
  This needs read access to the input devices; **you switch it on**, with one button on the Macros page (or
  `kheta-tool --setup-input`; undo with `kheta-tool --remove-input`). It is a udev rule that lets the logged-in user read
  keyboard and mouse events – i.e. any of that user's programs can see key presses (same as the `input` group, and as
  X11 allows anyway), so it is off by default.
- **Lighting:** the supported keyboard and mouse through a `hidraw` udev rule (installed by the package). Every other brand
  needs **OpenRGB**: on Arch `sudo pacman -S openrgb`; on Debian-based systems the official `.deb` from
  [openrgb.org](https://openrgb.org) (Debian 13 does not carry it). On Linux the package manager installs it, Kheta Tool
  does not download it.
- **On-screen display:** on X11 (and XWayland windows) it stays above the game; on pure Wayland the compositor decides, so
  run the game in borderless-window mode there.
- **Updates:** Kheta Tool tells you when a new release exists but does not install itself – you install the package.
- **Start at login:** the switch at the bottom left (`~/.config/autostart`).

**State of the Linux version – honestly.** The Linux version was tested on Debian 13 and Arch inside WSL: the whole UI
opens, sound (against a real sound server), system information, package installation and the PipeWire EQ (against real
PipeWire) work, and the macro engine's decision logic was checked with simulated events. **It has not been tried with a
real keyboard, mouse and headset on Linux yet**, so device control (HID), macros on real input devices, OpenRGB and
Wayland behaviour are untested there. Please report problems on the **Issues** tab.

### Development

**Developer:** [Khetaforlife](https://github.com/Khetaforlife)

Python 3 + PySide6 (Qt) UI, `hidapi` for USB lighting control, Windows Core Audio (`pycaw`, `comtypes`) for sound on
Windows, `pactl` / PipeWire on Linux; the Windows installer is built with PyInstaller and Inno Setup, the Linux packages with
`dpkg-deb` and `makepkg`. The whole program is one file (`kheta_tool.py`); platform-specific parts are `if IS_WIN: ... else: ...` blocks.

Build from source – requires Windows 10/11, Python 3.9+ (`py` launcher),
[Inno Setup 6](https://jrsoftware.org/isinfo.php) (`winget install JRSoftware.InnoSetup`):

```powershell
.\build.ps1
```

Output: `dist\Kheta Tool\` (program folder) and `dist\Kheta Tool Setup 2.0.0.exe` (installer).
Run without building: `py -m pip install -r requirements.txt`, then `py kheta_tool.py`.

To support a new device, add a device class to `kheta_tool.py` (like the `keyboard`/`mouse` parts) and an entry to `DRIVERS` (IDs + the required HID
channel). Report bugs or request devices on the **Issues** tab.

---

## Projekt felépítése / Project layout

```
kheta_tool.py              a teljes program egy fájlban / the whole program in one file:
                             alapok (plat, settings) · eszközök (keyboard, mouse, headset, openrgb, eq, strips, display, sysinfo, nettest …)
                             felület (app, pages2–pages6, preview, responsive) · makrók · frissítő · indítás (--selftest out.txt: headless device scan)
                             a Windows/Linux párok / the Windows/Linux pairs: `if IS_WIN: … else: …`
make_icon.py               kheta.ico előállítása / builds the icon
tools/make_screenshots.py  README képernyőképek / README screenshots
kheta_tool.spec            PyInstaller
installer/                 Windows: Inno Setup szkript / script
packaging/linux/           Linux: .deb és Arch PKGBUILD építés, udev-szabály, .desktop / build scripts, udev rule, desktop entry
```

## Licenc / License

MIT – lásd / see [`LICENSE`](LICENSE).

## Köszönet és jogi megjegyzés / Credits and legal

- A 2.18 új eszközeinek protokollját nyilvános projektek leírásából ismerem; a kód saját, tőlük kód nem került át. A teljes lista a
  THIRD_PARTY_NOTICES.md fájlban. / The protocols of the devices added in 2.18 are known from public projects; the code is our own,
  none of theirs was copied. Full list in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Az Instant chipes egér protokollja az open-isy4500-customizer projekt leírásán alapul (MIT, Copyright (c) 2026
  Buho Corps Systems). / The Instant-chip mouse protocol is based on the documentation of open-isy4500-customizer
  (MIT, Copyright (c) 2026 Buho Corps Systems). See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Az OpenRGB (openrgb.org, GPL-2.0) és az Equalizer APO (GPL-2.0, forráskód:
  https://sourceforge.net/projects/equalizerapo) külön programok. Változatlan, hivatalos kiadásuk a Kheta Tool telepítőjében van; a
  licencek szövege és a források címe a THIRD_PARTY_NOTICES.md fájlban. Mindkettőt a nyilvános felületükön keresztül vezérli. / OpenRGB and Equalizer APO (GPL-2.0, source:
  https://sourceforge.net/projects/equalizerapo) are separate programs. Their unmodified
  official builds ship inside the Kheta Tool installer; licenses and source links are in THIRD_PARTY_NOTICES.md. Both are controlled through their public interfaces.
- A Genesis Thor 303 protokollját a kompatibilitás érdekében a hivatalos szoftver vizsgálatával fejtettük vissza; a
  Kheta Tool nem tartalmaz gyártói szoftvert vagy kódot. / The Genesis Thor 303 protocol was reverse-engineered for
  interoperability; Kheta Tool contains no vendor software or code.
- A Kheta Tool független projekt, nem kapcsolódik a Genesis, ISY, Instant vagy Trust márkákhoz; használat saját
  felelősségre. / Kheta Tool is an independent project, not affiliated with Genesis, ISY, Instant or Trust; use at
  your own risk.
