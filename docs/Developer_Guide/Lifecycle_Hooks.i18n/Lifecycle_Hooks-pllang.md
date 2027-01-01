> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Haki Aura SL5: Dodano

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'przy ładowaniu_pliku'
HOOK_RELOAD = 'przy_przeładowaniu'
HOOK_UPSTREAM = 'na_zmianę_folderu'
HOOK_TICK = 'on_tick'

on_folder_change() i
on_reload() do wyzwalania logiki po ponownym załadowaniu na gorąco. Użyj tego, aby wykonać łańcuchowo wykonywanie skryptów nadrzędnych, takich jak secure_packer.py w przypadku złożonych pakietów.

# Przewodnik programisty: Haki cyklu życia wtyczek

Aura SL5 umożliwia wtyczkom (Mapom) zdefiniowanie konkretnych „Hooków”, które są wykonywane automatycznie w przypadku zmiany stanu modułu. Jest to niezbędne w przypadku zaawansowanych przepływów pracy, takich jak system **Bezpieczna mapa prywatna**.

## Hak `on_folder_change` Hak

Zaimplementowano wykrywanie haków `on_folder_change`. Program reloader skanuje teraz katalog

## Hak `on_reload()`

Funkcja `on_reload()` jest funkcją opcjonalną, którą można zdefiniować w dowolnym module Map.

### Zachowanie
*   **Wyzwalacz:** Wykonywany natychmiast po pomyślnym **przeładowaniu modułu na gorąco** (modyfikacja pliku + wyzwalanie głosowe).
*   **Kontekst:** Działa w głównym wątku aplikacji.
*   **Bezpieczeństwo:** Zapakowane w blok `try/except`. Błędy tutaj zostaną zarejestrowane, ale **nie spowodują awarii** aplikacji.

### Schemat użycia: „łańcuch szeregowy”
W przypadku złożonych pakietów (takich jak mapy prywatne) często masz wiele plików podrzędnych, ale tylko jeden centralny skrypt (`secure_packer.py`) powinien obsługiwać logikę.

Za pomocą haka możesz delegować zadanie w górę:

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

## Haki startowe: `on_plugin_load()` i `on_file_load()`

*   **Wyzwalacz:** Wykonywany raz na proces Aura podczas `load_maps_for_language()` (chroniony plikiem blokady PID w `state_manager.py`).
*   **Automatyczne uruchamianie:** Ponieważ `main.py` uruchamia początkowe przejście `'Program loaded'` zaraz po załadowaniu modelu, `on_plugin_load()` uruchamia się automatycznie przy uruchomieniu Aury.

## Okresowy hak: `on_tick()`

*   **Wyzwalacz:** Wywoływany okresowo (w odstępie ~5 sekund) z głównej pętli w `scripts/py/func/main.py` poprzez `run_tick_hooks()`.
*   **Przypadki użycia:** alarmy, liczniki czasu, przypomnienia lub proste okresowe kontrole stanu.
*   **Bezpieczeństwo i cykl życia:**
    *   Zapakowane w `try/except`, więc błędy wtyczek nigdy nie zakłócają przetwarzania wyzwalacza.
    *   Automatycznie pomijane podczas autotestów (`AURA_SELF_TEST_RUNNING=1` lub `core_logic_self_test_FILE_is_running`).
    *   Respektuje `PLUGINS_ENABLED`, `RULES_EXCLUDE` i ponowne ładowanie na gorąco poprzez `map_reloader.py`.
    *   **Ważne:** Utrzymuj `on_tick()` szybki i nieblokujący; odtwórz wątek w tle, jeśli operacja może zostać zablokowana.

## Trwałość wtyczek i wieloplatformowy TTS

*   **Przechowywanie danych:** Przechowuj trwały stan wtyczki pod `data/<plugin_name>/` (rozwiązany przez `get_aura_project_root()`).
*   **Wyjście mówione (TTS):** Użyj `speak_inclusive_fallback(text_to_speak, language_code)` z `scripts/py/func/audio_manager.py` (obsługuje asynchronicznie Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI i macOS `say`).
