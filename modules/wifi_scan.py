from __future__ import annotations

from .base import ModuleMetadata, ToolModule


class WifiScanModule(ToolModule):
    metadata = ModuleMetadata(
        name="Wi-Fi Passive Scanner",
        description="Receive-only SSID scan placeholder for legal discovery.",
    )

    def run(self) -> None:
        lines = [
            "Wi-Fi Passive Scanner",
            "--------------------",
            "This module is a placeholder.",
            "Implement receive-only scan logic (e.g., nmcli/iwlist parsing).",
            "No injection/deauth or interference is included.",
        ]
        self.hal.draw("\n".join(lines))
