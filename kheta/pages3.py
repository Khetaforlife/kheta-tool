"""Pages added in 2.2: WiFi / Bluetooth LED strips, PC case RGB, and combos reaching every device."""
from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QCheckBox, QComboBox, QFrame, QHBoxLayout, QLabel, QLineEdit, QSlider, QVBoxLayout

from . import plat, settings
from .app import PRESET_COLORS, Page, Swatch, card
from .devices import openrgb, pcrgb, strips
from .pages2 import _btn, _clear, _hint, hex_rgb


# --------------------------------------------------------------------------- combos -> every device
def combo_look(c):
    """(effect, colour) of a combo for devices that only know simple effects: static / breathing / rainbow / off."""
    m, k = c.get("mouse", {}), c.get("keyboard", {})
    mode = m.get("mode", "static")
    if mode == "off" or (k.get("brightness", 1) == 0 and mode == "off"):
        return "off", "#000000"
    if mode in ("static", "breathing"):
        return mode, m.get("color") or k.get("rgb", "#ffffff")
    return "rainbow", k.get("rgb", "#ffffff")


MODE_NAMES = {"static": ("static", "direct", "custom", "fixed"),
              "breathing": ("breathing", "pulse", "breath"),
              "rainbow": ("rainbow wave", "spectrum cycle", "rainbow", "color cycle", "colour cycle", "cycle", "wave"),
              "off": ("off",)}


def openrgb_mode_for(ctrl, effect):
    names = [m.name.lower() for m in ctrl.modes]
    for want in MODE_NAMES[effect]:
        for i, n in enumerate(names):
            if n == want or (len(want) > 4 and want in n):
                return i
    return None


def combo_targets(win):
    """Devices a combo also sets, besides the keyboard and the mouse: OpenRGB devices and LED strips with
    'Kombók is állítsák' on (default on)."""
    saved = win.cfg["openrgb"].get("devices", {})
    o = [c for c in win.rgb_shown if saved.get(win.rgb.key_of(c), {}).get("in_combos", True)]
    s = [x for x in win.cfg.get("strips", []) if x.get("in_combos", True)]
    return o, s


def apply_combo_everywhere(win, c):
    """Called by MainWindow.apply_combo: the combo's look on every OpenRGB device and LED strip that takes part."""
    effect, color = combo_look(c)
    o, s = combo_targets(win)
    for ctrl in o:
        idx = openrgb_mode_for(ctrl, effect)
        if idx is None and effect == "off":
            cfg = {"mode": openrgb_mode_for(ctrl, "static") or 0, "color": "#000000"}
        elif idx is None:
            cfg = {"mode": openrgb_mode_for(ctrl, "static") or 0, "color": color}
        else:
            cfg = {"mode": idx, "color": color}
        key = win.rgb.key_of(ctrl)
        old = win.cfg["openrgb"].setdefault("devices", {}).get(key, {})
        win.cfg["openrgb"]["devices"][key] = {**cfg, "in_combos": old.get("in_combos", True)}
        from .pages2 import apply_openrgb
        win.run(apply_openrgb, ctrl, cfg, coalesce=f"orgb:{key}")
    for x in s:
        x["on"] = effect != "off"
        if effect != "off":
            x["color"] = color
        x["effect"] = "rainbow" if effect == "rainbow" else "static"
        win.run(apply_strip, x, coalesce=f"strip:{x['dev']['address']}")
    settings.save(win.cfg)
    win.strips.render()
    return len(o) + len(s)


def apply_strip(x):
    strips.set_state(x["dev"], hex_rgb(x.get("color", "#ffffff")), x.get("brightness", 100), x.get("on", True),
                     x.get("effect", "static"))


