> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# Tab-Umschalten:

# Alt: 1-9
## Alt+9 löst alle Tasten aus

# Tab: 1-9
## 9 löst alle Tasten aus

# Ziffernblock: 1-9
## NumPad+9 löst alle Tasten aus

Routing & Regelverhalten
- **Einstellungen**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, aktiv, auch wenn `DEV_MODE = 1`; während `AURA_SELF_TEST_RUNNING` umgangen) und `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- **`FUZZY_MAP_pre` Full-Match**: Umgeht Scratchpad und injiziert direkt (nützlich für Befehle und Formularfelder).
- **Normale Rede & `FUZZY_MAP`**: Öffnet oder fügt Scratchpad hinzu, wenn der Überprüfungsmodus aktiviert ist.
- **CLI / API (`output_dir_override`)**: `/process_cli` fordert, Scratchpad zu umgehen und Ausgabedateien direkt zu schreiben.

