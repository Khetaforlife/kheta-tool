"""1.4.6: set clock, returning sensors, renewed certificate, half-written keys, full thread table."""
import os
import shutil
import ssl
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kheta_server as ks  # noqa: E402

OPENSSL = shutil.which("openssl")


def config(d, **kw):
    cfg = ks.Config(os.path.join(d, "c.json"))
    cfg.data.update(kw)
    return cfg


def snap(temp=None):
    return {"cpu": {"percent": 1, "load": None, "cores": 1}, "memory": {"percent": 1, "swap_total": 0}, "disks": [], "gpus": [],
            "sensors": {"temps": [{"name": "x", "value": temp}] if temp else []}, "services": [], "failed_units": [], "checks": [], "docker": None}


class Fixes(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)
        p = mock.patch.object(ks, "log", lambda m: None); p.start(); self.addCleanup(p.stop)

    def test_returning_sensor_waits_again(self):
        cfg = config(self.t.name)
        cfg.data["alerts"].update(enabled=True, temp=90, for_seconds=60)
        a, now = ks.AlertEngine(cfg, None), [1000.0]
        with mock.patch.object(ks.time, "monotonic", lambda: now[0]):
            a.evaluate(snap(95)); now[0] += 10
            a.evaluate(snap()); now[0] += 3600
            a.evaluate(snap(95)); self.assertEqual(a.active_list(), [])
            now[0] += 61
            a.evaluate(snap(95)); self.assertEqual(len(a.active_list()), 1)
            a.evaluate(snap()); self.assertEqual((a.active_list(), a.since), ([], {}))

    def test_clock_set_back(self):
        cfg = config(self.t.name, peers=[])
        s = mock.Mock(); s.get.return_value = {}
        f, wall = ks.Fleet(cfg, s), [1e9]
        with mock.patch.object(ks.time, "time", lambda: wall[0]):
            f.all(); wall[0] -= 7200
            with mock.patch.object(ks.time, "monotonic", lambda v=time.monotonic() + 10: v):
                f.all()
        self.assertEqual(s.get.call_count, 2)
        t = ks.Throttle(limit=2, lock=0.2)
        t.failed("1.2.3.4"); t.failed("1.2.3.4"); self.assertTrue(t.blocked("1.2.3.4"))
        with mock.patch.object(ks.time, "time", lambda: 0):
            time.sleep(0.3); self.assertFalse(t.blocked("1.2.3.4"))

    def test_half_written_key(self):
        cfg = config(self.t.name, keys=[{"name": "bad"}, {"key": ""}, "x", {"name": "good", "key": "ks_1"}])
        self.assertEqual(ks.check_key(cfg, "ks_1"), "good")
        self.assertIsNone(ks.check_key(cfg, "None"))

    def test_place_is_free_again_when_no_thread_starts(self):
        srv = ks.LimitedServer(("127.0.0.1", 0), ks.Handler)
        self.addCleanup(srv.server_close)
        with mock.patch.object(threading.Thread, "start", side_effect=RuntimeError("can't start new thread")):
            with self.assertRaises(RuntimeError):
                srv.process_request(mock.Mock(), ("10.0.0.1", 1))
        self.assertEqual((srv._all, srv._ips), (0, {}))

    @unittest.skipUnless(OPENSSL, "no openssl")
    def test_renewed_certificate(self):
        crt, key = os.path.join(self.t.name, "c.pem"), os.path.join(self.t.name, "k.pem")

        def make(cn, age):
            subprocess.run([OPENSSL, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", key, "-out", crt, "-days", "2",
                            "-subj", f"/CN={cn}"], check=True, capture_output=True, env=dict(os.environ, MSYS_NO_PATHCONV="1"))
            for f in (crt, key):
                os.utime(f, (time.time() - age,) * 2)
        make("old", 100)
        app = ks.App(config(self.t.name, host="127.0.0.1", port=0, tls={"cert": crt, "key": key}))
        with mock.patch.object(app.sampler, "start"), mock.patch.object(app.sampler.checker, "start"), mock.patch.object(app, "background"):
            threading.Thread(target=app.serve, daemon=True).start()
            for _ in range(100):
                if app.httpd and app.tls:
                    break
                time.sleep(0.05)
            time.sleep(0.2)
            at = app.httpd.server_address
            first = ssl.get_server_certificate(at)
            app.renew_cert(); self.assertEqual(ssl.get_server_certificate(at), first)
            make("new", 0)
            with open(crt, "rb") as f:
                good = f.read()
            with open(crt, "wb") as f:
                f.write(b"half")
            app.renew_cert(); self.assertEqual(ssl.get_server_certificate(at), first)       # the old one stays in use
            with open(crt, "wb") as f:
                f.write(good)
            app.renew_cert(); self.assertNotEqual(ssl.get_server_certificate(at), first)
            app.httpd.shutdown(); app.httpd.server_close()


if __name__ == "__main__":
    unittest.main()
