"""Settings, API and lock-out behaviour of kheta_server.py."""
import http.client
import json
import os
import sys
import tempfile
import threading
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kheta_server as ks  # noqa: E402


class BrokenConfig(unittest.TestCase):
    def test_never_overwritten_and_last_good_kept(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "config.json")
            cfg = ks.Config(path)
            ks.add_key(cfg, "main")
            with open(path, "w", encoding="utf-8") as f:
                f.write('{"keys": [ oops')
            os.utime(path, (1, 1))
            cfg.fresh()
            self.assertTrue(cfg.broken)
            self.assertEqual(cfg["keys"][0]["name"], "main")
            fresh = ks.Config(path)
            self.assertRaises(ks.ConfigError, ks.add_key, fresh, "x")
            with open(path, encoding="utf-8") as f:
                self.assertIn("oops", f.read())


class Api(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.app = ks.App(ks.Config(os.path.join(self.d.name, "c.json")))
        self.key = ks.add_key(self.app.cfg, "main")["key"]
        self.srv = ks.LimitedServer(("127.0.0.1", 0), ks.Handler)
        self.srv.app = self.app
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown(); self.srv.server_close(); self.d.cleanup()

    def conn(self):
        return http.client.HTTPConnection("127.0.0.1", self.srv.server_port, timeout=5)

    def test_refused_post_keeps_connection_usable(self):
        c = self.conn()
        c.request("POST", "/api/v1/speedtest", body=b"x" * 100, headers={"Authorization": "Bearer no"})
        r = c.getresponse(); r.read(); self.assertEqual(r.status, 401)
        c.request("GET", "/healthz")
        r = c.getresponse(); self.assertEqual((r.status, json.loads(r.read())), (200, {"ok": True}))

    def test_bad_content_length(self):
        c = self.conn()
        c.putrequest("POST", "/api/v1/nothing"); c.putheader("Content-Length", "-1")
        c.putheader("Authorization", "Bearer " + self.key); c.endheaders()
        self.assertEqual(c.getresponse().status, 404)

    def test_spoofed_forwarded_for_is_locked_out(self):
        codes = []
        for _ in range(10):
            c = self.conn()
            c.request("GET", "/api/v1/hello", headers={"Authorization": "Bearer no", "X-Forwarded-For": "127.0.0.1, 10.9.9.9"})
            codes.append(c.getresponse().status)
        self.assertEqual(codes[-1], 429)


if __name__ == "__main__":
    unittest.main()
