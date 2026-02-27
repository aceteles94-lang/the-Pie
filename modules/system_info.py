from __future__ import annotations

import platform

from .base import ModuleMetadata, ToolModule


class SystemInfoModule(ToolModule):
    metadata = ModuleMetadata(
        name="System Info Dashboard",
        description="Displays CPU/OS information for diagnostics.",
    )

    def run(self) -> None:
        status = self.hal.status()
        report = [
            "System Info",
            "-----------",
            f"Platform: {platform.platform()}",
            f"Machine: {platform.machine()}",
            f"Wi-Fi: {status.wifi_strength}",
            f"Battery: {status.battery}",
            "",
            "Press Back to return",
        ]
        self.hal.draw("\n".join(report))