# --------------------------------------------------------------------------- LED strips page
class StripCard(QFrame):
    def __init__(self, page, x):
        super().__init__()
        self.page, self.x = page, x
        self.setObjectName("card")
        lay = QVBoxLayout(self); lay.setContentsMargins(20, 16, 20, 18); lay.setSpacing(10)
        d = strips.Strip(**x["dev"])
        head = QHBoxLayout()
        t = QLabel(d.name); t.setStyleSheet("font-size:15px; font-weight:700;"); head.addWidget(t)
        sub = QLabel(f"{d.kind} · {strips.PROTOCOLS.get(d.proto, d.proto)} · {d.address}"); sub.setObjectName("hint")
        head.addWidget(sub); head.addStretch(1)
        self.on = QCheckBox("Bekapcsolva"); self.on.setChecked(x.get("on", True)); head.addWidget(self.on)
        lay.addLayout(head)

        row = QHBoxLayout(); row.addWidget(QLabel("Szín"))
        self.color = Swatch(x.get("color", "#8b5cff"), 30); row.addWidget(self.color)
        for c in PRESET_COLORS:
            s = Swatch(c, 24, pickable=False); s.clicked.connect(lambda _=False, c=c: self._pick(c)); row.addWidget(s)
        row.addSpacing(16); row.addWidget(QLabel("Fényerő"))
        self.bri = QSlider(Qt.Horizontal); self.bri.setRange(1, 100); self.bri.setValue(x.get("brightness", 100))
        row.addWidget(self.bri, 1)
        self.effect = QComboBox(); self.effect.addItem("Állandó szín", "static"); self.effect.addItem("Szivárvány", "rainbow")
        self.effect.setCurrentIndex(1 if x.get("effect") == "rainbow" else 0)
        if d.proto not in ("wled", "magichome"):
            self.effect.setEnabled(False); self.effect.setToolTip("Ennél a típusnál csak állandó szín állítható.")
        row.addWidget(self.effect)
        lay.addLayout(row)

        b = QHBoxLayout()
        self.combo = QCheckBox("A kombók és a Szinkron is állítsák"); self.combo.setChecked(x.get("in_combos", True))
        self.combo.toggled.connect(self._combo); b.addWidget(self.combo); b.addStretch(1)
        b.addWidget(_btn("Eltávolítás", fn=lambda: page.remove(x)))
        b.addWidget(_btn("Alkalmaz", "primary", self.apply)); lay.addLayout(b)
        self.color.changed.connect(lambda *_: self.apply())

    def _pick(self, c):
        self.color.set_color(c); self.apply()

    def _combo(self, on):
        self.x["in_combos"] = on; settings.save(self.page.win.cfg)

    def apply(self):
        self.x.update(on=self.on.isChecked(), color=self.color.color, brightness=self.bri.value(),
                      effect=self.effect.currentData())
        settings.save(self.page.win.cfg)
        self.page.win.run(apply_strip, self.x, coalesce=f"strip:{self.x['dev']['address']}",
                          ok=f"„{self.x['dev']['name']}” beállítva.")


