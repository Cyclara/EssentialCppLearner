"""
C++ / C 语法高亮组件。
"""
from __future__ import annotations

from PySide6.QtCore import QRegularExpression
from PySide6.QtGui import QSyntaxHighlighter, QTextCharFormat, QFont, QColor

class CppHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._rules: list[tuple[QRegularExpression, QTextCharFormat]] = []

        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#569cd6"))
        keyword_format.setFontWeight(QFont.Weight.Bold)
        keywords = ["auto", "bool", "break", "case", "char", "class", "const", "continue", "default", "do", "double", "else", "enum", "float", "for", "if", "int", "long", "namespace", "new", "private", "protected", "public", "return", "short", "static", "struct", "switch", "template", "this", "void", "while", "std"]
        for kw in keywords:
            self._rules.append((QRegularExpression(rf"\b{kw}\b"), keyword_format))

        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#ce9178"))
        self._rules.append((QRegularExpression(r"\".*?\""), string_format))

        preproc_format = QTextCharFormat()
        preproc_format.setForeground(QColor("#c586c0"))
        self._rules.append((QRegularExpression(r"^\s*#[a-zA-Z]+"), preproc_format))

        self._comment_format = QTextCharFormat()
        self._comment_format.setForeground(QColor("#6a9955"))
        self._comment_format.setFontItalic(True)
        self._rules.append((QRegularExpression(r"//[^\n]*"), self._comment_format))

    def highlightBlock(self, text: str) -> None:
        for pattern, fmt in self._rules:
            it = pattern.globalMatch(text)
            while it.hasNext():
                m = it.next()
                self.setFormat(m.capturedStart(), m.capturedLength(), fmt)
