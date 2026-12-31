#!/bin/bash
#
# setup/helpers/linux_mac/distros/manjaro_arch_setup.sh
# Run this setup script from the project's root directory.
#

SCRIPT_NAME=$(basename "$0")
# Check if the script is run from the project root.
# This check is more robust than changing directory.
if [ ! -f "scripts/infra/requirements/requirements.txt" ]; then
    echo "ERROR: Please run this script from the project's root directory."
    echo ""
    echo "cd .. ; ./setup/$SCRIPT_NAME"
    exit 1
fi

if [ "$(id -u)" -eq 0 ] && [ "${CI:-}" != "true" ] && [ ! -f "/.dockerenv" ]; then
    echo "[ERROR] Do not run this setup script with sudo/root." >&2
    echo "[INFO] Run it as your normal user: ./setup/linux_mac_setup.sh" >&2
    echo "[INFO] The script calls sudo internally only where required." >&2
    exit 1
fi

# Verify system Python to detect partial-upgrade mismatches early
SYSTEM_PYTHON_OK=0
if command -v python3 >/dev/null 2>&1 && python3 -c "import math, subprocess" >/dev/null 2>&1; then
    SYSTEM_PYTHON_OK=1
else
    echo "[WARN] System python3 is missing or broken (likely a partial upgrade / glibc mismatch)." >&2
    echo "[INFO] Recommended fix: sudo pacman -Syu" >&2
    if command -v uv >/dev/null 2>&1; then
        echo "[INFO] Continuing with uv-managed Python fallback." >&2
    else
        echo "[ERROR] uv is not available for fallback. Please fix system Python with: sudo pacman -Syu" >&2
        exit 1
    fi
fi

# Install only missing base packages to avoid unnecessary partial upgrades on Arch/Manjaro
MISSING_BASE_PKGS=()
for pkg in base-devel python python-pip uv gobject-introspection cairo; do
    if ! pacman -Q "$pkg" >/dev/null 2>&1; then
        MISSING_BASE_PKGS+=("$pkg")
    fi
done
if [ "${#MISSING_BASE_PKGS[@]}" -gt 0 ]; then
    echo "[INFO] Missing base packages: ${MISSING_BASE_PKGS[*]}"
    echo "[WARN] On Arch/Manjaro, run 'sudo pacman -Syu' before installing packages to avoid partial upgrades."
    sudo pacman -S --noconfirm --needed "${MISSING_BASE_PKGS[@]}"
fi

SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)

SL5NET_AURA_PROJECT_ROOT=$(cd "$SCRIPT_DIR/../../../.." && pwd)
cd "$SL5NET_AURA_PROJECT_ROOT"

echo "--> Running setup from project root: $(pwd)"
# --- End of location-independent block ---

set -e

echo "--- Starting STT Setup for Manjaro/Arch Linux ---"

# --- Python Virtual Environment ---
if [ -d ".venv" ] && ! ./.venv/bin/python -c "import math, subprocess" >/dev/null 2>&1; then
    echo "[WARN] Existing '.venv' Python is broken. Recreating virtual environment..." >&2
    rm -rf ".venv"
fi

if [ ! -d ".venv" ]; then
    if [ "$SYSTEM_PYTHON_OK" -eq 1 ]; then
        echo "--> Creating Python virtual environment with system Python in './.venv'"
        uv venv --python python3 .venv
    else
        echo "--> Creating Python 3.12 virtual environment with uv-managed Python in './.venv'"
        uv venv --managed-python --python 3.12 .venv
    fi
else
    echo "--> Virtual environment already exists. Skipping creation."
fi

if [ "$SYSTEM_PYTHON_OK" -eq 1 ]; then
    eval "$(./.venv/bin/python scripts/py/setup_config.py || python3 scripts/py/setup_config.py)"
else
    eval "$(./.venv/bin/python scripts/py/setup_config.py)"
fi
echo "LANG 1: $SELECTED_LANG | LANG 2: $SECOND_LANG | EXCLUDE_LANGUAGES: $EXCLUDE_LANGUAGES"
  