class StripPage(Page):
    def __init__(self, win):
        super().__init__(win, "strip", "LED-szalagok", "WiFi-s és Bluetooth-os szalagok, lámpák – telefonos app nélkül")
        self.found, self.other = [], []
        c, l = card("Keresés")
        l.addWidget(_hint("A Kheta Tool a helyi hálózaton és Bluetooth-on keresi a szalagokat, nem kell hozzá fiók. "
                          "Ismeri: WLED, Magic Home / Zengge, Govee (az appban kapcsold be a „LAN Control”-t), Yeelight "
                          "(„LAN vezérlés”), ELK-BLEDOM / duoCo / Lotus Lantern és Triones / Happy Lighting Bluetooth-os "
                          "szalagok. Bluetooth-nál a telefonos app ne legyen épp csatlakozva a szalaghoz."))
        r = QHBoxLayout()
        self.wifi_btn = _btn("WiFi-s szalagok keresése", "primary", self.scan_wifi); r.addWidget(self.wifi_btn)
        self.ble_btn = _btn("Bluetooth-os szalagok keresése", "primary", self.scan_ble); r.addWidget(self.ble_btn)
        if not strips.ble_available():
            self.ble_btn.setEnabled(False); self.ble_btn.setToolTip("A Bluetooth-modul hiányzik ebből a változatból.")
        r.addStretch(1); l.addLayout(r)
        self.results = QVBoxLayout(); self.results.setSpacing(6); l.addLayout(self.results)
        self.outer.addWidget(c)

        ca, la = card("Minden közeli eszköz (szűrés nélkül)")
        la.addWidget(_hint("A fenti keresés csak a felismert szalagokat mutatja. Itt minden Bluetooth-eszköz és minden "
                           "eszköz látszik a WiFi-hálózaton (a tévék, telefonok is) – ha a szalagod olyan telefonos appot "
                           "kér, amit nem ismerünk, itt kiválaszthatod, és kipróbálhatod vele a vezérlést."))
        ra = QHBoxLayout()
        self.allb_btn = _btn("Minden Bluetooth", fn=self.scan_all_ble); ra.addWidget(self.allb_btn)
        self.allw_btn = _btn("Minden WiFi-eszköz", fn=self.scan_all_lan); ra.addWidget(self.allw_btn)
        if not strips.ble_available():
            self.allb_btn.setEnabled(False)
        ra.addWidget(QLabel("Hozzáadás ezzel:"))
        self.all_proto = QComboBox(); self.all_proto.addItem("Automatikus felismerés", None)
        for k, v in strips.PROTOCOLS.items():
            self.all_proto.addItem(v, k)
        ra.addWidget(self.all_proto); ra.addStretch(1); la.addLayout(ra)
        self.all_results = QVBoxLayout(); self.all_results.setSpacing(4); la.addLayout(self.all_results)
        self.outer.addWidget(ca)

        c2, l2 = card("Kézi hozzáadás")
        l2.addWidget(_hint("Ha a keresés nem találja (pl. másik hálózatrészen van), add meg a címét: WiFi-nél az IP-címét "
                           "(a routerben vagy az appban látod), Bluetooth-nál a címét (pl. BE:58:00:12:34:56)."))
        r2 = QHBoxLayout()
        self.m_name = QLineEdit(); self.m_name.setPlaceholderText("Név (pl. Asztal alatti szalag)")
        self.m_proto = QComboBox()
        for k, v in strips.PROTOCOLS.items():
            self.m_proto.addItem(v, k)
        self.m_addr = QLineEdit(); self.m_addr.setPlaceholderText("IP-cím vagy Bluetooth-cím"); self.m_addr.setFixedWidth(210)
        r2.addWidget(self.m_name, 1); r2.addWidget(self.m_proto); r2.addWidget(self.m_addr)
        r2.addWidget(_btn("Hozzáadás", "primary", self._manual)); l2.addLayout(r2)
        self.outer.addWidget(c2)

        self.list = QVBoxLayout(); self.list.setSpacing(16); self.outer.addLayout(self.list)
        self.outer.addStretch(1)
        self.render()

    # -- scanning
    def scan_wifi(self):
        self.wifi_btn.setEnabled(False); self.wifi_btn.setText("Keresés…")

        def done(found):
            self.wifi_btn.setEnabled(True); self.wifi_btn.setText("WiFi-s szalagok keresése")
            self.found = [f for f in self.found if f.kind != "WiFi"] + found
            self._show_results("WiFi", found)
        self.win.run(strips.discover_wifi, done=done)

    def scan_ble(self):
        self.ble_btn.setEnabled(False); self.ble_btn.setText("Keresés… (6 mp)")

        def done(res):
            self.ble_btn.setEnabled(True); self.ble_btn.setText("Bluetooth-os szalagok keresése")
            found, self.other = res
            self.found = [f for f in self.found if f.kind != "Bluetooth"] + found
            self._show_results("Bluetooth", found)
            if self.other:
                self._show_all(found + self.other, "Bluetooth")
        self.win.run(strips.discover_ble, done=done)
        self.win.status("Bluetooth-keresés…")

    def scan_all_ble(self):
        self.allb_btn.setEnabled(False); self.allb_btn.setText("Keresés… (8 mp)")

        def done(res):
            self.allb_btn.setEnabled(True); self.allb_btn.setText("Minden Bluetooth")
            found, self.other = res
            self._show_all(found + self.other, "Bluetooth")
        self.win.run(strips.discover_ble, 8.0, done=done)

    def scan_all_lan(self):
        self.allw_btn.setEnabled(False); self.allw_btn.setText("Keresés…")

        def done(res):
            self.allw_btn.setEnabled(True); self.allw_btn.setText("Minden WiFi-eszköz")
            self._show_all(res, "WiFi")
        self.win.run(strips.discover_lan, done=done)

    def _show_all(self, devs, kind):
        _clear(self.all_results)
        if not devs:
            self.all_results.addWidget(_hint(f"Nem találtam {kind}-eszközt. " + (
                "Be van kapcsolva a Bluetooth?" if kind == "Bluetooth" else "Csatlakozik a gép a hálózathoz?")))
            return
        self.all_results.addWidget(_hint(f"{len(devs)} {kind}-eszköz található:"))
        for d in devs[:80]:
            r = QHBoxLayout()
            tag = f"  <span style='color:#3dd6ff'>LED-szalag: {strips.PROTOCOLS.get(d.proto, '')}</span>" if d.proto else ""
            lab = QLabel(f"<b>{d.name}</b>  <span style='color:#8f8aa8'>{d.address} · {d.info}</span>{tag}")
            r.addWidget(lab, 1)
            r.addWidget(_btn("Hozzáadás", "primary" if d.proto else "ghost", lambda d=d: self._add_any(d)))
            self.all_results.addLayout(r)

    def _add_any(self, d):
        """Adds a device from the full list: with the chosen protocol, or guesses it (automatic)."""
        proto = d.proto or self.all_proto.currentData()
        if proto:
            self.add(strips.Strip(proto, d.address, d.name)); return
        self.win.status(f"„{d.name}” vezérlésének felismerése…")
        wifi = d.kind == "WiFi"

        def done(res):
            p, note = (res, "") if wifi else res
            if p:
                self.add(strips.Strip(p, d.address, d.name))
            else:
                self.win.status(note or "Nem ismerem fel a vezérlését – válassz protokollt a „Hozzáadás ezzel” listában.",
                                error=True)
        self.win.run(strips.probe_wifi if wifi else strips.probe_ble, d.address, done=done)

    def _show_results(self, kind, found):
        _clear(self.results)
        known = {x["dev"]["address"] for x in self.win.cfg.get("strips", [])}
        new = [f for f in self.found if f.address not in known]
        if not self.found:
            self.results.addWidget(_hint(f"Nem találtam {kind}-os szalagot. Be van kapcsolva, és ugyanazon a hálózaton / "
                                         "közelben van? Ha a típusát nem ismeri a Kheta Tool, add hozzá kézzel."))
        for f in new:
            self.results.addLayout(self._row(f))
        if self.found and not new:
            self.results.addWidget(_hint("A talált szalagok már mind hozzá vannak adva."))
        if self.other and kind == "Bluetooth":
            self.results.addWidget(_hint(f"Mellette még {len(self.other)} másik Bluetooth-eszköz van a közelben – "
                                         "azokat lent, a „Minden közeli eszköz” kártyán látod, és kézzel is hozzáadhatod."))
        n = len(new)
        self.win.status(f"{n} új szalag található – kattints a „Csatlakozás”-ra." if n else f"{kind}-keresés kész.")

    def _row(self, f):
        r = QHBoxLayout()
        lab = QLabel(f"<b>{f.name}</b>  <span style='color:#8f8aa8'>{f.kind} · {strips.PROTOCOLS[f.proto]} · {f.address}</span>")
        r.addWidget(lab, 1); r.addWidget(_btn("Csatlakozás", "primary", lambda f=f: self.add(f)))
        return r

    def _manual(self):
        addr, name = self.m_addr.text().strip(), self.m_name.text().strip()
        if not addr:
            self.win.status("Add meg a szalag címét.", error=True); return
        proto = self.m_proto.currentData()
        self.add(strips.Strip(proto, addr, name or strips.PROTOCOLS[proto].split(" (")[0]))
        self.m_addr.clear(); self.m_name.clear()

    # -- saved strips
    def add(self, d):
        """Adds the strip and connects to it right away: it lights up in the accent colour when it worked."""
        lst = self.win.cfg.setdefault("strips", [])
        lst[:] = [x for x in lst if x["dev"]["address"] != d.address]
        x = {"dev": d.to_dict(), "color": "#8b5cff", "brightness": 100, "on": True, "in_combos": True, "effect": "static"}
        lst.append(x); settings.save(self.win.cfg)
        self.render()
        if self.found:
            self._show_results(d.kind, [])
        self.win.status(f"Csatlakozás: {d.name}…")
        self.win.run(apply_strip, x, ok=f"„{d.name}” csatlakoztatva – lilán kell világítania.")

    def remove(self, x):
        self.win.cfg["strips"].remove(x); settings.save(self.win.cfg); self.render()

    def render(self):
        _clear(self.list)
        lst = self.win.cfg.get("strips", [])
        for x in lst:
            self.list.addWidget(StripCard(self, x))
        self.set_present("full" if lst else None)

    def apply_saved(self):
        for x in self.win.cfg.get("strips", []):
            self.win.run(apply_strip, x, coalesce=f"strip:{x['dev']['address']}")


