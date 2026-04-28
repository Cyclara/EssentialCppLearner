"""
编译器定位。

查找顺序：
  1. 随程序分发的 vendor/mingw64/bin/g++.exe（或 gcc.exe）
  2. 系统 PATH 上的 g++ / gcc（shutil.which，不再用 shell=True）
  3. 都找不到 → 返回 None，UI 层显示"请重新安装"的友好提示

本模块不再包含运行时下载逻辑 —— MinGW 已在安装包/绿色 zip 里随程序分发。
"""
from __future__ import annotations

import shutil
from pathlib import Path
from typing import Optional

from core.paths import vendor_compiler


class CompilerBootstrap:

    @staticmethod
    def get_compiler_path(language: str = "cpp") -> Optional[str]:
        v = vendor_compiler(language)
        if v is not None:
            return str(v)

        exe = "g++" if language == "cpp" else "gcc"
        which = shutil.which(exe)
        if which:
            return which

        return None

    @staticmethod
    def compiler_for_source(src_path: str) -> Optional[str]:
        suffix = Path(src_path).suffix.lower()
        language = "c" if suffix == ".c" else "cpp"
        return CompilerBootstrap.get_compiler_path(language)
