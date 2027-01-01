> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Ganchos Aura SL5: Adicionados

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'on_tick'

on_folder_change() e
on_reload() para acionar a lógica após recarregamentos a quente. Use isso para execução em "cadeia" de scripts pais como secure_packer.py para pacotes complexos.

# Guia do desenvolvedor: ganchos do ciclo de vida do plug-in

Aura SL5 permite que plugins (Mapas) definam "Hooks" específicos que são executados automaticamente quando o estado do módulo muda. Isso é essencial para fluxos de trabalho avançados, como o sistema **Secure Private Map**.

## O gancho `on_folder_change` Gancho

Detecção de gancho `on_folder_change` implementada. O recarregador agora verifica o diretório

## O Gancho `on_reload()`

A função `on_reload()` é uma função opcional que você pode definir em qualquer módulo Mapa.

### Comportamento
*   **Trigger:** Executado imediatamente após um módulo ser recarregado com sucesso **hot-reload** (modificação de arquivo + trigger por voz).
*   **Contexto:** É executado no thread principal do aplicativo.
*   **Segurança:** Envolto em um bloco `try/except`. Os erros aqui serão registrados, mas **não travarão** o aplicativo.

### Padrão de uso: O "Daisy Chain"
Para pacotes complexos (como Mapas Privados), muitas vezes você tem muitos subarquivos, mas apenas um script central (`secure_packer.py`) deve lidar com a lógica.

Você pode usar o gancho para delegar a tarefa para cima:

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

## Ganchos de inicialização: `on_plugin_load()` e `on_file_load()`

*   **Trigger:** Executado uma vez por processo Aura durante o `load_maps_for_language()` (protegido por um arquivo de bloqueio PID no `state_manager.py`).
*   **Inicialização automática:** Como o `main.py` aciona uma passagem inicial do `'Program loaded'` logo após o carregamento dos modelos, o `on_plugin_load()` é executado automaticamente na inicialização do Aura.

## Gancho Periódico: `on_tick()`

*   **Trigger:** Chamado periodicamente (intervalo de aproximadamente 5 segundos) do loop principal em `scripts/py/func/main.py` via `run_tick_hooks()`.
*   **Casos de uso:** Alarmes, cronômetros, lembretes ou verificações periódicas leves de status.
*   **Segurança e Ciclo de Vida:**
    *   Envolvido em `try/except` para que erros de plug-in nunca interrompam o processamento do gatilho.
    *   Ignorado automaticamente durante os autotestes (`AURA_SELF_TEST_RUNNING=1` ou `core_logic_self_test_FILE_is_running`).
    *   Respeita `PLUGINS_ENABLED`, `RULES_EXCLUDE` e recarregamentos a quente via `map_reloader.py`.
    *   **Importante:** Mantenha o `on_tick()` rápido e sem bloqueio; gerar um thread em segundo plano se uma operação puder ser bloqueada.

## Persistência de plug-in e TTS multiplataforma

*   **Armazenamento de dados:** Armazene o estado persistente do plugin em `data/<plugin_name>/` (resolvido via `get_aura_project_root()`).
*   **Saída falada (TTS):** Use `speak_inclusive_fallback(text_to_speak, language_code)` do `scripts/py/func/audio_manager.py` (suporta Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI e macOS `say` de forma assíncrona).
