# Heartbeat Watchdog & Incident Snapshots

## Purpose

Detects when Aura's main process stops responding and automatically saves diagnostic info for later analysis.

## How the Heartbeat Works

- `aura_engine.py` writes the current Unix timestamp to `/tmp/sl5_aura/aura_engine.heartbeat` every 5 seconds (main loop in `scripts/py/func/main.py`)
- The startup wrapper `scripts/activate-venv_and_run-server.sh` also reads this file to decide whether a restart is needed

## Watchdog Script

- Location: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Runs every minute via cron
- Compares current time to the heartbeat timestamp
- Stale threshold: 30 seconds (6x the normal write interval)
- State is tracked in `scripts/monitoring/state/heartbeat_status` (`ok` or `stale`) to trigger a snapshot only on the ok to stale transition, not on every stale check

## Snapshot Contents

On transition to stale, `scripts/monitoring/snapshot/collect_snapshot.sh` writes a timestamped file to `incidents/`:

- Process status (`pgrep -af`)
- Last 200 lines of `log/aura_engine.log`
- Memory (`free -h`) and disk (`df -h`)
- `dmesg` tail (may fail with a permission error depending on system config)
- `uptime`

## Rotation

`scripts/monitoring/snapshot/rotate_snapshots.sh` keeps the 10 most recent snapshots, deleting older ones.

## Adjusting the Threshold

Edit `STALE_THRESHOLD_SECONDS` in `scripts/monitoring/heartbeat/watchdog_check.sh`.

## Known Limitation

`dmesg` may require elevated permissions on some systems. If so, the snapshot's dmesg section shows a permission error instead of kernel log output.

## Related

`docs/TROUBLESHOOTING.md` has the user-facing steps for a stale heartbeat.
