from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppSettings:
    app_name: str = "Portable Raspberry Pi Multi-Tool"
    mock_mode: bool = True
    menu_title: str = "Main Menu"
    target_fps: int = 10
    module_path: str = "modules"
    log_path: Path = Path("logs/device.log")


DEFAULT_SETTINGS = AppSettings()
