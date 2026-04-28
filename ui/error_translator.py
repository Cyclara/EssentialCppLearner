"""
报错翻译面板
"""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from core.error_db import analyze_error


class ErrorItemWidget(QFrame):
    goto_line = Signal(int)

    def __init__(self, line_num, raw_err, rule, parent=None):
        super().__init__(parent)
        self.setObjectName("errorItem")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)

        header = QHBoxLayout()
        cat_label = QLabel(f"[{rule.category}] {rule.plain_zh}")
        cat_label.setObjectName("errorItemHeader")
        cat_label.setWordWrap(True)
        header.addWidget(cat_label, 1)

        if line_num:
            btn = QPushButton(f"📍 跳转到第 {line_num} 行")
            btn.setObjectName("gotoLineBtn")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda: self.goto_line.emit(line_num))
            header.addWidget(btn)

        layout.addLayout(header)

        hint_str = "💡 可能原因：\n" + "\n".join([f"  · {h}" for h in rule.hint])
        hint_label = QLabel(hint_str)
        hint_label.setObjectName("errorItemHint")
        hint_label.setWordWrap(True)
        layout.addWidget(hint_label)

        if rule.example_fix:
            ex_label = QLabel(f"🔧 修正对比：\n{rule.example_fix}")
            ex_label.setObjectName("errorItemFix")
            ex_label.setWordWrap(True)
            layout.addWidget(ex_label)


class ErrorTranslatorPanel(QWidget):
    goto_line = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(4)

        self.title = QLabel("🤖 错误翻译助手")
        self.title.setObjectName("errorPanelTitle")
        self.layout.addWidget(self.title)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QScrollArea.Shape.NoFrame)

        self.container = QWidget()
        self.container_layout = QVBoxLayout(self.container)
        self.container_layout.setContentsMargins(0, 0, 0, 0)
        self.container_layout.setSpacing(4)
        self.container_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.scroll.setWidget(self.container)
        self.layout.addWidget(self.scroll)
        self.hide()

    def translate(self, stderr_output: str):
        # 清掉旧条目
        for i in reversed(range(self.container_layout.count())):
            widget_item = self.container_layout.itemAt(i).widget()
            if widget_item:
                widget_item.setParent(None)

        results = analyze_error(stderr_output)
        if not results and "error:" in stderr_output:
            lbl = QLabel("未能从错误库里匹配翻译。请看终端上方的红字原文哦。")
            lbl.setObjectName("errorItemHint")
            self.container_layout.addWidget(lbl)
            self.show()
            return

        if not results:
            self.hide()
            return

        for line_num, raw, rule in results:
            w = ErrorItemWidget(line_num, raw, rule)
            w.goto_line.connect(self.goto_line.emit)
            self.container_layout.addWidget(w)

        self.show()
