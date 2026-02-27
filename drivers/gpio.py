from __future__ import annotations

from dataclasses import dataclass

from config import InputEvent
from .base import DeviceStatus, DisplayDriver, HAL, InputDriver, SystemInfoProvider

try:
    import RPi.GPIO as GPIO
except ImportError:  # pragma: no cover - expected off-device
    GPIO = None


@dataclass(frozen=True)
class GPIOPins:
    up: int = 5
    down: int = 6
    select: int = 13
    back: int = 19


class GPIOInputDriver(InputDriver):
    def __init__(self, pins: GPIOPins) -> None:
        self.pins = pins
        self._setup_gpio()

    def _setup_gpio(self) -> None:
        if GPIO is None:
            raise RuntimeError("RPi.GPIO is not available. Use --mock on non-Pi systems.")
        GPIO.setmode(GPIO.BCM)
        for pin in (self.pins.up, self.pins.down, self.pins.select, self.pins.back):
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    def poll_event(self) -> InputEvent:
        if GPIO.input(self.pins.up) == 0:
            return InputEvent.UP
        if GPIO.input(self.pins.down) == 0:
            return InputEvent.DOWN
        if GPIO.input(self.pins.select) == 0:
            return InputEvent.SELECT
        if GPIO.input(self.pins.back) == 0:
            return InputEvent.BACK
        return InputEvent.NONE


class ConsoleDisplayDriver(DisplayDriver):
    def render(self, frame: str) -> None:
        print("\033[2J\033[H", end="")
        print(frame)


class PiSystemInfo(SystemInfoProvider):
    def get_status(self) -> DeviceStatus:
        return DeviceStatus(wifi_strength="?", battery="?", mode="LIVE")


def build_gpio_hal(pins: GPIOPins | None = None) -> HAL:
    return HAL(
        input_driver=GPIOInputDriver(pins or GPIOPins()),
        display_driver=ConsoleDisplayDriver(),
        sysinfo=PiSystemInfo(),
    )
