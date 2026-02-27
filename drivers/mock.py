from __future__ import annotations

import os
import queue
import shutil
import sys
from dataclasses import dataclass

from config import InputEvent
from .base import DeviceStatus, DisplayDriver, HAL, InputDriver, SystemInfoProvider


_KEYMAP = {
    "w": InputEvent.UP,
    "s": InputEvent.DOWN,
    "a": InputEvent.BACK,
    "d": InputEvent.SELECT,
    "\n": InputEvent.SELECT,
    "q": InputEvent.EXIT,
}


class MockInputDriver(InputDriver):
    """Simple keyboard-backed input for desktop testing."""

    def __init__(self) -> None:
        self._buffer: "queue.Queue[InputEvent]" = queue.Queue()

    def push_key(self, key: str) -> None:
        self._buffer.put(_KEYMAP.get(key, InputEvent.NONE))

    def poll_event(self) -> InputEvent:
        if not self._buffer.empty():
            return self._buffer.get_nowait()

        # Non-blocking terminal read for easy local use.
        if os.name == "posix" and sys.stdin.isatty():
            import select

            ready, _, _ = select.select([sys.stdin], [], [], 0)
            if ready:
                ch = sys.stdin.read(1)
                return _KEYMAP.get(ch, InputEvent.NONE)
        return InputEvent.NONE


class MockDisplayDriver(DisplayDriver):
    def render(self, frame: str) -> None:
        # Clear terminal and draw frame.
        print("\033[2J\033[H", end="")
        print(frame)


@dataclass
class MockSystemInfo(SystemInfoProvider):
    mode: str = "MOCK"

    def get_status(self) -> DeviceStatus:
        wifi = "OK" if shutil.which("iwconfig") else "n/a"
        return DeviceStatus(wifi_strength=wifi, battery="USB", mode=self.mode)


def build_mock_hal() -> HAL:
    return HAL(
        input_driver=MockInputDriver(),
        display_driver=MockDisplayDriver(),
        sysinfo=MockSystemInfo(),
    )
