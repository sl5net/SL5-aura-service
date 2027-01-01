> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Crochets Aura SL5 : ajoutés

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'on_tick'

on_folder_change() et
on_reload() pour déclencher la logique après les rechargements à chaud. Utilisez-le pour « chaîner » l'exécution avec des scripts parents comme secure_packer.py pour les packages complexes.

# Guide du développeur : Hooks du cycle de vie des plugins

Aura SL5 permet aux plugins (Maps) de définir des "Hooks" spécifiques qui s'exécutent automatiquement lorsque l'état du module change. Ceci est essentiel pour les flux de travail avancés tels que le système **Secure Private Map**.

## Le crochet `on_folder_change` Crochet

Implémentation de la détection de crochet `on_folder_change`. Le rechargeur analyse maintenant le répertoire

## Le crochet `on_reload()`

La fonction `on_reload()` est une fonction facultative que vous pouvez définir dans n'importe quel module Carte.

### Comportement
*   **Déclencheur :** Exécuté immédiatement après le **rechargement à chaud** réussi d'un module (modification de fichier + déclenchement vocal).
*   **Contexte :** S'exécute dans le thread principal de l'application.
*   **Sécurité :** Enveloppé dans un bloc `try/except`. Les erreurs ici seront enregistrées mais ne feront **pas planter** l'application.

### Modèle d'utilisation : la « daisy chain »
Pour les packages complexes (comme Private Maps), vous disposez souvent de nombreux sous-fichiers, mais un seul script central (`secure_packer.py`) doit gérer la logique.

Vous pouvez utiliser le hook pour déléguer la tâche vers le haut :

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

## Hooks de démarrage : `on_plugin_load()` et `on_file_load()`

*   **Déclencheur :** Exécuté une fois par processus Aura pendant `load_maps_for_language()` (gardé par un fichier de verrouillage PID dans `state_manager.py`).
*   **Démarrage automatique :** Étant donné que `main.py` déclenche une première passe `'Program loaded'` juste après le chargement des modèles, `on_plugin_load()` s'exécute automatiquement au démarrage d'Aura.

## Crochet périodique : `on_tick()`

*   **Déclencheur :** Appelé périodiquement (intervalle d'environ 5 secondes) depuis la boucle principale dans `scripts/py/func/main.py` via `run_tick_hooks()`.
*   **Cas d'utilisation :** Alarmes, minuteries, rappels ou contrôles d'état périodiques légers.
*   **Sécurité et cycle de vie :**
    *   Enveloppé dans `try/except` afin que les erreurs du plugin n'interrompent jamais le traitement du déclencheur.
    *   Automatiquement ignoré lors des auto-tests (`AURA_SELF_TEST_RUNNING=1` ou `core_logic_self_test_FILE_is_running`).
    *   Respecte `PLUGINS_ENABLED`, `RULES_EXCLUDE` et les recharges à chaud via `map_reloader.py`.
    *   **Important :** Gardez `on_tick()` rapide et non bloquant ; générer un thread d'arrière-plan si une opération peut bloquer.

## Persistance du plugin et TTS multiplateforme

*   **Stockage de données :** Stockez l'état persistant du plugin sous `data/<plugin_name>/` (résolu via `get_aura_project_root()`).
*   **Sortie vocale (TTS) :** Utilisez `speak_inclusive_fallback(text_to_speak, language_code)` à partir de `scripts/py/func/audio_manager.py` (prend en charge Linux `espeak`/`espeak-ng`, Windows PowerShell SAPI et macOS `say` de manière asynchrone).
