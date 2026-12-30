> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

Heartbeat Watchdog & Incident Snapshots

## Zweck

Erkennt, wenn der Hauptprozess von Aura aufhört zu reagieren und speichert automatisch diagnostische Informationen für spätere Analysen.

Wie der Heartbeat funktioniert

- `aura_engine.py` schreibt alle 5 Sekunden den aktuellen Unix-Zeitstempel in `/tmp/sl5_aura/aura_engine.heartbeat` (Hauptschleife in `scripts/py/func/main.py`)
- Der Startup-Wrapper `scripts/activate-venv_and_run-server.sh` liest auch diese Datei, um zu entscheiden, ob ein Neustart erforderlich ist

## Watchdog Script

- Standort: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Läuft jede Minute über Cron
- Vergleicht die aktuelle Zeit mit dem Heartbeat-Zeitstempel
- Stale-Schwelle: 30 Sekunden (6x das normale Schreibintervall)
- Der Zustand wird in `scripts/monitoring/state/heartbeat_status` (`ok` oder `stale`) verfolgt, um einen Snapshot nur beim Übergang von ok zu alt auszulösen, nicht bei jeder veralteten Überprüfung.

## Snapshot-Inhalte

Beim Übergang zu veraltet schreibt `scripts/monitoring/snapshot/collect_snapshot.sh` eine Zeitstempeldatei in `incidents/`:

- Prozessstatus (`pgrep -af`)
- Die letzten 200 Zeilen von `log/aura_engine.log`
- Speicher (`free -h`) und Festplatte (`df -h`)
- `dmesg` tail (kann mit einem Berechtigungsfehler je nach Systemkonfiguration fehlschlagen)
- `uptime`

EPMATHMARKEREP Rotation

`scripts/monitoring/snapshot/rotate_snapshots.sh` behält die 10 neuesten Snapshots und löscht ältere.

## Einstellen der Schwelle

Bearbeiten Sie `STALE_THRESHOLD_SECONDS` in `scripts/monitoring/heartbeat/watchdog_check.sh`.

## Bekannte Begrenzung

`dmesg` erfordert möglicherweise erhöhte Berechtigungen auf einigen Systemen. Wenn ja, zeigt der dmesg-Abschnitt des Snapshots einen Berechtigungsfehler anstelle der Kernelprotokollausgabe an.

Related

`docs/TROUBLESHOOTING.md` hat die benutzerseitigen Schritte für einen abgestandenen Herzschlag.
