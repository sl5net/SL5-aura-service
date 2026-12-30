> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# Heartbeat Watchdog & Incident Snapshots

Cel

Wykrywa, kiedy główny proces Aury przestaje odpowiadać i automatycznie zapisuje informacje diagnostyczne do późniejszej analizy.

# How the Heartbeat Works

- `aura_engine.py` zapisuje bieżący znacznik czasu Uniksa na `/tmp/sl5_aura/aura_engine.heartbeat` co 5 sekund (pętla główna w `scripts/py/func/main.py`)
- Rozpocząć owijanie `scripts/activate-venv_and_run-server.sh` również czyta ten plik, aby zdecydować, czy restart jest potrzebny

# # Watchdog Script

- Lokalizacja: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Biega co minutę przez cron
- Kompresuje bieżący czas do znacznika czasu bicia serca
- Próg opóźnienia: 30 sekund (6x normalny przedział zapisu)
- Państwo jest śledzone w `scripts/monitoring/state/heartbeat_status` (`ok` lub `stale`), aby uruchomić migawkę tylko w przypadku przejścia ok na nieświeży, nie w przypadku każdej próby

# # Snapshot content

Po przejściu na nieświeży, `scripts/monitoring/snapshot/collect_snapshot.sh` pisze plik oznaczony czasem do `incidents/`:

- Status procesu (`pgrep -af`)
- Ostatnie 200 linii `log/aura_engine.log`
- Pamięć (`free -h`) i dysk (`df -h`)
- `dmesg` tail (może nie powiodło się z błędem zezwolenia w zależności od konfiguracji systemu)
- `uptime`

# # Obrót

`scripts/monitoring/snapshot/rotate_snapshots.sh` przechowuje 10 ostatnich zdjęć, usuwając starsze.

# # Dostosowywanie progów

Edytuj `STALE_THRESHOLD_SECONDS` w `scripts/monitoring/heartbeat/watchdog_check.sh`.

Znane ograniczenie

`dmesg` może wymagać zwiększonych uprawnień na niektórych systemach. Jeśli tak, sekcja dmesg migawki pokazuje błąd w pozwoleniu zamiast wyjść dziennika jądra.

# # Powiązane

`docs/TROUBLESHOOTING.md` ma stojące przed użytkownikiem kroki dla tętna.
