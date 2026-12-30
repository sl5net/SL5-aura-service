#!/bin/bash
# 
# setup/linux_mac_setup.sh
# Universal POSIX setup dispatcher for Linux and macOS.

set -e

# Immediately terminate entire process group on single Ctrl+C
trap 'echo -e "\n[INFO] Setup aborted by user."; kill 0 2>/dev/null; exit 130' INT TERM

SCRIPT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
PROJECT_ROOT=$(cd "${SCRIPT_DIR}/.." && pwd)

if [ "$(id -u)" -eq 0 ] && [ "${CI:-}" != "true" ] && [ ! -f "/.dockerenv" ]; then
    echo "[ERROR] Do not run this setup script with sudo/root." >&2
    echo "[INFO] Run it as your normal user: ./setup/linux_mac_setup.sh" >&2
    echo "[INFO] Child scripts call sudo internally only where required." >&2
    exit 1
fi

mkdir -p "${PROJECT_ROOT}/log/setup"
exec > >(tee -a "${PROJECT_ROOT}/log/setup/linux_mac_setup.log") 2>&1
OS_TYPE=$(uname -s)

SETUPS_DIR="${SCRIPT_DIR}/helpers/linux_mac/distros"

if [ "${OS_TYPE}" = "Darwin" ]; then
    TARGET="${SETUPS_DIR}/macos_setup.sh"
    echo "[INFO] Detected macOS (Darwin). Dispatching to ${TARGET}..."
elif [ "${OS_TYPE}" = "Linux" ]; then
    if [ ! -f "/etc/os-release" ]; then
        echo "[ERROR] Cannot detect Linux distribution: /etc/os-release not found."
        exit 1
    fi
    OS_ID=$(grep -E '^ID=' /etc/os-release | cut -d= -f2 | tr -d '"' | tr '[:upper:]' '[:lower:]')
    OS_LIKE=$(grep -E '^ID_LIKE=' /etc/os-release | cut -d= -f2 | tr -d '"' | tr '[:upper:]' '[:lower:]')
    case "${OS_ID}" in
        manjaro|arch|endeavouros|garuda)
            TARGET="${SETUPS_DIR}/manjaro_arch_setup.sh"
            ;;
        linuxmint)
            TARGET="${SETUPS_DIR}/mint_setup.sh"
            ;;
        ubuntu|debian|pop)
            TARGET="${SETUPS_DIR}/ubuntu_setup.sh"
            ;;
        fedora|rhel|centos|rocky|almalinux)
            TARGET="${SETUPS_DIR}/fedora_setup.sh"
            ;;
        opensuse*|suse)
            TARGET="${SETUPS_DIR}/suse_setup.sh"
            ;;
        *)
            if [[ "${OS_LIKE}" =~ (arch) ]]; then
                TARGET="${SETUPS_DIR}/manjaro_arch_setup.sh"
            elif [[ "${OS_LIKE}" =~ (ubuntu|debian) ]]; then
                TARGET="${SETUPS_DIR}/ubuntu_setup.sh"
            elif [[ "${OS_LIKE}" =~ (fedora|rhel) ]]; then
                TARGET="${SETUPS_DIR}/fedora_setup.sh"
            elif [[ "${OS_LIKE}" =~ (suse) ]]; then
                TARGET="${SETUPS_DIR}/suse_setup.sh"
            else
                echo "[ERROR] Unsupported Linux distribution: ID='${OS_ID}', ID_LIKE='${OS_LIKE}'"
                echo "[INFO] Please run the appropriate script manually from setup/helpers/linux_mac/distros/"
                exit 1
            fi
            ;;
    esac
    echo "[INFO] Detected Linux (${OS_ID}). Dispatching to ${TARGET}..."
else
    echo "[ERROR] Unsupported OS platform: ${OS_TYPE}"
    echo "[INFO] For Windows, please run: setup/windows11_setup.bat or setup/windows11_setup.ps1"
    exit 1
fi

if [ ! -f "${TARGET}" ]; then
    echo "[ERROR] Setup script not found: ${TARGET}" >&2
    exit 1
fi

chmod +x "${TARGET}"

"${TARGET}" "$@"

if [ "${CI}" != "true" ] && [ -t 0 ]; then
    READ_OPTS=()
    if [ "${AUTO_TIMEOUT_ENABLED:-1}" = "1" ]; then
        TIMEOUT_SEC="${AUTO_TIMEOUT_SECONDS:-8}"
        READ_OPTS+=("-t" "${TIMEOUT_SEC}")
    fi

    echo ""
    read "${READ_OPTS[@]}" -r -p "Run CopyQ setup and hotkey configuration now? [Y/n] " user_choice || user_choice="y"
    user_choice=${user_choice:-y}
    if [[ "${user_choice}" =~ ^[yY](es)?$ ]]; then
        "${SCRIPT_DIR}/helpers/linux_mac/setup_copyq.sh" "${SELECTED_HOTKEY:-F12}"
    fi
    echo ""
    read "${READ_OPTS[@]}" -r -p "Run Aura now? [Y/n] " user_choice || user_choice="y"
    user_choice=${user_choice:-y}
    if [[ "${user_choice}" =~ ^[yY](es)?$ ]]; then
        "${SCRIPT_DIR}/../scripts/restart_venv_and_run-server.sh"
    fi
fi

