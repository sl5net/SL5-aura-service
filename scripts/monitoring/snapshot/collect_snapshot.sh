#!/bin/bash
# monitoring/snapshot/collect_snapshot.sh

collect_snapshot() {
    local incidents_dir="$1"
    local log_file="$2"
    local process_pattern="$3"
    local snapshot_file="$incidents_dir/incident_$(date +%Y%m%d_%H%M%S).txt"

    mkdir -p "$incidents_dir"

    {
        echo "=== SNAPSHOT TIME ==="
        date "+%Y-%m-%d %H:%M:%S %Z"

        echo
        echo "=== PROCESS STATUS (pgrep -af) ==="
        pgrep -af "$process_pattern" || echo "No matching process found."

        echo
        echo "=== LOG TAIL ($log_file, last 200 lines) ==="
        if [ -f "$log_file" ]; then
            tail -n 200 "$log_file"
        else
            echo "Log file not found: $log_file"
        fi

        echo
        echo "=== MEMORY (free -h) ==="
        free -h

        echo
        echo "=== DISK (df -h) ==="
        df -h

        echo
        echo "=== DMESG TAIL (last 100 lines, OOM check) ==="
        dmesg -T 2>&1 | tail -n 100

        echo
        echo "=== UPTIME ==="
        uptime
    } > "$snapshot_file"

    echo "$snapshot_file"
}
