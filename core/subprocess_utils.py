"""
subprocess 的安全封装：Windows 下永远隐藏黑色 cmd 窗口。

GUI 程序（console=False）调用 subprocess 时，若不加 CREATE_NO_WINDOW，
会在调用瞬间闪出一个黑框。本模块提供和 subprocess 同名的包装函数，
所有代码统一走这里，不再直接 import subprocess。
"""
from __future__ import annotations

import subprocess
import sys
from typing import Any

_IS_WINDOWS = sys.platform.startswith("win")

if _IS_WINDOWS:
    CREATE_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    _STARTUPINFO = subprocess.STARTUPINFO()
    _STARTUPINFO.dwFlags |= subprocess.STARTF_USESHOWWINDOW
else:
    CREATE_NO_WINDOW = 0
    _STARTUPINFO = None


def _inject(kwargs: dict) -> dict:
    if _IS_WINDOWS:
        kwargs.setdefault("creationflags", CREATE_NO_WINDOW)
        kwargs.setdefault("startupinfo", _STARTUPINFO)
    return kwargs


def run(*args, **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(*args, **_inject(kwargs))


def check_output(*args, **kwargs) -> Any:
    return subprocess.check_output(*args, **_inject(kwargs))


def Popen(*args, **kwargs) -> subprocess.Popen:
    return subprocess.Popen(*args, **_inject(kwargs))
