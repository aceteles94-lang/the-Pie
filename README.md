# Portable Raspberry Pi Multi-Tool Device

A Python-first, Flipper-style educational multi-tool platform for Raspberry Pi with a menu-driven UI, modular plugins, and clean hardware abstraction.

## Highlights

- Raspberry Pi OS friendly architecture
- GPIO + mock input support (`Up`, `Down`, `Select`, `Back`)
- Pluggable module system with auto-discovery
- Hardware abstraction layer for display and controls
- Mock mode for desktop development and CI

## Quick start (desktop/mock)

```bash
python3 main.py --mock
```

### Controls in mock mode

- `w`: Up
- `s`: Down
- `d` or `enter`: Select
- `a`: Back
- `q`: Quit

## Project layout

- `main.py` - boot logic + main app loop
- `config/` - constants and settings
- `ui/` - text menu renderer and status bar
- `drivers/` - hardware abstraction + GPIO/mock implementations
- `modules/` - tool plugins
- `tests/` - basic plugin/input tests

## Boot auto-launch (Raspberry Pi)

Use systemd to run at startup:

```ini
[Unit]
Description=Portable Multi-Tool UI
After=network.target

[Service]
Type=simple
User=pi
WorkingDirectory=/home/pi/the-Pie
ExecStart=/usr/bin/python3 /home/pi/the-Pie/main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Save as `/etc/systemd/system/portable-multitool.service`, then:

```bash
sudo systemctl daemon-reload
sudo systemctl enable portable-multitool.service
sudo systemctl start portable-multitool.service
```

## Legal note

Only implement legal, authorized, educational interactions. Example plugins included here are safe placeholders for receive-only scanning and local diagnostics.
