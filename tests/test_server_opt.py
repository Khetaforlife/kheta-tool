"""1.4.5: hanging checks, stopped services, clock jumps, duplicate sensor names, double counted traffic."""
import collections
import os
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kheta_server as ks  # noqa: E402


def config(d, **kw):
    cfg = ks.Config(os.path.join(d, "c.json"))
    cfg.data.update(kw)
    return cfg


class Fixes(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.addCleanup(self.t.cleanup)

    def test_hanging_check_runs_again_after_it_returns(self):
        go = threading.Event()
        r = ks.CheckRunner(config(self.t.name))
        c = {"name": "a", "type": "tcp", "target": "x:1", "timeout": 1}

        def hang(_c):
            go.wait(10)
            return {"ok": True, "ms": 1, "status": None, "error": ""}
        with mock.patch.object(ks, "run_check", hang), mock.patch.object(ks, "_check_timeout", lambda c: -2.8):
            r._probe(c)
            self.assertIn("a", r.stuck)
            go.set()
            for _ in range(100):
                if not r.stuck:
                    break
                time.sleep(0.02)
        self.assertFalse(r.stuck)

    def test_mistyped_check_values(self):
        self.assertEqual(ks._check_timeout({"timeout": "sok"}), 5.0)
        self.assertEqual(ks._check_every({"every": "sok"}), 60)

    def test_stopped_service_shows_its_state(self):
        res = mock.Mock(stdout="active\ninactive\nfailed\n", returncode=3)
        with mock.patch.object(ks.subprocess, "run", return_value=res) as run:
            out = ks._services(["a", "b", "c"])
        self.assertEqual([x["state"] for x in out], ["active", "inactive", "failed"])
        self.assertEqual([x["ok"] for x in out], [True, False, False])
        self.assertEqual(run.call_count, 1)

    def test_cache_survives_clock_set_back(self):
        s = ks.Sampler(config(self.t.name))
        n = []
        real = time.monotonic()
        with mock.patch.object(ks.time, "time", lambda: 1.0), mock.patch.object(ks.time, "monotonic", lambda: 5.0):
            s.cached("k", 3600, lambda: n.append(1))           # just booted: the first call must still measure
        with mock.patch.object(ks.time, "monotonic", lambda: real + 4000):
            s.cached("k", 3600, lambda: n.append(1))
        self.assertEqual(len(n), 2)

    def test_same_named_sensors_do_not_hide_the_hot_one(self):
        e = ks.AlertEngine(config(self.t.name), None)
        e.cfg.data["alerts"].update(for_seconds=0, webhook="")
        with mock.patch.object(ks, "log"), mock.patch.object(e, "checks", lambda s: iter([
                ("temp:d", "d", 90, 85, "°C"), ("temp:d", "d", 40, 85, "°C")])):
            e.evaluate({}); e.evaluate({})
        self.assertEqual([a["value"] for a in e.active_list()], [90])
        self.assertEqual(len(e.recent()), 1)

    def test_bridge_traffic_counted_once(self):
        N = collections.namedtuple("N", "bytes_recv bytes_sent errin errout dropin dropout")
        nics = {"lo": N(9, 9, 0, 0, 0, 0), "eth0": N(100, 50, 1, 0, 0, 0), "docker0": N(100, 50, 0, 0, 0, 0)}
        s = ks.Sampler(config(self.t.name))
        with mock.patch.object(ks.psutil, "net_io_counters", lambda pernic=False: nics), \
                mock.patch.object(ks.os.path, "exists", lambda p: p == "/sys/class/net/eth0/device"):
            out = s.network(1.0)
        self.assertEqual((out["rx_total"], out["tx_total"], out["errors"]), (100, 50, 1))

    def test_top_processes(self):
        p = ks._top_processes(3)
        self.assertLessEqual(len(p["cpu"]), 3)
        self.assertGreater(p["count"], 0)
        self.assertFalse(any("_p" in r for r in p["cpu"] + p["mem"]))

    def test_half_hour_speedtest(self):
        cfg = config(self.t.name)
        a = mock.Mock(action="set", value="0.5"); a.name = "speedtest_every_hours"
        self.assertEqual(ks.cmd_config(cfg, a), 0)
        self.assertEqual(cfg["speedtest_every_hours"], 0.5)


if __name__ == "__main__":
    unittest.main()
