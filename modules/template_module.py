from __future__ import annotations

from .base import ModuleMetadata, ToolModule


class ExampleTemplateModule(ToolModule):
    metadata = ModuleMetadata(
        name="Example Module Template",
        description="Copy this module to create a new tool plugin.",
    )

    def run(self) -> None:
        self.hal.draw(
            "\n".join(
                [
                    "Example Template",
                    "----------------",
                    "1) Duplicate this file under modules/",
                    "2) Rename class + metadata",
                    "3) Implement run()",
                    "4) Keep behavior legal and authorized",
                ]
            )
        )
