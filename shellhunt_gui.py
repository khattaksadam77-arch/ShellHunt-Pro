from __future__ import annotations

import json
import math
import sys
import time
from datetime import datetime
from pathlib import Path
from threading import Event

try:
    from PySide6.QtCore import QObject, QThread, Signal, Qt, QPropertyAnimation, QEasingCurve, QPointF, QRectF
    from PySide6.QtGui import QAction, QFont, QPainter, QPainterPath, QPen, QBrush, QColor, QPolygonF, QLinearGradient, QIcon, QPixmap
    from PySide6.QtWidgets import (
        QApplication, QFileDialog, QFrame, QHBoxLayout, QHeaderView, QLabel,
        QMainWindow, QMessageBox, QPushButton, QProgressBar, QStackedWidget, QButtonGroup,
        QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget, QComboBox, QLineEdit, QGraphicsOpacityEffect,
        QGridLayout, QScrollArea, QSizePolicy
    )
except ModuleNotFoundError as exc:
    if exc.name and exc.name.startswith("PySide6"):
        print(
            "ShellHunt GUI dependency is missing. Install it with: "
            "python -m pip install -r requirements-gui.txt",
            file=sys.stderr,
        )
        raise SystemExit(1) from exc
    raise

from shellhunt import __version__
from shellhunt.scanner import FileResult, load_rules, scan_directory
from shellhunt.reporting import build_report, write_html_report, write_json_report, write_text_report


APP_NAME = "ShellHunt Desktop"
APP_VERSION = __version__


DARK_STYLE = """
QWidget { background:#0a1020; color:#e7edf7; font-family:'Segoe UI','Arial',sans-serif; font-size:13px; }
QMainWindow { background:#0a1020; }
QMenuBar { background:#0d1628; color:#aab8cc; border-bottom:1px solid #1c2b43; padding:5px 10px; }
QMenuBar::item { padding:7px 11px; border-radius:6px; }
QMenuBar::item:selected { background:#1b2b45; color:#fff; }
QMenu { background:#111d31; color:#e7edf7; border:1px solid #2a3b56; padding:6px; }
QMenu::item { padding:8px 24px; border-radius:5px; }
QMenu::item:selected { background:#1c3555; }
QFrame#Sidebar { background:#080f20; border-right:1px solid #182c4b; }
QLabel#Brand { color:#f7faff; font-size:22px; font-weight:800; padding:2px 3px; }
QLabel#BrandAccent { color:#25c7ff; font-size:11px; font-weight:700; }
QLabel#Muted { color:#8294ad; }
QLabel#PageTitle { color:#f4f7fc; font-size:27px; font-weight:700; }
QLabel#Metric { color:#f5f8ff; font-size:26px; font-weight:750; }
QLabel#Eyebrow { color:#8ea2bd; font-size:10px; font-weight:700; }
QLabel#Badge { color:#fff; background:#e8264a; border-radius:9px; padding:1px 7px; font-size:11px; font-weight:800; }
QFrame#SystemCard { background:#07231f; border:1px solid #0d7a5c; border-radius:13px; }
QLabel#SystemTitle { color:#19e39a; font-size:14px; font-weight:800; }
QLabel#VersionPill { color:#04150e; background:#19e39a; border-radius:9px; padding:3px 10px; font-weight:800; }
QPushButton#LinkButton { background:transparent; border:0; color:#25c7ff; padding:4px 6px; font-weight:700; }
QPushButton#LinkButton:hover { color:#8fe9ff; background:transparent; }
QLabel#StatusPill { color:#79e3c1; background:#102d2c; border:1px solid #1d5b51; border-radius:10px; padding:7px 12px; font-size:11px; font-weight:700; }
QFrame#TopBar { background:#0d1729; border:1px solid #1e2d45; border-radius:13px; }
QFrame#Panel, QFrame#MetricCard { background:#09172e; border:1px solid #17427a; border-radius:14px; }
QFrame#Panel:hover, QFrame#MetricCard:hover { border-color:#27aaff; }
QFrame#MetricCard { padding:3px; }
QPushButton { background:#182941; color:#dce7f5; border:1px solid #2a405d; border-radius:9px; padding:10px 15px; font-weight:650; }
QPushButton:hover { background:#203653; border-color:#3b587b; }
QPushButton:pressed { background:#142238; }
QPushButton#Primary { background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #087fca,stop:1 #5228b8); color:#fff; border:1px solid #28baff; }
QPushButton#Primary:hover { background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #0a9be8,stop:1 #6a3ee0); }
QPushButton#Primary:pressed { background:#1068b0; }
QPushButton#StopButton { background:#3a1220; color:#ff8fa8; border:1px solid #8a2440; }
QPushButton#StopButton:hover { background:#4d1629; border-color:#e8264a; }
QLabel#Verdict { font-size:13px; font-weight:800; padding:5px 12px; border-radius:9px; }
QLabel#StatValue { color:#f5f8ff; font-size:15px; font-weight:800; }
QLabel#StatLabel { color:#8294ad; font-size:10px; font-weight:700; }
QTableWidget#ReportTable { background:#081426; border:1px solid #1c3559; border-radius:9px; }
QTableWidget#ReportTable::item { padding:4px 8px; }
QScrollArea { border:0; background:transparent; }
QPushButton#NavButton { background:transparent; color:#9aabc2; border:1px solid transparent; border-radius:9px; text-align:left; padding:12px 14px; font-weight:600; }
QPushButton#NavButton:hover { background:#14243a; color:#eaf2ff; }
QPushButton#NavButton:checked { color:#fff; background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #087fca,stop:1 #5228b8); border:1px solid #28baff; }
QPushButton:disabled { color:#64748b; background:#131f31; border-color:#202e43; }
QLineEdit, QComboBox { background:#0d192b; color:#e7edf7; border:1px solid #2a3d58; border-radius:9px; padding:9px 11px; selection-background-color:#176eb4; }
QLineEdit:focus, QComboBox:focus { border:1px solid #278bd0; }
QComboBox::drop-down { border:0; width:26px; }
QComboBox QAbstractItemView { background:#111d31; color:#e7edf7; border:1px solid #2a3d58; selection-background-color:#1c3555; }
QTableWidget { background:#0e192b; alternate-background-color:#121f33; color:#dce6f4; border:1px solid #263852; border-radius:11px; gridline-color:#1c2b42; selection-background-color:#1b3b5e; selection-color:#fff; }
QHeaderView::section { background:#15243a; color:#9fb0c6; padding:12px 10px; border:0; border-bottom:1px solid #2a3b55; font-weight:700; }
QTableWidget::item { padding:9px; border-bottom:1px solid #1b2a40; }
QProgressBar { background:#1a2a40; border:0; border-radius:5px; height:9px; text-align:center; color:#dce7f5; }
QProgressBar::chunk { background:#20a4df; border-radius:5px; }
QStatusBar { background:#0d1729; color:#8497b1; border-top:1px solid #1c2b43; }
QToolTip { color:#f4f7fc; background:#17263d; border:1px solid #3a5272; padding:6px 8px; }
QScrollBar:vertical { background:#0d1729; width:10px; margin:2px; }
QScrollBar::handle:vertical { background:#30445f; min-height:25px; border-radius:4px; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
"""


class ScanWorker(QObject):
    finished = Signal(object)
    failed = Signal(str)
    progress = Signal(int, int, str)
    stopped = Signal()

    def __init__(self, root: Path, rules_path: Path | None, cancel_event: Event):
        super().__init__()
        self.root = root
        self.rules_path = rules_path
        self.cancel_event = cancel_event

    def run(self):
        try:
            rules = load_rules(self.rules_path) if self.rules_path else load_rules()
            results = scan_directory(
                self.root,
                rules=rules,
                progress_callback=self.progress.emit,
                cancel_check=self.cancel_event.is_set,
            )
            if self.cancel_event.is_set():
                self.stopped.emit()
            self.finished.emit(results)
        except Exception as exc:
            self.failed.emit(str(exc))


def format_count(value: int) -> str:
    """Comma-format a real count for dashboard display."""
    return f"{int(value):,}"


def share_text(part: int, whole: int, noun: str = "of scanned files") -> str:
    if whole <= 0:
        return "No scan yet"
    return f"{100 * part / whole:.1f}% {noun}"


