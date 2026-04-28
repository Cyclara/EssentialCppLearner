"""
角落浮现的 Toast 通知（成就解锁 / 成功提示）。

特性：
- 从主窗口右上角滑入（QPropertyAnimation 控制 pos）
- 淡入 / 停留 / 淡出（QGraphicsOpacityEffect 控制透明度）
- 可连续触发，新的会替换旧的（互不干扰）
- 点击可立即关闭
"""
from __future__ import annotations

from PySide6.QtCore import (
    QEasingCurve,
    QPoint,
    QPropertyAnimation,
    Qt,
    QTimer,
)
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import (
    QFrame,
    QGraphicsOpacityEffect,
    QHBoxLayout,
    QLabel,
    QVBoxLayout,
    QWidget,
)


class Toast(QFrame):
    """一个生命周期自管理的浮窗。显示 3 秒后自动消失。"""

    MARGIN_TOP = 16
    MARGIN_RIGHT = 24
    DISPLAY_MS = 3000
    ANIM_MS = 260

    def __init__(self, parent: QWidget, icon: str, title: str, text: str) -> None:
        super().__init__(parent)
        self.setObjectName("toast")
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.setFixedWidth(320)

        self._build(icon, title, text)

        self._opacity = QGraphicsOpacityEffect(self)
        self._opacity.setOpacity(0.0)
        self.setGraphicsEffect(self._opacity)

        self._fade = QPropertyAnimation(self._opacity, b"opacity", self)
        self._fade.setDuration(self.ANIM_MS)
        self._fade.setEasingCurve(QEasingCurve.Type.OutCubic)

        self._slide = QPropertyAnimation(self, b"pos", self)
        self._slide.setDuration(self.ANIM_MS)
        self._slide.setEasingCurve(QEasingCurve.Type.OutCubic)

        self._close_timer = QTimer(self)
        self._close_timer.setSingleShot(True)
        self._close_timer.timeout.connect(self._start_hide)

    def _build(self, icon: str, title: str, text: str) -> None:
        wrap = QHBoxLayout(self)
        wrap.setContentsMargins(14, 12, 14, 12)
        wrap.setSpacing(12)

        icon_lbl = QLabel(icon)
        icon_lbl.setObjectName("toastIcon")
        icon_lbl.setFixedWidth(28)
        icon_lbl.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)

        right = QVBoxLayout()
        right.setSpacing(2)
        title_lbl = QLabel(title)
        title_lbl.setObjectName("toastTitle")
        title_lbl.setWordWrap(True)
        text_lbl = QLabel(text)
        text_lbl.setObjectName("toastText")
        text_lbl.setWordWrap(True)
        right.addWidget(title_lbl)
        right.addWidget(text_lbl)

        wrap.addWidget(icon_lbl)
        wrap.addLayout(right, 1)

    def show_at_corner(self) -> None:
        parent = self.parentWidget()
        if parent is None:
            self.show()
            return

        self.adjustSize()
        target_x = parent.width() - self.width() - self.MARGIN_RIGHT
        target_y = self.MARGIN_TOP
        start_x = target_x
        start_y = self.MARGIN_TOP - 24  # 从稍上方滑入

        self.move(start_x, start_y)
        self.show()
        self.raise_()

        self._fade.stop()
        self._fade.setStartValue(0.0)
        self._fade.setEndValue(1.0)
        self._fade.start()

        self._slide.stop()
        self._slide.setStartValue(QPoint(start_x, start_y))
        self._slide.setEndValue(QPoint(target_x, target_y))
        self._slide.start()

        self._close_timer.start(self.DISPLAY_MS)

    def _start_hide(self) -> None:
        self._fade.stop()
        self._fade.setStartValue(self._opacity.opacity())
        self._fade.setEndValue(0.0)
        self._fade.finished.connect(self.close)
        self._fade.start()

    def mousePressEvent(self, event) -> None:  # type: ignore[override]
        if event.button() == Qt.MouseButton.LeftButton:
            self._close_timer.stop()
            self._start_hide()
        super().mousePressEvent(event)


def show_achievement_toast(parent: QWidget, title: str) -> None:
    """成就解锁的便捷封装。"""
    Toast(parent, icon="🏆", title="成就解锁！", text=title).show_at_corner()


def show_success_toast(parent: QWidget, text: str) -> None:
    Toast(parent, icon="✅", title="成功", text=text).show_at_corner()


def show_info_toast(parent: QWidget, text: str) -> None:
    Toast(parent, icon="💡", title="提示", text=text).show_at_corner()
