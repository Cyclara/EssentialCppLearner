"""
文件管理核心：模式切换 + 脏位追踪 + 磁盘 I/O + 最近文件列表。

两种文档模式：
- CHAPTER：浏览章节示例（可随意改，不保存回章节目录）
- FILE：    用户自己的文件，支持保存到磁盘

FileManager 只维护状态，不碰 UI；信号由 MainWindow 接住去更新 ModeBar
和标题栏。
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from PySide6.QtCore import QObject, Signal

from core.paths import recent_files_path, workspace_dir
from core.settings import Settings


MODE_CHAPTER = "chapter"
MODE_FILE = "file"

# 新建文件的默认模板（避免新手对空白编辑器无从下手）
DEFAULT_CPP_TEMPLATE = """// hello.cpp
#include <iostream>
using namespace std;

int main()
{
    cout << "Hello, C++!" << endl;
    return 0;
}
"""

DEFAULT_C_TEMPLATE = """/* hello.c */
#include <stdio.h>

int main(void)
{
    printf("Hello, C!\\n");
    return 0;
}
"""


class RecentFiles:
    """最近文件列表，最多 10 条，自动去已不存在的。"""

    MAX = 10

    def __init__(self) -> None:
        self._path = recent_files_path()
        self._items: list[str] = []
        self._load()

    def _load(self) -> None:
        if self._path.exists():
            try:
                data = json.loads(self._path.read_text(encoding="utf-8"))
                if isinstance(data, list):
                    self._items = [str(x) for x in data]
            except Exception:
                self._items = []
        self.prune()

    def save(self) -> None:
        try:
            self._path.write_text(
                json.dumps(self._items, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except Exception:
            pass

    def prune(self) -> None:
        self._items = [p for p in self._items if Path(p).exists()]
        self.save()

    def items(self) -> list[str]:
        return list(self._items)

    def add(self, path: str) -> None:
        norm = str(Path(path).resolve())
        self._items = [p for p in self._items if str(Path(p).resolve()) != norm]
        self._items.insert(0, norm)
        self._items = self._items[: self.MAX]
        self.save()

    def clear(self) -> None:
        self._items = []
        self.save()


class FileManager(QObject):
    """文档模式 + 脏位的单一真相。"""

    mode_changed = Signal(str, str)   # (mode, display_title)
    dirty_changed = Signal(bool)

    def __init__(self) -> None:
        super().__init__()
        self.mode: str = MODE_CHAPTER
        self.current_path: Optional[str] = None
        self.chapter_title: str = ""
        self._baseline: str = ""
        self._dirty: bool = False
        self._settings = Settings()
        self._untitled_counter: int = 0

    # --- helpers ---

    @property
    def dirty(self) -> bool:
        return self._dirty

    def is_file_mode(self) -> bool:
        return self.mode == MODE_FILE

    def display_title(self) -> str:
        if self.mode == MODE_CHAPTER:
            return self.chapter_title or "（未选择章节）"
        if self.current_path is None:
            self._untitled_counter = self._untitled_counter or 1
            return f"未命名-{self._untitled_counter}.cpp"
        return Path(self.current_path).name

    def last_dir(self) -> str:
        v = self._settings.get("last_dir")
        if v and Path(v).exists():
            return v
        return str(workspace_dir())

    def remember_dir(self, path: str) -> None:
        d = str(Path(path).resolve().parent)
        self._settings.set("last_dir", d)

    # --- mode transitions ---

    def enter_chapter(self, title: str, content: str) -> None:
        self.mode = MODE_CHAPTER
        self.chapter_title = title
        self.current_path = None
        self._set_baseline(content)
        self.mode_changed.emit(self.mode, title)

    def new_untitled(self, template: str = DEFAULT_CPP_TEMPLATE) -> str:
        """进入 FILE 模式，返回模板内容供编辑器加载。"""
        self.mode = MODE_FILE
        self.current_path = None
        self._untitled_counter += 1
        self._set_baseline(template)
        self.mode_changed.emit(self.mode, self.display_title())
        return template

    def open_path(self, path: str) -> str:
        """打开磁盘文件，返回文件内容供编辑器加载。"""
        text = Path(path).read_text(encoding="utf-8")
        self.mode = MODE_FILE
        self.current_path = str(Path(path).resolve())
        self._set_baseline(text)
        self.remember_dir(self.current_path)
        self.mode_changed.emit(self.mode, self.display_title())
        return text

    def save_to_current(self, text: str) -> bool:
        """保存到 current_path；返回是否成功。若没有路径应先调 save_as。"""
        if self.mode != MODE_FILE or not self.current_path:
            return False
        Path(self.current_path).write_text(text, encoding="utf-8")
        self._set_baseline(text)
        return True

    def save_as(self, path: str, text: str) -> None:
        Path(path).write_text(text, encoding="utf-8")
        self.mode = MODE_FILE
        self.current_path = str(Path(path).resolve())
        self._set_baseline(text)
        self.remember_dir(self.current_path)
        self.mode_changed.emit(self.mode, self.display_title())

    # --- dirty tracking ---

    def update_dirty(self, current_text: str) -> None:
        new_dirty = current_text != self._baseline
        if new_dirty != self._dirty:
            self._dirty = new_dirty
            self.dirty_changed.emit(self._dirty)

    def _set_baseline(self, text: str) -> None:
        self._baseline = text
        if self._dirty:
            self._dirty = False
            self.dirty_changed.emit(False)