# --------------------------------------------------------------------------- PC case RGB (on the RGB page)
class CaseCard(QFrame):
    """What lights this PC's case: motherboard, RGB programs/drivers found, PawnIO, OpenRGB as administrator."""

    def __init__(self, win):
        super().__init__()
        self.win = win
        self.setObjectName("card")
        self.lay = QVBoxLayout(self); self.lay.setContentsMargins(20, 16, 20, 18); self.lay.setSpacing(10)
        t = QLabel("GÉPHÁZ RGB (ALAPLAP, VENTILÁTOROK, MEMÓRIA, VIDEÓKÁRTYA)"); t.setObjectName("cardTitle")
        self.lay.addWidget(t)
        self.body = QVBoxLayout(); self.body.setSpacing(8); self.lay.addLayout(self.body)
        self.body.addWidget(_hint("Felismerés…"))
        from PySide6.QtCore import QTimer
        QTimer.singleShot(300, self.scan)  # after the main window is complete

    def scan(self):
        self.win.run(pcrgb.summary, done=self.show_summary)

    def show_summary(self, s):
        _clear(self.body)
        if s["board"]:
            rgb = f" – gyártói fényrendszer: {s['board_rgb']}" if s["board_rgb"] else ""
            self.body.addWidget(QLabel(f"<b>Alaplap:</b> {s['board']}{rgb}"))
        sw = s["software"]
        if sw:
            for name, running, _inst in sw:
                st = "<span style='color:#ffd36b'>fut</span>" if running else "telepítve"
                self.body.addWidget(QLabel(f"<b>Felismert RGB-program:</b> {name} ({st})"))
            if any(r for _n, r, _i in sw):
                self.body.addWidget(_hint("A futó gyári RGB-programok átállíthatják a színeket, amit a Kheta Tool beállít. "
                                          "Ha a Kheta Toollal vezérled a gépházat, zárd be őket (vagy kapcsold ki bennük a "
                                          "világítás vezérlését)."))
        else:
            self.body.addWidget(_hint("Gyári RGB-programot (Armoury Crate, MSI Center, RGB Fusion, iCUE, NZXT CAM…) nem találtam."))
        if plat.IS_LINUX:
            ok = "<span style='color:#5ff0a8'>elérhető</span>" if s["pawnio"] else "<span style='color:#ff7b93'>nem elérhető</span>"
            self.body.addWidget(QLabel(f"<b>I²C busz</b> (alaplap / memória fényéhez): {ok}"))
            self.body.addWidget(_hint("A ventilátor-, szalag- és videókártya-vezérlőket az OpenRGB magától látja – fent, az "
                                      "eszközlistában jelennek meg. Az alaplapon és a memórián lévő fényhez a Linux i2c-dev "
                                      "modulja és az openrgb udev-szabályai kellenek (a Kheta Tool csomag ezeket "
                                      "beállítja; utána jelentkezz ki és be, majd nyomj Újrafelismerést)."))
            r = QHBoxLayout(); r.addWidget(_btn("⟳  Újrafelismerés", fn=self.scan)); r.addStretch(1)
            self.admin_btn = _btn("", "primary", lambda: None); self.admin_btn.hide()
            self.body.addLayout(r)
            return
        pw = "<span style='color:#5ff0a8'>telepítve</span>" if s["pawnio"] else "<span style='color:#ff7b93'>nincs telepítve</span>"
        self.body.addWidget(QLabel(f"<b>PawnIO driver</b> (alaplap / memória fényéhez): {pw}"))
        self.body.addWidget(_hint("A ventilátor-, szalag- és videókártya-vezérlőket (Corsair, NZXT, Lian Li, Thermaltake, "
                                  "ASUS/MSI/Gigabyte USB-s vezérlők) az OpenRGB magától látja – fent, az eszközlistában "
                                  "jelennek meg. Az alaplapon és a memórián lévő fényhez az OpenRGB-nek rendszergazdaként "
                                  "kell futnia, és kell hozzá a PawnIO driver."))
        r = QHBoxLayout()
        if not s["pawnio"]:
            r.addWidget(_btn("PawnIO driver oldalának megnyitása",
                             fn=lambda: QDesktopServices.openUrl(QUrl(pcrgb.PAWNIO_PAGE))))
        self.admin_btn = _btn("OpenRGB indítása rendszergazdaként", "primary", self.start_admin)
        self.admin_btn.setEnabled(not openrgb.admin)
        if openrgb.admin:
            self.admin_btn.setText("Rendszergazdaként fut ✓")
        r.addWidget(self.admin_btn); r.addWidget(_btn("⟳  Újrafelismerés", fn=self.scan)); r.addStretch(1)
        self.body.addLayout(r)

    def start_admin(self):
        self.admin_btn.setEnabled(False); self.admin_btn.setText("Indítás… (Windows-jóváhagyás)")

        def done(ok):
            self.admin_btn.setText("Rendszergazdaként fut ✓" if ok else "OpenRGB indítása rendszergazdaként")
            self.admin_btn.setEnabled(not ok)
            self.win.rgb._update_state()
            if ok:
                from PySide6.QtCore import QTimer
                QTimer.singleShot(2500, self.win.rgb.refresh)
        def job():
            if not openrgb.installed():
                raise RuntimeError("Az OpenRGB nincs telepítve: futtasd újra a telepítőt.")
            return openrgb.start_admin()
        self.win.run(job, done=done, ok="OpenRGB rendszergazdaként fut – a gépház eszközei beolvasva.")
