#!/usr/bin/env bash
set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# Use Python uninstaller only if python3 passes a basic stdlib health check
if command -v python3 >/dev/null 2>&1 && python3 -c "import math, subprocess, tarfile, pathlib" >/dev/null 2>&1; then
    chmod +x "$PROJECT_ROOT/scripts/py/uninstall.py"
    exec python3 "$PROJECT_ROOT/scripts/py/uninstall.py" "$@"
fi

echo "[WARN] System python3 is missing or broken. Using shell fallback uninstaller." >&2

PURGE=0
AUTO_YES=0
for arg in "$@"; do
    case "$arg" in
        --purge) PURGE=1 ;;
        --yes|-y) AUTO_YES=1 ;;
    esac
done

if [ "$AUTO_YES" -eq 0 ]; then
    printf "Are you sure you want to uninstall SL5 Aura? (y/N) "
    read -r CONFIRM
    case "$CONFIRM" in
        [yY]|[yY][eE][sS]) ;;
        *) echo "[INFO] Uninstallation cancelled by user." >&2; exit 0 ;;
    esac
fi

KEEP_MAPS=1
if [ "$PURGE" -eq 1 ]; then
    KEEP_MAPS=0
elif [ "$AUTO_YES" -eq 0 ]; then
    printf "Keep custom maps and user configurations in 'config/maps/'? (Y/n) "
    read -r ANS_MAPS
    case "$ANS_MAPS" in
        [nN]|[nN][oO]) KEEP_MAPS=0 ;;
    esac
fi

echo "[INFO] Stopping running Aura processes..." >&2
pkill -f "restart_venv_and_run-server.sh" >/dev/null 2>&1 || true
pkill -f "aura_engine" >/dev/null 2>&1 || true
rm -rf /tmp/sl5_aura

echo "[INFO] Removing autostart configurations..." >&2
OS_TYPE="$(uname -s)"
if [ "$OS_TYPE" = "Linux" ]; then
    rm -f "$HOME/.config/autostart/aura_engine.desktop" "$HOME/.config/autostart/aura_engine.sh.desktop"
elif [ "$OS_TYPE" = "Darwin" ]; then
    PLIST_FILE="$HOME/Library/LaunchAgents/com.sl5net.aura.plist"
    if [ -f "$PLIST_FILE" ]; then
        launchctl unload "$PLIST_FILE" >/dev/null 2>&1 || true
        rm -f "$PLIST_FILE"
    fi
fi

if [ "$KEEP_MAPS" -eq 0 ] && [ -d "$PROJECT_ROOT/config/maps" ]; then
    BACKUP_PATH="$HOME/sl5_aura_maps_backup_$(date +%Y%m%d_%H%M%S).tar.gz"
    if tar -czf "$BACKUP_PATH" -C "$PROJECT_ROOT/config" maps >/dev/null 2>&1; then
        echo "[OK] Backup of custom maps created at: $BACKUP_PATH" >&2
    else
        echo "[WARN] Failed to create maps backup." >&2
    fi
fi

echo "[INFO] Removing application files and virtual environments..." >&2
PARENT_DIR="$(basename "$(dirname "$PROJECT_ROOT")")"
REPO_DIR="$(basename "$PROJECT_ROOT")"
if [ "$PURGE" -eq 1 ] && [ "$PARENT_DIR" = "opt" ] && [ "$REPO_DIR" = "sl5-aura-service" ]; then
    cd /tmp || true
    rm -rf "$PROJECT_ROOT"
else
    rm -rf "$PROJECT_ROOT/.venv" "$PROJECT_ROOT/.tmp" "$PROJECT_ROOT/__pycache__" "$PROJECT_ROOT/aura_engine.log"
    if [ "$KEEP_MAPS" -eq 0 ]; then
        rm -rf "$PROJECT_ROOT/config/maps"
    fi
fi

echo "[OK] SL5 Aura has been successfully uninstalled." >&2
