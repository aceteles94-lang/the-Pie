from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from drivers import HAL


@dataclass
class ModuleMetadata:
    name: str
    description: str
    safe_use_only: str = "Authorized and educational use only"


class ToolModule(ABC):
    metadata: ModuleMetadata

    def __init__(self, hal: HAL) -> None:
        self.hal = hal

    @abstractmethod
    def run(self) -> None:
        raise NotImplementedError
