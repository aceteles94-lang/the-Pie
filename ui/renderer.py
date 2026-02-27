from __future__ import annotations

from drivers import DeviceStatus


def render_frame(menu_lines: list[str], status: DeviceStatus) -> str:
    status_line = f"WiFi:{status.wifi_strength} | Battery:{status.battery} | Mode:{status.mode}"
    footer = "[w/s]=move [d/enter]=select [a]=back [q]=quit"
    return "\n".join([status_line, "-" * max(len(status_line), len(footer)), *menu_lines, "", footer])
