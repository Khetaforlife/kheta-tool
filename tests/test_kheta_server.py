"""Disk list and power sensors of kheta_server.py.  Run: python -m unittest discover -s tests   (needs psutil)"""
import os
import sys
import tempfile
import unittest
from types import SimpleNamespace as NS
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import kheta_server as ks  # noqa: E402

# what the service sees under ProtectSystem=strict, PrivateTmp=true and ProtectHome=true
SANDBOXED = r"""
60 59 8:2 / / ro,relatime shared:1 - ext4 /dev/sda2 rw,errors=remount-ro
61 60 8:17 / /mnt/data ro,relatime shared:30 - ext4 /dev/sdb1 rw
62 60 8:33 / /mnt/my\040disk ro,relatime - xfs /dev/sdc1 rw,attr2
63 60 7:1 / /mnt/image ro,relatime - ext4 /dev/loop1 ro
64 60 8:49 / /home ro,relatime - ext4 /dev/sdd1 rw
65 64 0:25 /systemd/inaccessible/dir /home ro,nosuid - tmpfs tmpfs rw,mode=755
66 60 8:2 /var/tmp/systemd-private/tmp /var/tmp rw,relatime shared:1 - ext4 /dev/sda2 rw,errors=remount-ro
"""


def part(device, mount, fs, opts):
    return NS(device=device, mountpoint=mount, fstype=fs, opts=opts)


PARTS = [part("/dev/sda2", "/", "ext4", "ro,relatime"), part("/dev/sdb1", "/mnt/data", "ext4", "ro,relatime"),
         part("/dev/sdc1", "/mnt/my disk", "xfs", "ro,relatime"), part("/dev/loop1", "/mnt/image", "ext4", "ro,relatime"),
         part("/dev/sdd1", "/home", "ext4", "ro,relatime"), part("/dev/sda2", "/var/tmp", "ext4", "rw,relatime")]


class Disks(unittest.TestCase):
    def mounts(self, text, parts=PARTS):
        """Mount points _disks_now() reports; text = content of mountinfo, None = no such file."""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "mountinfo")
            if text is not None:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(text.lstrip("\n"))
            real = ks._mountinfo
            with mock.patch.object(ks, "IS_WIN", False), mock.patch.object(ks, "_mountinfo", lambda: real(path)), \
                    mock.patch.object(ks.psutil, "disk_partitions", lambda all=False: parts), \
                    mock.patch.object(ks.psutil, "disk_usage", lambda m: NS(total=100, used=95, percent=95.0)), \
                    mock.patch.object(ks.os, "statvfs", lambda m: NS(f_files=10, f_ffree=5), create=True):
                return [x["mount"] for x in ks._disks_now()]

    def test_sandbox_keeps_writable_disks(self):
        # the system disk is "/", not /var/tmp; the image is skipped; so is the /home that tmpfs covers
        self.assertEqual(self.mounts(SANDBOXED), ["/", "/mnt/data", "/mnt/my disk"])

    def test_real_read_only_image_is_skipped(self):
        line = "63 60 7:1 / /mnt/image ro,relatime - ext4 /dev/loop1 ro\n"
        self.assertEqual(self.mounts(line, [PARTS[3]]), [])

    def test_missing_mountinfo_falls_back_to_mount_options(self):
        self.assertEqual(self.mounts(None), ["/var/tmp"])

    def test_malformed_mountinfo_falls_back_to_mount_options(self):
        self.assertEqual(self.mounts("garbage\n\n1 2 - x\n"), ["/var/tmp"])

    def test_plain_system(self):
        text = "1 0 8:2 / / rw - ext4 /dev/sda2 rw\n2 1 7:1 / /mnt/image ro - ext4 /dev/loop1 ro\n"
        self.assertEqual(self.mounts(text, [part("/dev/sda2", "/", "ext4", "rw"), PARTS[3]]), ["/"])


class Power(unittest.TestCase):
    def test_power_is_added_and_the_rest_is_unchanged(self):
        sensors = [{"hw": "Ryzen", "type": "Temperature", "name": "Tctl", "value": 51.26},
                   {"hw": "Board", "type": "Fan", "name": "Fan #1", "value": 900.0},
                   {"hw": "Board", "type": "Voltage", "name": "Vcore", "value": 1.2},
                   {"hw": "Ryzen", "type": "Power", "name": "CPU Package", "value": 43.21}]
        with mock.patch.object(ks, "IS_WIN", False), mock.patch.object(ks, "sysinfo_linux_sensors", lambda: sensors):
            self.assertEqual(ks._sensors_now(), {"temps": [{"name": "Ryzen Tctl", "value": 51.3}],
                                                 "fans": [{"name": "Board Fan #1", "rpm": 900}],
                                                 "power": [{"name": "Ryzen CPU Package", "value": 43.2}]})


if __name__ == "__main__":
    unittest.main()
