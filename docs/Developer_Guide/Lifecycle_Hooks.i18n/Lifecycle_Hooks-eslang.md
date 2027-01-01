> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Ganchos Aura SL5: Agregados

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'en_carga_archivo'
HOOK_RELOAD = 'al_recargar'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'en_tick'

on_folder_change() y
on_reload() para activar la lógica después de recargas en caliente. Utilice esto para la ejecución en cadena de scripts principales como Secure_packer.py para paquetes complejos.

# Guía para desarrolladores: enlaces del ciclo de vida de los complementos

Aura SL5 permite que los complementos (Mapas) definan "Hooks" específicos que se ejecutan automáticamente cuando cambia el estado del módulo. Esto es esencial para flujos de trabajo avanzados como el sistema **Secure Private Map**.

## El gancho `on_folder_change` Gancho

Se implementó la detección de gancho `on_folder_change`. El recargador ahora escanea el directorio.

## El gancho `on_reload()`

La función `on_reload()` es una función opcional que puede definir en cualquier módulo de Mapa.

### Comportamiento
*   **Activador:** Se ejecuta inmediatamente después de que un módulo se **recarga en caliente** con éxito (modificación de archivo + activador de voz).
*   **Contexto:** Se ejecuta dentro del hilo principal de la aplicación.
*   **Seguridad:** Envuelto en un bloque `try/except`. Los errores aquí se registrarán pero **no bloquearán** la aplicación.

### Patrón de uso: la "cadena tipo margarita"
Para paquetes complejos (como Private Maps), a menudo tiene muchos subarchivos, pero solo un script central (`secure_packer.py`) debe manejar la lógica.

Puedes usar el gancho para delegar la tarea hacia arriba:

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

## Ganchos de inicio: `on_plugin_load()` y `on_file_load()`

*   **Activador:** Se ejecuta una vez por proceso de Aura durante `load_maps_for_language()` (protegido por un archivo de bloqueo PID en `state_manager.py`).
*   **Inicio automático:** Dado que `main.py` activa un pase inicial de `'Program loaded'` justo después de cargar los modelos, `on_plugin_load()` se ejecuta automáticamente al iniciar Aura.

## Gancho periódico: `on_tick()`

*   **Activador:** Se llama periódicamente (intervalo de ~5 segundos) desde el bucle principal en `scripts/py/func/main.py` a través de `run_tick_hooks()`.
*   **Casos de uso:** Alarmas, temporizadores, recordatorios o comprobaciones de estado periódicas ligeras.
*   **Seguridad y ciclo de vida:**
    *   Envuelto en `try/except` para que los errores del complemento nunca interrumpan el procesamiento del activador.
    *   Omitido automáticamente durante las autopruebas (`AURA_SELF_TEST_RUNNING=1` o `core_logic_self_test_FILE_is_running`).
    *   Respeta `PLUGINS_ENABLED`, `RULES_EXCLUDE` y recargas en caliente a través de `map_reloader.py`.
    *   **Importante:** Mantenga `on_tick()` rápido y sin bloqueos; genera un hilo en segundo plano si una operación puede bloquearse.

## Persistencia de complementos y TTS multiplataforma

*   **Almacenamiento de datos:** Almacena el estado del complemento persistente en `data/<plugin_name>/` (resuelto a través de `get_aura_project_root()`).
*   **Salida hablada (TTS):** Utilice `speak_inclusive_fallback(text_to_speak, language_code)` desde `scripts/py/func/audio_manager.py` (admite Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI y macOS `say` de forma asincrónica).