def _gradient_text(painter, rect, text, font, colors=("#ffffff", "#25c7ff"), alignment=Qt.AlignmentFlag.AlignLeft):
    painter.setFont(font)
    text_width = painter.fontMetrics().horizontalAdvance(text)
    start_x = rect.left() + max(0, (rect.width() - text_width) / 2) if alignment == Qt.AlignmentFlag.AlignCenter else rect.left()
    gradient = QLinearGradient(start_x, 0, start_x + max(text_width, 1), 0)
    gradient.setColorAt(0, QColor(colors[0]))
    gradient.setColorAt(1, QColor(colors[1]))
    painter.setPen(QPen(QBrush(gradient), 1))
    painter.drawText(rect, alignment | Qt.AlignmentFlag.AlignVCenter, text)


class GradientLabel(QLabel):
    """Label painted with a white-to-cyan gradient, matching the reference brand/title."""

    def __init__(self, text, font_size=22, alignment=Qt.AlignmentFlag.AlignLeft):
        super().__init__(text)
        self._font_size = font_size
        self._alignment = alignment
        self.setMinimumHeight(font_size + 12)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        font = QFont("Segoe UI", self._font_size, QFont.Weight.ExtraBold)
        _gradient_text(painter, self.rect(), self.text(), font, alignment=self._alignment)
        painter.end()


