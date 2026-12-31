#!/bin/bash
# scripts/restart_venv_and_run-server.sh

# --- Configuration ---
SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

SL5NET_AURA_PROJECT_ROOT=$(realpath "$SCRIPT_DIR/..")

cd "$SL5NET_AURA_PROJECT_ROOT" || { echo "Error cd $SL5NET_AURA_PROJECT_ROOT to Project-Root ==> exit"; exit 1; }


SERVER_SCRIPT="$SCRIPT_DIR/activate-venv_and_run-server.sh"

#SERVICE_NAME_MAIN="aura_engine.py"
SERVICE_NAME_MAIN="/aura_engine\.py"

SERVICE_NAME_API="scripts.py.service_api"

os_type=$(uname -s)
if [[ "$os_type" == "MINGW"* || "$os_type" == "CYGWIN"* || "$os_type" == "MSYS"* ]]; then
    # This is a Windows-based shell environment
    detected_os="windows"
else
    # This is any other OS (Linux, macOS, FreeBSD, etc.)
    detected_os="other"
fi

if [ "$detected_os" = "windows" ]; then
  echo "please start type_watcher.ahk"
  echo "please start trigger-hotkeys.ahk"
else
  SERVICE_NAME_WATCHER="type_watcher_keep_alive.sh"
  SERVICE_NAME_WATCHER2="type_watcher_keep_alive.sh"
fi


export LC_ALL=en_US.UTF-8
export LC_CTYPE=en_US.UTF-8

echo "Requesting restart for all services…"

# --- Step 1: Check if any of the target processes are running ---
# The -f flag for pgrep searches the full command line.

if ! pgrep -f "$SERVICE_NAME_MAIN" > /dev/null && ! pgrep -f "$SERVICE_NAME_WATCHER" > /dev/null && ! pgrep -f "$SERVICE_NAME_API" > /dev/null; then
  
    echo "Info: No running server or watcher processes found. Starting fresh."
else
    # --- Step 2: Kill ALL old processes (Main Service AND Watcher) ---
    echo "Stopping old processes…"
    # Use -f to match the full command line, just like in pgrep.
    # pkill -f "$SERVICE_NAME_MAIN"
    
    # Use -f to match the full command line, just like in pgrep.
    pkill -9 -f "$SERVICE_NAME_MAIN"
    pkill -f "$SERVICE_NAME_WATCHER"

    # Stop stale API process (restarts on demand via run_palette_command.py)
    pkill -f "$SERVICE_NAME_API"


    # realpath /tmp/../tmp/../tmp
    # /tmp
    # SL5NET_AURA_PROJECT_ROOT=realpath $SCRIPT_DIR/..
    SL5NET_AURA_PROJECT_ROOT=$(realpath "$SCRIPT_DIR/..")

    echo SCRIPT_DIR=$SCRIPT_DIR
    echo SL5NET_AURA_PROJECT_ROOT=$SL5NET_AURA_PROJECT_ROOT

    echo "Activating virtual environment at '$SL5NET_AURA_PROJECT_ROOT/.venv'…"
    cd $SL5NET_AURA_PROJECT_ROOT

#    find . | grep -E "(__pycache__|\.pyc|\.pyo$)" | xargs rm -rf

    # https://stackoverflow.com/ai-assist/chat/2ca510cd-662e-444c-8a95-73b3826771df
    find . -type d -name "__pycache__" -prune -exec rm -rf {} +
    find . -type f \( -name "*.pyc" -o -name "*.pyo" \) -delete

    if [ "$detected_os" = "windows" ]; then
        VENV_ACTIVATE="$SL5NET_AURA_PROJECT_ROOT/.venv/Scripts/activate"
        VENV_PYTHON="$SL5NET_AURA_PROJECT_ROOT/.venv/Scripts/python.exe"
    else
        VENV_ACTIVATE="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/activate"
        VENV_PYTHON="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python"
    fi

    if [ ! -x "$VENV_PYTHON" ]; then
        if command -v uv >/dev/null 2>&1; then
            if command -v python3 >/dev/null 2>&1 && python3 -c "import math, subprocess" >/dev/null 2>&1; then
                uv venv --python python3 .venv
            else
                uv venv --managed-python --python 3.12 .venv
            fi
        else
            python3 -m venv .venv
        fi
    fi

    [ -f "$VENV_ACTIVATE" ] && source "$VENV_ACTIVATE"
    end_aura_enginePY="$SL5NET_AURA_PROJECT_ROOT/scripts/py/end_aura_engine.py"
    echo end_aura_enginePY=$end_aura_enginePY
    if [ -x "$VENV_PYTHON" ]; then
        "$VENV_PYTHON" "$end_aura_enginePY"
    fi



    # --- Step 3: Reliably wait for BOTH processes to terminate ---
    echo -n "Waiting for all processes to shut down "
    TIMEOUT_SECONDS=10
    for (( i=0; i<TIMEOUT_SECONDS; i++ )); do
        # The loop continues as long as EITHER the main service OR the watcher is found.

        # Wait until main service, watcher, and API process are all stopped.
        if ! pgrep -f "$SERVICE_NAME_MAIN" > /dev/null && ! pgrep -f "$SERVICE_NAME_WATCHER" > /dev/null && ! pgrep -f "$SERVICE_NAME_API" > /dev/null; then
          
            echo -e "\nInfo: All services have been terminated."
            break # Exit the loop, we are done waiting.
        fi
        echo -n "."
        sleep 1
    done
fi

sleep 1

# --- Step 4: Start the new server instance ---
echo "Starting new server and watcher…"
if [ -x "$SERVER_SCRIPT" ]; then
    "$SERVER_SCRIPT"
else
    echo "Error: Server script is not executable: $SERVER_SCRIPT"
    echo "Please run: chmod +x $SERVER_SCRIPT"
    exit 1
fi

echo "Server started or closed now."
