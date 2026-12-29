#!/bin/bash
# monitoring/snapshot/rotate_snapshots.sh

rotate_snapshots() {
    local incidents_dir="$1"
    local max_count="$2"

    local total_count
    total_count=$(ls -1 "$incidents_dir"/incident_*.txt 2>/dev/null | wc -l)

    if [ "$total_count" -le "$max_count" ]; then
        return 0
    fi

    local excess_count=$((total_count - max_count))

    ls -1t "$incidents_dir"/incident_*.txt | tail -n "$excess_count" | while read -r old_file
    do
        rm -f "$old_file"
    done
}
