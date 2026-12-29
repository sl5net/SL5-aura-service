#!/bin/bash
# monitoring/heartbeat/watchdog_check.sh

SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
PROJECT_ROOT=$(realpath "$SCRIPT_DIR/../../..")

source "$SCRIPT_DIR/get_heartbeat_age_seconds.sh"
source "$PROJECT_ROOT/scripts/monitoring/snapshot/collect_snapshot.sh"
source "$PROJECT_ROOT/scripts/monitoring/snapshot/rotate_snapshots.sh"

HEARTBEAT_FILE="/tmp/sl5_aura/aura_engine.heartbeat"
LOG_FILE="$PROJECT_ROOT/log/aura_engine.log"
INCIDENTS_DIR="$PROJECT_ROOT/incidents"
STATE_DIR="$PROJECT_ROOT/scripts/monitoring/state"
STATE_FILE="$STATE_DIR/heartbeat_status"
PROCESS_PATTERN="/aura_engine\.py"

STALE_THRESHOLD_SECONDS=30
MAX_SNAPSHOT_COUNT=10

mkdir -p "$STATE_DIR"

age=$(get_heartbeat_age_seconds "$HEARTBEAT_FILE")

previous_status="ok"
if [ -f "$STATE_FILE" ]; then
    previous_status=$(cat "$STATE_FILE")
fi

if [ "$age" = "missing" ] || [ "$age" -gt "$STALE_THRESHOLD_SECONDS" ]
then
    current_status="stale"
else
    current_status="ok"
fi

if [ "$current_status" = "stale" ] && [ "$previous_status" = "ok" ]
then
    snapshot_path=$(collect_snapshot "$INCIDENTS_DIR" "$LOG_FILE" "$PROCESS_PATTERN")
    rotate_snapshots "$INCIDENTS_DIR" "$MAX_SNAPSHOT_COUNT"
fi

echo "$current_status" > "$STATE_FILE"
