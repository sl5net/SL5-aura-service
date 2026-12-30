> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# Heartbeat Watchdog &gt; instantáneas de incidentes

## Purpose

Detecta cuando el proceso principal de Aura deja de responder y automáticamente ahorra información de diagnóstico para el análisis posterior.

## How the Heartbeat Works

- `aura_engine.py` escribe el actual Timetamp Unix a `/tmp/sl5_aura/aura_engine.heartbeat` cada 5 segundos (lazo principal en `scripts/py/func/main.py`)
- El envoltorio de arranque `scripts/activate-venv_and_run-server.sh` también lee este archivo para decidir si se necesita un reinicio

## Watchdog Script

- Ubicación: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Corre cada minuto a través de cron
- Compara el tiempo actual con el ritmo cardíaco
- Umbral de escalera: 30 segundos (6x el intervalo de escritura normal)
- El estado se rastrea en `scripts/monitoring/state/heartbeat_status` (`ok` o `stale`) para desencadenar una instantánea sólo en la transición correcta para estabilizar, no en cada comprobación de la situación

## Snapshot Contents

En la transición a la estalla, `scripts/monitoring/snapshot/collect_snapshot.sh` escribe un archivo a vecestampado a `incidents/`:

- Estado del proceso (`pgrep -af`)
- Últimas 200 líneas de `log/aura_engine.log`
- Memoria (`free -h`) y disco (`df -h`)
- cola `dmesg` (puede fallar con un error de permiso dependiendo del configuración del sistema)
- `uptime`

## Rotation

`scripts/monitoring/snapshot/rotate_snapshots.sh` mantiene las 10 instantáneas más recientes, eliminando las más antiguas.

## Adjusting the Threshold

Editar `STALE_THRESHOLD_SECONDS` en `scripts/monitoring/heartbeat/watchdog_check.sh`.

## Known Limitation

`dmesg` puede requerir permisos elevados en algunos sistemas. Si es así, la sección dmesg de la instantánea muestra un error de permiso en lugar de la salida del registro del kernel.

## Related

`docs/TROUBLESHOOTING.md` tiene los pasos orientados al usuario para un latido del corazón.
