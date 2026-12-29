#!/bin/bash
# scripts/activate-venv_and_run-server.sh
# Exit immediately if a command fails

SCRIPT_firstName="aura_engine"
SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

# SL5NET_AURA_PROJECT_ROOT="$SCRIPT_DIR/.."


SL5NET_AURA_PROJECT_ROOT=$(realpath "$SCRIPT_DIR/..")

mkdir -p /tmp/sl5_aura

sl5net_aura_project_root="/tmp/sl5_aura/sl5net_aura_project_root"
echo "$SL5NET_AURA_PROJECT_ROOT" > "$sl5net_aura_project_root"

os_type=$(uname -s)
if [[ "$os_type" == "MINGW"* || "$os_type" == "CYGWIN"* || "$os_type" == "MSYS"* ]]; then
    # This is a Windows-based shell environment
    detected_os="windows"
else
    # This is any other OS (Linux, macOS, FreeBSD, etc.)
    detected_os="other"
fi


# Kill any existing watcher instances to prevent ghost processes and lockfile conflicts
pkill -f "type_watcher.sh" || true
pkill -f "type_watcher_keep_alive.sh" || true
rm -f /tmp/sl5_aura/type_watcher.lock /tmp/sl5_aura/type_watcher_keep_alive.lock 2>/dev/null || true

# guarantee that no stale
# processes from old paths or failed lockfile cleanups interfere with the new # instance. It is the most reliable way to handle path renames without leaving background processes behind.




set -e


HEARTBEAT_FILE="/tmp/sl5_aura/$SCRIPT_firstName.heartbeat"
SCRIPT_TO_START="$SCRIPT_DIR/../$SCRIPT_firstName.py"
MAX_STALE_SECONDS=5

# export DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/1000/bus"
export DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$(id -u)/bus"


export DISPLAY=:0

# if [ -f "$HOME/.Xauthority" ]; then export XAUTHORITY="$HOME/.Xauthority"; else XAUTH_TMP=$(ls -t /tmp/xauth_* 2>/dev/null | head -n 1); [ -n "$XAUTH_TMP" ] && export XAUTHORITY="$XAUTH_TMP"; fi

if command -v systemctl >/dev/null 2>&1; then
    USER_ENV=$(systemctl --user show-environment 2>/dev/null | grep -E '^(DISPLAY|WAYLAND_DISPLAY|XAUTHORITY|DBUS_SESSION_BUS_ADDRESS)=' | sed 's/^/export /' || true)
    [ -n "$USER_ENV" ] && eval "$USER_ENV"
fi
if [ -z "$XAUTHORITY" ]; then
    if [ -f "$HOME/.Xauthority" ]; then export XAUTHORITY="$HOME/.Xauthority"; else XAUTH_TMP=$(ls -t /tmp/xauth_* 2>/dev/null | head -n 1); [ -n "$XAUTH_TMP" ] && export XAUTHORITY="$XAUTH_TMP"; fi
fi



export DICTATION_SERVICE_STARTED_CORRECTLY="true"

if [ -f "$HEARTBEAT_FILE" ]
then
    last_update=$(cat "$HEARTBEAT_FILE")
    current_time=$(date +%s)
    age=$((current_time - last_update))

    if [ "$age" -lt "$MAX_STALE_SECONDS" ]
    then
        echo "Service appears to be running and healthy."
        exit 0
    else
        echo "Service heartbeat is stale. Attempting to restart."
    fi
else
    echo "Service is not running."
fi

echo "Activating virtual environment at '$SL5NET_AURA_PROJECT_ROOT/.venv'…"

if [ ! -f "$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3" ]; then
    echo "Virtual environment not found. Creating it at '$SL5NET_AURA_PROJECT_ROOT/.venv'…"
    python3 -m venv "$SL5NET_AURA_PROJECT_ROOT/.venv"
fi


source "$SL5NET_AURA_PROJECT_ROOT/.venv/bin/activate"

echo "Starting Python server from '$SL5NET_AURA_PROJECT_ROOT'…"
# We run the python script using its absolute path to be safe

