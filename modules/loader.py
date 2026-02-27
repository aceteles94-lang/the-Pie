from __future__ import annotations

import importlib
import pkgutil
from types import ModuleType
from typing import Iterable, Type

from drivers import HAL
from .base import ToolModule


def _discover_module_packages(namespace: str = "modules") -> Iterable[str]:
    pkg = importlib.import_module(namespace)
    for info in pkgutil.iter_modules(pkg.__path__, prefix=f"{namespace}."):
        if info.name.endswith(".base") or info.name.endswith(".loader"):
            continue
        yield info.name


def _load_tool_classes(py_module: ModuleType) -> list[Type[ToolModule]]:
    classes: list[Type[ToolModule]] = []
    for value in py_module.__dict__.values():
        if isinstance(value, type) and issubclass(value, ToolModule) and value is not ToolModule:
            classes.append(value)
    return classes


def load_modules(hal: HAL, namespace: str = "modules") -> list[ToolModule]:
    loaded: list[ToolModule] = []
    for dotted in _discover_module_packages(namespace):
        py_module = importlib.import_module(dotted)
        for tool_cls in _load_tool_classes(py_module):
            loaded.append(tool_cls(hal))
    return loaded
