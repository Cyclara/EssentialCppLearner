"""
向后兼容 shim：resource_path 的权威实现在 core.paths。
"""
from core.paths import resource_path

__all__ = ["resource_path"]
