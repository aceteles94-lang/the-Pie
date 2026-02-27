from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, List

from config import InputEvent


@dataclass
class MenuItem:
    label: str
    action: Callable[[], None]


class Menu:
    def __init__(self, title: str, items: List[MenuItem]) -> None:
        self.title = title
        self.items = items
        self.index = 0

    def handle(self, event: InputEvent) -> None:
        if not self.items:
            return
        if event == InputEvent.UP:
            self.index = (self.index - 1) % len(self.items)
        elif event == InputEvent.DOWN:
            self.index = (self.index + 1) % len(self.items)
        elif event == InputEvent.SELECT:
            self.items[self.index].action()

    def render_lines(self) -> list[str]:
        lines = [self.title, "=" * len(self.title)]
        for idx, item in enumerate(self.items):
            prefix = ">" if idx == self.index else " "
            lines.append(f"{prefix} {item.label}")
        return lines
