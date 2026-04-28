"""
交互式终端组件：编译 + 运行 + 支持 stdin 输入。

run_code 接受可选的 source_path / working_dir，用来支持两种场景：
- 章节模式：无路径，默认 .cpp，在临时目录里编译运行
- 用户文件模式：有路径，按扩展名选 gcc/gpp，以文件所在目录为 cwd
  （这样相对路径读写如 ifstream("data.txt") 能找到同目录文件）
"""
from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtCore import QProcess, Signal
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QVBoxLayout,
    QWidget,
)

from core.compiler_bootstrap import CompilerBootstrap
from core.paths import build_tmp_dir


class Terminal(QWidget):
    run_started = Signal()
    run_finished = Signal(str)  # "success", "compile", "runtime", "terminated"

    def __init__(self, parent=None):
        super().__init__(parent)

        self._tmp_dir = build_tmp_dir()
        self._src_path: Path = self._tmp_dir / "scratch.cpp"
        self._exe_path: Path = self._tmp_dir / "scratch.exe"

        self.process: Optional[QProcess] = None
        self.compile_process: Optional[QProcess] = None
        self.is_running_user_code = False

        self._build_ui()

    # ------------------------------------------------------------------

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.output_edit = QPlainTextEdit()
        self.output_edit.setObjectName("terminalOutput")
        self.output_edit.setReadOnly(True)

        input_layout = QHBoxLayout()
        self.input_edit = QLineEdit()
        self.input_edit.setPlaceholderText("程序运行中时，在这里输入并按回车...")
        self.input_edit.setEnabled(False)
        self.input_edit.returnPressed.connect(self._on_input_return)
        input_layout.addWidget(self.input_edit, 1)

        layout.addWidget(self.output_edit, 1)
        layout.addLayout(input_layout)
        self.write_output("> 准备就绪. 等待编译 / 运行命令...")

    def write_output(self, text):
        self.output_edit.appendPlainText(text)
        scrollbar = self.output_edit.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def clear(self):
        self.output_edit.clear()

    # ------------------------------------------------------------------
    # 读取子进程输出（容错解码）
    # ------------------------------------------------------------------

    @staticmethod
    def _decode(data: bytes) -> str:
        if not data:
            return ""
        for enc in ("utf-8", "gbk"):
            try:
                return data.decode(enc)
            except UnicodeDecodeError:
                continue
        return data.decode("utf-8", errors="replace")

    def _read_process_output(self, process):
        if not process:
            return ""
        return self._decode(bytes(process.readAllStandardOutput().data()))

    def _read_process_error(self, process):
        if not process:
            return ""
        return self._decode(bytes(process.readAllStandardError().data()))

    def _on_compile_stdout(self):
        text = self._read_process_output(self.compile_process)
        if text.strip():
            self.write_output(text.strip())

    def _on_compile_stderr(self):
        text = self._read_process_error(self.compile_process)
        if text.strip():
            self.write_output(text.strip())

    def _on_run_stdout(self):
        text = self._read_process_output(self.process)
        if text.strip():
            self.write_output(text.strip())

    def _on_run_stderr(self):
        text = self._read_process_error(self.process)
        if text.strip():
            self.write_output(text.strip())

    # ------------------------------------------------------------------

    def _on_input_return(self):
        if not self.is_running_user_code or not self.process:
            return
        text = self.input_edit.text()
        self.input_edit.clear()
        self.write_output(f"> {text}")
        input_bytes = (text + "\n").encode("utf-8")
        if self.process.state() == QProcess.ProcessState.Running:
            self.process.write(input_bytes)

    def terminate_process(self):
        if self.compile_process and self.compile_process.state() != QProcess.ProcessState.NotRunning:
            self.compile_process.kill()
        if self.process and self.process.state() != QProcess.ProcessState.NotRunning:
            self.process.kill()

    # ------------------------------------------------------------------
    # 核心：编译 + 运行
    # ------------------------------------------------------------------

    def run_code(
        self,
        source_code: str,
        source_path: Optional[str] = None,
        working_dir: Optional[str] = None,
    ) -> None:
        if self.is_running_user_code:
            self.write_output("> [忽略] 上一次运行还在进行中...")
            return

        self.clear()
        self.run_started.emit()

        # 根据扩展名选语言（未给 source_path 时默认 .cpp）
        suffix = Path(source_path).suffix.lower() if source_path else ".cpp"
        language = "c" if suffix == ".c" else "cpp"
        basename = Path(source_path).name if source_path else "scratch.cpp"
        if not basename.lower().endswith((".c", ".cpp", ".cc", ".cxx")):
            basename = "scratch.cpp"

        # 把当前缓冲写到临时目录，用真实文件名以便 g++ 报错消息显示真实源名
        self._src_path = self._tmp_dir / basename
        self._exe_path = self._tmp_dir / (Path(basename).stem + ".exe")
        try:
            self._src_path.write_text(source_code, encoding="utf-8")
        except Exception as e:
            self.write_output(f"> ❌ 无法写入临时源文件: {e}")
            self.run_finished.emit("terminated")
            return

        compiler_exe = CompilerBootstrap.get_compiler_path(language)
        if not compiler_exe:
            disp = "g++" if language == "cpp" else "gcc"
            self.write_output(f"> ❌ 找不到 {disp} 编译器。")
            QMessageBox.critical(
                self.window(),
                "编译器丢了",
                "程序找不到随附的 MinGW 编译器。\n\n"
                "请尝试重新安装本程序，或联系发布者。\n"
                "（若你是开发者：请将 mingw64 放入项目的 vendor/ 目录。）",
            )
            self.run_finished.emit("terminated")
            return

        self.write_output(f"> 正在编译 ({language.upper()}): {basename}")

        self.compile_process = QProcess(self)
        self.compile_process.setWorkingDirectory(str(self._tmp_dir))
        self.compile_process.readyReadStandardOutput.connect(self._on_compile_stdout)
        self.compile_process.readyReadStandardError.connect(self._on_compile_stderr)
        self.compile_process.finished.connect(self._on_compile_finished)

        # 保存运行阶段的 cwd（file 模式下传入 = 源文件同目录，方便相对路径 I/O）
        self._run_cwd = working_dir or str(self._tmp_dir)

        self.compile_process.start(
            compiler_exe,
            [
                "-O0",
                "-g",
                "-Wall",
                "-finput-charset=UTF-8",
                "-fexec-charset=UTF-8",
                str(self._src_path),
                "-o",
                str(self._exe_path),
            ],
        )

    def _on_compile_finished(self, exitCode, exitStatus):
        if exitStatus == QProcess.ExitStatus.CrashExit:
            self.write_output("> 编译被强制终止。")
            self.run_finished.emit("terminated")
            return

        if exitCode != 0:
            self.write_output("> 编译失败！")
            self.run_finished.emit("compile")
            return

        self.write_output("> 编译成功. 正在运行...\n" + "-" * 30)
        self.is_running_user_code = True
        self.input_edit.setEnabled(True)
        self.input_edit.setFocus()

        self.process = QProcess(self)
        self.process.setWorkingDirectory(self._run_cwd)
        self.process.readyReadStandardOutput.connect(self._on_run_stdout)
        self.process.readyReadStandardError.connect(self._on_run_stderr)
        self.process.finished.connect(self._on_run_finished)
        self.process.start(str(self._exe_path))

    def _on_run_finished(self, exitCode, exitStatus):
        self.is_running_user_code = False
        self.input_edit.setEnabled(False)
        self.write_output("-" * 30)
        if exitStatus == QProcess.ExitStatus.CrashExit:
            self.write_output("> 程序异常终止 / 被手动强制关闭 💥")
            self.run_finished.emit("terminated")
        elif exitCode != 0:
            self.write_output(f"> 程序返回了非零状态码: {exitCode}")
            self.run_finished.emit("runtime")
        else:
            self.write_output("> 程序运行完毕 (exit code: 0)")
            self.run_finished.emit("success")