class Sparkline(QWidget):
    """Mini line drawn only from real per-file scores; empty before a scan."""

    def __init__(self, accent, parent=None):
        super().__init__(parent)
        self.accent = QColor(accent)
        self.values = []
        self.setFixedHeight(14)

    def set_values(self, values):
        self.values = [max(0, min(100, int(v))) for v in values]
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if len(self.values) < 2:
            painter.setPen(QPen(QColor(90, 120, 160, 90), 1, Qt.PenStyle.DashLine))
            painter.drawLine(2, self.height() - 4, self.width() - 2, self.height() - 4)
            painter.end()
            return
        rect = self.rect().adjusted(2, 3, -2, -3)
        points = [QPointF(rect.left() + rect.width() * i / (len(self.values) - 1),
                           rect.bottom() - rect.height() * v / 100) for i, v in enumerate(self.values)]
        area = QPainterPath(points[0])
        for pt in points[1:]:
            area.lineTo(pt)
        area.lineTo(rect.right(), rect.bottom())
        area.lineTo(rect.left(), rect.bottom())
        area.closeSubpath()
        fill = QColor(self.accent)
        fill.setAlpha(55)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(fill)
        painter.drawPath(area)
        painter.setPen(QPen(self.accent, 2, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.drawPolyline(QPolygonF(points))
        painter.end()


class MetricCard(QFrame):
    def __init__(self, label: str, icon: str = "●", accent: str = "#12bfff", value: str = "0"):
        super().__init__()
        self.setObjectName("MetricCard")
        self.accent = accent
        layout = QVBoxLayout(self)
        layout.setSpacing(2)
        layout.setContentsMargins(10, 7, 10, 7)
        top = QHBoxLayout()
        tile = QLabel(icon)
        tile.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tile.setFixedSize(32, 32)
        c = QColor(accent)
        tile.setStyleSheet(f"background:rgba({c.red()},{c.green()},{c.blue()},38); color:{accent}; border:1px solid {accent}; border-radius:10px; font-size:18px; font-weight:800;")
        top.addWidget(tile)
        caption = QLabel(label)
        caption.setWordWrap(True)
        caption.setStyleSheet("color:#c7d5ea; font-size:12px; font-weight:650;")
        top.addWidget(caption, 1)
        layout.addLayout(top)
        bottom = QHBoxLayout()
        bottom.setSpacing(8)
        self.value = QLabel(value)
        self.value.setObjectName("Metric")
        bottom.addWidget(self.value)
        self.sublabel = QLabel("No scan yet")
        self.sublabel.setObjectName("Muted")
        self.sublabel.setWordWrap(True)
        bottom.addWidget(self.sublabel, 1)
        layout.addLayout(bottom)
        self.sparkline = Sparkline(accent)
        layout.addWidget(self.sparkline)

    def set_value(self, value, sublabel=None, spark_values=None):
        self.value.setText(format_count(value) if isinstance(value, int) else str(value))
        if sublabel is not None:
            self.sublabel.setText(sublabel)
        if spark_values is not None:
            self.sparkline.set_values(spark_values)


class WaveFooter(QWidget):
    """Decorative neon wave under the sidebar status card (reference motif)."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(44)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        for color, amp, phase in (("#12bfff", 13, 0.0), ("#7b4dff", 17, 1.4)):
            path = QPainterPath()
            for x in range(0, self.width() + 4, 4):
                y = self.height() / 2 + amp * math.sin(phase + x / 34)
                path.moveTo(x, y) if x == 0 else path.lineTo(x, y)
            painter.setPen(QPen(QColor(color), 2))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawPath(path)
        painter.end()


def draw_brand_mark(painter: QPainter, rect: QRectF) -> None:
    """Draw the hooded shield + magnifier mark inside *rect*.

    Single shared drawing used by the sidebar BrandMark, the window icon and
    scripts/make_icon.py (EXE/installer icon), so GUI and installer branding
    can never drift apart. Coordinates are designed on a 150x150 canvas.
    """
    painter.save()
    painter.translate(rect.left(), rect.top())
    painter.scale(rect.width() / 150, rect.height() / 150)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(20, 150, 255, 28))
    painter.drawEllipse(13, 8, 124, 124)
    shield = QPolygonF([QPointF(75, 5), QPointF(132, 34), QPointF(124, 96), QPointF(75, 139), QPointF(26, 96), QPointF(18, 34)])
    painter.setPen(QPen(QColor("#18bfff"), 4))
    painter.setBrush(QColor("#071a38"))
    painter.drawPolygon(shield)
    inner = QPolygonF([QPointF(75, 17), QPointF(119, 40), QPointF(112, 91), QPointF(75, 126), QPointF(38, 91), QPointF(31, 40)])
    painter.setPen(QPen(QColor("#5c9dff"), 2))
    painter.setBrush(QColor("#09244c"))
    painter.drawPolygon(inner)
    hood = QPolygonF([QPointF(47, 91), QPointF(48, 57), QPointF(57, 36), QPointF(75, 27), QPointF(93, 36), QPointF(102, 57), QPointF(103, 91), QPointF(91, 107), QPointF(59, 107)])
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor("#020817"))
    painter.drawPolygon(hood)
    face = QPolygonF([QPointF(59, 58), QPointF(75, 48), QPointF(91, 58), QPointF(87, 79), QPointF(75, 88), QPointF(63, 79)])
    painter.setBrush(QColor("#071329"))
    painter.drawPolygon(face)
    painter.setPen(QPen(QColor("#42d7ff"), 2))
    painter.drawLine(61, 72, 69, 69)
    painter.drawLine(81, 69, 89, 72)
    painter.setPen(QPen(QColor("#d8f4ff"), 6))
    painter.setBrush(QColor(15, 49, 88, 245))
    painter.drawEllipse(94, 88, 31, 31)
    painter.setPen(QPen(QColor("#32caff"), 3))
    painter.drawEllipse(99, 93, 21, 21)
    painter.setPen(QPen(QColor("#e8f8ff"), 7, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
    painter.drawLine(119, 116, 136, 134)
    painter.restore()


def make_brand_pixmap(size: int = 256) -> QPixmap:
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    draw_brand_mark(painter, QRectF(0, 0, size, size))
    painter.end()
    return pixmap


class BrandMark(QWidget):
    """Neon shield logo with a hooded analyst and magnifier, drawn in vector."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(118, 118)

    def paintEvent(self, event):
        painter = QPainter(self)
        draw_brand_mark(painter, QRectF(self.rect()))
        painter.end()


class RiskTrendChart(QWidget):
    """Plots actual per-file scores from the most recent scan."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.values = []
        self.setMinimumHeight(92)

    def set_values(self, values):
        self.values = [max(0, min(100, int(v))) for v in values[:20]]
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(42, 12, -18, -30)
        painter.setPen(QPen(QColor("#1a3559"), 1, Qt.PenStyle.DashLine))
        for i in range(5):
            y = rect.top() + rect.height() * i / 4
            painter.drawLine(int(rect.left()), int(y), int(rect.right()), int(y))
            painter.setPen(QColor("#7e9cbd"))
            painter.drawText(3, int(y + 4), str(100 - i * 25))
            painter.setPen(QPen(QColor("#1a3559"), 1, Qt.PenStyle.DashLine))
        if len(self.values) < 2:
            painter.setPen(QColor("#91a5c2"))
            painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, "Run a scan to view file risk scores")
            painter.end()
            return
        points = []
        for i, value in enumerate(self.values):
            x = rect.left() + rect.width() * i / (len(self.values) - 1)
            y = rect.bottom() - rect.height() * value / 100
            points.append(QPointF(x, y))
        path = QPolygonF(points)
        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0, QColor(16, 190, 255, 100))
        gradient.setColorAt(1, QColor(92, 70, 255, 8))
        from PySide6.QtGui import QPainterPath
        curve = QPainterPath(points[0])
        for prev, point in zip(points, points[1:]):
            mid = QPointF((prev.x() + point.x()) / 2, (prev.y() + point.y()) / 2)
            curve.quadTo(prev, mid)
        curve.lineTo(points[-1])
        area = QPainterPath(curve)
        area.lineTo(rect.right(), rect.bottom())
        area.lineTo(rect.left(), rect.bottom())
        area.closeSubpath()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(gradient)
        painter.drawPath(area)
        line_gradient = QLinearGradient(rect.topLeft(), rect.topRight())
        line_gradient.setColorAt(0, QColor("#16caff"))
        line_gradient.setColorAt(1, QColor("#7864ff"))
        painter.setPen(QPen(QBrush(line_gradient), 3, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.drawPath(curve)
        painter.setBrush(QColor("#06142a"))
        painter.setPen(QPen(QColor("#a7f1ff"), 2))
        for point in points:
            painter.drawEllipse(point, 4, 4)
        # max-score callout (real value from this scan)
        peak = max(range(len(self.values)), key=lambda i: self.values[i])
        label = f"Max score {self.values[peak]}"
        painter.setFont(QFont("Segoe UI", 9, QFont.Weight.Bold))
        width = painter.fontMetrics().horizontalAdvance(label) + 18
        box = QRectF(min(max(points[peak].x() - width / 2, rect.left()), rect.right() - width),
                     max(points[peak].y() - 34, rect.top()), width, 24)
        painter.setPen(QPen(QColor("#2a6ea8"), 1))
        painter.setBrush(QColor(8, 22, 44, 235))
        painter.drawRoundedRect(box, 7, 7)
        painter.setPen(QColor("#dff4ff"))
        painter.drawText(box, Qt.AlignmentFlag.AlignCenter, label)
        painter.setFont(QFont("Segoe UI", 9))
        painter.setPen(QColor("#8298b8"))
        painter.drawText(int(rect.left()), int(rect.bottom() + 21), "File 1")
        tail = f"File {len(self.values)}  →"
        painter.drawText(int(rect.right() - painter.fontMetrics().horizontalAdvance(tail)), int(rect.bottom() + 21), tail)
        painter.end()


class RiskDonutChart(QWidget):
    """Risk distribution ring derived from the current scan result counts."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.counts = {"High": 0, "Medium": 0, "Low": 0}
        self.setMinimumSize(92, 92)

    def set_counts(self, counts):
        self.counts = dict(counts)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        size = min(self.width(), self.height()) - 28
        rect = QRectF((self.width() - size) / 2, (self.height() - size) / 2, size, size)
        total = sum(self.counts.values())
        colors = [QColor("#ff365e"), QColor("#ffa51f"), QColor("#08d69b")]
        values = [self.counts.get(k, 0) for k in ("High", "Medium", "Low")]
        painter.setPen(QPen(QColor("#182e4b"), 18, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
        painter.drawArc(rect, 90 * 16, -360 * 16)
        if total:
            start = 90 * 16
            for value, color in zip(values, colors):
                span = int(-360 * 16 * value / total)
                painter.setPen(QPen(color, 18, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))
                painter.drawArc(rect, start, span)
                start += span
        painter.setPen(QColor("#f5f8ff"))
        painter.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        painter.drawText(self.rect().adjusted(0, -9, 0, -9), Qt.AlignmentFlag.AlignCenter, f"{(100 * max(values) / total):.1f}%" if total else "0")
        painter.setFont(QFont("Segoe UI", 9))
        painter.setPen(QColor("#9aacc6"))
        largest = ("High", "Medium", "Low")[values.index(max(values))] if total else ""
        painter.drawText(self.rect().adjusted(0, 15, 0, 15), Qt.AlignmentFlag.AlignCenter, f"{largest} Risk" if total else "No scan yet")
        painter.end()


class ShellHuntWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME}  •  v{APP_VERSION}")
        self.resize(1280, 800)
        self.setMinimumSize(980, 640)
        self.setToolTip("ShellHunt performs read-only static analysis of supported script files.")
        self.results: list[FileResult] = []
        self.visible_results: list[FileResult] = []
        self.scan_root: Path | None = None
        self.rules_path: Path | None = None
        self.thread: QThread | None = None
        self.worker: ScanWorker | None = None
        self.cancel_event: Event | None = None
        self.chart_animations = []
        self.motion_enabled = True
        self.accent_color = '#20c8ff'
        self.last_scan_at: datetime | None = None
        self.scan_started_at: datetime | None = None
        self._scan_started_mono: float | None = None
        self.scan_duration_s: float | None = None
        self.scan_origin = "scanner"
        self.activity_events: list[tuple[str, str, datetime]] = []

        central = QWidget()
        self.setCentralWidget(central)
        outer = QHBoxLayout(central)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(250)
        side = QVBoxLayout(sidebar)
        side.setContentsMargins(18, 22, 18, 18)
        side.setSpacing(8)
        logo_row = QHBoxLayout()
        logo_row.addStretch()
        self.brand_mark = BrandMark()
        logo_row.addWidget(self.brand_mark)
        logo_row.addStretch()
        side.addLayout(logo_row)
        brand = GradientLabel("ShellHunt-Pro", 23, Qt.AlignmentFlag.AlignCenter)
        side.addWidget(brand)
        sub = QLabel("Advanced Security Scanner")
        sub.setObjectName("Muted")
        sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        side.addWidget(sub)
        side.addSpacing(10)

        self.dashboard_nav = QPushButton("▦   Overview")
        self.scan_nav = QPushButton("⌕   File Scanner")
        self.results_nav = QPushButton("▤   Findings")
        self.custom_rules_nav = QPushButton("⬡   Custom Rules")
        self.help_nav = QPushButton("ⓘ   Help && About")
        self.settings_nav = QPushButton("⚙   Settings")
        self.reports_nav = QPushButton("▥   Reports")
        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)
        self.findings_badge = QLabel("")
        self.findings_badge.setObjectName("Badge")
        self.findings_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.findings_badge.setFixedHeight(20)
        self.findings_badge.setMinimumWidth(24)
        self.findings_badge.hide()
        for button in (self.dashboard_nav, self.scan_nav, self.results_nav, self.reports_nav, self.custom_rules_nav, self.settings_nav):
            button.setObjectName("NavButton")
            button.setCheckable(True)
            button.setMinimumHeight(40)
            self.nav_group.addButton(button)
            if button is self.results_nav:
                row = QHBoxLayout()
                row.setContentsMargins(0, 0, 0, 0)
                row.addWidget(button, 1)
                row.addWidget(self.findings_badge, 0, Qt.AlignmentFlag.AlignVCenter)
                side.addLayout(row)
            else:
                side.addWidget(button)
        self.dashboard_nav.setChecked(True)
        self.dashboard_nav.clicked.connect(lambda: self._navigate(0))
        self.scan_nav.clicked.connect(lambda: self._navigate(1))
        self.results_nav.clicked.connect(lambda: self._navigate(2))
        self.custom_rules_nav.clicked.connect(self._open_custom_rules)
        self.settings_nav.clicked.connect(lambda: self._navigate(3))
        self.reports_nav.clicked.connect(self.export_reports)
        self.help_nav.setMinimumHeight(40)
        self.help_nav.setObjectName("NavButton")
        self.help_nav.clicked.connect(self.show_help)
        side.addWidget(self.help_nav)
        side.addStretch()
        system_card = QFrame()
        system_card.setObjectName("SystemCard")
        system_box = QVBoxLayout(system_card)
        self.system_title = QLabel("◈  No scan yet")
        self.system_title.setObjectName("SystemTitle")
        self.system_detail = QLabel("Last scan: —\nRun a scan to see real results.")
        self.system_detail.setObjectName("Muted")
        self.system_detail.setWordWrap(True)
        system_box.addWidget(self.system_title)
        system_box.addWidget(self.system_detail)
        side.addWidget(system_card)
        side.addWidget(WaveFooter())
        version = QLabel(f"ShellHunt Desktop\nv{APP_VERSION}")
        version.setObjectName("Muted")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        side.addWidget(version)
        outer.addWidget(sidebar)

        content = QWidget()
        self.content_layout = QVBoxLayout(content)
        self.content_layout.setContentsMargins(18, 14, 18, 10)
        self.content_layout.setSpacing(18)
        outer.addWidget(content, 1)

        self.pages = QStackedWidget()
        self.content_layout.addWidget(self.pages)
        self.pages.addWidget(self._build_dashboard())
        self.pages.addWidget(self._build_scanner())
        self.pages.addWidget(self._build_findings())
        self.pages.addWidget(self._build_settings())
        self.page_opacity = QGraphicsOpacityEffect(self.pages)
        self.pages.setGraphicsEffect(self.page_opacity)
        self.ready_label = QLabel("●  Ready for Scan")
        self.ready_label.setStyleSheet("color:#19e39a; font-weight:700; padding-left:8px;")
        self.statusBar().addWidget(self.ready_label)
        center_version = QLabel(f"ShellHunt-Pro v{APP_VERSION}  |  Local read-only analysis")
        center_version.setObjectName("Muted")
        self.statusBar().addPermanentWidget(center_version)
        self.statusBar().showMessage("Local analysis only • Source files remain untouched.")
        self.setWindowIcon(self._make_window_icon())

        file_menu = self.menuBar().addMenu("File")
        open_action = QAction("Select scan folder…", self)
        open_action.triggered.connect(self.choose_folder)
        file_menu.addAction(open_action)
        export_action = QAction("Export reports…", self)
        export_action.triggered.connect(self.export_reports)
        file_menu.addAction(export_action)
        open_action.setShortcut("Ctrl+O")
        export_action.setShortcut("Ctrl+E")
        help_menu = self.menuBar().addMenu("Help")
        guide_action = QAction("User guide  (F1)", self)
        guide_action.setShortcut("F1")
        guide_action.triggered.connect(self.show_help)
        help_menu.addAction(guide_action)
        about_action = QAction("About ShellHunt", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)


    def _make_window_icon(self):
        icon = QIcon()
        for size in (16, 32, 64, 128, 256):
            icon.addPixmap(make_brand_pixmap(size))
        return icon

    def _open_custom_rules(self):
        self._navigate(1)
        self.choose_rules()

    def _navigate(self, index: int):
        self.pages.setCurrentIndex(index)
        for nav_index, button in enumerate(
                (self.dashboard_nav, self.scan_nav, self.results_nav, self.settings_nav)):
            button.setChecked(nav_index == index)
        if self.motion_enabled:
            self.page_opacity.setOpacity(0.72)
            animation = QPropertyAnimation(self.page_opacity, b"opacity", self)
            animation.setDuration(230)
            animation.setStartValue(0.72)
            animation.setEndValue(1.0)
            animation.setEasingCurve(QEasingCurve.Type.OutCubic)
            animation.start()
            self._page_animation = animation

    def _build_settings(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(16)
        layout.addLayout(self._heading("Workspace Settings", "Personalize the ShellHunt desktop experience."))
        panel = QFrame()
        panel.setObjectName("Panel")
        box = QVBoxLayout(panel)
        box.addWidget(QLabel("Interface preferences"))
        self.motion_button = QPushButton("✓   Smooth page animations: ON")
        self.motion_button.setCheckable(True)
        self.motion_button.setChecked(True)
        self.motion_button.clicked.connect(self._toggle_motion)
        box.addWidget(self.motion_button)
        box.addWidget(QLabel("Accent color"))
        self.accent_selector = QComboBox()
        self.accent_selector.addItem("Electric Cyan", "#20c8ff")
        self.accent_selector.addItem("Neon Violet", "#8b70ff")
        self.accent_selector.addItem("Ocean Blue", "#258bff")
        self.accent_selector.currentIndexChanged.connect(self._change_accent)
        box.addWidget(self.accent_selector)
        box.addWidget(QLabel("Privacy & scanning"))
        privacy = QLabel("● Local processing only\n● Read-only file inspection\n● Scanned content is never executed\n● Scanner does not upload files to a cloud service")
        privacy.setObjectName("Muted")
        box.addWidget(privacy)
        layout.addWidget(panel)
        layout.addStretch()
        return page

    def _pulse_control(self, widget):
        if not self.motion_enabled:
            return
        effect = widget.graphicsEffect()
        if effect is None:
            effect = QGraphicsOpacityEffect(widget)
            widget.setGraphicsEffect(effect)
        animation = QPropertyAnimation(effect, b"opacity", self)
        animation.setDuration(180)
        animation.setStartValue(0.62)
        animation.setEndValue(1.0)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.start()
        self._control_animations = getattr(self, "_control_animations", [])
        self._control_animations.append(animation)

    def _toggle_motion(self, checked):
        self.motion_enabled = checked
        self.motion_button.setText("✓   Smooth page animations: ON" if checked else "○   Smooth page animations: OFF")
        self._pulse_control(self.motion_button)

    def _change_accent(self, index):
        self.accent_color = self.accent_selector.itemData(index)
        for button in (self.scan_button, self.quick_scan_button):
            button.setStyleSheet(f"QPushButton#Primary {{ background:{self.accent_color}; color:#fff; border:1px solid {self.accent_color}; }}")
        self._pulse_control(self.accent_selector)
        self.statusBar().showMessage(f"Accent theme changed to {self.accent_selector.currentText()}", 2500)

    def _heading(self, title: str, subtitle: str) -> QVBoxLayout:
        layout = QVBoxLayout()
        title_label = QLabel(title)
        title_label.setObjectName("PageTitle")
        subtitle_label = QLabel(subtitle)
        subtitle_label.setObjectName("Muted")
        layout.addWidget(title_label)
        layout.addWidget(subtitle_label)
        return layout

    def _build_quick_scan(self) -> QFrame:
        """Compact scan controls on Overview, sharing scanner state/logic."""
        panel = QFrame()
        panel.setObjectName("Panel")
        box = QVBoxLayout(panel)
        box.setContentsMargins(14, 7, 14, 7)
        box.setSpacing(4)
        row = QHBoxLayout()
        row.setSpacing(9)
        title = QLabel("⌕   Quick Scan")
        title.setStyleSheet("font-size:15px;font-weight:800;color:#eaf5ff;")
        row.addWidget(title)
        self.quick_path = QLabel("No folder selected — choose a folder to scan")
        self.quick_path.setObjectName("Muted")
        self.quick_path.setToolTip("Selected scan folder (same selection as File Scanner)")
        self.quick_path.setMinimumWidth(0)
        self.quick_path.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        row.addWidget(self.quick_path, 1)
        self.quick_rules_label = QLabel("Rules: Default")
        self.quick_rules_label.setObjectName("Eyebrow")
        row.addWidget(self.quick_rules_label)
        self.quick_rules_button = QPushButton("Custom rules")
        self.quick_rules_button.setToolTip("Optional: load a JSON file containing your own detection rules.")
        self.quick_rules_button.clicked.connect(self.choose_rules)
        row.addWidget(self.quick_rules_button)
        self.quick_choose_button = QPushButton("📁  Browse folder")
        self.quick_choose_button.clicked.connect(lambda: self.choose_folder(stay_on_overview=True))
        row.addWidget(self.quick_choose_button)
        self.quick_scan_button = QPushButton("▶   Start Scan")
        self.quick_scan_button.setObjectName("Primary")
        self.quick_scan_button.clicked.connect(lambda: self.start_scan(origin="overview"))
        row.addWidget(self.quick_scan_button)
        self.quick_stop_button = QPushButton("■   Stop")
        self.quick_stop_button.setObjectName("StopButton")
        self.quick_stop_button.setEnabled(False)
        self.quick_stop_button.clicked.connect(self.stop_scan)
        row.addWidget(self.quick_stop_button)
        for button in (self.quick_rules_button, self.quick_choose_button,
                       self.quick_scan_button, self.quick_stop_button):
            button.setFixedHeight(34)
        box.addLayout(row)
        progress_row = QHBoxLayout()
        progress_row.setSpacing(10)
        self.quick_progress = QProgressBar()
        self.quick_progress.setRange(0, 100)
        self.quick_progress.setValue(0)
        self.quick_progress.setTextVisible(False)
        self.quick_progress.setFixedHeight(8)
        progress_row.addWidget(self.quick_progress, 1)
        self.quick_status = QLabel("Ready to scan")
        self.quick_status.setObjectName("Muted")
        self.quick_status.setMaximumWidth(300)
        progress_row.addWidget(self.quick_status)
        box.addLayout(progress_row)
        return panel

    def _build_scan_report(self) -> QFrame:
        """Full scan-report result panel: verdict, stats grid, top findings."""
        panel = QFrame()
        panel.setObjectName("Panel")
        box = QVBoxLayout(panel)
        box.setContentsMargins(14, 8, 14, 8)
        box.setSpacing(5)
        header = QHBoxLayout()
        title = QLabel("▤   Scan Report")
        title.setStyleSheet("font-size:16px;font-weight:700;color:#eaf5ff;")
        header.addWidget(title)
        header.addStretch()
        self.report_export_button = QPushButton("Export Reports")
        self.report_export_button.clicked.connect(self.export_reports)
        header.addWidget(self.report_export_button)
        self.report_findings_button = QPushButton("View Findings  →")
        self.report_findings_button.setObjectName("LinkButton")
        self.report_findings_button.clicked.connect(lambda: self._navigate(2))
        header.addWidget(self.report_findings_button)
        box.addLayout(header)
        self.report_verdict = QLabel("Run a scan to generate the full report")
        self.report_verdict.setObjectName("Verdict")
        self.report_verdict.setStyleSheet(
            "color:#a9c3e2; background:#0d1d36; border:1px solid #24466e;")
        box.addWidget(self.report_verdict)
        grid = QGridLayout()
        grid.setHorizontalSpacing(14)
        grid.setVerticalSpacing(2)
        self.report_stats = {}
        stat_defs = [
            ("scanned", "FILES SCANNED"), ("clean", "CLEAN FILES"),
            ("flagged", "FLAGGED FILES"), ("indicators", "TOTAL INDICATORS"),
            ("highest", "HIGHEST SCORE"), ("average", "AVG FLAGGED SCORE"),
            ("duration", "SCAN DURATION"), ("rules", "RULES USED"),
        ]
        for index, (key, caption) in enumerate(stat_defs):
            cell = QVBoxLayout()
            cell.setSpacing(0)
            value = QLabel("—")
            value.setObjectName("StatValue")
            label = QLabel(caption)
            label.setObjectName("StatLabel")
            cell.addWidget(value)
            cell.addWidget(label)
            grid.addLayout(cell, index // 4, index % 4)
            self.report_stats[key] = value
        box.addLayout(grid)
        self.report_meta = QLabel("No scan yet — results, top findings and export will appear here.")
        self.report_meta.setObjectName("Muted")
        self.report_meta.setWordWrap(True)
        box.addWidget(self.report_meta)
        self.report_table = QTableWidget(0, 4)
        self.report_table.setObjectName("ReportTable")
        self.report_table.setHorizontalHeaderLabels(
            ["Top findings — click to inspect", "Risk", "Score", "Top indicators"])
        self.report_table.verticalHeader().setVisible(False)
        self.report_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.report_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.report_table.setFixedHeight(104)
        header_view = self.report_table.horizontalHeader()
        header_view.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header_view.setSectionResizeMode(1, QHeaderView.ResizeMode.Fixed)
        header_view.setSectionResizeMode(2, QHeaderView.ResizeMode.Fixed)
        header_view.setSectionResizeMode(3, QHeaderView.ResizeMode.Fixed)
        self.report_table.setColumnWidth(1, 84)
        self.report_table.setColumnWidth(2, 52)
        self.report_table.setColumnWidth(3, 150)
        self.report_table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.report_table.cellClicked.connect(self._open_report_finding)
        box.addWidget(self.report_table)
        return panel

    def _open_report_finding(self, row: int, _column: int):
        item = self.report_table.item(row, 0)
        if item is None:
            return
        path = item.data(Qt.ItemDataRole.UserRole) or item.text()
        self.filter_box.setCurrentText("All risk levels")
        self.search_box.clear()
        self.populate_table()
        for index, result in enumerate(self.visible_results):
            if result.path == path:
                self.findings_table.selectRow(index)
                self.findings_table.scrollToItem(self.findings_table.item(index, 0))
                break
        self._navigate(2)

    def _build_dashboard(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(8)

        title_row = QHBoxLayout()
        title_block = QVBoxLayout()
        title_block.setSpacing(0)
        title_block.addWidget(GradientLabel("Security Overview", 24))
        subtitle = QLabel("Local, read-only threat analysis — scan and full report on one page.")
        subtitle.setObjectName("Muted")
        subtitle.setStyleSheet("font-size:12px;")
        title_block.addWidget(subtitle)
        title_row.addLayout(title_block)
        title_row.addStretch()
        self.dashboard_status = QLabel("●  LOCAL  |  READ-ONLY  |  Last scan: —")
        self.dashboard_status.setObjectName("StatusPill")
        title_row.addWidget(self.dashboard_status, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addLayout(title_row)
        layout.addWidget(self._build_quick_scan())

        cards = QHBoxLayout()
        cards.setSpacing(12)
        self.card_scanned = MetricCard("Files Scanned", "📁", "#12bfff")
        self.card_flagged = MetricCard("Files with Indicators", "▤", "#875cff")
        self.card_high = MetricCard("High Risk", "⚠", "#ff365e")
        self.card_medium = MetricCard("Medium Risk", "⚠", "#ffa51f")
        self.card_low = MetricCard("Low Risk", "✓", "#08d69b")
        accents = ("#12bfff", "#875cff", "#ff365e", "#ffa51f", "#08d69b")
        for card, accent in zip((self.card_scanned, self.card_flagged, self.card_high, self.card_medium, self.card_low), accents):
            card.setStyleSheet("QFrame#MetricCard { border:1px solid " + accent + "; border-top:3px solid " + accent + "; background:#091831; }")
            cards.addWidget(card, 1)
        layout.addLayout(cards)

        charts = QHBoxLayout()
        charts.setSpacing(14)
        activity_panel = QFrame()
        activity_panel.setObjectName("Panel")
        activity_layout = QVBoxLayout(activity_panel)
        activity_layout.setContentsMargins(12, 8, 12, 8)
        activity_header = QHBoxLayout()
        activity_title = QLabel("ϟ   Scan Activity")
        activity_title.setStyleSheet("font-size:15px;font-weight:700;color:#eaf5ff;")
        activity_header.addWidget(activity_title)
        activity_header.addStretch()
        self.activity_range = QLabel("CURRENT SCAN  •  FILE RISK SCORES")
        self.activity_range.setObjectName("Eyebrow")
        activity_header.addWidget(self.activity_range)
        activity_layout.addLayout(activity_header)
        self.risk_trend = RiskTrendChart()
        activity_layout.addWidget(self.risk_trend)
        charts.addWidget(activity_panel, 7)

        risk_panel = QFrame()
        risk_panel.setObjectName("Panel")
        risk_layout = QVBoxLayout(risk_panel)
        risk_layout.setContentsMargins(12, 8, 12, 8)
        risk_heading = QLabel("◈   Risk Distribution")
        risk_heading.setStyleSheet("font-size:15px;font-weight:700;color:#eaf5ff;")
        risk_layout.addWidget(risk_heading)
        risk_body = QHBoxLayout()
        self.risk_donut = RiskDonutChart()
        risk_body.addWidget(self.risk_donut, 3)
        legend = QVBoxLayout()
        self.risk_legend = {}
        for name, color in (("High", "#ff365e"), ("Medium", "#ffa51f"), ("Low", "#08d69b")):
            line = QHBoxLayout()
            dot = QLabel("●")
            dot.setStyleSheet(f"color:{color};font-size:16px;")
            text = QLabel(name + " Risk")
            count = QLabel("0  •  0%")
            count.setObjectName("Muted")
            line.addWidget(dot)
            line.addWidget(text, 1)
            line.addWidget(count)
            legend.addLayout(line)
            self.risk_legend[name] = count
        legend.addStretch()
        risk_body.addLayout(legend, 4)
        risk_layout.addLayout(risk_body)
        charts.addWidget(risk_panel, 5)
        layout.addLayout(charts)

        bottom = QHBoxLayout()
        bottom.setSpacing(14)
        bottom.addWidget(self._build_scan_report(), 9)

        side_column = QVBoxLayout()
        side_column.setSpacing(14)
        recent_panel = QFrame()
        recent_panel.setObjectName("Panel")
        recent_layout = QVBoxLayout(recent_panel)
        recent_layout.setContentsMargins(12, 9, 12, 9)
        recent_header = QHBoxLayout()
        recent_title = QLabel("⚡   Recent Activity")
        recent_title.setStyleSheet("font-size:15px;font-weight:700;color:#eaf5ff;")
        recent_header.addWidget(recent_title)
        recent_header.addStretch()
        view_all = QPushButton("View All  →")
        view_all.setObjectName("LinkButton")
        view_all.clicked.connect(lambda: self._navigate(2))
        recent_header.addWidget(view_all)
        recent_layout.addLayout(recent_header)
        self.recent_activity_labels = []
        for _ in range(4):
            line = QLabel("•  No scan activity yet")
            line.setObjectName("Muted")
            line.setWordWrap(True)
            recent_layout.addWidget(line)
            self.recent_activity_labels.append(line)
        side_column.addWidget(recent_panel, 1)

        updates_panel = QFrame()
        updates_panel.setObjectName("Panel")
        updates_layout = QVBoxLayout(updates_panel)
        updates_layout.setContentsMargins(12, 9, 12, 9)
        updates_layout.setSpacing(5)
        updates_header = QHBoxLayout()
        updates_title = QLabel("🚀   Latest Updates")
        updates_title.setStyleSheet("font-size:15px;font-weight:700;color:#eaf5ff;")
        updates_header.addWidget(updates_title)
        updates_header.addStretch()
        changelog_button = QPushButton("Changelog  →")
        changelog_button.setObjectName("LinkButton")
        changelog_button.clicked.connect(self.show_changelog)
        updates_header.addWidget(changelog_button)
        updates_layout.addLayout(updates_header)
        pill_row = QHBoxLayout()
        version_pill = QLabel(f"v{APP_VERSION}")
        version_pill.setObjectName("VersionPill")
        pill_row.addWidget(version_pill)
        pill_row.addWidget(QLabel("Unreleased — Quick Scan + full Scan Report on Overview"), 1)
        updates_layout.addLayout(pill_row)
        for item in (
            "✓  Scan directly from Overview; full report result below",
            "✓  Same GUI source ships in the Windows installer EXE",
        ):
            label = QLabel(item)
            label.setObjectName("Muted")
            label.setWordWrap(True)
            updates_layout.addWidget(label)
        side_column.addWidget(updates_panel, 1)
        bottom.addLayout(side_column, 4)
        layout.addLayout(bottom)
        layout.addStretch(1)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(page)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        return scroll

    def _build_scanner(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(16)
        layout.addLayout(self._heading("File Scanner", "Choose a directory and run a local static-analysis scan."))
        panel = QFrame()
        panel.setObjectName("Panel")
        panel_layout = QVBoxLayout(panel)
        self.selected_path = QLabel("No folder selected")
        self.selected_path.setWordWrap(True)
        self.selected_path.setObjectName("Muted")
        panel_layout.addWidget(QLabel("1. Select the folder that contains the files you are authorized to inspect."))
        panel_layout.addWidget(self.selected_path)
        controls = QHBoxLayout()
        self.choose_button = QPushButton("Browse folder")
        self.choose_button.clicked.connect(self.choose_folder)
        self.scan_button = QPushButton("Start scan")
        self.scan_button.setObjectName("Primary")
        self.scan_button.clicked.connect(self.start_scan)
        self.rules_button = QPushButton("Load custom rules")
        self.rules_button.setToolTip("Optional: load a JSON file containing your own detection rules.")
        self.rules_button.clicked.connect(self.choose_rules)
        self.stop_button = QPushButton("Stop scan")
        self.stop_button.setEnabled(False)
        self.stop_button.clicked.connect(self.stop_scan)
        controls.addWidget(self.choose_button)
        controls.addWidget(self.scan_button)
        controls.addWidget(self.stop_button)
        controls.addWidget(self.rules_button)
        controls.addStretch()
        panel_layout.addLayout(controls)
        self.progress = QProgressBar()
        self.progress.setRange(0, 100)
        self.progress.setValue(0)
        panel_layout.addWidget(self.progress)
        self.scan_status = QLabel("Ready to scan")
        self.scan_status.setObjectName("Muted")
        panel_layout.addWidget(self.scan_status)
        panel_layout.addWidget(QLabel("ShellHunt reads supported script files only. It does not run, edit, or delete them."))
        layout.addWidget(panel)
        layout.addStretch()
        return page

    def _build_findings(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(14)
        header = QHBoxLayout()
        header.addLayout(self._heading("Scan Findings", "Review flagged files, severity and detection evidence."))
        header.addStretch()
        self.filter_box = QComboBox()
        self.filter_box.addItems(["All risk levels", "High", "Medium", "Low", "No indicators"])
        self.filter_box.currentTextChanged.connect(self.populate_table)
        self.filter_box.setToolTip("Show results by risk level.")
        header.addWidget(self.filter_box)
        export = QPushButton("Export reports")
        export.clicked.connect(self.export_reports)
        header.addWidget(export)
        layout.addLayout(header)
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("Search by file name, finding, or evidence…")
        self.search_box.setClearButtonEnabled(True)
        self.search_box.textChanged.connect(self.populate_table)
        layout.addWidget(self.search_box)
        self.results_hint = QLabel("Tip: double-click a row to inspect the detection evidence and line number.")
        self.results_hint.setObjectName("Muted")
        layout.addWidget(self.results_hint)
        self.findings_table = QTableWidget(0, 5)
        self.findings_table.setHorizontalHeaderLabels(["File", "Risk", "Score", "Findings", "SHA-256"])
        self.findings_table.setAlternatingRowColors(True)
        self.findings_table.setWordWrap(True)
        self.findings_table.setToolTip("Double-click any result to view its detection details.")
        self.findings_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.findings_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.findings_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        self.findings_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.findings_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.findings_table)
        self.findings_table.cellDoubleClicked.connect(self.show_finding_details)
        return page

    def _log_activity(self, icon: str, text: str):
        self.activity_events.insert(0, (icon, text, datetime.now()))
        del self.activity_events[4:]
        self._render_activity()

    def _render_activity(self):
        for index, label in enumerate(self.recent_activity_labels):
            if index < len(self.activity_events):
                icon, text, when = self.activity_events[index]
                label.setText(f"{icon}  {text}    •    Today, {when:%I:%M %p}")
                label.setStyleSheet("color:#dce7f5;")
            else:
                label.setText("•  No scan activity yet" if not self.activity_events else "")
                label.setStyleSheet("color:#8294ad;")

    def show_changelog(self):
        QMessageBox.information(
            self, f"ShellHunt-Pro v{APP_VERSION} — Unreleased",
            "• Reference-matched neon dashboard using real scan data only\n"
            "• CI --fail-on exit codes, SARIF 2.1.0 export, allowlist\n"
            "• Context signals no longer flag otherwise clean files\n"
            "• HTML reports include finding line numbers\n"
            "• Windows installer EXE bundles this identical GUI source\n\n"
            "Full history: CHANGELOG.md in the repository.")

    def choose_folder(self, stay_on_overview: bool = False):
        folder = QFileDialog.getExistingDirectory(self, "Select folder to scan")
        if folder:
            self.scan_root = Path(folder)
            self.selected_path.setText(str(self.scan_root))
            self.quick_path.setText(str(self.scan_root))
            self._log_activity("📁", f"Folder selected: {self.scan_root.name}")
            if not stay_on_overview:
                self._navigate(1)

    def choose_rules(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Select custom rules", "", "JSON rules (*.json)")
        if file_name:
            try:
                load_rules(Path(file_name))
                self.rules_path = Path(file_name)
                self.quick_rules_label.setText(f"Rules: {self.rules_path.name}")
                self._set_scan_status(f"Custom rules loaded: {self.rules_path.name}")
                self._log_activity("⬡", "Custom rules loaded")
            except Exception as exc:
                QMessageBox.critical(self, "Invalid rules", str(exc))

    def _set_scan_status(self, text: str):
        self.scan_status.setText(text)
        self.quick_status.setText(text)

    def _sync_scan_controls(self, scanning: bool):
        for button in (self.scan_button, self.quick_scan_button,
                       self.choose_button, self.quick_choose_button,
                       self.rules_button, self.quick_rules_button):
            button.setEnabled(not scanning)
        self.stop_button.setEnabled(scanning)
        self.quick_stop_button.setEnabled(scanning)

    def _set_progress(self, value: int, maximum: int):
        for bar in (self.progress, self.quick_progress):
            bar.setRange(0, maximum)
            bar.setValue(value)

    def start_scan(self, origin: str = "scanner"):
        if self.scan_root is None:
            self.choose_folder(stay_on_overview=origin == "overview")
        if self.scan_root is None:
            return
        if self.thread is not None and self.thread.isRunning():
            return
        self.scan_origin = origin
        self.scan_started_at = datetime.now()
        self._scan_started_mono = time.monotonic()
        self.scan_duration_s = None
        self._sync_scan_controls(scanning=True)
        self._set_progress(0, 100)
        self.cancel_event = Event()
        self._set_scan_status("Preparing scan…")
        self.ready_label.setText("●  Scanning…")
        self._log_activity("ϟ", "Scan started")
        self.statusBar().showMessage(f"Scanning {self.scan_root}")
        self.thread = QThread()
        self.worker = ScanWorker(self.scan_root, self.rules_path, self.cancel_event)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.scan_finished)
        self.worker.failed.connect(self.scan_failed)
        self.worker.progress.connect(self.update_scan_progress)
        self.worker.stopped.connect(lambda: self._set_scan_status("Stopped by user • Partial results are shown below"))
        self.worker.finished.connect(self.thread.quit)
        self.worker.failed.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.worker.failed.connect(self.worker.deleteLater)
        self.thread.finished.connect(self._thread_cleanup)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def stop_scan(self):
        if self.cancel_event is not None:
            self.cancel_event.set()
            self.stop_button.setEnabled(False)
            self.quick_stop_button.setEnabled(False)
            self._set_scan_status("Stopping safely… finishing the current file")
            self.statusBar().showMessage("Stop requested; waiting for the current file operation to finish.")

    def update_scan_progress(self, done: int, total: int, current: str):
        if total > 0:
            self._set_progress(min(done, total), total)
            self._set_scan_status(f"Scanning {done:,} / {total:,} files • {current}")
        else:
            self._set_progress(1, 1)
            self._set_scan_status("No supported files found" if current == "Complete" else current)

    def _reset_scan_controls(self):
        self._sync_scan_controls(scanning=False)
        self._set_progress(100, 100)

    def scan_finished(self, results):
        self.results = results
        self.last_scan_at = datetime.now()
        if self._scan_started_mono is not None:
            self.scan_duration_s = max(0.0, time.monotonic() - self._scan_started_mono)
        self._reset_scan_controls()
        was_stopped = self.cancel_event is not None and self.cancel_event.is_set()
        self._set_scan_status(f"Stopped • {len(results)} partial results" if was_stopped else f"Completed • {len(results)} supported files inspected")
        self.ready_label.setText("●  Ready for Scan")
        flagged_count = sum(1 for r in results if r.score > 0)
        self._log_activity("✓", f"Scan {'stopped' if was_stopped else 'completed'} — {len(results):,} files, {flagged_count:,} with indicators")
        self.statusBar().showMessage("Partial results ready for review." if was_stopped else "Scan completed. Review findings before taking action.")
        self.refresh_summary()
        self.populate_table()
        # Overview scans stay on Overview so the full Scan Report is visible;
        # File Scanner scans keep the previous jump to Findings.
        self._navigate(0 if self.scan_origin == "overview" else 2)

    def scan_failed(self, message: str):
        self.ready_label.setText("●  Ready for Scan")
        self._log_activity("⚠", "Scan failed")
        self._reset_scan_controls()
        self._set_scan_status("Scan failed")
        self.statusBar().showMessage("Scan failed")
        QMessageBox.critical(self, "Scan failed", message)

    def _thread_cleanup(self):
        self.thread = None
        self.worker = None
        self.cancel_event = None

    def _animate_chart_bar(self, bar, value):
        animation = QPropertyAnimation(bar, b"value", self)
        animation.setDuration(520)
        animation.setStartValue(bar.value())
        animation.setEndValue(value)
        animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        animation.start()
        self.chart_animations.append(animation)

    def _refresh_scan_report(self, flagged, risk_counts):
        """Populate the Overview Scan Report from real results only."""
        total = len(self.results)
        if self.last_scan_at is None:
            self.report_verdict.setText("Run a scan to generate the full report")
            self.report_verdict.setStyleSheet(
                "color:#a9c3e2; background:#0d1d36; border:1px solid #24466e;")
            for value in self.report_stats.values():
                value.setText("—")
            self.report_meta.setText(
                "No scan yet — verdict, full statistics, top findings and export "
                "will appear here after your first scan.")
            self.report_table.setRowCount(0)
            return
        clean = total - len(flagged)
        indicators = sum(len(r.findings) for r in self.results)
        highest = max((r.score for r in self.results), default=0)
        average = (sum(r.score for r in flagged) / len(flagged)) if flagged else 0.0
        if risk_counts["High"]:
            verdict = (f"⚠  High-risk findings require immediate review — "
                       f"{risk_counts['High']:,} High, {len(flagged):,} flagged of {total:,} files")
            style = "color:#ffb3c2; background:#33101c; border:1px solid #8a2440;"
        elif flagged:
            verdict = (f"◈  Review recommended — {len(flagged):,} of {total:,} files flagged "
                       f"({risk_counts['Medium']:,} Medium, {risk_counts['Low']:,} Low)")
            style = "color:#ffd9a0; background:#2e2110; border:1px solid #8a6424;"
        else:
            verdict = f"✓  No indicators found in {total:,} scanned files — review still advised"
            style = "color:#8ff0cd; background:#07231f; border:1px solid #0d7a5c;"
        self.report_verdict.setText(verdict)
        self.report_verdict.setStyleSheet(style)
        duration = f"{self.scan_duration_s:.1f}s" if self.scan_duration_s is not None else "—"
        values = {
            "scanned": format_count(total),
            "clean": f"{clean:,} ({100 * clean / total:.0f}%)" if total else "0",
            "flagged": f"{len(flagged):,} ({100 * len(flagged) / total:.0f}%)" if total else "0",
            "indicators": format_count(indicators),
            "highest": f"{highest}/100",
            "average": f"{average:.1f}/100" if flagged else "—",
            "duration": duration,
            "rules": self.rules_path.name if self.rules_path else "Default",
        }
        for key, text in values.items():
            self.report_stats[key].setText(text)
        started = f"{self.scan_started_at:%I:%M:%S %p}" if self.scan_started_at else "—"
        self.report_meta.setText(
            f"Folder: {self.scan_root.name if self.scan_root else '—'}   •   Started {started}   •   "
            f"Finished {self.last_scan_at:%I:%M:%S %p}   •   "
            f"High {risk_counts['High']:,} / Medium {risk_counts['Medium']:,} / Low {risk_counts['Low']:,}")
        top = sorted(flagged, key=lambda r: r.score, reverse=True)[:5]
        self.report_table.setRowCount(len(top))
        risk_colors = {"High": "#ff5c7a", "Medium": "#ffa51f", "Low": "#08d69b"}
        for row, result in enumerate(top):
            categories = []
            for finding in result.findings:
                if finding.category not in categories:
                    categories.append(finding.category)
            cells = [result.path, result.risk, str(result.score),
                     ", ".join(categories[:3]) or "—"]
            for col, text in enumerate(cells):
                item = QTableWidgetItem(text)
                item.setToolTip(result.path)
                if col == 0:
                    item.setData(Qt.ItemDataRole.UserRole, result.path)
                if col == 1:
                    item.setForeground(QColor(risk_colors.get(result.risk, "#e7edf7")))
                    item.setFont(QFont("Segoe UI", 10, QFont.Weight.Bold))
                self.report_table.setItem(row, col, item)
            self.report_table.setRowHeight(row, 19)

    def refresh_summary(self):
        flagged = [r for r in self.results if r.score > 0]
        total = len(self.results)
        risk_counts = {name: sum(r.risk == name for r in flagged) for name in ("High", "Medium", "Low")}
        scores = [r.score for r in self.results]
        self.card_scanned.set_value(total, "Supported files inspected" if total else "No scan yet", scores)
        self.card_flagged.set_value(len(flagged), share_text(len(flagged), total), [r.score for r in flagged])
        for card, name in ((self.card_high, "High"), (self.card_medium, "Medium"), (self.card_low, "Low")):
            card.set_value(risk_counts[name], share_text(risk_counts[name], len(flagged), "of flagged files"),
                           [r.score for r in flagged if r.risk == name])
        self.risk_trend.set_values([r.score for r in flagged[:20]])
        self.risk_donut.set_counts(risk_counts)
        risk_total = max(1, sum(risk_counts.values()))
        for name, count_label in self.risk_legend.items():
            count = risk_counts[name]
            count_label.setText(f"{count:,}  •  {100 * count / risk_total:.1f}%")
        # Findings badge: real flagged count, hidden before any scan.
        if flagged:
            self.findings_badge.setText(format_count(len(flagged)))
            self.findings_badge.show()
        else:
            self.findings_badge.hide()
        # Honest status wording from real results — never an absolute safety claim.
        if self.last_scan_at is None:
            self.dashboard_status.setText("●  LOCAL  |  READ-ONLY  |  Last scan: —")
            self.system_title.setText("◈  No scan yet")
            self.system_detail.setText("Last scan: —\nRun a scan to see real results.")
        else:
            stamp = f"Today, {self.last_scan_at:%I:%M %p}"
            self.dashboard_status.setText(f"●  LOCAL  |  READ-ONLY  |  Last scan: {stamp}")
            if risk_counts["High"]:
                self.system_title.setText("⚠  Review High findings")
            elif flagged:
                self.system_title.setText("◈  Last scan complete")
            else:
                self.system_title.setText("✓  No indicators found")
            self.system_detail.setText(
                f"Last scan: {stamp}\n{total:,} files • {len(flagged):,} with indicators")
        self._refresh_scan_report(flagged, risk_counts)

    def populate_table(self):
        if not hasattr(self, "findings_table"):
            return
        selected = self.filter_box.currentText() if hasattr(self, "filter_box") else "All risk levels"
        if selected == "No indicators":
            visible = [r for r in self.results if r.score == 0 and not r.error]
        elif selected == "All risk levels":
            visible = self.results
        else:
            visible = [r for r in self.results if r.risk == selected]
        query = self.search_box.text().strip().casefold() if hasattr(self, "search_box") else ""
        if query:
            visible = [r for r in visible if query in r.path.casefold() or query in (r.error or "").casefold() or any(query in (f.category + " " + f.description + " " + f.evidence).casefold() for f in r.findings)]
        self.visible_results = visible
        self.results_hint.setText(f"Showing {len(visible)} of {len(self.results)} scanned files • Double-click a row for evidence and line numbers.")
        self.findings_table.setRowCount(len(visible))
        for row, result in enumerate(visible):
            findings = "; ".join(f"{f.category}: {f.description}" for f in result.findings) or (result.error or "No indicators")
            values = [result.path, result.risk, str(result.score), findings, result.sha256[:16] if result.sha256 else "—"]
            for col, value in enumerate(values):
                item = QTableWidgetItem(value)
                if col == 1:
                    item.setForeground(Qt.GlobalColor.red if result.risk == "High" else Qt.GlobalColor.yellow if result.risk == "Medium" else Qt.GlobalColor.green)
                self.findings_table.setItem(row, col, item)
        self.findings_table.resizeRowsToContents()

    def show_finding_details(self, row: int, _column: int):
        path_item = self.findings_table.item(row, 0)
        if not path_item:
            return
        result = next((r for r in self.results if r.path == path_item.text()), None)
        if result is None:
            return
        details = [f"File: {result.path}", f"Risk: {result.risk}", f"Score: {result.score}/100", f"SHA-256: {result.sha256 or 'Unavailable'}", ""]
        for finding in result.findings:
            details.append(f"[{finding.category}] {finding.description}")
            if finding.line:
                details.append(f"Line: {finding.line}")
            if finding.evidence:
                details.append(f"Evidence: {finding.evidence}")
            details.append("")
        if result.error:
            details.append(f"Note: {result.error}")
        QMessageBox.information(self, "Finding details", "\n".join(details) or "No additional details.")

    def export_reports(self):
        if not self.results or self.scan_root is None:
            QMessageBox.information(self, "No scan results", "Run a scan before exporting reports.")
            return
        prefix, _ = QFileDialog.getSaveFileName(self, "Export report (choose filename prefix)", "shellhunt-report", "Report prefix (*)")
        if not prefix:
            return
        try:
            report = build_report(self.scan_root, self.results)
            target = Path(prefix)
            write_json_report(report, target.with_suffix(".json"))
            write_text_report(report, target.with_suffix(".txt"))
            write_html_report(report, target.with_suffix(".html"))
            QMessageBox.information(self, "Reports exported", f"Reports saved:\n{target.with_suffix('.json')}\n{target.with_suffix('.txt')}\n{target.with_suffix('.html')}")
        except Exception as exc:
            QMessageBox.critical(self, "Export failed", str(exc))

    def show_help(self):
        guide = """BEFORE YOU START
Use ShellHunt only on folders you own or are authorized to inspect. Start with the included lab_webroot folder to learn the interface.

1. SELECT A FOLDER
Open File Scanner, choose Browse folder, and select a website root, project folder, or safe test directory.

2. OPTIONAL CUSTOM RULES
Choose Load custom rules and select a JSON rules file. This is optional; built-in rules load automatically. Invalid rules are rejected with an error message.

3. RUN THE SCAN
Press Start scan. The scan runs in the background and reports file progress. Stop scan requests a safe stop between file operations; partial results can still be reviewed.

4. REVIEW FINDINGS
Open Findings. Use the risk dropdown and search box to narrow results. Double-click a row to inspect categories, line numbers, evidence snippets, and the SHA-256 fingerprint.

5. EXPORT REPORTS
Choose Export reports to save JSON, TXT, and HTML reports. Store reports securely because paths and evidence snippets may contain sensitive information.

RISK GUIDE
High (60–100): review first. Medium (30–59): investigate. Low (1–29): lower-priority indicator. Zero: no configured indicator detected. Scores are heuristic triage priorities, not malware probabilities. No finding does not prove a file is safe.

SAFETY
ShellHunt reads supported files only. It does not execute, edit, delete, or quarantine scanned files. See USER_GUIDE.md in the repository for the full guide."""
        QMessageBox.information(self, "ShellHunt — Quick User Guide", guide)

    def show_about(self):
        QMessageBox.about(self, "About ShellHunt", f"{APP_NAME} v{APP_VERSION}\n\nDefensive static-analysis desktop interface.\nScanned files are not executed or modified.")


def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_STYLE)
    app.setFont(QFont("Segoe UI", 10))
    window = ShellHuntWindow()
    window.setWindowOpacity(0.0)
    window.show()
    fade = QPropertyAnimation(window, b"windowOpacity", window)
    fade.setDuration(520)
    fade.setStartValue(0.0)
    fade.setEndValue(1.0)
    fade.setEasingCurve(QEasingCurve.Type.OutCubic)
    fade.start()
    window._fade_animation = fade
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
