"""
主窗口聚合
"""
from __future__ import annotations

import json
import os
import random
from pathlib import Path

from PySide6.QtCore import QEvent, Qt, QSize, QTimer
from PySide6.QtGui import (
    QAction,
    QFont,
    QKeySequence,
    QStandardItem,
    QStandardItemModel,
    QTextCursor,
)
from PySide6.QtWidgets import (
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QSplitter,
    QStatusBar,
    QTextEdit,
    QToolBar,
    QTreeView,
    QVBoxLayout,
    QWidget,
)

from core.file_manager import (
    DEFAULT_C_TEMPLATE,
    DEFAULT_CPP_TEMPLATE,
    FileManager,
    MODE_CHAPTER,
    MODE_FILE,
    RecentFiles,
)
from core.progress import ProgressManager
from core.settings import Settings
from ui.avg_box import AVGDialogueBox
from ui.code_editor import CodeEditor
from ui.error_translator import ErrorTranslatorPanel
from ui.highlighter import CppHighlighter
from ui.md_renderer import md_to_html
from ui.mode_bar import ModeBar
from ui.terminal import Terminal
from ui.toast import show_achievement_toast, show_info_toast, show_success_toast
from utils import resource_path


class MainWindow(QMainWindow):
    _ENCOURAGEMENTS = [
        "太棒了！完美运行，毫无 Bug！✨",
        "漂亮！这一节你已经掌握得很扎实了~",
        "运行成功！继续保持这个节奏！🚀",
        "看来你对 C++ 越来越有感觉了呢！",
        "零 Bug 通过，给你点个大大的赞 👍",
    ]

    _COMPILE_FAIL_HINTS = [
        "编译好像出错了哦，看看终端里的报错信息，是不是少了分号或者拼错单词了？",
        "别灰心~ 编译错误是最好的老师。仔细读读 g++ 的提示！",
    ]

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Essential C++ 学习器")
        self.resize(1500, 900)

        self._settings = Settings()
        self.fm = FileManager()
        self.recent = RecentFiles()

        # 字体大小（全局统一，落盘到 %APPDATA%/.../settings.json）
        self._font_size = self._clamp_font(int(self._settings.get("font_size", 11)))
        self._default_font_size = 11

        self._build_ui()
        self._build_menubar()
        self._build_toolbar()
        self._build_statusbar()
        self._populate_tree()
        self._apply_font_size()

        # Ctrl+滚轮 缩放：监听编辑器和终端的滚轮事件
        for w in (self.code_editor, self.terminal.output_edit, self.terminal.input_edit):
            w.installEventFilter(self)

        self.terminal.run_started.connect(self._on_run_started)
        self.terminal.run_finished.connect(self._on_run_finished)

        self.code_editor.textChanged.connect(self._on_editor_changed)
        self.fm.dirty_changed.connect(self._on_dirty_changed)
        self.fm.mode_changed.connect(self._on_mode_changed)

        # 挂载经验系统信号
        self.pm = ProgressManager()
        self.pm.xp_added.connect(self._on_xp_added)
        self.pm.level_up.connect(self._on_level_up)
        self.pm.achievement_unlocked.connect(self._on_achievement_unlocked)
        self._sync_progress_ui()
        self._update_window_title()

        # 第一次启动时弹一次欢迎 + 快捷键速览（看过即隐）
        QTimer.singleShot(500, self._maybe_show_welcome)

    # ------------------------------------------------------------------
    # UI 搭建
    # ------------------------------------------------------------------

    def _build_ui(self) -> None:
        self.tree = QTreeView()
        self.tree.setHeaderHidden(True)
        self.tree.setObjectName("chapterTree")
        self.tree.setMinimumWidth(240)
        self.tree_model = QStandardItemModel()
        self.tree.setModel(self.tree_model)
        self.tree.clicked.connect(self._on_tree_clicked)

        self.content_view = QTextEdit()
        self.content_view.setReadOnly(True)
        self.content_view.setObjectName("contentView")

        self.avg_box = AVGDialogueBox()

        center_splitter = QSplitter(Qt.Orientation.Vertical)
        center_splitter.addWidget(self.content_view)
        center_splitter.addWidget(self.avg_box)
        center_splitter.setStretchFactor(0, 1)
        center_splitter.setStretchFactor(1, 0)
        center_splitter.setSizes([700, 140])

        self.code_editor = CodeEditor()
        editor_font = QFont("Consolas", 11)
        editor_font.setStyleHint(QFont.StyleHint.Monospace)
        self.code_editor.setFont(editor_font)
        self.code_editor.setTabStopDistance(4 * 8)
        self.highlighter = CppHighlighter(self.code_editor.document())

        self.mode_bar = ModeBar()

        self.terminal = Terminal()
        self.terminal.output_edit.setFont(editor_font)
        self.terminal.input_edit.setFont(editor_font)

        self.error_panel = ErrorTranslatorPanel()
        self.error_panel.goto_line.connect(self._on_goto_line)

        # 编辑器面板：模式条 + 编辑器
        editor_pane = QWidget()
        ep_layout = QVBoxLayout(editor_pane)
        ep_layout.setContentsMargins(0, 0, 0, 0)
        ep_layout.setSpacing(0)
        ep_layout.addWidget(self.mode_bar)
        ep_layout.addWidget(self.code_editor, 1)

        right_splitter = QSplitter(Qt.Orientation.Vertical)
        right_splitter.addWidget(editor_pane)

        terminal_container = QWidget()
        tc_layout = QVBoxLayout(terminal_container)
        tc_layout.setContentsMargins(0, 0, 0, 0)
        tc_layout.setSpacing(0)
        tc_layout.addWidget(self.terminal, 1)
        tc_layout.addWidget(self.error_panel, 0)

        right_splitter.addWidget(self._wrap_with_label("💻 终端输出 (支持交互)", terminal_container))
        right_splitter.setStretchFactor(0, 3)
        right_splitter.setStretchFactor(1, 1)
        right_splitter.setSizes([600, 240])

        main_splitter = QSplitter(Qt.Orientation.Horizontal)
        main_splitter.addWidget(self._wrap_with_label("📚 章节导航", self.tree))
        main_splitter.addWidget(center_splitter)
        main_splitter.addWidget(right_splitter)
        main_splitter.setStretchFactor(0, 0)
        main_splitter.setStretchFactor(1, 2)
        main_splitter.setStretchFactor(2, 2)
        main_splitter.setSizes([260, 620, 620])

        self.setCentralWidget(main_splitter)

    @staticmethod
    def _wrap_with_label(title: str, widget: QWidget) -> QWidget:
        wrapper = QWidget()
        layout = QVBoxLayout(wrapper)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        label = QLabel(title)
        label.setObjectName("paneTitle")
        layout.addWidget(label)
        layout.addWidget(widget, 1)
        return wrapper

    # ------------------------------------------------------------------
    # 菜单栏
    # ------------------------------------------------------------------

    def _build_menubar(self) -> None:
        mb = self.menuBar()

        # --- 文件 ---
        file_menu = mb.addMenu("文件(&F)")

        self.act_new = QAction("新建 C++ 文件", self, shortcut=QKeySequence.StandardKey.New)
        self.act_new.triggered.connect(self._on_new_file)
        file_menu.addAction(self.act_new)

        act_new_c = QAction("新建 C 文件", self)
        act_new_c.triggered.connect(self._on_new_c_file)
        file_menu.addAction(act_new_c)

        self.act_open = QAction("打开...", self, shortcut=QKeySequence.StandardKey.Open)
        self.act_open.triggered.connect(self._on_open_file)
        file_menu.addAction(self.act_open)

        self.act_save = QAction("保存", self, shortcut=QKeySequence.StandardKey.Save)
        self.act_save.triggered.connect(self._on_save)
        file_menu.addAction(self.act_save)

        self.act_save_as = QAction("另存为...", self, shortcut=QKeySequence.StandardKey.SaveAs)
        self.act_save_as.triggered.connect(self._on_save_as)
        file_menu.addAction(self.act_save_as)

        file_menu.addSeparator()

        self.recent_menu = file_menu.addMenu("最近文件")
        self._rebuild_recent_menu()

        file_menu.addSeparator()
        act_exit = QAction("退出", self, shortcut="Alt+F4")
        act_exit.triggered.connect(self.close)
        file_menu.addAction(act_exit)

        # --- 编辑 ---
        edit_menu = mb.addMenu("编辑(&E)")
        for text, key, fn in [
            ("撤销", QKeySequence.StandardKey.Undo, self.code_editor.undo),
            ("重做", QKeySequence.StandardKey.Redo, self.code_editor.redo),
            (None, None, None),
            ("剪切", QKeySequence.StandardKey.Cut, self.code_editor.cut),
            ("复制", QKeySequence.StandardKey.Copy, self.code_editor.copy),
            ("粘贴", QKeySequence.StandardKey.Paste, self.code_editor.paste),
            (None, None, None),
            ("全选", QKeySequence.StandardKey.SelectAll, self.code_editor.selectAll),
        ]:
            if text is None:
                edit_menu.addSeparator()
                continue
            a = QAction(text, self, shortcut=key)
            a.triggered.connect(fn)
            edit_menu.addAction(a)

        # --- 运行 ---
        run_menu = mb.addMenu("运行(&R)")
        self.run_action = QAction("运行", self, shortcut="F5")
        self.run_action.triggered.connect(self._on_run_clicked)
        run_menu.addAction(self.run_action)

        self.stop_action = QAction("终止", self, shortcut="Shift+F5")
        self.stop_action.setEnabled(False)
        self.stop_action.triggered.connect(self._on_stop_clicked)
        run_menu.addAction(self.stop_action)

        act_clear = QAction("清空终端", self)
        act_clear.triggered.connect(lambda: self.terminal.clear())
        run_menu.addAction(act_clear)

        # --- 视图 ---
        view_menu = mb.addMenu("视图(&V)")
        act_zoom_in = QAction("字体放大", self, shortcut=QKeySequence.StandardKey.ZoomIn)
        act_zoom_in.triggered.connect(self.zoom_in)
        view_menu.addAction(act_zoom_in)
        act_zoom_in_alt = QAction("字体放大 (Ctrl+=)", self, shortcut="Ctrl+=")
        act_zoom_in_alt.triggered.connect(self.zoom_in)
        view_menu.addAction(act_zoom_in_alt)

        act_zoom_out = QAction("字体缩小", self, shortcut=QKeySequence.StandardKey.ZoomOut)
        act_zoom_out.triggered.connect(self.zoom_out)
        view_menu.addAction(act_zoom_out)

        act_zoom_reset = QAction("字体重置", self, shortcut="Ctrl+0")
        act_zoom_reset.triggered.connect(self.zoom_reset)
        view_menu.addAction(act_zoom_reset)

        # --- 帮助 ---
        help_menu = mb.addMenu("帮助(&H)")
        act_shortcuts = QAction("快捷键一览", self, shortcut="F1")
        act_shortcuts.triggered.connect(self._on_shortcuts)
        help_menu.addAction(act_shortcuts)
        help_menu.addSeparator()
        act_about = QAction("关于", self)
        act_about.triggered.connect(self._on_about)
        help_menu.addAction(act_about)

    def _rebuild_recent_menu(self) -> None:
        self.recent_menu.clear()
        items = self.recent.items()
        if not items:
            empty = QAction("（暂无）", self)
            empty.setEnabled(False)
            self.recent_menu.addAction(empty)
            return
        for path in items:
            a = QAction(Path(path).name, self)
            a.setToolTip(path)
            a.triggered.connect(lambda _checked=False, p=path: self._open_recent(p))
            self.recent_menu.addAction(a)
        self.recent_menu.addSeparator()
        act_clear = QAction("清空最近记录", self)
        act_clear.triggered.connect(self._clear_recent)
        self.recent_menu.addAction(act_clear)

    # ------------------------------------------------------------------
    # 工具栏、状态栏
    # ------------------------------------------------------------------

    def _build_toolbar(self) -> None:
        tb = QToolBar("Main Toolbar")
        tb.setMovable(False)
        tb.setIconSize(QSize(16, 16))
        self.addToolBar(tb)

        act_new = QAction("📄  新建", self)
        act_new.setToolTip("新建 C++ 文件 (Ctrl+N)")
        act_new.triggered.connect(self._on_new_file)
        tb.addAction(act_new)

        act_open = QAction("📂  打开", self)
        act_open.setToolTip("打开已有文件 (Ctrl+O)")
        act_open.triggered.connect(self._on_open_file)
        tb.addAction(act_open)

        act_save = QAction("💾  保存", self)
        act_save.setToolTip("保存当前文件 (Ctrl+S)")
        act_save.triggered.connect(self._on_save)
        tb.addAction(act_save)

        tb.addSeparator()

        tb_run = QAction("▶  运行", self)
        tb_run.setToolTip("编译并运行 (F5)")
        tb_run.triggered.connect(self._on_run_clicked)
        tb.addAction(tb_run)
        self._tb_run_action = tb_run

        tb_stop = QAction("⏹  终止", self)
        tb_stop.setToolTip("强制结束正在运行的程序 (Shift+F5)")
        tb_stop.triggered.connect(self._on_stop_clicked)
        tb_stop.setEnabled(False)
        tb.addAction(tb_stop)
        self._tb_stop_action = tb_stop

        act_clear_tb = QAction("🗑  清空终端", self)
        act_clear_tb.setToolTip("清空终端里的输出内容")
        act_clear_tb.triggered.connect(lambda: self.terminal.clear())
        tb.addAction(act_clear_tb)

    def _build_statusbar(self) -> None:
        sb = QStatusBar()
        sb.showMessage("就绪  ·  请从左侧选择一节内容开始学习")

        self.level_label = QLabel()
        self.level_label.setFont(QFont("Microsoft YaHei", 9, QFont.Weight.Bold))
        self.level_label.setObjectName("levelLabel")

        self.xp_bar = QProgressBar()
        self.xp_bar.setFixedWidth(150)
        self.xp_bar.setTextVisible(True)

        sb.addPermanentWidget(self.level_label)
        sb.addPermanentWidget(self.xp_bar)
        self.setStatusBar(sb)

    def _sync_progress_ui(self) -> None:
        title = self.pm.get_title_for_level()
        lvl = self.pm.level
        self.level_label.setText(f"🏅 Lv.{lvl} {title}")
        self.xp_bar.setMaximum(self.pm.get_max_xp_for_next_level())
        self.xp_bar.setValue(self.pm.xp)
        self.xp_bar.setFormat("%v / %m XP")

    # ------------------------------------------------------------------
    # 章节树
    # ------------------------------------------------------------------

    def _populate_tree(self) -> None:
        root = self.tree_model.invisibleRootItem()
        try:
            with open(resource_path("chapters/metadata.json"), "r", encoding="utf-8") as f:
                metadata = json.load(f)
        except Exception:
            metadata = {}

        for chapter_title, sections in metadata.items():
            chapter_item = QStandardItem(chapter_title)
            chapter_item.setEditable(False)
            chapter_item.setData(None, Qt.ItemDataRole.UserRole)
            for section_title, rel_path in sections.items():
                section_item = QStandardItem(section_title)
                section_item.setEditable(False)
                section_item.setData(
                    {"title": section_title, "path": rel_path},
                    Qt.ItemDataRole.UserRole,
                )
                chapter_item.appendRow(section_item)
            root.appendRow(chapter_item)
        self.tree.expandAll()

    def _on_tree_clicked(self, index) -> None:
        item = self.tree_model.itemFromIndex(index)
        node_data = item.data(Qt.ItemDataRole.UserRole)
        if not node_data:
            return
        if not self._confirm_discard_if_dirty():
            return

        self.pm.unlock_achievement("chapter_master")

        rel_path = node_data["path"]
        title = node_data["title"]
        base_dir = resource_path(os.path.join("chapters", rel_path))

        try:
            with open(os.path.join(base_dir, "content.md"), "r", encoding="utf-8") as f:
                self.content_view.setHtml(md_to_html(f.read()))
        except Exception:
            self.content_view.setHtml(md_to_html(f"# {title}\n\n（暂无内容）"))

        try:
            with open(os.path.join(base_dir, "dialogue.json"), "r", encoding="utf-8") as f:
                dlg = json.load(f)
                if "dialogues" in dlg:
                    self.avg_box.load_dialogue_array(dlg["dialogues"])
                else:
                    self.avg_box.set_dialogue(dlg.get("text", ""))
        except Exception:
            self.avg_box.set_dialogue("")

        try:
            with open(os.path.join(base_dir, "code.cpp"), "r", encoding="utf-8") as f:
                code = f.read()
        except Exception:
            code = f"// {title}\n// 还没有示例代码，自由发挥吧！\n"

        self._load_into_editor(code)
        self.fm.enter_chapter(title, code)
        self.statusBar().showMessage(f"当前: {title}")

    # ------------------------------------------------------------------
    # 文件菜单动作
    # ------------------------------------------------------------------

    def _on_new_file(self) -> None:
        if not self._confirm_discard_if_dirty():
            return
        template = self.fm.new_untitled(DEFAULT_CPP_TEMPLATE)
        self._load_into_editor(template)

    def _on_new_c_file(self) -> None:
        if not self._confirm_discard_if_dirty():
            return
        template = self.fm.new_untitled(DEFAULT_C_TEMPLATE)
        self._load_into_editor(template)

    def _on_open_file(self) -> None:
        if not self._confirm_discard_if_dirty():
            return
        path, _ = QFileDialog.getOpenFileName(
            self,
            "打开文件",
            self.fm.last_dir(),
            "C/C++ 源码 (*.cpp *.cc *.cxx *.c *.h *.hpp);;所有文件 (*.*)",
        )
        if not path:
            return
        try:
            text = self.fm.open_path(path)
        except Exception as e:
            QMessageBox.warning(self, "打开失败", f"无法读取文件：\n{e}")
            return
        self._load_into_editor(text)
        self.recent.add(path)
        self._rebuild_recent_menu()

    def _open_recent(self, path: str) -> None:
        if not Path(path).exists():
            QMessageBox.information(self, "提示", f"文件已不存在：\n{path}")
            self.recent.prune()
            self._rebuild_recent_menu()
            return
        if not self._confirm_discard_if_dirty():
            return
        try:
            text = self.fm.open_path(path)
        except Exception as e:
            QMessageBox.warning(self, "打开失败", f"无法读取文件：\n{e}")
            return
        self._load_into_editor(text)
        self.recent.add(path)
        self._rebuild_recent_menu()

    def _clear_recent(self) -> None:
        self.recent.clear()
        self._rebuild_recent_menu()

    def _on_save(self) -> bool:
        if self.fm.mode == MODE_CHAPTER:
            QMessageBox.information(
                self,
                "章节示例是只读的",
                "当前正在浏览章节示例，改动不会覆盖章节。\n\n"
                "如果想保留你的修改，请用【另存为...】保存到自己的文件夹 📁。",
            )
            return False
        if self.fm.current_path is None:
            return self._on_save_as()
        try:
            ok = self.fm.save_to_current(self.code_editor.toPlainText())
        except Exception as e:
            QMessageBox.warning(self, "保存失败", f"写入文件时出错：\n{e}")
            return False
        if ok:
            self.statusBar().showMessage(f"✅ 已保存到 {self.fm.current_path}", 3000)
            self.recent.add(self.fm.current_path)
            self._rebuild_recent_menu()
        return ok

    def _on_save_as(self) -> bool:
        default_name = "untitled.cpp"
        if self.fm.current_path:
            default_name = Path(self.fm.current_path).name
        default_path = str(Path(self.fm.last_dir()) / default_name)
        path, _ = QFileDialog.getSaveFileName(
            self,
            "另存为",
            default_path,
            "C++ 源码 (*.cpp);;C 源码 (*.c);;头文件 (*.h *.hpp);;所有文件 (*.*)",
        )
        if not path:
            return False
        try:
            self.fm.save_as(path, self.code_editor.toPlainText())
        except Exception as e:
            QMessageBox.warning(self, "保存失败", f"写入文件时出错：\n{e}")
            return False
        self.statusBar().showMessage(f"✅ 已保存到 {path}", 3000)
        self.recent.add(path)
        self._rebuild_recent_menu()
        return True

    # ------------------------------------------------------------------
    # 未保存保护
    # ------------------------------------------------------------------

    def _confirm_discard_if_dirty(self) -> bool:
        """返回 True 表示可以继续，False 表示用户取消。"""
        if not self.fm.dirty:
            return True
        if self.fm.mode == MODE_CHAPTER:
            return True  # 章节内改动不视为可保存的修改

        title = self.fm.display_title()
        box = QMessageBox(self)
        box.setWindowTitle("未保存的修改")
        box.setIcon(QMessageBox.Icon.Question)
        box.setText(f"📝 你修改了 {title} 但还没保存。")
        box.setInformativeText("继续前要先保存一下吗？")
        save_btn = box.addButton("保存", QMessageBox.ButtonRole.AcceptRole)
        discard_btn = box.addButton("不保存", QMessageBox.ButtonRole.DestructiveRole)
        cancel_btn = box.addButton("取消", QMessageBox.ButtonRole.RejectRole)
        box.setDefaultButton(save_btn)
        box.exec()
        clicked = box.clickedButton()
        if clicked is save_btn:
            return self._on_save()
        if clicked is discard_btn:
            return True
        return False

    def closeEvent(self, event) -> None:  # type: ignore[override]
        if self._confirm_discard_if_dirty():
            event.accept()
        else:
            event.ignore()

    # ------------------------------------------------------------------
    # 编辑器 ↔ FileManager 同步
    # ------------------------------------------------------------------

    def _load_into_editor(self, text: str) -> None:
        """把文本塞进编辑器，并保证 FileManager 基线对齐（不触发脏位）。"""
        self.code_editor.blockSignals(True)
        self.code_editor.setPlainText(text)
        self.code_editor.blockSignals(False)
        self.fm.update_dirty(text)  # 通常刚加载 == baseline，脏位清零

    def _on_editor_changed(self) -> None:
        self.fm.update_dirty(self.code_editor.toPlainText())

    def _on_dirty_changed(self, dirty: bool) -> None:
        self.mode_bar.set_dirty(dirty)
        self._update_window_title()

    def _on_mode_changed(self, mode: str, title: str) -> None:
        if mode == MODE_CHAPTER:
            self.mode_bar.set_chapter(title)
        else:
            self.mode_bar.set_file(title, self.fm.current_path)
        self._update_window_title()

    def _update_window_title(self) -> None:
        dirty = "●  " if self.fm.dirty and self.fm.is_file_mode() else ""
        doc = self.fm.display_title()
        self.setWindowTitle(f"{dirty}{doc}  —  Essential C++ 学习器")

    # ------------------------------------------------------------------
    # 运行、状态同步
    # ------------------------------------------------------------------

    def _on_run_clicked(self) -> None:
        code = self.code_editor.toPlainText()
        if not code.strip():
            self.avg_box.set_dialogue("编辑器里还是空的哦~ 先写点代码再运行吧！")
            return
        src_path = self.fm.current_path if self.fm.is_file_mode() else None
        working_dir = str(Path(src_path).parent) if src_path else None
        self.terminal.run_code(code, source_path=src_path, working_dir=working_dir)

    # ------------------------------------------------------------------
    # 字体缩放（全局：编辑器 + 终端输出 + 终端输入）
    # ------------------------------------------------------------------

    @staticmethod
    def _clamp_font(size: int) -> int:
        return max(8, min(24, int(size)))

    def _apply_font_size(self) -> None:
        f = QFont("Consolas", self._font_size)
        f.setStyleHint(QFont.StyleHint.Monospace)
        self.code_editor.setFont(f)
        self.code_editor.setTabStopDistance(
            4 * self.code_editor.fontMetrics().horizontalAdvance(" ")
        )
        self.terminal.output_edit.setFont(f)
        self.terminal.input_edit.setFont(f)

    def zoom_in(self) -> None:
        new = self._clamp_font(self._font_size + 1)
        if new == self._font_size:
            return
        self._font_size = new
        self._apply_font_size()
        self._settings.set("font_size", self._font_size)
        self.statusBar().showMessage(f"字体大小: {self._font_size}pt", 1500)

    def zoom_out(self) -> None:
        new = self._clamp_font(self._font_size - 1)
        if new == self._font_size:
            return
        self._font_size = new
        self._apply_font_size()
        self._settings.set("font_size", self._font_size)
        self.statusBar().showMessage(f"字体大小: {self._font_size}pt", 1500)

    def zoom_reset(self) -> None:
        self._font_size = self._default_font_size
        self._apply_font_size()
        self._settings.set("font_size", self._font_size)
        self.statusBar().showMessage(f"字体大小已重置: {self._font_size}pt", 1500)

    def eventFilter(self, obj, event) -> bool:
        if (
            event.type() == QEvent.Type.Wheel
            and event.modifiers() & Qt.KeyboardModifier.ControlModifier
        ):
            delta = event.angleDelta().y()
            if delta > 0:
                self.zoom_in()
            elif delta < 0:
                self.zoom_out()
            return True
        return super().eventFilter(obj, event)

    def _on_stop_clicked(self) -> None:
        self.terminal.terminate_process()

    def _on_goto_line(self, line_num: int) -> None:
        cursor = self.code_editor.textCursor()
        cursor.movePosition(QTextCursor.MoveOperation.Start)
        cursor.movePosition(
            QTextCursor.MoveOperation.Down,
            QTextCursor.MoveMode.MoveAnchor,
            line_num - 1,
        )
        self.code_editor.setTextCursor(cursor)
        self.code_editor.setFocus()

    def _on_run_started(self) -> None:
        self.error_panel.hide()
        self.run_action.setEnabled(False)
        self.stop_action.setEnabled(True)
        self._tb_run_action.setEnabled(False)
        self._tb_stop_action.setEnabled(True)
        self.statusBar().showMessage("正在编译 / 运行中...")

    def _on_run_finished(self, reason: str) -> None:
        self.run_action.setEnabled(True)
        self.stop_action.setEnabled(False)
        self._tb_run_action.setEnabled(True)
        self._tb_stop_action.setEnabled(False)
        self.statusBar().showMessage("就绪")

        if reason == "success":
            self.avg_box.set_dialogue(random.choice(self._ENCOURAGEMENTS))
            self.pm.add_xp(15, "代码正常运行！")
            self.pm.unlock_achievement("first_blood")
        elif reason == "compile":
            self.avg_box.set_dialogue(random.choice(self._COMPILE_FAIL_HINTS))
            self.error_panel.translate(self.terminal.output_edit.toPlainText())
            self.pm.unlock_achievement("error_hunter")
        elif reason == "terminated":
            self.avg_box.set_dialogue("程序跑太久被强制停掉啦~ 或者遇到了死循环！")
        elif reason == "runtime":
            self.avg_box.set_dialogue("程序崩溃了 💥 可能是数组越界、除零、空指针之类的问题！")

    def _on_xp_added(self, amount: int, total: int, reason: str) -> None:
        self._sync_progress_ui()
        self.statusBar().showMessage(f"✨ 获得 {amount} XP ({reason})", 3000)

    def _on_level_up(self, new_level: int) -> None:
        self.avg_box.set_dialogue(
            f"🎉 升级啦！！你现在是 Lv.{new_level} {self.pm.get_title_for_level()} 了！"
        )

    def _on_achievement_unlocked(self, ach_id: str, title: str) -> None:
        show_achievement_toast(self, title)
        self.avg_box.set_dialogue(f"🏆 解锁成就：{title}\n快去试试更多操作吧！")

    # ------------------------------------------------------------------
    # 关于
    # ------------------------------------------------------------------

    def _on_about(self) -> None:
        QMessageBox.about(
            self,
            "关于 Essential C++ 学习器",
            "<h3>Essential C++ 学习器</h3>"
            "<p>基于 PySide6 的 Windows 桌面学习程序，陪你一边读讲解、"
            "一边敲代码、一边运行，循序渐进掌握 C++。</p>"
            "<p>编译器：随程序分发的 MinGW-w64 UCRT GCC<br/>"
            "界面：PySide6 (LGPL)</p>",
        )

    def _on_shortcuts(self) -> None:
        """帮助 → 快捷键一览。"""
        html = """
        <h3 style="color:#4ec9b0;">⌨️ 快捷键一览</h3>
        <table cellspacing="6" cellpadding="4">
          <tr><td colspan="2" style="color:#569cd6;"><b>📄 文件操作</b></td></tr>
          <tr><td><b>Ctrl + N</b></td><td>新建 C++ 文件</td></tr>
          <tr><td><b>Ctrl + O</b></td><td>打开已有文件</td></tr>
          <tr><td><b>Ctrl + S</b></td><td>保存当前文件</td></tr>
          <tr><td><b>Ctrl + Shift + S</b></td><td>另存为</td></tr>
          <tr><td colspan="2"><br/></td></tr>
          <tr><td colspan="2" style="color:#569cd6;"><b>▶️ 运行</b></td></tr>
          <tr><td><b>F5</b></td><td>编译并运行</td></tr>
          <tr><td><b>Shift + F5</b></td><td>终止运行</td></tr>
          <tr><td colspan="2"><br/></td></tr>
          <tr><td colspan="2" style="color:#569cd6;"><b>✏️ 编辑</b></td></tr>
          <tr><td><b>Ctrl + Z</b></td><td>撤销</td></tr>
          <tr><td><b>Ctrl + Y</b></td><td>重做</td></tr>
          <tr><td><b>Ctrl + X / C / V</b></td><td>剪切 / 复制 / 粘贴</td></tr>
          <tr><td><b>Ctrl + A</b></td><td>全选</td></tr>
          <tr><td colspan="2"><br/></td></tr>
          <tr><td colspan="2" style="color:#569cd6;"><b>🔍 视图</b></td></tr>
          <tr><td><b>Ctrl + =</b></td><td>字体放大</td></tr>
          <tr><td><b>Ctrl + -</b></td><td>字体缩小</td></tr>
          <tr><td><b>Ctrl + 0</b></td><td>字体重置</td></tr>
          <tr><td><b>Ctrl + 滚轮</b></td><td>滚轮缩放字体</td></tr>
          <tr><td colspan="2"><br/></td></tr>
          <tr><td colspan="2" style="color:#569cd6;"><b>❓ 帮助</b></td></tr>
          <tr><td><b>F1</b></td><td>打开这个快捷键面板</td></tr>
        </table>
        <p style="color:#8b949e;"><i>提示：菜单栏每一项都会在右侧显示对应快捷键，随时可查。</i></p>
        """
        box = QMessageBox(self)
        box.setWindowTitle("快捷键一览")
        box.setTextFormat(Qt.TextFormat.RichText)
        box.setText(html)
        box.setIcon(QMessageBox.Icon.NoIcon)
        box.exec()

    def _maybe_show_welcome(self) -> None:
        """第一次启动时弹一次欢迎 + 快捷键提示，之后不再弹。"""
        if self._settings.get("seen_welcome", False):
            return
        box = QMessageBox(self)
        box.setWindowTitle("欢迎使用 Essential C++ 学习器 🐣")
        box.setTextFormat(Qt.TextFormat.RichText)
        box.setText(
            "<h3 style='color:#4ec9b0;'>👋 欢迎！几个你一定会用到的快捷键：</h3>"
            "<table cellspacing='6' cellpadding='2'>"
            "<tr><td><b>Ctrl + N</b></td><td>新建文件</td></tr>"
            "<tr><td><b>Ctrl + S</b></td><td>保存</td></tr>"
            "<tr><td><b>F5</b></td><td>编译并运行</td></tr>"
            "<tr><td><b>F1</b></td><td>查看全部快捷键</td></tr>"
            "</table>"
            "<p>左侧点 <b>1.1 如何撰写 C++ 程序</b> 即可开始第一节。祝学习愉快！</p>"
            "<p style='color:#8b949e;'><i>本提示只会出现这一次。随时可在【帮助 → 快捷键一览】再看。</i></p>"
        )
        box.setIcon(QMessageBox.Icon.NoIcon)
        box.exec()
        self._settings.set("seen_welcome", True)
