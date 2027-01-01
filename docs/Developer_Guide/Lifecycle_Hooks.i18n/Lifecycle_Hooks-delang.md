> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Aura SL5-Haken: Hinzugefügt

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'on_tick'

on_folder_change() und
on_reload() zum Auslösen der Logik nach Hot-Reloads. Verwenden Sie dies, um die Ausführung komplexer Pakete mit übergeordneten Skripten wie secure_packer.py zu verketten.

# Entwicklerhandbuch: Plugin-Lebenszyklus-Hooks

Mit Aura SL5 können Plugins (Maps) spezifische „Hooks“ definieren, die automatisch ausgeführt werden, wenn sich der Status des Moduls ändert. Dies ist für erweiterte Arbeitsabläufe wie das **Secure Private Map**-System unerlässlich.

## Der `on_folder_change`-Hook Hook

`on_folder_change`-Hook-Erkennung implementiert. Der Reloader durchsucht nun das Verzeichnis

## Der `on_reload()`-Hook

Die `on_reload()`-Funktion ist eine optionale Funktion, die Sie in jedem Map-Modul definieren können.

### Verhalten
*   **Trigger:** Wird sofort ausgeführt, nachdem ein Modul erfolgreich **hot-reloaded** wurde (Dateiänderung + Sprachauslöser).
*   **Kontext:** Wird im Hauptanwendungsthread ausgeführt.
*   **Sicherheit:** Eingepackt in einen `try/except`-Block. Fehler hier werden protokolliert, führen jedoch **nicht zum Absturz** der Anwendung.

### Nutzungsmuster: Die „Daisy Chain“
Bei komplexen Paketen (wie Private Maps) gibt es oft viele Unterdateien, aber nur ein zentrales Skript (`secure_packer.py`) sollte die Logik übernehmen.

Mit dem Hook können Sie die Aufgabe nach oben delegieren:

```python
# Example: Delegating logic to a parent script
import importlib.util
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def on_reload():
    """
    Searches for 'secure_packer.py' in parent directories and executes it.
    """
    logger.info("🔄 Map modified. Triggering packer...")
    
    current_path = Path(__file__).resolve()
    search_dir = current_path.parent
    packer_script = None

    # Search upwards (max 4 levels)
    for _ in range(4):
        candidate = search_dir / "secure_packer.py"
        if candidate.exists():
            packer_script = candidate
            break
        if search_dir.name in ["maps", "config"]: break
        search_dir = search_dir.parent

    if packer_script:
        try:
            # Dynamic Import & Execution
            spec = importlib.util.spec_from_file_location("packer_dyn", packer_script)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            if hasattr(module, 'on_reload'):
                module.on_reload()
        except Exception as e:
            logger.error(f"❌ Failed to run packer: {e}")
```

## Startup-Hooks: `on_plugin_load()` und `on_file_load()`

*   **Auslöser:** Wird einmal pro Aura-Prozess während `load_maps_for_language()` ausgeführt (geschützt durch eine PID-Sperrdatei in `state_manager.py`).
*   **Automatischer Start:** Da `main.py` direkt nach dem Laden der Modelle einen ersten `'Program loaded'`-Durchlauf auslöst, wird `on_plugin_load()` beim Aura-Start automatisch ausgeführt.

## Periodischer Hook: `on_tick()`

*   **Trigger:** Wird regelmäßig (~5-Sekunden-Intervall) von der Hauptschleife in `scripts/py/func/main.py` über `run_tick_hooks()` aufgerufen.
*   **Anwendungsfälle:** Alarme, Timer, Erinnerungen oder einfache regelmäßige Statusprüfungen.
*   **Sicherheit und Lebenszyklus:**
    *   In `try/except` verpackt, sodass Plugin-Fehler niemals die Triggerverarbeitung unterbrechen.
    *   Wird bei Selbsttests automatisch übersprungen (`AURA_SELF_TEST_RUNNING=1` oder `core_logic_self_test_FILE_is_running`).
    *   Respektiert `PLUGINS_ENABLED`, `RULES_EXCLUDE` und Hot-Reloads über `map_reloader.py`.
    *   **Wichtig:** Halten Sie `on_tick()` schnell und nicht blockierend; Erzeugt einen Hintergrundthread, wenn ein Vorgang blockiert werden könnte.

## Plugin-Persistenz und plattformübergreifendes TTS

*   **Datenspeicherung:** Permanenten Plugin-Status unter `data/<plugin_name>/` speichern (aufgelöst über `get_aura_project_root()`).
*   **Gesprochene Ausgabe (TTS):** Verwenden Sie `speak_inclusive_fallback(text_to_speak, language_code)` von `scripts/py/func/audio_manager.py` (unterstützt asynchron Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI und macOS `say`).
