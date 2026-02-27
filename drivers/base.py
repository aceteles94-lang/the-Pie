from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Optional

from config import InputEvent


@dataclass
class DeviceStatus:
    wifi_strength: str = "--"
    battery: str = "N/A"
    mode: str = "MOCK"


class InputDriver(ABC):
    @abstractmethod
    def poll_event(self) -> InputEvent:
        raise NotImplementedError


class DisplayDriver(ABC):
    @abstractmethod
    def render(self, frame: str) -> None:
        raise NotImplementedError


class SystemInfoProvider(ABC):
    @abstractmethod
    def get_status(self) -> DeviceStatus:
        raise NotImplementedError


@dataclass
class HAL:
    input_driver: InputDriver
    display_driver: DisplayDriver
    sysinfo: SystemInfoProvider

    def poll_input(self) -> InputEvent:
        return self.input_driver.poll_event()

    def draw(self, frame: str) -> None:
        self.display_driver.render(frame)

    def status(self) -> DeviceStatus:
        return self.sysinfo.get_status()