echo "Starting service…"

#    RSS (Resident Set Size): Das ist der tatsächliche RAM-Verbrauch in htop oder top. Mit mimalloc sollte dieser Wert nach einem anfänglichen Anstieg sehr stabil bleiben und bei Inaktivität des Services sogar leicht sinken (weil mimalloc Speicher aggressiver ans OS zurückgibt als die Standard-glibc).

# Installation: sudo pacman -S mimalloc

# export PYTHONDONTWRITEBYTECODE=1

# Python environment settings
export PYTHONUNBUFFERED=1
export PYTHONDONTWRITEBYTECODE=1

export AIRFLOW__CORE__DAGS_FOLDER="$SL5NET_AURA_PROJECT_ROOT/orchestration/dags"
export AIRFLOW_HOME="$SL5NET_AURA_PROJECT_ROOT/orchestration"
# airflow scheduler # TODO its only protoype 20.5.'26 18:27 Wed

# --- Memory Allocator Logic (mimalloc) ---
MIMALLOC_FOUND=false

# Check if we are on Windows (Git Bash / MSYS)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" || "$OSTYPE" == "win32" ]]; then
    # On Windows, LD_PRELOAD does not work like on Linux.
    # To use mimalloc on Windows, Python usually needs to be linked during compilation.
    echo "Note: Memory allocator override (mimalloc) is skipped on Windows."
else
    # Potential paths for mimalloc on various Linux distributions
    # 1. Arch Linux: /usr/lib/libmimalloc.so
    # 2. Ubuntu/Debian: /usr/lib/x86_64-linux-gnu/libmimalloc.so.2 (or .so)
    # 3. Manual installs: /usr/local/lib/libmimalloc.so
    POSSIBLE_MIMALLOC_PATHS=(
        "/usr/lib/libmimalloc.so"
        "/usr/lib/x86_64-linux-gnu/libmimalloc.so"
        "/usr/lib/x86_64-linux-gnu/libmimalloc.so.2"
        "/usr/local/lib/libmimalloc.so"
    )

    for path in "${POSSIBLE_MIMALLOC_PATHS[@]}"; do
        if [ -f "$path" ]; then
            export LD_PRELOAD="$path"
            MIMALLOC_FOUND=true
            echo "Info: Using mimalloc for improved memory management ($path)."
            break
        fi
    done

    if [ "$MIMALLOC_FOUND" = false ]; then
        echo "Warning: mimalloc library not found. Falling back to default allocator."
        echo "Hint: Install it with 'sudo apt install libmimalloc-dev' (Ubuntu) or 'sudo pacman -S mimalloc' (Arch)."
    fi
fi

echo "LD_PRELOAD=$LD_PRELOAD"  # ← zur Bestätigung

# --- Start the Service ---
echo "Starting $SCRIPT_TO_START…"
#python3 "$SCRIPT_TO_START" &
"$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3" "$SCRIPT_TO_START" &



if [ "$detected_os" = "windows" ]; then
  echo "please start type_watcher.ahk"
  echo "please start trigger-hotkeys.ahk"
else
  # Dynami User-ID D-Bus
  USER_ID=$(id -u)

  # ony when DBUS_SESSION_BUS_ADDRESS
  if [ -z "$DBUS_SESSION_BUS_ADDRESS" ]; then
      export DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/$USER_ID/bus"
  fi

  # DISPLAY XAUTHORITY
  export DISPLAY="${DISPLAY:-:0}"
  # XAUTHORITY wird weiter unten dynamisch gesetzt

#  $SL5NET_AURA_PROJECT_ROOT/scripts/type_watcher/type_watcher_keep_alive.sh & # then it was not running at first dictation!! 31.7.'26 10:45 Fri
  # echo 'nohup "$SL5NET_AURA_PROJECT_ROOT/scripts/type_watcher/type_watcher_keep_alive.sh" >/dev/null 2>&1 &'

  nohup "$SL5NET_AURA_PROJECT_ROOT/scripts/type_watcher/type_watcher_keep_alive.sh" >/dev/null 2>&1 &
fi



