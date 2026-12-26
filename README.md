# minecraft-touchpad-guard

A tiny systemd user service for **KDE Plasma 6 (Wayland)** that automatically locks your laptop touchpad while **Minecraft** is running and unlocks it as soon as you close the game.

## Features
- Detects Minecraft Java Edition (Vanilla, Fabric, Quilt, Forge, Prism Launcher, MultiMC, Lunar, Badlion, legacy launchers, generic `--assetsDir` / `--gameDir` clients) and Bedrock via `mcpelauncher-client`.
- **Ignores dedicated Minecraft servers** (`nogui`, `KnotServer`, `MinecraftServer`, `FMLServerTweaker`, `--launchTarget=*server*`).
- Only unlocks the touchpad if **this service** locked it — if you manually disabled your touchpad beforehand, it stays disabled.
- Persists lock state (`~/.local/state/minecraft-touchpad-guard/state.json`) so it automatically restores your touchpad on next startup after a crash or unclean shutdown.
- Controls touchpad via `org.kde.touchpad` DBus with a direct KWin `InputDeviceManager` fallback.

## Requirements
- Linux with **KDE Plasma 6** (Wayland) and `systemd --user`
- Python 3.10+ and PyGObject (`python3-gobject` on Fedora/Nobara, `python3-gi` on Debian/Ubuntu, `python-gobject` on Arch)

## Install

```bash
git clone git@github.com:Akkan0fc/minecraft-touchpad-guard.git
cd minecraft-touchpad-guard
chmod +x install.sh uninstall.sh minecraft-touchpad-guard
./install.sh
```

## Usage

```bash
# Check service status
systemctl --user status minecraft-touchpad-guard.service

# View logs
journalctl --user -u minecraft-touchpad-guard.service -f

# Check live touchpad and Minecraft detection
~/.local/bin/minecraft-touchpad-guard --status
```

## Uninstall

```bash
./uninstall.sh
```

## License

MIT — see [LICENSE](LICENSE).
