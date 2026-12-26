# Kheta Server

**Fejlesztő / Developer:** [Khetaforlife](https://github.com/Khetaforlife) · MIT

## 🇭🇺 Magyar

A **Kheta Server** a Kheta Tool szerver-kiadása: terminálos, ablak nélküli program **Debianra és Archra** (Linux). Egyetlen fájl (`kheta_server.py`), csak a Python és a `psutil` kell hozzá.

### Képek

<p align="center">
  <img src="docs/screenshots/server-fleet.png" width="98%" alt="Böngészős nézet: az összes gép egy oldalon">
  <img src="docs/screenshots/server-terminal.png" width="54%" alt="Terminál: élő nézet">
  <img src="docs/screenshots/server-status.png" width="44%" alt="Állapotoldal: elérhetőség-ellenőrzések">
</p>

A képeken kitalált gépek láthatók.

### Mit tud?

- **Mérés:** processzor (magonként, load), memória + swap, lemezek (foglaltság, inode, I/O), hálózat (sebesség, kapcsolatok, hibák), hőmérsékletek és ventilátorok (Linuxon), NVIDIA videókártya, legnagyobb folyamatok, nyitott portok, belépett felhasználók.
- **Szerver-funkciók:** figyelt szolgáltatások (systemd), hibás systemd egységek, Docker-konténerek állapota, várakozó csomagfrissítések (apt / pacman), üzemidő.
- **Speedtest:** letöltés, feltöltés, ping, jitter, csomagvesztés, bufferbloat – kérésre vagy ütemezve (`speedtest_every_hours`).
- **Riasztás:** küszöbök (CPU, RAM, swap, lemez, hőmérséklet, load, leállt szolgáltatás, hibás konténer), amit egy érték egy ideig túllép; naplóba és – ha megadod – **webhookra** (Discord / Slack / ntfy-kompatibilis JSON) megy.
- **Adatnapló:** opcionális CSV, napi fájlokban, beállítható megőrzéssel.
- **Hosszú előzmény (opcionális):** `config set history.enabled true` – percenként egy minta (CPU, RAM, hálózat, hőmérséklet), alapból 14 napig (`history.keep_days`, legfeljebb 90), összesen legfeljebb ~200 MB. `kheta-server history --hours 24` vagy `/api/v1/history?hours=24`.
- **Elérhetőség-ellenőrzés:** `kheta-server checks add web https://pelda.hu` / `checks add db 10.0.0.5:5432 --every 30`. Két egymás utáni hiba után riaszt (naplóba és webhookra). Célpontot csak a parancssorral lehet megadni, az API-n át nem; átirányítást nem követ, a kulcsot nem küldi el.
- **Állapotoldal:** `http://gép:8765/status` – az elérhetőség-ellenőrzések és a legutóbbi kiesések; csak API-kulccsal látszik bármi (a lap maga üres váz), ugyanazon a hálózati korláton, mint az API.
- **API-kulcs és több gép egy nézetben:** minden gép egy csak-olvasható HTTP API-t ad (`/api/v1/...`), API-kulccsal védve. A gépeket egymáshoz kapcsolhatod (`peers add`), és bármelyik gépen megnézheted **az összeset egyben**: terminálban (`watch`) vagy böngészőben (a gép címe, `http://gép:8765/`, telefonról is).

**Csak írd be: `kheta-server`** – kiírja a gép grafikonjait és állapotát, utána egy `kheta>` parancssor vár. Itt minden parancs szóként megy (`status` / `g` = grafikonok újra, `fleet`, `watch`, `speedtest`, `peers`, `key`, `config`, `expose`, `service`, `help`, `exit`), nem kell közben programot váltani.

### Gyors indulás

| Rendszer | Telepítés | Indítás |
|---|---|---|
| Debian / Ubuntu | `sudo apt install ./kheta-server_1.4.6_all.deb` | magától elindul (systemd) |
| Arch / Manjaro | `sudo pacman -U kheta-server-1.4.6-1-any.pkg.tar.zst` | `sudo systemctl enable --now kheta-server` |
| Bármi, kézzel | `python kheta_server.py init` majd `python kheta_server.py run` | előtérben fut |

```
kheta-server update                           # új verzió keresése és telepítése (a program magától is jelzi, 3 óránként nézi a GitHubot)
kheta-server expose tailscale                 # csak a Tailscale-címen érhető el (ajánlott); local = semmi; lan = minden hálózat
kheta-server key show                         # az API-kulcs (sudo / rendszergazdai terminál)
kheta-server watch                            # élő nézet: ez a gép + az összes hozzáadott gép
kheta-server status [--json]                  # egyszeri állapot
kheta-server peers add web2 10.0.0.12 ks_...  # másik gép hozzáadása a címével és az ő kulcsával
kheta-server peers                            # a hozzáadott gépek és elérhetőségük
kheta-server speedtest [--peer web2]          # sebességmérés itt vagy a másik gépen
kheta-server key add grafana                  # újabb kulcs, pl. egy másik programnak (külön törölhető)
kheta-server key new main                     # kulcs cseréje, ha kiszivárgott
kheta-server config set services nginx,sshd   # figyelt szolgáltatások
kheta-server config set alerts.webhook https://...
kheta-server config set speedtest_every_hours 6
```

A `watch` billentyűi: `←` / `→` vagy `Tab` gépváltás, `1`–`9` közvetlen választás, `s` speedtest a kijelölt gépen, `r` frissítés, `q` kilépés. A beállítások és a kulcsok módosítását a futó szerver magától észreveszi, nem kell újraindítani.

### Két gép összekötése

1. Mindkét gépen telepítsd a Kheta Servert; a `kheta-server key show` kiírja az adott gép kulcsát.
2. Az **A** gépen: `kheta-server peers add gepB 10.0.0.12 <B kulcsa>`. Innentől az A gép nézete (terminál, böngésző, `/api/v1/fleet`) B-t is mutatja.
3. Fordítva is megteheted, vagy hozzáadhatsz mindenkit mindenkihez.

### Biztonság

- Minden adat-végpont API-kulcsot kér (`Authorization: Bearer <kulcs>` vagy `X-API-Key`); a kulcs összehasonlítása időzítés-biztos, 8 hibás próba után 5 percre tiltja a címet (a gép saját, helyi címét nem). A böngészős oldal a kulcsot csak az adott lap memóriájában tartja.
- Az API **csak olvas** (kivéve a speedtest indítását). Nem fut le rajta parancs, nem lehet fájlt kérni.
- **Alapból semmi nem érhető el kívülről** (1.1-től): a program csak ezen a gépen (`127.0.0.1`) figyel. Ha a gépen fut a **Tailscale**, az első beállításkor magától csak a Tailscale-címen (`100.x.x.x`) figyel – így nincs nyitott port sem az interneten, sem a helyi hálózaton, és a forgalmat a Tailscale titkosítja, nem kell külön VPN-bajlódás. Váltás: `kheta-server expose tailscale` (ajánlott) / `local` / `lan` (minden hálózaton, nem ajánlott). Ha a Tailscale induláskor később jön fel, a szerver megvárja.64.0.0/10` címekről enged.
- Más hálózaton TLS-t is állíthatsz: `config set tls.cert /út/cert.pem`, `config set tls.key /út/key.pem` (önaláírt tanúsítványnál a másik oldalon `peers add ... --insecure`).
- A beállításfájl a kulcsokat tartalmazza: Linuxon `/etc/kheta-server/config.json` (0640, `kheta-server` csoport). Ezért a `key`, `peers`, `watch` parancsokat `sudo`-val kell futtatni (vagy vedd fel magad a `kheta-server` csoportba Linuxon).
- A Linux-szolgáltatás külön, jogosultság nélküli felhasználóval fut, megszorított systemd-beállításokkal.
- Megújuló tanúsítvány (1.4.6): a megújított TLS-tanúsítványt a futó szerver egy percen belül átveszi, újraindítás nem kell. A kitiltás és a riasztások ideje nem függ a rendszerórától.
- Hosszú üzem (1.4.1): a `server.log` 5 MB-nál forog (3 régi fájl marad); az ellenőrzés keménykorlátot kap még lassú névfeloldásnál is; ugyanarról a hibáról 10 percen belül legfeljebb 4 webhook-üzenet megy, a többi csak a naplóba; az `update` ellenőrző összeget kér (`--sha256` kézzel); a systemd-egység nulla jogosultsággal, memória- (300 MB) és szálkorláttal fut (`systemd-analyze security`: 3.3 OK).
- Megerősítés (1.4): a tétlen kapcsolatot 15 mp után lezárja; egyszerre legfeljebb 64 kapcsolat és címenként 8; a más gépektől kapott szövegeket a weboldalak kikódolják; az `expose lan` csak TLS-sel megy; az `update` ellenőrző összeg (SHA-256) nélküli fájlt nem telepít; fordított proxy mögött a valódi kliens címét (`X-Forwarded-For`) tiltja, nem a proxyét; a `config set share_details false` elrejti az API-ból a felhasználóneveket, a belépett felhasználókat és a nyitott portokat.

### Korlátok

- Lemezek (1.4.3): a systemd-szolgáltatás is látja az adatlemezeket, és riaszt rájuk; a valóban csak olvasható lemezképek kimaradnak. A külön partíción lévő `/home` a szolgáltatásból nem látszik (`ProtectHome=true`).
- Fogyasztás (1.4.3): a `/api/v1/status` `sensors.power` mezője wattban adja, amit a kernel mér. A processzor energiaszámlálóját (RAPL) alapból csak a root olvashatja, ezért a szolgáltatásnál ez hiányozhat.
- Linuxon a Docker-állapothoz a futtató felhasználónak el kell érnie a Docker-socketet.
- Fejlesztés alatt: valódi gépek közötti hosszú üzemet még nem teszteltem.

---

## 🇬🇧 English

**Kheta Server** is the server edition of Kheta Tool: a terminal, windowless program for **Debian and Arch** (Linux). One file (`kheta_server.py`); it needs only Python and `psutil`.

### Pictures

<p align="center">
  <img src="docs/screenshots/server-fleet.png" width="98%" alt="Browser view: every machine on one page">
  <img src="docs/screenshots/server-terminal.png" width="54%" alt="Terminal: live view">
  <img src="docs/screenshots/server-status.png" width="44%" alt="Status page: availability checks">
</p>

The machines in the pictures are invented.

### Features

- **Measuring:** CPU (per core, load), memory + swap, disks (usage, inodes, I/O), network (rates, connections, errors), temperatures and fans (Linux), NVIDIA GPU, top processes, listening ports, logged-in users.
- **Server features:** watched services (systemd), failed systemd units, Docker container status, pending package updates (apt / pacman), uptime.
- **Speed test:** download, upload, ping, jitter, packet loss, bufferbloat – on request or scheduled (`speedtest_every_hours`).
- **Alerts:** thresholds (CPU, RAM, swap, disk, temperature, load, a stopped service, an unhealthy container) that a value must exceed for a while; sent to the log and, if set, to a **webhook** (Discord / Slack / ntfy-compatible JSON).
- **Data log:** optional CSV, one file a day, configurable retention.
- **Long history (optional):** `config set history.enabled true` – one sample a minute (CPU, RAM, network, temperature), 14 days by default (`history.keep_days`, up to 90), at most ~200 MB in total. `kheta-server history --hours 24` or `/api/v1/history?hours=24`.
- **Availability checks:** `kheta-server checks add web https://example.com` / `checks add db 10.0.0.5:5432 --every 30`. Two failures in a row raise an alert (log and webhook). Targets can be set only from the command line, never through the API; redirects are not followed and the key is never sent.
- **Status page:** `http://machine:8765/status` – the checks and the latest outages; nothing shows without an API key (the page itself is an empty shell), behind the same network limit as the API.
- **API key and several machines in one view:** each machine serves a read-only HTTP API (`/api/v1/...`) protected by API keys. Link machines to each other (`peers add`) and see **all of them at once** from any machine: in the terminal (`watch`) or in a browser (`http://machine:8765/`, phone included).

**Just type `kheta-server`** – it prints this machine's graphs and state, then waits at a `kheta>` prompt. Every command works as a plain word there (`status` / `g` = show the graphs again, `fleet`, `watch`, `speedtest`, `peers`, `key`, `config`, `expose`, `service`, `help`, `exit`), no switching between programs.

### Quick start

| System | Install | Start |
|---|---|---|
| Debian / Ubuntu | `sudo apt install ./kheta-server_1.4.6_all.deb` | starts by itself (systemd) |
| Arch / Manjaro | `sudo pacman -U kheta-server-1.4.6-1-any.pkg.tar.zst` | `sudo systemctl enable --now kheta-server` |
| Anything, by hand | `python kheta_server.py init`, then `python kheta_server.py run` | runs in the foreground |

```
kheta-server update                           # look for a new version and install it (the program also announces it, checks GitHub every 3 hours)
kheta-server expose tailscale                 # reachable on the Tailscale address only (advised); local = nothing; lan = every network
kheta-server key show                         # the API key (sudo / administrator terminal)
kheta-server watch                            # live view: this machine + every linked machine
kheta-server status [--json]                  # one-off status
kheta-server peers add web2 10.0.0.12 ks_...  # link another machine with its address and ITS key
kheta-server peers                            # linked machines and whether they answer
kheta-server speedtest [--peer web2]          # speed test here or on the other machine
kheta-server key add grafana                  # another key, e.g. for another program (revocable on its own)
kheta-server key new main                     # replace a key that leaked
kheta-server config set services nginx,sshd   # watched services
kheta-server config set alerts.webhook https://...
kheta-server config set speedtest_every_hours 6
```

Keys in `watch`: `←` / `→` or `Tab` switch machine, `1`–`9` pick one, `s` speed test on the selected machine, `r` refresh, `q` quit. The running server notices changes to keys and settings by itself, no restart needed.

### Linking two machines

1. Install Kheta Server on both; `kheta-server key show` prints that machine's key.
2. On machine **A**: `kheta-server peers add machineB 10.0.0.12 <B's key>`. From then on A's view (terminal, browser, `/api/v1/fleet`) shows B too.
3. You can do the reverse as well, or add everyone to everyone.

### Security

- Every data endpoint needs an API key (`Authorization: Bearer <key>` or `X-API-Key`); keys are compared in constant time; 8 wrong tries lock an address out for 5 minutes (not the machine's own local address). The browser page keeps the key only in that tab's memory.
- The API is **read-only** (except starting a speed test). It runs no commands and serves no files.
- **Nothing is reachable from outside by default** (since 1.1): the program listens only on this machine (`127.0.0.1`). If **Tailscale** runs on the machine, the first set-up makes it listen on the Tailscale address (`100.x.x.x`) only – no port is open to the internet or the local network, and Tailscale encrypts the traffic, so no separate VPN fuss. Switch with `kheta-server expose tailscale` (advised) / `local` / `lan` (every network, not advised). If Tailscale comes up later at boot, the server waits for it.64.0.0/10` when Tailscale is used.
- On other networks you can also set up TLS: set `config set tls.cert /path/cert.pem` and `tls.key /path/key.pem` (for a self-signed certificate use `peers add ... --insecure` on the other side).
- The config file holds the keys: `/etc/kheta-server/config.json` on Linux (0640, group `kheta-server`). So run `key`, `peers`, `watch` with `sudo` (or add yourself to the `kheta-server` group on Linux).
- The Linux service runs as its own unprivileged user with hardened systemd settings.
- Renewed certificate (1.4.6): the running server takes over a renewed TLS certificate within a minute, no restart needed. Lock-outs and alert delays do not depend on the system clock.
- Long running (1.4.1): `server.log` rotates at 5 MB (3 old files kept); a check has a hard deadline even when name resolution hangs; at most 4 webhook messages about the same problem in 10 minutes (the rest go to the log only); `update` needs a checksum (`--sha256` by hand); the systemd unit runs with no capabilities and memory (300 MB) and task limits (`systemd-analyze security`: 3.3 OK).
- Hardening (1.4): idle connections are closed after 15 s; at most 64 connections at once and 8 per address; every text from other machines is escaped in the web pages; `expose lan` works only with TLS; `update` refuses a file without a SHA-256 checksum; behind a reverse proxy the real client address (`X-Forwarded-For`) is locked out, not the proxy; `config set share_details false` hides user names, logged-in users and open ports from the API.

### Limits

- Disks (1.4.3): the systemd service sees the data disks too and raises alerts for them; really read-only images are left out. A `/home` on its own partition is not visible to the service (`ProtectHome=true`).
- Power (1.4.3): `sensors.power` in `/api/v1/status` gives what the kernel measures, in watts. Only root may read the processor's energy counter (RAPL) by default, so it can be missing when running as the service.
- On Linux, Docker status needs the service user to reach the Docker socket.
- Work in progress: long-running use between real machines is not tested yet.
