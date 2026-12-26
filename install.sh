#!/usr/bin/env sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
BIN_DIR="${HOME}/.local/bin"
UNIT_DIR="${XDG_CONFIG_HOME:-${HOME}/.config}/systemd/user"

mkdir -p "$BIN_DIR" "$UNIT_DIR"
install -m 755 "$SCRIPT_DIR/minecraft-touchpad-guard" "$BIN_DIR/minecraft-touchpad-guard"
install -m 644 "$SCRIPT_DIR/systemd/minecraft-touchpad-guard.service" "$UNIT_DIR/minecraft-touchpad-guard.service"

systemctl --user daemon-reload
systemctl --user enable --now minecraft-touchpad-guard.service

echo "Installed and started minecraft-touchpad-guard.service"
echo "Check status with: systemctl --user status minecraft-touchpad-guard.service"
echo "Check detection with: $BIN_DIR/minecraft-touchpad-guard --status"