# setup/manjaro_arch_setup.sh
# --- 1. System Dependencies ---
echo "--> Checking for a compatible Java version (>=17)…"

JAVA_OK=0
if command -v java &> /dev/null; then
    VERSION=$(java -version 2>&1 | awk -F[\".] '/version/ {print ($2 == "1") ? $3 : $2}')
    if [ "$VERSION" -ge 17 ]; then
        echo "    -> Found compatible Java version $VERSION. OK."
        JAVA_OK=1
    else
        echo "    -> Found Java version $VERSION, but we need >=17."
    fi
else
    echo "    -> No Java executable found."
fi
if [ "$JAVA_OK" -eq 0 ]; then
    echo "    -> Installing a modern JDK to satisfy the requirement…"
    sudo pacman -S --noconfirm --needed jdk-openjdk
fi
echo "--> Installing other core dependencies…"
sudo pacman -S --noconfirm --needed \
    inotify-tools wget unzip portaudio xdotool wl-clipboard

sudo pacman -S --noconfirm --needed sdl2 sdl2_mixer sdl2_ttf sdl2_image


# --- 3. Python Requirements ---
     #DNS_OK=0
     #for attempt in 1 2 3; do
     #    if getent hosts pypi.org >/dev/null 2>&1; then
     #        DNS_OK=1
     #        break
     #    fi
     #    echo "[WARN] Cannot resolve pypi.org (attempt $attempt/3). Retrying in 2s..." >&2
     #    sleep 2
     #done
     #if [ "$DNS_OK" -eq 0 ]; then
     #    echo "[ERROR] Network/DNS error: unable to resolve pypi.org." >&2
     #    echo "[INFO] Check your internet connection/DNS and re-run setup." >&2
     #    exit 1
     #fi
     #echo "--> Installing Python requirements into the virtual environment"
     #uv pip install --python .venv/bin/python -r scripts/infra/requirements/requirements.txt
# --- 4. Project Structure and Configuration ---
echo "--> Setting up project directories and initial files…"
# THIS IS THE KEY CHANGE. We call the Python script and pass the current
# working directory (which is the project root) as an argument.
# This one command replaces all old 'mkdir' and 'touch' commands for the project structure.

./.venv/bin/python "scripts/py/func/create_required_folders.py" "$(pwd)"


# ==============================================================================
# --- 4.1. Download and Extract Required Components ---
# This block intelligently handles downloads and extractions.
echo "--> Checking for required components (LanguageTool, Vosk-Models)…"
source "$(dirname "${BASH_SOURCE[0]}")/../download_and_extract_helper.sh"
if [ -f "$(dirname "${BASH_SOURCE[0]}")/../install_cudatext.sh" ]; then
    echo "--> Installing CudaText and plugins"
    bash "$(dirname "${BASH_SOURCE[0]}")/../install_cudatext.sh"
fi
# ==============================================================================

# --- Configure default model ---
echo "--> Configuring default model in config/model_name.txt…"
if [ "${CI:-}" = "true" ]; then
    echo "vosk-model-small-en-us-0.15" > config/model_name.txt
elif [ "${SELECTED_LANG:-}" = "de" ]; then
    echo "vosk-model-de-0.21" > config/model_name.txt
else
    echo "Please set a vosk-model in config/model_name.txt e.g. vosk-model-en-us-0.22 and check https://alphacephei.com/vosk/models"
fi



# After: show preview and ask for confirmation (default: no)
echo "The script can optionally run a full system upgrade (pacman -Syu)."
echo "This may download and install many packages (kernel, libs, etc.)."

# Use native bash read with timeout to avoid python stdin EOF error
read_upgrade="n"
if [ -t 0 ]; then
    read -t 8 -p "Run full system upgrade now? (y/N) [Auto N in 8s]: " read_upgrade || true
fi
read_upgrade=${read_upgrade:-n}


if [[ "$read_upgrade" =~ ^[Yy]$ ]]; then
    echo "Running system upgrade (this may be large)…"
    sudo pacman -Syu
else
    echo "Skipping full system upgrade. You can run 'sudo pacman -Syu' later."
fi
