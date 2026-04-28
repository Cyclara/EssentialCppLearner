"""
通用 JSON 设置存取（落盘在 %APPDATA%/EssentialCppLearner/settings.json）。

使用方式：
    s = Settings()
    s.get("font_size", 11)
    s.set("font_size", 13)
    s.save()
"""
from __future__ import annotations

import json
from typing import Any

from core.paths import settings_path


class Settings:
    def __init__(self) -> None:
        self._path = settings_path()
        self._data: dict[str, Any] = {}
        self._load()

    def _load(self) -> None:
        if self._path.exists():
            try:
                self._data = json.loads(self._path.read_text(encoding="utf-8"))
            except Exception:
                self._data = {}
        else:
            self._data = {}

    def save(self) -> None:
        try:
            self._path.write_text(
                json.dumps(self._data, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
        except Exception:
            pass

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def set(self, key: str, value: Any) -> None:
        # 写前重读，避免多实例互相覆盖对方写入的键
        self._load()
        self._data[key] = value
        self.save()
