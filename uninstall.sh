#!/usr/bin/env sh
set -eu

BIN_FILE="${HOME}/.local/bin/minecraft-touchpad-guard"
UNIT_FILE="${XDG_CONFIG_HOME:-${HOME}/.config}/systemd/user/minecraft-touchpad-guard.service"
STATE_DIR="${HOME}/.local/state/minecraft-touchpad-guard"

if command -v systemctl >/dev/null 2>&1; then
    systemctl --user disable --now minecraft-touchpad-guard.service 2>/dev/null || true
fi

rm -f "$BIN_FILE" "$UNIT_FILE"
rm -rf "$STATE_DIR"

if command -v systemctl >/dev/null 2>&1; then
    systemctl --user daemon-reload 2>/dev/null || true
fi

echo "Uninstalled minecraft-touchpad-guard."
