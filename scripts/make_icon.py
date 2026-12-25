"""Generate ShellHunt icon/installer artwork at build time.

The artwork is painted with the exact same ``draw_brand_mark`` code the GUI
sidebar and window icon use, so the Windows EXE icon, installer wizard and
in-app branding are identical by construction. Outputs are build artifacts
(gitignored), generated in CI before PyInstaller/Inno Setup run:

    python scripts/make_icon.py [--out-dir assets/generated]

Produces shellhunt.ico (multi-size), shellhunt.png, wizard.bmp
(164x314, Inno Setup WizardImageFile) and wizard-small.bmp (55x58,
WizardSmallImageFile).
"""
from __future__ import annotations

import argparse
import os
import struct
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PySide6.QtCore import QBuffer, QIODevice, QRectF, Qt  # noqa: E402
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPixmap  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from shellhunt import __version__  # noqa: E402
from shellhunt_gui import draw_brand_mark, make_brand_pixmap  # noqa: E402

ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def _wizard_image(width: int, height: int, with_text: bool) -> QPixmap:
    pixmap = QPixmap(width, height)
    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    gradient = QLinearGradient(0, 0, width, height)
    gradient.setColorAt(0, QColor("#071a38"))
    gradient.setColorAt(1, QColor("#0a1020"))
    painter.fillRect(pixmap.rect(), gradient)
    mark = min(width, height) * (0.78 if with_text else 0.92)
    draw_brand_mark(painter, QRectF((width - mark) / 2, height * 0.08, mark, mark))
    if with_text:
        painter.setPen(QColor("#f5f8ff"))
        painter.setFont(QFont("Segoe UI", 15, QFont.Weight.ExtraBold))
        painter.drawText(QRectF(0, height * 0.62, width, 30),
                         Qt.AlignmentFlag.AlignCenter, "ShellHunt-Pro")
        painter.setPen(QColor("#25c7ff"))
        painter.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
        painter.drawText(QRectF(0, height * 0.62 + 32, width, 22),
                         Qt.AlignmentFlag.AlignCenter, f"Desktop v{__version__}")
        painter.setPen(QColor("#8294ad"))
        painter.setFont(QFont("Segoe UI", 8))
        painter.drawText(QRectF(6, height - 44, width - 12, 36),
                         Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap,
                         "Defensive web-shell detection\nLocal • Read-only")
    painter.end()
    return pixmap


def _png_bytes(pixmap: QPixmap) -> bytes:
    buffer = QBuffer()
    buffer.open(QIODevice.OpenModeFlag.WriteOnly)
    if not pixmap.save(buffer, "PNG"):
        raise RuntimeError("Could not encode icon PNG")
    return bytes(buffer.data())


def _ico_bytes() -> bytes:
    """Pack a standards-compliant multi-size ICO with PNG entries.

    Qt's own ICO writer emits a single uncompressed 256px DIB entry, which
    PyInstaller's Windows icon copier rejects (error 193). PNG-compressed
    entries (Windows Vista+) at every standard size are accepted by both
    PyInstaller and Inno Setup.
    """
    images = [(size, _png_bytes(make_brand_pixmap(size))) for size in ICO_SIZES]
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = len(header) + 16 * len(images)
    entries = b""
    payload = b""
    for size, data in images:
        dimension = 0 if size == 256 else size  # 0 means 256 in ICO format
        entries += struct.pack(
            "<BBBBHHII", dimension, dimension, 0, 0, 1, 32, len(data), offset
        )
        payload += data
        offset += len(data)
    return header + entries + payload


def generate(out_dir: Path) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = []
    png = out_dir / "shellhunt.png"
    if not make_brand_pixmap(512).save(str(png), "PNG"):
        raise RuntimeError(f"Could not write {png}")
    written.append(png)
    ico = out_dir / "shellhunt.ico"
    ico.write_bytes(_ico_bytes())
    written.append(ico)
    for name, size, text in (("wizard.bmp", (164, 314), True),
                             ("wizard-small.bmp", (55, 58), False)):
        target = out_dir / name
        if not _wizard_image(*size, text).save(str(target), "BMP"):
            raise RuntimeError(f"Could not write {target}")
        written.append(target)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", default="assets/generated",
                        help="Directory for generated icon/wizard artwork")
    args = parser.parse_args()
    app = QApplication([])  # noqa: F841 - required for QPixmap painting
    for path in generate(Path(args.out_dir)):
        print(f"generated {path} ({path.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
