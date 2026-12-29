#!/bin/bash
# monitoring/heartbeat/get_heartbeat_age_seconds.sh

get_heartbeat_age_seconds() {
    local heartbeat_file="$1"

    if [ ! -f "$heartbeat_file" ]; then
        echo "missing"
        return 1
    fi

    local last_update
    last_update=$(cat "$heartbeat_file")

    local current_time
    current_time=$(date +%s)

    echo $((current_time - last_update))
}
