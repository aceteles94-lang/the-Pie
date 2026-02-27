from config import InputEvent
from drivers.mock import build_mock_hal
from modules import load_modules
from ui.menu import Menu, MenuItem


def test_menu_navigation_wraps() -> None:
    called = []
    menu = Menu(
        "Test",
        [MenuItem("A", lambda: called.append("A")), MenuItem("B", lambda: called.append("B"))],
    )
    menu.handle(InputEvent.UP)
    assert menu.index == 1
    menu.handle(InputEvent.SELECT)
    assert called == ["B"]


def test_module_loader_discovers_modules() -> None:
    hal = build_mock_hal()
    loaded = load_modules(hal)
    names = {m.metadata.name for m in loaded}
    assert "System Info Dashboard" in names
    assert "Wi-Fi Passive Scanner" in names
