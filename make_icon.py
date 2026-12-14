"""Writes kheta.ico with every Windows size (16-256 px) drawn natively from the vector logo."""
import os
import struct
import sys

from PySide6.QtCore import QBuffer, QByteArray, QIODevice
from PySide6.QtWidgets import QApplication

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kheta_tool as icons  # noqa: E402

SIZES = (16, 20, 24, 32, 40, 48, 64, 96, 128, 256)


def png_bytes(size):
    ba = QByteArray(); buf = QBuffer(ba); buf.open(QIODevice.WriteOnly)
    icons.logo_pixmap(size).save(buf, "PNG")
    return bytes(ba)


def main(out):
    app = QApplication.instance() or QApplication([])  # noqa: F841 - needed for QPixmap
    images = [png_bytes(s) for s in SIZES]
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = 6 + 16 * len(images)
    entries = b""
    for s, data in zip(SIZES, images):
        dim = 0 if s >= 256 else s
        entries += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    with open(out, "wb") as f:
        f.write(header + entries + b"".join(images))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "kheta.ico"))
