from __future__ import annotations

import argparse
import time
from typing import Callable

from config import DEFAULT_SETTINGS, InputEvent
from drivers import HAL, build_gpio_hal, build_mock_hal
from modules import load_modules
from ui import Menu, MenuItem, render_frame


class App:
    def __init__(self, hal: HAL) -> None:
        self.hal = hal
        self._running = True
        self._active_message = ""
        self.menu = self._build_menu()

    def _build_menu(self) -> Menu:
        items: list[MenuItem] = []
        for module in load_modules(self.hal):
            items.append(
                MenuItem(
                    label=module.metadata.name,
                    action=self._make_module_runner(module.run, module.metadata.name),
                )
            )
        items.append(MenuItem(label="Exit", action=self.stop))
        return Menu(DEFAULT_SETTINGS.menu_title, items)

    def _make_module_runner(self, runner: Callable[[], None], name: str) -> Callable[[], None]:
        def wrapped() -> None:
            runner()
            self._active_message = f"Ran: {name}"

        return wrapped

    def stop(self) -> None:
        self._running = False

    def tick(self) -> None:
        event = self.hal.poll_input()
        if event == InputEvent.EXIT:
            self.stop()
            return
        if event == InputEvent.BACK:
            self._active_message = "Back"
        else:
            self.menu.handle(event)

        menu_lines = self.menu.render_lines()
        if self._active_message:
            menu_lines += ["", f"Status: {self._active_message}"]
        self.hal.draw(render_frame(menu_lines, self.hal.status()))

    def run(self) -> None:
        while self._running:
            self.tick()
            time.sleep(1 / DEFAULT_SETTINGS.target_fps)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=DEFAULT_SETTINGS.app_name)
    parser.add_argument("--mock", action="store_true", help="Force mock HAL for desktop development")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    use_mock = args.mock or DEFAULT_SETTINGS.mock_mode
    hal = build_mock_hal() if use_mock else build_gpio_hal()
    App(hal).run()


if __name__ == "__main__":
    main()
