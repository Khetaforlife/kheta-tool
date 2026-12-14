# Kheta Server

**Fejlesztő / Developer:** [Khetaforlife](https://github.com/Khetaforlife) · MIT

## 🇭🇺 Magyar

A **Kheta Server** a Kheta Tool szerver-kiadása: terminálos, ablak nélküli program **Debianra, Archra és Windows 11-re** (Windows Serverre is). Egyetlen fájl (`kheta_server.py`), csak a Python és a `psutil` kell hozzá.

### Mit tud?

- **Mérés:** processzor (magonként, load), memória + swap, lemezek (foglaltság, inode, I/O), hálózat (sebesség, kapcsolatok, hibák), hőmérsékletek és ventilátorok (Linuxon), NVIDIA videókártya, legnagyobb folyamatok, nyitott portok, belépett felhasználók.
- **Szerver-funkciók:** figyelt szolgáltatások (systemd / Windows-szolgáltatás), hibás systemd egységek, Docker-konténerek állapota, várakozó csomagfrissítések (apt / pacman), üzemidő.
- **Speedtest:** letöltés, feltöltés, ping, jitter, csomagvesztés, bufferbloat – kérésre vagy ütemezve (`speedtest_every_hours`).
- **Riasztás:** küszöbök (CPU, RAM, swap, lemez, hőmérséklet, load, leállt szolgáltatás, hibás konténer), amit egy érték egy ideig túllép; naplóba és – ha megadod – **webhookra** (Discord / Slack / ntfy-kompatibilis JSON) megy.
- **Adatnapló:** opcionális CSV, napi fájlokban, beállítható megőrzéssel.
- **API-kulcs és több gép egy nézetben:** minden gép egy csak-olvasható HTTP API-t ad (`/api/v1/...`), API-kulccsal védve. A gépeket egymáshoz kapcsolhatod (`peers add`), és bármelyik gépen megnézheted **az összeset egyben**: terminálban (`watch`) vagy böngészőben (a gép címe, `http://gép:8765/`, telefonról is).

**Csak írd be: `kheta-server`** – kiírja a gép grafikonjait és állapotát, utána egy `kheta>` parancssor vár. Itt minden parancs szóként megy (`status` / `g` = grafikonok újra, `fleet`, `watch`, `speedtest`, `peers`, `key`, `config`, `expose`, `service`, `help`, `exit`), nem kell közben programot váltani.

### Gyors indulás

| Rendszer | Telepítés | Indítás |
|---|---|---|
| Debian / Ubuntu | `sudo apt install ./kheta-server_1.2.0_all.deb` | magától elindul (systemd) |
| Arch / Manjaro | `sudo pacman -U kheta-server-1.2.0-1-any.pkg.tar.zst` | `sudo systemctl enable --now kheta-server` |
| Windows 11 / Server | `Kheta Server Setup 1.3.0.exe` (rendszergazdaként) | a telepítő feladatként beállítja |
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
3. Fordítva is megteheted, vagy hozzáadhatsz mindenkit mindenkihez. Nem kell, hogy mindkét gép szerver legyen: egy asztali Windows is futtathatja ugyanezt a programot (a Kheta Tool mellett), és úgy ő is bekapcsolódik.

### Biztonság

- Minden adat-végpont API-kulcsot kér (`Authorization: Bearer <kulcs>` vagy `X-API-Key`); a kulcs összehasonlítása időzítés-biztos, 8 hibás próba után 5 percre tiltja a címet (a gép saját, helyi címét nem). A böngészős oldal a kulcsot csak az adott lap memóriájában tartja.
- Az API **csak olvas** (kivéve a speedtest indítását). Nem fut le rajta parancs, nem lehet fájlt kérni.
- **Alapból semmi nem érhető el kívülről** (1.1-től): a program csak ezen a gépen (`127.0.0.1`) figyel. Ha a gépen fut a **Tailscale**, az első beállításkor magától csak a Tailscale-címen (`100.x.x.x`) figyel – így nincs nyitott port sem az interneten, sem a helyi hálózaton, és a forgalmat a Tailscale titkosítja, nem kell külön VPN-bajlódás. Váltás: `kheta-server expose tailscale` (ajánlott) / `local` / `lan` (minden hálózaton, nem ajánlott). Ha a Tailscale induláskor később jön fel, a szerver megvárja. Windowson a tűzfalszabály Tailscale esetén csak a `100.64.0.0/10` címekről enged.
- Más hálózaton TLS-t is állíthatsz: `config set tls.cert /út/cert.pem`, `config set tls.key /út/key.pem` (önaláírt tanúsítványnál a másik oldalon `peers add ... --insecure`).
- A beállításfájl a kulcsokat tartalmazza: Linuxon `/etc/kheta-server/config.json` (0640, `kheta-server` csoport), Windowson `C:\ProgramData\Kheta Server` (csak rendszergazda). Ezért a `key`, `peers`, `watch` parancsokat `sudo`-val / rendszergazdai terminálból kell futtatni (vagy vedd fel magad a `kheta-server` csoportba Linuxon).
- A Linux-szolgáltatás külön, jogosultság nélküli felhasználóval fut, megszorított systemd-beállításokkal.

### Korlátok

- Windowson hőmérséklet / ventilátor nincs (ehhez külön szenzor-kiolvasó kellene); a csomagfrissítés-ellenőrzés csak Linuxon van.
- Linuxon a Docker-állapothoz a futtató felhasználónak el kell érnie a Docker-socketet.
- Fejlesztés alatt: valódi gépek közötti hosszú üzemet még nem teszteltem.

---

## 🇬🇧 English

**Kheta Server** is the server edition of Kheta Tool: a terminal, windowless program for **Debian, Arch and Windows 11** (Windows Server too). One file (`kheta_server.py`); it needs only Python and `psutil`.

### Features

- **Measuring:** CPU (per core, load), memory + swap, disks (usage, inodes, I/O), network (rates, connections, errors), temperatures and fans (Linux), NVIDIA GPU, top processes, listening ports, logged-in users.
- **Server features:** watched services (systemd / Windows services), failed systemd units, Docker container status, pending package updates (apt / pacman), uptime.
- **Speed test:** download, upload, ping, jitter, packet loss, bufferbloat – on request or scheduled (`speedtest_every_hours`).
- **Alerts:** thresholds (CPU, RAM, swap, disk, temperature, load, a stopped service, an unhealthy container) that a value must exceed for a while; sent to the log and, if set, to a **webhook** (Discord / Slack / ntfy-compatible JSON).
- **Data log:** optional CSV, one file a day, configurable retention.
- **API key and several machines in one view:** each machine serves a read-only HTTP API (`/api/v1/...`) protected by API keys. Link machines to each other (`peers add`) and see **all of them at once** from any machine: in the terminal (`watch`) or in a browser (`http://machine:8765/`, phone included).

**Just type `kheta-server`** – it prints this machine's graphs and state, then waits at a `kheta>` prompt. Every command works as a plain word there (`status` / `g` = show the graphs again, `fleet`, `watch`, `speedtest`, `peers`, `key`, `config`, `expose`, `service`, `help`, `exit`), no switching between programs.

### Quick start

| System | Install | Start |
|---|---|---|
| Debian / Ubuntu | `sudo apt install ./kheta-server_1.2.0_all.deb` | starts by itself (systemd) |
| Arch / Manjaro | `sudo pacman -U kheta-server-1.2.0-1-any.pkg.tar.zst` | `sudo systemctl enable --now kheta-server` |
| Windows 11 / Server | `Kheta Server Setup 1.3.0.exe` (as administrator) | the installer sets up a scheduled task |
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
3. You can do the reverse as well, or add everyone to everyone. Both machines need not be servers: a Windows desktop can run the same program (next to Kheta Tool) and join in.

### Security

- Every data endpoint needs an API key (`Authorization: Bearer <key>` or `X-API-Key`); keys are compared in constant time; 8 wrong tries lock an address out for 5 minutes (not the machine's own local address). The browser page keeps the key only in that tab's memory.
- The API is **read-only** (except starting a speed test). It runs no commands and serves no files.
- **Nothing is reachable from outside by default** (since 1.1): the program listens only on this machine (`127.0.0.1`). If **Tailscale** runs on the machine, the first set-up makes it listen on the Tailscale address (`100.x.x.x`) only – no port is open to the internet or the local network, and Tailscale encrypts the traffic, so no separate VPN fuss. Switch with `kheta-server expose tailscale` (advised) / `local` / `lan` (every network, not advised). If Tailscale comes up later at boot, the server waits for it. On Windows the firewall rule allows only `100.64.0.0/10` when Tailscale is used.
- On other networks you can also set up TLS: set `config set tls.cert /path/cert.pem` and `tls.key /path/key.pem` (for a self-signed certificate use `peers add ... --insecure` on the other side).
- The config file holds the keys: `/etc/kheta-server/config.json` on Linux (0640, group `kheta-server`), `C:\ProgramData\Kheta Server` on Windows (administrators only). So run `key`, `peers`, `watch` with `sudo` / from an administrator terminal (or add yourself to the `kheta-server` group on Linux).
- The Linux service runs as its own unprivileged user with hardened systemd settings.

### Limits

- No temperatures / fans on Windows (that would need a separate sensor reader); the package-update check is Linux only.
- On Linux, Docker status needs the service user to reach the Docker socket.
- Work in progress: long-running use between real machines is not tested yet.
