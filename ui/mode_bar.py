"""
文档模式条：显示在编辑器上方，告诉用户"现在正在看什么"。

两种视觉状态，通过 QSS property 选择器切换：
    [mode="chapter"] 蓝灰底 —— 章节示例（修改不保存回章节）
    [mode="file"]    中性灰 —— 我的文件（Ctrl+S 直接存盘）

未保存修改时右侧显示 ● 实心点。
"""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QSizePolicy


class ModeBar(QFrame):
    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("modeBar")
        self.setFixedHeight(32)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 12, 0)
        layout.setSpacing(8)

        self._icon = QLabel("📖")
        self._icon.setObjectName("modeBarIcon")
        self._icon.setFixedWidth(20)

        self._title = QLabel("（未选择）")
        self._title.setObjectName("modeBarTitle")
        self._title.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        self._title.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)

        self._dirty_dot = QLabel("")
        self._dirty_dot.setObjectName("modeBarDirty")
        self._dirty_dot.setFixedWidth(20)
        self._dirty_dot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._hint = QLabel("")
        self._hint.setObjectName("modeBarHint")
        self._hint.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        layout.addWidget(self._icon)
        layout.addWidget(self._title)
        layout.addWidget(self._dirty_dot)
        layout.addWidget(self._hint)

        self.set_chapter("（未选择章节）")

    def set_chapter(self, title: str) -> None:
        self._icon.setText("📖")
        self._title.setText(f"章节示例 · {title}")
        self._title.setToolTip(title)
        self._hint.setText("修改仅为练习，不会覆盖章节")
        self._apply_mode("chapter")
        self.set_dirty(False)

    def set_file(self, path_or_untitled: str, path: str | None = None) -> None:
        self._icon.setText("📝")
        if path:
            name = Path(path).name
            self._title.setText(f"{name}")
            self._title.setToolTip(path)
        else:
            self._title.setText(f"{path_or_untitled}（未保存到磁盘）")
            self._title.setToolTip("尚未保存 —— 按 Ctrl+S 选择保存位置")
        self._hint.setText("Ctrl+S 保存")
        self._apply_mode("file")

    def set_dirty(self, dirty: bool) -> None:
        self._dirty_dot.setText("●" if dirty else "")

    def _apply_mode(self, mode: str) -> None:
        self.setProperty("mode", mode)
        self.style().unpolish(self)
        self.style().polish(self)
        for child in (self._icon, self._title, self._dirty_dot, self._hint):
            child.setProperty("mode", mode)
            child.style().unpolish(child)
            child.style().polish(child)
