"""
集中管理所有运行时路径。

开发环境下以项目根目录为基准，打包后（PyInstaller --onedir）以 sys._MEIPASS
或 exe 同级目录为基准。所有用户数据（进度、设置、最近文件等）写入
%APPDATA%/EssentialCppLearner/，永不写入程序安装目录。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

APP_NAME = "EssentialCppLearner"


def _frozen() -> bool:
    return getattr(sys, "frozen", False)


def _meipass() -> Path | None:
    m = getattr(sys, "_MEIPASS", None)
    return Path(m) if m else None


def resource_base() -> Path:
    """只读资源（chapters/ styles/ assets/ vendor/）所在根目录。"""
    mp = _meipass()
    if mp is not None:
        return mp
    return Path(__file__).resolve().parent.parent


def resource_path(relative: str) -> str:
    """兼容旧 utils.resource_path，返回字符串路径。"""
    return str(resource_base() / relative)


def appdata_dir() -> Path:
    """用户可写数据目录，自动创建。"""
    base = os.environ.get("APPDATA") or os.path.expanduser("~")
    p = Path(base) / APP_NAME
    p.mkdir(parents=True, exist_ok=True)
    return p


def workspace_dir() -> Path:
    """默认工作区：用户文档下的 EssentialCppLearner 文件夹。"""
    docs = Path(os.path.expanduser("~")) / "Documents"
    if not docs.exists():
        docs = Path(os.path.expanduser("~"))
    p = docs / APP_NAME
    p.mkdir(parents=True, exist_ok=True)
    return p


def progress_path() -> Path:
    return appdata_dir() / "progress.json"


def settings_path() -> Path:
    return appdata_dir() / "settings.json"


def recent_files_path() -> Path:
    return appdata_dir() / "recent_files.json"


def build_tmp_dir() -> Path:
    """编译临时目录（每次运行写在这里，不污染工作区）。"""
    p = appdata_dir() / "build_tmp"
    p.mkdir(parents=True, exist_ok=True)
    return p


def vendor_mingw_bin() -> Path | None:
    """返回随程序分发的 MinGW bin 目录（如存在）。"""
    candidates = [
        resource_base() / "vendor" / "mingw64" / "bin",
        resource_base().parent / "vendor" / "mingw64" / "bin",
    ]
    for c in candidates:
        if (c / "g++.exe").exists():
            return c
    return None


def vendor_compiler(language: str = "cpp") -> Path | None:
    """语言取 'cpp' 或 'c'，返回 vendor 下对应编译器的绝对路径。"""
    bin_dir = vendor_mingw_bin()
    if bin_dir is None:
        return None
    exe = "g++.exe" if language == "cpp" else "gcc.exe"
    p = bin_dir / exe
    return p if p.exists() else None
