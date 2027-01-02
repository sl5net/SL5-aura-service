# scripts/py/func/process_text_in_background.py
import difflib
import importlib
import importlib.util
import locale
import logging
import os
import pkgutil
import platform
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Any

import psutil
from thefuzz import fuzz

from scripts.py.func.config.dynamic_settings import settings
from scripts.py.func.guess_lt_language_from_model import guess_lt_language_from_model

from . import global_state
from .audio.handle_tts_fallback import handle_tts_fallback
from .auto_fix_module import try_auto_fix_module
from .checks.trigger_aura_maintenance import trigger_aura_maintenance

from .scratchpad.get_scratchpad_initial_lt_mode import (
    get_scratchpad_initial_lt_mode,
)
from .scratchpad.route_to_scratchpad import route_to_scratchpad

# from .config.regex_cache import REGEX_COMPILE_CACHE
from .config.regex_cache import get_cached_regex
from .correct_text_by_languagetool import correct_text_by_languagetool
from .get_active_window_title import get_active_window_title_safe
from .global_state import (
    OUT_OF_ORDER_CACHE,
    SEQUENCE_LOCK,
    SESSION_LAST_PROCESSED,
    SIGNATURE_TIMES,
    resolve_execute_only,
)
from .log_memory_details import log4DEV
from .map_reloader import auto_reload_modified_maps
from .should_skip_idle_rule import should_skip_idle_rule
from .normalize_punctuation import normalize_punctuation
from .notify import notify
from .process_text_in_background_helper.load_module_from_path import (
    load_module_from_path,
)
from .process_text_in_background_helper.resolve_file_replacement import (
    resolve_file_replacement,
)
from .process_text_in_background_helper.run_on_match_exec import run_on_match_exec
from .setup_initial_model import get_model_name_from_key
from .state_manager import should_trigger_startup
from .utils.aura_cache import get_cached_result, set_cached_result
from .window_filter import is_window_title_skippable
from .windows_apply_correction_with_sync import windows_apply_correction_with_sync

# global last_signature_time

_active_window_title = ""

# scripts/py/func/process_text_in_background.py
GLOBAL_PUNCTUATION_MAP = {} # noqa: F824
GLOBAL_FUZZY_MAP_PRE = [] # noqa: F824
GLOBAL_FUZZY_MAP = [] # noqa: F824

# Interesting from GitHub CI (17.8.'26 08:48 Mon, False 812 MAPS online, True 811 Maps,17.8.'26 09:04 Mon False: 810 Maps, avg 0.10s, 17.8.'26 09:28 Mon: Aura Core Logic (39 Tests across 812 Maps, avg 0.09s warm / 0.45s cold) )



def _str_to_bool(val: Any) -> bool:
    if isinstance(val, bool):
        return val
    if val is None:
        return False
    s = str(val).strip().lower()
    return s in ("1", "true", "t", "yes", "y", "on")

# def resolve_execute_only(options: Mapping[str, Any])->bool:
#     if getattr(SEQUENCE_LOCK, 'execute_only_event').is_set():
#         return True
#     if 'execute_only' not in options:
#         return getattr(SEQUENCE_LOCK, 'execute_only_event').is_set()
#     if _str_to_bool(options.get('execute_only')):
#         getattr(SEQUENCE_LOCK, 'execute_only_event').set()
#         return True
#     return getattr(SEQUENCE_LOCK, 'execute_only_event').is_set()

# def resolve_execute_only_OLD_20260707_0042(options: Mapping[str, Any], current_flag: bool) -> bool:
#     if current_flag:
#         return True
#     if 'execute_only' not in options:
#         return current_flag
#     return _str_to_bool(options.get('execute_only'))
#


def ensure_path(p: str | os.PathLike | Path | None) -> Path | None:
    if p is None:
        return None
    return p if isinstance(p, (Path, os.PathLike)) else Path(p)



def normalize_fuzzy_map_rule_entry(entry):
    if len(entry) == 2:
        return *entry, 75, {'command_flags': re.IGNORECASE}
    if len(entry) == 3:
        if isinstance(entry[2], dict):
            # Fall: (Ersatz, Pattern, {Optionen}) -> Die 0 (Schwelle) fehlt!
            return entry[0], entry[1], 100, entry[2]
        else:
            # Fall: (Ersatz, Pattern, Schwelle) -> Die Optionen fehlen!
            return entry[0], entry[1], entry[2], {'command_flags': re.IGNORECASE}

        # return (*entry, {'command_flags': re.IGNORECASE})


    return entry

def execute_hook(logger, module, hook_name, lock_key):
    if hasattr(module, hook_name):
        # Unique lock ID for the specific hook and context
        full_lock_id = f"{lock_key}_{hook_name}"
        if should_trigger_startup(full_lock_id):
            try:
                # Correct way to call a function by string name
                hook_func = getattr(module, hook_name)
                if callable(hook_func):
                    hook_func()
            except Exception as e:
                logger.error(f"Error in {hook_name} for {lock_key}: {e}")

def repariere_pakete_mit_laenderkuerzeln(logger, basis_pfad: Path, aktuelle_tiefe: int = 1, max_tiefe: int = 2):
    """
    Durchsucht den gegebenen Pfad und seine direkten Unterordner (bis max_tiefe)
    und erstellt fehlende __init__.py-Dateien.

    Args:
        basis_pfad: Der Pfad, der gescannt werden soll (als Path-Objekt).
        aktuelle_tiefe: Interne Zählvariable. Startet bei 1.
        max_tiefe: Die maximale Rekursionstiefe (hier 2).
    """

    if not basis_pfad.is_dir():
        # print(f"Warnung: path '{basis_pfad}' not exist or is no folder.")
        return

    # Liste, um die Unterordner für die nächste Rekursion zu speichern
    unterordner_zur_weitergabe = []
    reparierte_anzahl = 0

    # 1. Scanne den aktuellen Pfad (basis_pfad) und repariere fehlende __init__.py
    for eintrag in basis_pfad.iterdir():
        # logger.info(f"eintrag {eintrag } llllllllllllllllllllllllllllllllllllllllll")

        if eintrag.is_dir() and eintrag.name != '__pycache__':
            init_datei = eintrag / "__init__.py"

            # Speichere den Ordner für die nächste Stufe
            unterordner_zur_weitergabe.append(eintrag)

            # 1.1 REPARATUR des aktuellen Unterordners
            if not init_datei.exists():
                try:
                    init_datei.touch()
                    if global_state.LOGGING_ENABLED:
                        logger.info(f"Repariert (Stufe {aktuelle_tiefe}): __init__.py erstellt in: {eintrag}")
                    reparierte_anzahl += 1
                except OSError as e:
                    logger.error(
                        f"FEHLER: Konnte __init__.py in '{eintrag}' nicht erstellen: {e}")
            else:
                if global_state.LOGGING_ENABLED:
                    logger.info(f"found init_datei in: {eintrag}")

    # 2. Rekursion in die nächste Stufe (Ländercodes)
    if aktuelle_tiefe < max_tiefe:
        if global_state.LOGGING_ENABLED:
            logger.info(
                f"🗺️ {aktuelle_tiefe} < {max_tiefe} ##########################################################################################################################################")
        for unterordner in unterordner_zur_weitergabe:
            if global_state.LOGGING_ENABLED:
                logger.info(
                f"🗺️ {unterordner} OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO")

            # Rufe die Funktion für jeden Unterordner auf (z.B. Ländercode-Ordner)
            reparierte_anzahl += repariere_pakete_mit_laenderkuerzeln(logger,
                unterordner,
                aktuelle_tiefe + 1,
                max_tiefe
            )

    return reparierte_anzahl

# This is your function at line 17


# from config.settings import ENABLE_AUTO_LANGUAGE_DETECTION, ADD_TO_SENCTENCE


# Assumes 'models' directory is at the project root, parallel to 'scripts'
from scripts.py.func.get_project_root import get_aura_project_root

SL5NET_AURA_PROJECT_ROOT = get_aura_project_root()

MODEL_PATH = SL5NET_AURA_PROJECT_ROOT / "models" / "lid.176.bin"



fasttext_model = None # Ensure variable exists
if settings.ENABLE_AUTO_LANGUAGE_DETECTION:
    if not MODEL_PATH.exists():
        # Using logger that will be passed into the main function later
        logging.error(f"ERROR: Auto language detection is enabled, but model file is missing: {MODEL_PATH}")
        # Or ideally, log this with a logger instance.
    else:
        import fasttext
        fasttext_model = fasttext.load_model(str(MODEL_PATH))


        print("168: TODO: performance killer (2025-1225-1950)")
        print("168: TODO: performance killer (2025-1225-1950)")
        print("168: TODO: performance killer (2025-1225-1950)")



# from .audio_manager import unmute_microphone

"""
doc:
how test language tool in command line:
curl --data "language=de-DE&text=das stimmt unsere ist nicht absolut fehlerfrei" http://localhost:8082/v2/check
"""

# from config.settings import SUSPICIOUS_THRESHOLD, SUSPICIOUS_TIME_WINDOW

# scripts/py/func/process_text_in_background.py:120


def is_plugin_enabled(hierarchical_key, plugins_config):
    current_key_parts = hierarchical_key.split('/')
    #  root to top
    # e.g. first "game/0ad" then "game/0ad"
    for i in range(len(current_key_parts)):
        # Assemble the current key, e.g. first 'game', then 'game/0ad'
        current_key = "/".join(current_key_parts[:i + 1])

        if plugins_config.get(current_key) is False:
            # As soon as we find a 'false' in the chain, the decision is made.
            return False

    # When we have gone through the entire hierarchy and not a single one
    # 'False' gefunden haben, ist das Modul aktiviert.

    # process_text_in_background.py:260 (is_plugin_enabled)
    return True

_plugin_state_cache: dict = {'siglen': -1, 'last_write': 0.0}

def _write_plugin_state_log(enabled, disabled, rule_count, run_mode_override):
    # Signatur nur aus stabilen Daten (kein Timestamp)
    sig    = f"{rule_count}|{sorted(enabled)}|{sorted(disabled)}|{run_mode_override}"
    siglen = len(sig)
    now    = time.monotonic()

    # Both guards: skip if strlen equals OR last write < 60s
    if (siglen == _plugin_state_cache['siglen'] or
            now - _plugin_state_cache['last_write'] < 60):
        return

    LOG_DIR = SL5NET_AURA_PROJECT_ROOT / "log"
    log_path = Path( LOG_DIR / 'plugins_state.log')
    content = (
        f"# {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        f" | run_mode={run_mode_override or 'None'}\n\n"
        f"FUZZY_MAP_pre: {rule_count} rules loaded\n\n"
        "✅ ENABLED:\n"  + "".join(f"   {k}\n" for k in sorted(enabled))  +
        "\n🚫 DISABLED:\n" + "".join(f"   {k}\n" for k in sorted(disabled))
    )


    log_path.write_text(content, encoding='utf-8')
    _plugin_state_cache['siglen']     = siglen
    _plugin_state_cache['last_write'] = now




def load_maps_for_language(lang_code, logger, run_mode_override=None):
    # process_text_in_background.py:265 (load_maps_for_language)
    if getattr(settings, "DEV_MODE_memory", False):
        from .log_memory_details import log_memory_details
        log_memory_details("def load_maps_for_language", logger)

    if global_state.LOGGING_ENABLED:
        logger.info(f"🗺️Starting recursive map loading for language: {lang_code}, run_mode_override:{run_mode_override}")

    settings.reload_settings()

    if getattr(settings, "DEV_MODE_memory", False):
        from .log_memory_details import log_memory_details
        log_memory_details("next: auto_reload_modified_maps", logger)


    from .rule_exclusion import prune_runtime_exclusions
    if prune_runtime_exclusions(lang_code=lang_code):
        clear_global_maps(logger)

    # First reload all modules in memory to capture changes
    was_reloaded_temp = auto_reload_modified_maps(logger,run_mode_override)

    if getattr(settings, "DEV_MODE_memory", False):
        from .log_memory_details import log_memory_details
        log_memory_details("last: auto_reload_modified_maps", logger)

    punctuation_map = {}
    fuzzy_map_pre   = []
    fuzzy_map       = []
    global_state.ALWAYS_EXCLUDE_WHILE_WINDOW_RULES = {}
    global_state.ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_BY_SOURCE = {}

    # process_text_in_background.py:290 (load_maps_for_language)
    try:
        maps_package = importlib.import_module('config.languagetool_server.maps')
        log4DEV("whats this?", logger)
    except ModuleNotFoundError:
        maps_package = importlib.import_module('config.maps')
        log4DEV("whats this?", logger)

    # scripts/py/func/process_text_in_background.py:332 in load_maps_for_language()

    plugin_name_before = ''
    plugin_name = ''
    ENABLED_modname_list = []
    DISABLED_modname_list = []

    if run_mode_override:
        RUN_MODE = run_mode_override
    else:
        RUN_MODE = os.getenv('RUN_MODE')  # returns None or the value

    # logger.info(f'245: run_mode_override:{run_mode_override} , run_mode:{RUN_MODE}')
    # process_text_in_background.py:310 (load_maps_for_language)
    for importer, modname, ispkg in pkgutil.walk_packages(
            path=maps_package.__path__,
            prefix=maps_package.__name__ + '.',
            onerror=lambda x: None):

        # if "09_personal_signature" in modname:
        #     logger.info("🛑🛑🛑🛑🛑 scripts/py/func/process_text_in_background.py:358 🛑🛑🛑🛑🛑🛑🛑🛑🛑")
        #     logger.info(f"'09_personal_signature' in modname; load_maps_for_language modname: {modname!r}")

        is_private = False

        # scripts/py/func/process_text_in_background.py:316 (load_maps_for_language)
        if "._" in modname or "/_" in modname or "\\_" in modname  :
            is_private = True
            if settings.DEV_MODE_show_when_private_map_found:
                log4DEV(f"is_private: 📚Found module candidate: {modname}",logger)

        if RUN_MODE == "API_SERVICE" and ( "._" in modname or "/_" in modname  ):
            continue # maps with underscore are private
        # logger.debug(f"📚Found module candidate: {modname}",logger)
        # log4DEV(f"📚Found module candidate: {modname}",logger)


        #     In modules use import os and os.getenv('RUN_MODE') where needed.

        #test 55test 55test 55test 55Jeffs


        if ispkg:
            continue

        if f".{lang_code}." not in modname:
            continue

        # log4DEV(f"############################## modname {modname}",logger)

        # process_text_in_background.py:341 (load_maps_for_language)

            # for key, val in modname.items():
            #     if isinstance(val, dict):
            #         val['is_private'] = is_private
            #         val['source_modname'] = modname

        log_all_map_ENABLED = True and settings.DEV_MODE
        hierarchical_key = None
        if ".plugins." in modname:

            logger.info(
                f"🔍 PLUGINS_ENABLED-Check: key={hierarchical_key!r}, value={settings.PLUGINS_ENABLED.get(hierarchical_key, '(not set)')}")

            if len(parts := modname.split('.plugins.', 1)[1].split('.')) < 2:
                logger.warning(f"Could not determine plugin_name from modname: {modname}. Skipping.")
                continue

            MAP_FILE_NAMES = {"FUZZY_MAP", "FUZZY_MAP_pre", "PUNCTUATION_MAP"}
            if modname.split(".")[-1] not in MAP_FILE_NAMES:
                continue

            plugin_name_before, plugin_name = plugin_name, parts[-3]
            hierarchical_key = "/".join(parts[:-2])


            log4DEV(f'##### {hierarchical_key} #######', logger)
            log4DEV(hierarchical_key, logger)


            if not is_plugin_enabled(hierarchical_key, settings.PLUGINS_ENABLED):
                if global_state.LOGGING_ENABLED:
                    logger.info(f"🚫🗺️ DISABLED: {hierarchical_key}")

                if (getattr(settings, 'show_PLUGINS_DISABLED', True)
                        and plugin_name_before != plugin_name ):
                    if global_state.LOGGING_ENABLED:
                        logger.info(f"🗺️ FALSE (by hierarchy): {hierarchical_key} ▉ {modname[:-4]}…")

                    #basis_pfad = Path(os.path.dirname(settings._settings_file_path)) / "maps"
                    #eltern_pfad_maps = basis_pfad / hierarchical_key
                    # repariere_pakete_mit_laenderkuerzeln(logger, eltern_pfad_maps, max_tiefe=1)

                    DISABLED_modname_list.append(hierarchical_key)

                continue

            # scripts/py/func/process_text_in_background.py:304 (load_maps_for_language)
            if plugin_name_before != plugin_name:

                if settings.show_PLUGINS_ENABLED:
                    # logger.info(f"🗺️ ENABLED: {hierarchical_key} ▉ {modname[:-4]}…")
                    ENABLED_modname_list.append(hierarchical_key)


                # pprint.pprint(vars(settings))

                #basis_pfad = Path(os.path.dirname(settings._settings_file_path)) / "maps"

                # eltern_pfad_maps = basis_pfad / hierarchical_key
                # repariere_pakete_mit_laenderkuerzeln(logger,eltern_pfad_maps, max_tiefe=2)
                # print(f"eltern_pfad_maps={eltern_pfad_maps} -> anzahl: {anzahl}")
                # exit(1)


        from .rule_exclusion import get_active_runtime_exclusions, is_target_excluded
        _excl_target = hierarchical_key or modname.split("config.maps.", 1)[-1].replace(".", "/")
        _rules_exclude = getattr(settings, "RULES_EXCLUDE", ())
        if is_target_excluded(_excl_target, _rules_exclude, get_active_runtime_exclusions()):
            with SEQUENCE_LOCK.lock:
                global_state.TICK_HOOKS.pop(modname, None)
            if modname in sys.modules:
                del sys.modules[modname]
                import gc
                gc.collect()
            if hierarchical_key and hierarchical_key not in DISABLED_modname_list:
                DISABLED_modname_list.append(hierarchical_key)
            if global_state.LOGGING_ENABLED:
                logger.info(f"🚫🗺️ EXCLUDED (RULES_EXCLUDE): {_excl_target}")
            continue

        try:
            # process_text_in_background.py:430 (load_maps_for_language)
            module = importlib.import_module(modname)

            # logger.info(f"🗺️ Processing: {modname}")
            # logger.info(f"🔎 Checking {modname} for hooks. Attributes: {dir(module)}")

            # logger.info(f"313: found on_startup: {plugin_name}")
            # logger.info(f"1 {module.__dir__()}_on_startup")
            # logger.info(f"2 {module.Path}_on_startup")
            # logger.info(f"3 {module.Path}_on_startup")
            # logger.info(f"4 {module.RULES_FILE_PATH}_ 123456789")
            # logger.info(f"5 {module.__package__}_on_startup")
            # logger.info(f"6 {module.__cached__}_on_startup")
            # logger.info(f"7 {hierarchical_key}{module.__dir__()}_on_startup")
            # sys.exit(1)

            # {module.__package__}

            execute_hook(logger, module, 'on_plugin_load', hierarchical_key)
            execute_hook(logger, module, 'on_file_load', module.__package__)
            with SEQUENCE_LOCK.lock:
                if hasattr(module, 'on_tick') and callable(module.on_tick):
                    global_state.TICK_HOOKS[modname] = module.on_tick
                else:
                    global_state.TICK_HOOKS.pop(modname, None)

            # hook_name = 'on_package_when_first_speak_trigger_is_pressed'
            # if hasattr(module, hook_name):
            #     if should_trigger_startup(f"{hierarchical_key}_{hook_name}"):
            #         if should_trigger_startup(f"{module.RULES_FILE_PATH}_{hook_name}"):
            #             try:
            #                 hook_function = getattr(module, hook_name)
            #                 hook_function()
            #             except Exception as e:
            #                 m = f"336: {hook_name} failed for {hierarchical_key}_{hook_name}: {e}"
            #                 logger.info(m)
            #
            # hook_name = 'on_startup_when_first_speak_trigger_is_pressed'
            # if hasattr(module, hook_name):
            #     if should_trigger_startup(f"{module.RULES_FILE_PATH}_{hook_name}"):
            #         try:
            #             hook_function = getattr(module, hook_name)
            #             hook_function()
            #         except Exception as e:
            #             m = f"319: on_startup failed for {hierarchical_key}_{hook_name}: {e}"
            #             # logger.error(m)
            #             logger.info(m)

            # --- Metadaten  ---
            _module_file_path = getattr(module.__spec__, 'origin', None) if hasattr(module, '__spec__') else None

            # Store relative path for consistent cache keys
            _src_path = modname
            if _module_file_path:
                _mp = str(_module_file_path)
                try:
                    _src_path = str(Path(_mp).relative_to(SL5NET_AURA_PROJECT_ROOT))
                except ValueError:
                    _src_path = _mp

            injection_data = {
                'source_modname': modname,
                'source_path': _src_path
            }
            if is_private:
                injection_data['is_private'] = True

            if hasattr(module, 'PUNCTUATION_MAP'):

                if is_private:
                    m = (f"⚠️ 💥 🚨 🛑 SECURITY WARNING: Found 'PUNCTUATION_MAP' in 🔑 private module '{modname}' "
                         f"Punctuation maps do NOT support privacy masking! "
                         f"Entries from this map will be logged in plain text. "
                         f"Please move sensitive rules to 'FUZZY_MAP'.")
                    if global_state.LOGGING_ENABLED:
                        logger.info(m)
                        logger.warning(m)
                        print(m)

                punctuation_map.update(module.PUNCTUATION_MAP)


            if hierarchical_key and hasattr(module, 'ALWAYS_EXCLUDE_WHILE_WINDOW'):
                global_state.ALWAYS_EXCLUDE_WHILE_WINDOW_RULES[hierarchical_key] = list(
                    module.ALWAYS_EXCLUDE_WHILE_WINDOW
                )
            if hierarchical_key and hasattr(module, 'WHILE_WINDOW_ALWAYS_EXCLUDE_RULES'):
                global_state.ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_BY_SOURCE[hierarchical_key] = list(
                    module.WHILE_WINDOW_ALWAYS_EXCLUDE_RULES
                )
            if hasattr(module, 'FUZZY_MAP_pre'):

                # if 'z_fallback_llm' in modname:
                #     sys.stderr.write(f"DEBUG z_fallback_llm FUZZY_MAP_pre: {len(module.FUZZY_MAP_pre)} rules\n")
                #     for e in module.FUZZY_MAP_pre:
                #         sys.stderr.write(f"  rule: {str(e[1])[:80]}\n")
                #     sys.stderr.flush()



                for entry in module.FUZZY_MAP_pre:
                    if isinstance(entry, dict):
                        entry.update(injection_data)
                        fuzzy_map_pre.append(entry)
                    elif isinstance(entry, (list, tuple)) and len(entry) > 0:
                        last_item = entry[-1]
                        if isinstance(last_item, dict):
                            last_item.update(injection_data)
                            fuzzy_map_pre.append(entry)
                        elif len(entry) in (2, 3):
                            _, _, norm_threshold, norm_opts = normalize_fuzzy_map_rule_entry(entry)
                            norm_opts.update(injection_data)
                            fuzzy_map_pre.append((entry[0], entry[1], norm_threshold, norm_opts))
                        else:
                            fuzzy_map_pre.append(entry)
                    else:
                        fuzzy_map_pre.append(entry)
            if hasattr(module, 'FUZZY_MAP'):
                # 1. Get the raw map data
                raw_map = module.FUZZY_MAP

                # 2. Standardize the data structure using a list comprehension
                #    This ensures every item is 4 elements long (or fails if it's not 3 or 4)
                standardized_map = []
                for item in raw_map:
                    item_len = len(item)


                    if item_len == 2:
                        # Normalize 2-tuple (replacement, pattern) to 4-tuple like FUZZY_MAP_pre
                        _, _, threshold, opts = normalize_fuzzy_map_rule_entry(item)
                        opts.update(injection_data)
                        standardized_map.append((item[0], item[1], threshold, opts))

                    elif item_len == 3:

                        if is_private:
                            standardized_map.append(item + (injection_data.copy(),))
                        else:
                            standardized_map.append(item + (injection_data.copy(),))

                    elif item_len == 4:
                        options_dict = item[3]
                        options_dict.update(injection_data)
                        standardized_map.append(item)

                    else:
                        logger.error(f"warning: FUZZY_MAP-length: ({item_len}): {item}",
                                     file=sys.stderr)

                fuzzy_map.extend(standardized_map)

                # 3. Extend the main fuzzy_map with the standardized rules
                # fuzzy_map.extend(standardized_map)

        except Exception as e:

            # scripts/py/func/process_text_in_background.py:553 in def load_maps_for_language
            file_path = None
            spec = importer.find_spec(modname)
            if spec and spec.origin:
                file_path = spec.origin

            if 'file_path' in locals() and try_auto_fix_module(file_path, e, logger):
                if global_state.LOGGING_ENABLED:
                    logger.info("🔧 Auto-Fix in Background-Loop finished! try Reload…")
                try:
                    importlib.invalidate_caches()
                    # Here you have to look at how the module was originally loaded
                    # Meistens so:
                    module = importlib.import_module(modname)
                    importlib.reload(module)

                    # If we are here, it worked!
                    # Depending on your logic, you may now need to add the module to the list
                    # or just do 'continue' so that the next loop run loads it cleanly.
                    if global_state.LOGGING_ENABLED:
                        logger.info("✅ Modul repaired. ")

                    if platform.system() == "Windows":
                        windows_apply_correction_with_sync()

                    continue

                except Exception as retry_err:
                    logger.error(f"❌ Reload failed: {retry_err}")
                    logger.info(f"❌ Reload failed: {retry_err}")
                    log4DEV(f"❌ Reload failed: {retry_err}",logger)
            # --- AUTO-FIX ENDE ---




    if settings.show_PLUGINS_ENABLED:
        enabled_modname_str = '▉'.join(ENABLED_modname_list)
        if global_state.LOGGING_ENABLED:
            logger.info(f"🗺️ ENABLED: ▉{enabled_modname_str}▉")

    if global_state.LOGGING_ENABLED:
        logger.info(f"🗺️ Map loading complete. Found {len(fuzzy_map_pre)} FUZZY_MAP_pre rules.")

    if getattr(settings, "DEV_MODE_memory", False):
        from scripts.py.func.log_memory_details import log_memory_details
        log_memory_details("next: return punctuation_map, fuzzy_map_pre, fuzzy_map", logger)

    # process_text_in_background.py:502 (load_maps_for_language)

    _write_plugin_state_log(
        enabled=ENABLED_modname_list,
        disabled=DISABLED_modname_list,
        rule_count=len(fuzzy_map_pre),
        run_mode_override=run_mode_override
    )
    _write_active_maps_cache(lang_code, fuzzy_map_pre, fuzzy_map, punctuation_map, was_reloaded=was_reloaded_temp)
    return punctuation_map, fuzzy_map_pre, fuzzy_map



# Helper to check if a string contains regex special characters
def is_regex_pattern(pattern):
    # simple heuristic
    return any(char in pattern for char in r'^$*+?{}[]\|()")')



def apply_fuzzy_replacement_logic(processed_text, replacement, threshold, logger):
    # is called in apply_all_rules_may_until_stable(

    if SEQUENCE_LOCK.execute_only_event.is_set():
        execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
        print(f'676: execute_only={execute_only}')
        return '20260708_1947 no text after replacement'

    log_all_processed_text = settings.DEV_MODE and False

    if type(processed_text) is int:
        if log_all_processed_text:
            logger.info(f"apply_fuzzy_replacement_logic():168: type(processed_text:{processed_text}) is int replacement:{replacement}")
        if processed_text==0:
            return processed_text
    # Ensure match_phrase is a string for fuzzy comparison if it's not a regex pattern
    # The threshold is given as a percentage (e.g., 82). difflib.SequenceMatcher ratio is 0.0-1.0.
    # So, we convert the threshold to a float between 0 and 1.
    similarity_threshold = threshold / 100.0 if threshold is not None else 0.70  # Default to 70% if no threshold given

    # Find possible fuzzy matches in the processed_text for the 'match_phrase'.
    # difflib.get_close_matches finds the best matches.
    # However, for finding and replacing *within* a text, we usually need to iterate
    # through the words of the text and compare each.

    # A simpler approach for "simple fuzzy match" if 'match_phrase' is a target word:
    # Iterate through words in processed_text and check similarity.

    result_text = processed_text
    words_in_text = re.findall(r'\b\w+\b', result_text)  
    found_fuzzy_match = False
    for word_in_text in words_in_text:
        words_in_text = re.findall(r'\b\w+\b', result_text)
        temp_text_for_fuzzy_replace = result_text



        for word_in_text_idx, word_in_text in enumerate(words_in_text):
            sm = difflib.SequenceMatcher(None, word_in_text.lower(),
                                         replacement.lower())  # Case-insensitive fuzzy
            similarity_ratio = sm.ratio()

            if similarity_ratio >= similarity_threshold:
                found_fuzzy_match = True
                if global_state.LOGGING_ENABLED:
                    logger.info(
                        f"✨Fuzzy Match found: '{word_in_text}' vs target '{replacement}' (Similarity: {similarity_ratio:.2f}, Threshold: {similarity_threshold:.2f})")
                # For simplicity, we'll use a direct string replace here.
                # A more precise method might involve finding the exact span of the word in original text.

                # For simple replacement of the *first* fuzzy matched instance:
                original_word_length = len(word_in_text)
                start_index = temp_text_for_fuzzy_replace.lower().find(word_in_text.lower())

                if start_index != -1:
                    temp_text_for_fuzzy_replace = (
                            temp_text_for_fuzzy_replace[:start_index] +
                            replacement +
                            temp_text_for_fuzzy_replace[start_index + original_word_length:]
                    )

                    # scripts/py/func/process_text_in_background.py:560 (apply_fuzzy_replacement_logic)
                    # is_private = "/_" in source_path or "\\_" in source_path

                    found_fuzzy_match = True

                    if global_state.LOGGING_ENABLED:
                        logger.info(
                            f"Fuzzy: '{result_text}' -> '{temp_text_for_fuzzy_replace}' (Target: '{replacement}')")
                    result_text = temp_text_for_fuzzy_replace

                    # If one fuzzy match is enough for this rule, break the inner loop
                    break  # Break from inner word iteration


        if found_fuzzy_match:
            # current_rule_matched = True  # Mark rule as matched due to fuzzy
            break  # Break the main loop after a successful fuzzy match as per original logic
    return result_text


def apply_all_rules_may_until_stable(processed_text, fuzzy_map_pre, logger,
        interface,run_pipeline_callback=None, is_inner_rule=False, lang_code=None, window_title=None):
    win_title = window_title if window_title is not None else _active_window_title
    new_processed_text, full_text_replaced_by_rule, skip_list, privacy_taint_occurred = apply_all_rules_until_stable(
    processed_text, fuzzy_map_pre, logger, interface,
    run_pipeline_callback=run_pipeline_callback,
    is_inner_rule=is_inner_rule,
    lang_code=lang_code,
    window_title=win_title
    )

    is_private = False
    if privacy_taint_occurred:
        is_private = True

        if settings.DEV_MODE_show_when_private_map_found:
            log4DEV("is_private: 📚Found module candidate", logger)

    if SEQUENCE_LOCK.execute_only_event.is_set():
        return '20260708_1949 no text after replacement', True, skip_list, privacy_taint_occurred

    a_rule_matched = False
    if new_processed_text is False:
        #made_a_change_in_cycle = False
        log4DEV("new_processed_text is return … None", logger)

        return new_processed_text, None, skip_list, privacy_taint_occurred


    if full_text_replaced_by_rule:
        # source_modname = options_dict.get('source_modname', '')

        log4DEV("full_text_replaced_by_rule --> skip_list.append('LanguageTool')", logger)
        skip_list.append('LanguageTool')
        # regex_pre_is_replacing_all_maybeTEST1 = True
        log4DEV(f"242: 🔁??? new_processed_text: {new_processed_text}", logger)

        if SEQUENCE_LOCK.execute_only_event.is_set():
            new_processed_text = '20260708_1950 no text after replacement'



        return new_processed_text, True, skip_list, privacy_taint_occurred

    log4DEV(f"new_processed_text: {new_processed_text},  "
        f"skip_list:{skip_list} ,  full_text_replaced_by_rule: '{full_text_replaced_by_rule}'   ",logger)

    # if regex_pre_is_replacing_all_maybe:
    #     regex_match_found_prev = True  # need to be then also true for historical reasons. to be compatible to rest of the code
    log4DEV(f"skip_list={skip_list} 🔁🔁🔁🔁🔁 full_text_replaced_by_rule: '{full_text_replaced_by_rule}' ",logger)


    # print(f"\n[DEBUG-API] Window: '{_active_window_title}' | Text: '{processed_text}'")

    if new_processed_text:
        processed_text = new_processed_text
        log4DEV(f"251: 🔁🔁🔁🔁🔁 full_text_replaced_by_rule: '{full_text_replaced_by_rule}' ", logger)
    else:
        # scripts/py/func/process_text_in_background.py:248 (apply_all_rules_may_until_stable)
        #for replacement, match_phrase, threshold, *flags_list, rule_mode in fuzzy_map_pre:


        _local_pass_exclusions = []
        for entry in fuzzy_map_pre:

            if SEQUENCE_LOCK.execute_only_event.is_set():
                break

            if len(entry) < 4:
                entry =normalize_fuzzy_map_rule_entry(entry)

            replacement, match_phrase, threshold, options_dict = entry

            if replacement is None:
                continue

            # DEACTIVATED HERE to preserve raw path for plugins:
            # replacement = resolve_file_replacement(replacement, options_dict, logger)

            # 1. Try to determine privacy from options
            # Assuming 'options_dict' is defined earlier in the loop (it usually is)

            source_modname = options_dict.get('source_modname', '')

            from .rule_exclusion import is_rule_excluded
            if is_rule_excluded(
                options_dict,
                match_phrase,
                getattr(settings, "RULES_EXCLUDE", ()),
                _local_pass_exclusions,
            ):
                continue

            if options_dict.get('is_private'):
                # Best case: The loader already flagged it
                is_private = True
            elif "/_" in str(source_modname) or "\\_" in str(source_modname):
                # Fallback: Check path string
                is_private = True

            # Track global taint for this function execution

            # for replacement, match_phrase, threshold, options_dict in fuzzy_map_pre:

            # logger.info(f"252: 🔁??? threshold: '{threshold}' based on pattern '{match_phrase}'")

            command_flags = options_dict.get('command_flags', 0)  # Hier extrahierst du den INTEGER korrekt

            only_in_windows_list = options_dict.get('only_in_windows', [])

            exclude_windows_list = options_dict.get('exclude_windows', [])
            window_ignore_case = options_dict.get('window_ignore_case', None)
            if is_window_title_skippable(win_title, only_in_list=only_in_windows_list, exclude_list=exclude_windows_list, logger=logger, ignore_case=window_ignore_case):

                continue

            # def is_window_title_skippable(active_title, only_in_list=None, exclude_list=None):




            # skip_this_regex_pattern = False
            # if only_in_windows_list:
            #     skip_this_regex_pattern = True
            #     show_debug_prints = True
            #     for pattern in only_in_windows_list:
            #         compiled_p = get_compiled_regex(pattern, logger)
            #         if compiled_p and compiled_p.search(str(_active_window_title)):
            #             skip_this_regex_pattern = False
            #             if show_debug_prints:
            #                 m_202601180206 = f"🔵 window_title: {_active_window_title} ◀️ {pattern[0:72]} …"
            #                 logger.info(f'{exclude_windows_list} matched: 🥳 {m_202601180206}')
            #             break
            # if skip_this_regex_pattern:
            #     continue
            #
            #
            # skip_this_regex_pattern = False
            # if exclude_windows_list and _active_window_title:
            #     show_debug_prints = False
            #     for pattern in exclude_windows_list:
            #         compiled_p = get_compiled_regex(pattern,logger)
            #         if compiled_p and compiled_p.search(str(_active_window_title)):
            #             skip_this_regex_pattern = True
            #             if show_debug_prints:
            #                 m_202601180206 = f"🔵 window_title: {_active_window_title} ◀️ {pattern[0:72]} …"
            #                 logger.info(f'{exclude_windows_list} matched: 🥳 {m_202601180206}')
            #             break
            # if skip_this_regex_pattern:
            #     continue



            # logger.info(f"248: threshold={threshold} , skip_list: {skip_list}")

            # flags = flags_list[0] if flags_list else 0  # Default: 0 (case-sensitive)

            if is_regex_pattern(match_phrase):
                logger.debug(f" '👀pre -->{match_phrase}<-- 👀")

            # regex_pre_is_replacing_all_maybeTEST1 = match_phrase.startswith('^') and match_phrase.endswith('$')
            #regex_pre_is_replacing_all_maybe = regex_pre_is_replacing_all_maybeTEST1

            if should_skip_idle_rule(options_dict):
                continue

            # Flag to track if a match (regex or fuzzy) was found for the current iteration
            current_rule_matched = False

            # scripts/py/func/process_text_in_background.py:835
            try:

                match_obj = re.search(match_phrase, processed_text, flags=command_flags)

                if match_obj:

                    
                    # logger.info(
                    #     f"🔁 455: Regex_pre in: '{processed_text}' --> '{replacement}' based on pattern '{match_phrase}'")

                    new_text = re.sub(
                        match_phrase,
                        replacement.strip(),
                        processed_text,
                        flags=command_flags
                    )
                    original_text_before_rule = processed_text

                    on_match_exec_list = options_dict.get('on_match_exec', [])
                    match_data = {
                        'original_text': original_text_before_rule,
                        'text_after_replacement': new_text,
                        'regex_match_obj': match_obj,
                        'rule_options': options_dict,
                        'interface': interface
                    }

                    script_result = run_on_match_exec(on_match_exec_list, match_data, logger)
                    new_current_text = ''
                    if isinstance(script_result, str):
                        new_current_text = script_result

                    # 3. Späte Auflösung (nur falls kein Abbruch durch Exception erfolgte)
                    resolved_replacement = resolve_file_replacement(replacement, options_dict, logger)
                    new_text = re.sub(
                        match_phrase,
                        resolved_replacement.strip(),
                        processed_text,
                        flags=command_flags
                    )                    # logger.info(
                    # f"🔁 464: '{new_text}'")


                    original_text_before_rule = processed_text
                    log4DEV(f'original_text_before_rule = processed_text ===> {original_text_before_rule}',logger)
                    log4DEV(f'original_text_before_rule = processed_text ===> {original_text_before_rule} <- {processed_text}',logger)


                    if new_text != original_text_before_rule:

                        # skip_list = options_dict.get('skip_list', [])
                        rule_skip_list = options_dict.get('skip_list', [])

                        a_rule_matched = True
                        new_processed_text = new_text
                        skip_list = rule_skip_list

                        from .rule_exclusion import activate_rule_exclusions
                        activate_rule_exclusions(
                            options_dict,
                            match_phrase,
                            pass_exclusions=_local_pass_exclusions,
                            raw_global_rules=getattr(settings, "RULES_EXCLUDE", ()),
                        )

                        if is_private:
                            if global_state.LOGGING_ENABLED:
                                logger.info(
                                    f"apply_all_rules_may_until_stable -> 470: 🚀Regex_pre: '***' -> '***' (Pattern: '{match_phrase}')")
                            processed_text = new_text
                        else:
                            if global_state.LOGGING_ENABLED:
                                logger.info(
                                    f"apply_all_rules_may_until_stable -> 470: 🚀Regex_pre: '{processed_text}' -> '{new_text}' (Pattern: '{match_phrase}')")
                            processed_text = new_text
                    else:
                        log4DEV(
                            f"not changed: '{processed_text}' ???? '{new_text}' (Pattern: '{match_phrase}')",logger)
                        processed_text = new_text # its a bit strange to replace same with same. but anyhow it should possible (4.12.'25 13:46 Thu)


                    # a_rule_matched = True

                    if is_private:
                        privacy_taint_occurred = True



                    # exclude_windows check before executing script
                    exclude_windows_list = options_dict.get('exclude_windows', [])
                    if exclude_windows_list and _active_window_title:
                        if any(re.search(p, str(win_title), re.IGNORECASE)
                               for p in exclude_windows_list):
                            continue

                    on_match_exec_list = options_dict.get('on_match_exec', [])

                    # <<< ÄNDERUNG 3: Bereite das 'match_data'-Paket für die Skripte vor
                    match_data = {
                        'original_text': original_text_before_rule,
                        'text_after_replacement': new_text,
                        'regex_match_obj': match_obj,
                        'rule_options': options_dict,
                        'interface': interface
                    }

                    for script_path in on_match_exec_list:
                        module = load_module_from_path(script_path)
                        if global_state.LOGGING_ENABLED:
                            logger.info(f"360: script_path:'{script_path}'")
                        if hasattr(module, 'execute'):
                            script_result = module.execute(match_data)

                            # lang_for_tts = "de-DE"

                            new_current_text = ''
                            if isinstance(script_result, str):
                                new_current_text = script_result
                                # lang_for_tts bleibt der Standardwert "de-DE"

                            elif isinstance(script_result, dict):
                                new_current_text = script_result.get("text")  # Hole den Text aus dem Dictionary
                                lang_for_tts = script_result.get("lang", "de-DE")

                                execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
                                if not privacy_taint_occurred and not execute_only:
                                    handle_tts_fallback(new_current_text, lang_for_tts, logger)
                                if global_state.LOGGING_ENABLED:
                                    logger.info(f"289: handle_tts_fallback({new_current_text}, {lang_for_tts}, logger)")

                            if new_current_text:
                                processed_text = new_current_text

                            sys.stderr.write(f"DEBUG 925: new_current_text='{new_current_text}'\n")
                            sys.stderr.flush()

                            # return processed_text, a_rule_matched, skip_list # in

                            if SEQUENCE_LOCK.execute_only_event.is_set():
                                processed_text = '20260708_1951 no text after replacement'
                                a_rule_matched = True

                            return processed_text, a_rule_matched, skip_list, privacy_taint_occurred

                    log4DEV(f"a_rule_matched({a_rule_matched}) -> break",logger)
                    break  # Found a definitive match, stop this loop
            except re.error as e:
                logger.warning(f"Invalid regex_pre pattern in FUZZY_MAP_pre: '{match_phrase}'. Error: {e}")
                continue  # Skip this invalid rule

            if not current_rule_matched:
                # logger.info(f"310: new: new_processed_text={new_processed_text}, threshold={threshold} , a_rule_matched={a_rule_matched}")
                # , is in # file config/languagetool_server/PUNCTUATION_MAP.py
                # if type(new_processed_text) is int and new_processed_text == 0:
                # if log_all_processed_text:
                # log4DEV(f'TODO: what to do here? new_processed_text={new_processed_text}',logger)
                # new_processed_text = ''
                new_processed_text = apply_fuzzy_replacement_logic(new_processed_text, replacement, threshold, logger)
                # log4DEV(f"new: new_processed_text={new_processed_text} , threshold={threshold} , a_rule_matched={a_rule_matched}",logger)


    log4DEV(f"new_processed_text: {new_processed_text} , a_rule_matched: {a_rule_matched}, skip_list: {skip_list}",logger)

    if SEQUENCE_LOCK.execute_only_event.is_set():
        return '20260708_1948 no text after replacement', True, skip_list, privacy_taint_occurred
    else:
        return new_processed_text, a_rule_matched, skip_list, privacy_taint_occurred




# scripts/py/func/process_text_in_background.py:1043
def process_text_in_background(logger,
       LT_LANGUAGE,
       raw_text,
       output_dir,
       recording_time,
       active_lt_url,
       output_dir_override = None,
       chunk_id: int = 0,
       session_id: int = 0,
       unmasked = False,
       interface: str = 'speech',
       custom_rules = None,
       input_source: str = 'mic'
       ):
    
    suspend_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path(
        "/tmp")) / "sl5_aura" / "aura_vosk_suspended.flag"
    is_suspended = suspend_flag.exists()
    if is_suspended and input_source == 'mic':
        return ""  # early-exit guard; see is_live_speech_request check below for output_dir_override nuance


    new_current_text = None
    processed_text = None
    if settings.DEV_MODE:
        try:
            with open("/tmp/sl5_aura/debug_api_entry.txt", "a") as f:
                f.write(f"\n--- API ENTRY at {time.strftime('%H:%M:%S')} ---\n")
                f.write(f"output_dir: '{output_dir}'\n")
                f.write(f"Raw-Text: '{raw_text}'\n")
                f.write(f"Length: {len(raw_text)}\n")
                f.write(f"Hex: {raw_text.encode('utf-8').hex() if raw_text else 'None'}\n")
        except Exception as e:
            with open("/tmp/sl5_aura/debug_crash.txt", "a") as f:
                f.write(f"CRASH: {e!s}\n")


    # scripts/py/func/process_text_in_background.py:588 (process_text_in_background)

    # print(f':st: \nprocess_text_in_background:910 chunk_id={chunk_id} session_id={session_id} unmasked={unmasked}\n\n')

    # log4DEV('hallo',logger)

    # print(f':st: \nprocess_text_in_background:912 raw_text:{raw_text}')

    RUN_MODE = os.getenv('RUN_MODE')
    output_dir_override = ensure_path(output_dir_override)
    output_dir = ensure_path(output_dir)

    # required_windows = cmd_config['only_in_windows']
    # required_windows = 'dummy'

    # clipboard_text_linux = get_clipboard_text_linux()

    # scripts/py/func/process_text_in_background.py:782 (process_text_in_background)
    # start = time.time()
    _active_window_title = get_active_window_title_safe()
    # end = time.time()
    # duration = end - start # its about 3milliSeconds

    if settings.DEV_MODE:
        try:
            with open("/tmp/sl5_aura/debug_api_entry.txt", "a") as f:
                f.write(f"\n--- API ENTRY at {time.strftime('%H:%M:%S')} ---\n")
                f.write(f"_active_window_title: '{_active_window_title}'\n")
                f.write(f"output_dir: '{output_dir}'\n")
                f.write(f"Raw-Text: '{raw_text}'\n")
                f.write(f"Length: {len(raw_text)}\n")
                f.write(f"Hex: {raw_text.encode('utf-8').hex() if raw_text else 'None'}\n")
        except Exception as e:
            with open("/tmp/sl5_aura/debug_crash.txt", "a") as f:
                f.write(f"CRASH: {e!s}\n")


    # print(f':st: \nprocess_text_in_background:933 raw_text:{raw_text}')


    if settings.DEV_MODE:
        AURA_SELF_TEST_RUNNING = os.getenv("AURA_SELF_TEST_RUNNING")
        if global_state.LOGGING_ENABLED:
            logger.info(f'scripts/py/func/process_text_in_background.py:911 os.getenv("AURA_SELF_TEST_RUNNING"): {AURA_SELF_TEST_RUNNING}')


    if settings.DEV_MODE or True:
        # Because it's a new feature and we're not quite sure if it works very well on Windows, it's good to have output (original: 'because it's a new feature and we're not quite sure if it works very well on Windows, it's good to have output ' ). 3/12/26 06:36 Thu

        # It is also helpful when create rules if you know exactly which names are being used
        # todo : set not always true maybe
        print(f"window_title: 🔵 '{_active_window_title}' ")

    # start = time.time()
    # wt = get_active_window_title_safe()
    # end = time.time()
    # duration = end - start
    # print(f"DISPLAY wt: {wt} duration: {duration} clipboard: {c}")

    # print(f':st: \nprocess_text_in_background:949 raw_text:{raw_text}')


    privacy_taint_occurred = False

    if RUN_MODE == "API_SERVICE" and unmasked is True:
        run_mode_override = "API_SERVICE_local"
        if global_state.LOGGING_ENABLED:
            logger.info(f"616: temporary run_mode_override={run_mode_override} (unmasked request).")
    else:
        run_mode_override = RUN_MODE

        # if getattr(settings, "DEV_MODE_all_processing", False):
        if getattr(settings, "DEV_MODE_all_processing", False):
            logger.info(f"📍run_mode_override={run_mode_override}.")


        # --- KRITISCHE SEQUENZPRÜFUNG AM ANFANG DER FUNKTION ---

    # print(f':st: \nprocess_text_in_background:967 raw_text:{raw_text}')

    # scripts/py/func/process_text_in_background.py:1118
    # if chunk_id > 0:
    if chunk_id > 0 and custom_rules is None:  # protect for Makro-Rekursion

        # 1. Warte-Loop, um die Reihenfolge zu garantieren scripts/py/func/process_text_in_background.py:947
        wait_count = 0
        while True:
            # print(f':st: \nprocess_text_in_background:975 raw_text:{raw_text}')

            expected_id = 0
            with SEQUENCE_LOCK.lock:
                expected_id = SESSION_LAST_PROCESSED.get(session_id, 0) + 1

            if chunk_id == expected_id:
                # It's our turn!
                break

            if chunk_id < expected_id:
                # Has already been processed/refurbished (or we are a duplicate). Cancel!
                if global_state.LOGGING_ENABLED:
                    logger.info(f"ID {chunk_id} skipped. Already processed up to {expected_id - 1}.")
                    logger.info(f"ID {chunk_id} skipped. Already processed up to {expected_id - 1}.")
                    logger.info(f"ID {chunk_id} skipped. Already processed up to {expected_id - 1}.")
                    logger.info(f"ID {chunk_id} skipped. Already processed up to {expected_id - 1}.")
                return

            # We're too fast. Put it in the cache and wait.
            # Log only every N iterations:
            if wait_count % 100 == 0:
                if global_state.LOGGING_ENABLED:
                    logger.info(f"ID {chunk_id} arrived early. Waiting for {expected_id}…")
            wait_count += 1

            # --- CACHE: Legt uns in den Warte-Cache und wartet auf andere Threads, die abarbeiten ---
            with SEQUENCE_LOCK.lock:
                if chunk_id not in OUT_OF_ORDER_CACHE:
                    OUT_OF_ORDER_CACHE[chunk_id] = (logger, LT_LANGUAGE, raw_text, output_dir, recording_time, active_lt_url, output_dir_override)

            # Kurze, effiziente Wartezeit, um den Thread freizugeben
            # scripts/py/func/process_text_in_background.py:1156
            time.sleep(0.005)

            with SEQUENCE_LOCK.lock:

                # --- If the cache entry is no longer there, it was picked up by another thread ---

                if chunk_id not in OUT_OF_ORDER_CACHE:
                    # The chunk was just shared by another thread, so check again.
                    continue


                # 2. Erfolgreich an der Reihe: Aktualisiere die letzte verarbeitete ID
        with SEQUENCE_LOCK.lock:
            SESSION_LAST_PROCESSED[session_id] = chunk_id


    # print(f':st: \nprocess_text_in_background:1021 raw_text:{raw_text}')


        # 3. Check cache: After we are processed, check if we were blockers for others
        # Another block would have to go here to clean up the cache. (We will implement this later)

    # --- ENDE DER SEQUENZPRÜFUNG ---


    if custom_rules is not None:
        new_punctuation = []
        new_fuzzy_pre = custom_rules
        new_fuzzy = []

    else:
        from .rule_exclusion import (
            prune_runtime_exclusions,
            sync_always_exclude_while_window,
            sync_always_exclude_rules_while_window,
        )
        if sync_always_exclude_while_window(_active_window_title):
            if global_state.LOGGING_ENABLED:
                logger.info(f"🪟🚫 ALWAYS_EXCLUDE_WHILE_WINDOW activated for window: '{_active_window_title}'")
            clear_global_maps(logger)
        if sync_always_exclude_rules_while_window(_active_window_title):
            if global_state.LOGGING_ENABLED:
                logger.info(f"🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '{_active_window_title}'")
            clear_global_maps(logger)
        if prune_runtime_exclusions(window_title=_active_window_title, lang_code=LT_LANGUAGE):
            clear_global_maps(logger)
            
        # scripts/py/func/process_text_in_background.py:1176 (process_text_in_background)
        new_punctuation, new_fuzzy_pre, new_fuzzy = load_maps_for_language(LT_LANGUAGE, logger, run_mode_override)

    # scripts/py/func/process_text_in_background.py:1176 (process_text_in_background)
    # new_punctuation, new_fuzzy_pre, new_fuzzy = load_maps_for_language(LT_LANGUAGE, logger,run_mode_override)

    if getattr(settings, "DEV_MODE_all_processing", False):
        logger.info(f"📍new_punctuation={new_punctuation}")
        log4DEV(f"📍new_punctuation={new_punctuation}",logger)

    new_processed_text = ''
    skip_list=[]
    options_dict = None
    log4DEV(f"skip_list: {skip_list}", logger)


    # scripts/py/func/process_text_in_background.py:978
    # timestamp = int(time.time() * 1000)
    timestamp = str(recording_time).replace('.', '_')

    if output_dir_override:
        unique_output_file = output_dir_override / f"tts_output_{timestamp}.txt" # if output_dir_override:
    else:
        unique_output_file = output_dir / f"tts_output_{timestamp}.txt" # else:




    # print(f':st: \nprocess_text_in_background:1061\n')
    # print(f':st: \nprocess_text_in_background:1062 output_dir_override:{output_dir_override} settings.DEV_MODE:{settings.DEV_MODE}\n')

    if settings.DEV_MODE or output_dir_override: # some test. want check if we can change setting and get some setting correct back ( 2026-0104-1433 4.1.'26 14:33 Sun )

        # print(f':st: \nprocess_text_in_background:1061 output_dir_override:{output_dir_override}\n\n')


        if output_dir_override: # z.B. /tmp/sl5_aura/sl5_aura_self_test/task_0/tts_output_1774694763_2155313.txt
            unique_output_file = output_dir_override / f"tts_output_{timestamp}.txt"

            # print(f':st: \nprocess_text_in_background:1061 unique_output_file:{unique_output_file}\n\n')



            # output_dir_override: /tmp/sl5_aura/tts_output
            # print(f"🌞🌞🌞 \n raw_text: {raw_text} \n")
            # print(f"🌞🌞🌞 \n output_dir: {output_dir} \n")
            # print(f":st: 🌞🌞🌞  \n output_dir_override: {output_dir_override}\n ")
            # print(f":st: 🌞🌞🌞 unique_output_file: {unique_output_file}\n ")
            # sys.exit(1)

        else:
            unique_output_file = output_dir / f"tts_output_{timestamp}.txt"


        if not privacy_taint_occurred:
            log4DEV(f'raw_text:{raw_text}',logger)
        if raw_text == '->SPEECH_PAUSE_TIMEOUT<-':
            if not privacy_taint_occurred:

                log4DEV(f'raw_text:{raw_text}',logger)
            raw_text = settings.SPEECH_PAUSE_TIMEOUT
            if not SEQUENCE_LOCK.execute_only_event.is_set():
                unique_output_file.write_text(f'{raw_text!s}', encoding="utf-8-sig")

            # print(f':st: \nprocess_text_in_background:1089 raw_text:{raw_text}')

            return raw_text
        if raw_text == '->AUDIO_INPUT_DEVICE<-':
            if not privacy_taint_occurred:

                log4DEV(f'raw_text:{raw_text}',logger)
            raw_text = settings.AUDIO_INPUT_DEVICE
            unique_output_file.write_text(f'{raw_text!s}', encoding="utf-8-sig")
            return raw_text


    # print(f':st: \nprocess_text_in_background:1098 raw_text:{raw_text}')



    try:

        # if settings.DEV_MODE:
        #     logger.info(f"start sanitize_transcription_start")
        raw_text = sanitize_transcription_start(raw_text)
        # if settings.DEV_MODE:
        #     logger.info(f"end sanitize_transcription_start")

        # print(f':st: \nprocess_text_in_background:1123 raw_text:{raw_text}')


        # ZWNBSP

        # DEV_MODE_all_processing = settings.DEV_MODE and True
        if not privacy_taint_occurred:

            log4DEV(f"THREAD: Starting processing for: '{raw_text}'", logger)

        notify("Processing…", f"THREAD: Starting processing for: '{raw_text}'", "low", replace_tag="transcription_status")


        lang_code_predictions = ''

        # log4DEV(f"process_text_in_background.py:850 (process_text_in_background) raw_text:{raw_text}", logger)

        # print(f':st: \nprocess_text_in_background:1128 raw_text:{raw_text}')


        if len(raw_text) > 0:
            try:
                if LT_LANGUAGE == 'en-US':
                    threshold = 0.50  # Low threshold: switch even if not 100% sure it's German
                else:
                    threshold=0.60
                predictions = None
                if settings.ENABLE_AUTO_LANGUAGE_DETECTION:
                    if not privacy_taint_occurred:
                        if global_state.LOGGING_ENABLED:
                            logger.info(f"👀👀👀 Start lang_code predictions for: '{raw_text}'")
                    # predictions = fasttext_model.predict(raw_text, threshold=threshold)

                if predictions:
                    if global_state.LOGGING_ENABLED:
                        logger.info(
                            f"---------------------------> predictions: {predictions} , LT_LANGUAGE: {LT_LANGUAGE}")
                    if predictions[0] and predictions[0][0]:
                        lang_code_predictions = predictions[0][0].replace('__label__', '')
                        # logger.info(f"Raw prediction object: {predictions}")

                        if not privacy_taint_occurred:
                            if global_state.LOGGING_ENABLED:
                                logger.info(f"👀👀👀 lang_code predictions of '{raw_text}': {lang_code_predictions} 👀")

                        # get something like language_code = "en-US":
                        lang_code_predictions = guess_lt_language_from_model(logger, lang_code_predictions)

                        # if predictions and predictions[0]:
                        if LT_LANGUAGE != lang_code_predictions:
                            if global_state.LOGGING_ENABLED:
                                logger.info(f'❌❌❌  {lang_code_predictions} != {LT_LANGUAGE} old +++++++++++++++++++++')
                                logger.info(f'❌❌❌  {lang_code_predictions} != {LT_LANGUAGE} old +++++++++++++++++++++')
                                logger.info(f'❌❌❌  {lang_code_predictions} != {LT_LANGUAGE} old +++++++++++++++++++++')
                                logger.info(f'❌❌❌  {lang_code_predictions} != {LT_LANGUAGE} old +++++++++++++++++++++')

                            LT_LANGUAGE = lang_code_predictions

                            # get something like 'en-US': 'vosk-model-en-us-0.22':
                            model_name = get_model_name_from_key(lang_code_predictions)

                            (SL5NET_AURA_PROJECT_ROOT / "config" / "model_name.txt").write_text(model_name)
                            # load_maps_for_language(lang_code_predictions, logger)

                    # print(f':st: \nprocess_text_in_background:1185 raw_text:{raw_text}')


            except Exception as e:
                logger.info(f"❌❌❌ An exception in lang_code predictions  {e} lang_code: {lang_code_predictions} , LT_LANGUAGE: {LT_LANGUAGE}")
                logger.info(f"❌❌❌ An exception in lang_code predictions  {e} lang_code: {lang_code_predictions} , LT_LANGUAGE: {LT_LANGUAGE}")
                logger.info(f"❌❌❌ An exception in lang_code predictions  {e} lang_code: {lang_code_predictions} , LT_LANGUAGE: {LT_LANGUAGE}")
                # lang_code_predictions = 'de'
                # print(f':st: \nprocess_text_in_background:1172 raw_text:{raw_text} =====> exit')

                sys.exit(1)

        # print(f':st: \nprocess_text_in_background:1182 raw_text:{raw_text}')


        # scripts/py/func/process_text_in_background.py:898 (process_text_in_background)
        normalize_punctuation_changed = False
        is_only_number = False
        if not privacy_taint_occurred:

            log4DEV(f"process_text_in_background.py:900 (process_text_in_background) raw_text:{raw_text}", logger)
        processed_text, was_exact_match = normalize_punctuation(raw_text, new_punctuation, logger)

        # print(f':st: \nprocess_text_in_background:1208 processed_text:"{processed_text}"')



        # if len(processed_text) != len(raw_text):
        if processed_text != raw_text:
            normalize_punctuation_changed = True
            new_processed_text = processed_text
            if not privacy_taint_occurred:

                log4DEV(f"process_text_in_background.py:426 (process_text_in_background) processed_text:{processed_text} ?? normalize_punctuation_changed_size:{normalize_punctuation_changed}", logger)

        if normalize_punctuation_changed:
            processed_text = re.sub(r'(?<=\d)\s+(?=\d)', '', processed_text)

            is_only_number =  processed_text.isdigit()

        # scripts/py/func/process_text_in_background.py

        # print(f':st: \nprocess_text_in_background:1227 raw_text:"{raw_text}" processed_text:"{processed_text}"')


        #regex_pre_is_replacing_all = False
        regex_match_found_prev = False
        regex_pre_is_replacing_all_maybe = False
        result_languagetool = None

        if not privacy_taint_occurred:

            log4DEV(
                f"processed_text:'{processed_text}' new_processed_text:'{new_processed_text}'",logger)

        if not was_exact_match:

            regex_pre_is_replacing_all_maybeTEST1 = None

            if not privacy_taint_occurred:

                log4DEV(f"new_processed_text: {new_processed_text}"
                    f" regex_pre_is_replacing_all_maybe:{regex_pre_is_replacing_all_maybe}"
                    f" normalize_punctuation_changed_size={normalize_punctuation_changed}"
                    f" regex_pre_is_replacing_all_maybeTEST1:{regex_pre_is_replacing_all_maybeTEST1}"
                    f" regex_match_found_prev:{regex_match_found_prev}",logger)


            if settings.default_mode_is_all:
                # if true call iteratively all rules

                if not privacy_taint_occurred:
                    # log4DEV("Applying all rules until stable (default 'all' mode).", logger)

                    # print(f':st: \nprocess_text_in_background:1227 raw_text:"{raw_text}" processed_text:"{processed_text}"')

                    # --- CALLBACK for RECURSION ---
                    def run_pipeline_callback(text, rule):


                        if SEQUENCE_LOCK.execute_only_event.is_set():
                            return '20260708_1952 no text after replacement'
                        else:
                            return process_text_in_background(
                                logger, LT_LANGUAGE, text,
                                output_dir, recording_time, active_lt_url,
                                output_dir_override=output_dir_override,
                                chunk_id=chunk_id, session_id=session_id,
                                unmasked=unmasked, interface=interface,
                                custom_rules=[rule]
                            )



                    if not SEQUENCE_LOCK.execute_only_event.is_set():
                        # is_inner_rule
                        execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
                        # logging.info(f"1522: execute_only={execute_only}")
                        # logging.info(f"1522: execute_only={execute_only}")



                        # logging.info(f"1523: execute_only={execute_only}")
                        # logging.info(f"1523: execute_only={execute_only}")

                        from scripts.py.func.global_state import SilentException
                        try:
                            (new_processed_text
                                 , regex_pre_is_replacing_all_maybe
                                 , skip_list, privacy_taint_occurred) = apply_all_rules_may_until_stable(
                                processed_text,
                                new_fuzzy_pre,
                                logger,
                                interface,
                                run_pipeline_callback=run_pipeline_callback,
                                is_inner_rule=(custom_rules is not None),
                                lang_code=LT_LANGUAGE,
                                window_title=_active_window_title
                            )
                        except SilentException:
                            time.sleep(0.005)
                            return '20260709_0439 no text after replacement'
                        except Exception as e:
                            if 'no text after replacement' in str(e):
                                time.sleep(0.005)
                                return '20260709_0439 no text after replacement'
                            raise
                        
                # if not privacy_taint_occurred:
                    # log4DEV(f"new_processed_text: {new_processed_text}"
                    #     f" regex_pre_is_replacing_all_maybe:{regex_pre_is_replacing_all_maybe} "
                    #     f" skip_list={skip_list}",logger)


            regex_pre_is_replacing_all = regex_pre_is_replacing_all_maybe # and regex_match_found_prev

            # if not privacy_taint_occurred:
            #     log4DEV(f"new_processed_text: {new_processed_text}"
            #         f" regex_pre_is_replacing_all:{regex_pre_is_replacing_all} "
            #         f" regex_pre_is_replacing_all_maybe:{regex_pre_is_replacing_all_maybe}"
            #         f" normalize_punctuation_changed_size={normalize_punctuation_changed}"
            #         f" regex_pre_is_replacing_all_maybeTEST1:{regex_pre_is_replacing_all_maybeTEST1}"
            #         f" regex_match_found_prev:{regex_match_found_prev}"
            #         f" skip_list={skip_list}",logger)

                # log4DEV(f"new_processed_text:{new_processed_text}, regex_pre_is_replacing_all_maybe:{regex_pre_is_replacing_all_maybe}",logger)
                #
                # log4DEV(f"LT_LANGUAGE = {LT_LANGUAGE} , SkipList=skip_list = {skip_list} , regex_pre_is_replacing_all_maybe ={regex_pre_is_replacing_all_maybe}",logger) #
            if regex_pre_is_replacing_all:
                if processed_text == 'english please' and LT_LANGUAGE == 'de-DE':
                    processed_text = 'Ok, lets write in english now.'
                    LT_LANGUAGE =  'en-US' # 'de-DE'
                    model_name = get_model_name_from_key(LT_LANGUAGE)
                    (SL5NET_AURA_PROJECT_ROOT / "config" / "model_name.txt").write_text(model_name)
                    # load_maps_for_language(LT_LANGUAGE, logger)

                elif processed_text == 'Deutsch bitte':
                    processed_text = 'Klar, jetzt Deutsch.'
                    LT_LANGUAGE =  'de-DE' # 'en-US' # 'de-DE'
                    model_name = get_model_name_from_key(LT_LANGUAGE)
                    (SL5NET_AURA_PROJECT_ROOT / "config" / "model_name.txt").write_text(model_name)
                    # load_maps_for_language(LT_LANGUAGE, logger)
                    # Switched to English mill ﻿ Deutsche Putin the

            if not privacy_taint_occurred:

                log4DEV(f"if ({not regex_pre_is_replacing_all}"
                    f" and not {is_only_number}"
                    f" and 📚📚'LanguageTool'📚📚 not in SkipList:{skip_list} "
                    f" and not ( … {processed_text}",logger)

            # print(f":st: \n new_processed_text={new_processed_text} processed_text={processed_text} 1317\n\n", logger)


            # scripts/py/func/process_text_in_background.py:982 (process_text_in_background)
            if (not regex_pre_is_replacing_all and not is_only_number and 'LanguageTool' not in skip_list ):

                print(f":st: \n new_processed_text={new_processed_text} processed_text={processed_text} privacy_taint_occurred={privacy_taint_occurred} 1324\n\n", logger)




                if new_processed_text ==0:
                    new_processed_text = processed_text

                # print(f":st: \n new_processed_text={new_processed_text} processed_text={processed_text} privacy_taint_occurred={privacy_taint_occurred} 1331\n\n", logger)


                if not privacy_taint_occurred:

                    print(f":st: \n new_processed_text={new_processed_text} processed_text={processed_text} privacy_taint_occurred={privacy_taint_occurred} 1336\n\n")

                # print(f"and not LanguageTool new_processed_text: {new_processed_text} 1339 ")

                # sys.stderr.write(f"1339 new_processed_text={new_processed_text}\n")
                # sys.stderr.flush()
                

                # Do not skip sync LanguageTool for CLI/override calls that bypass Scratchpad
                # Allow Scratchpad in DEV_MODE=1; guard against self-tests and CLI overrides
                skip_sync_lt_for_scratchpad = (
                    not os.getenv("AURA_SELF_TEST_RUNNING") != "1"
                    and custom_rules is None                
                    and output_dir_override is None
                    and not regex_pre_is_replacing_all_maybe
                    and getattr(settings, "SCRATCHPAD_REVIEW_MODE_ENABLED", False)
                    and get_scratchpad_initial_lt_mode(settings) in ("async", "skip")
                )
                
                
                if skip_sync_lt_for_scratchpad:
                    log4DEV("Skipping sync LanguageTool for Scratchpad.", logger)
                    result_languagetool = new_processed_text
                else:
                    try:
                        # scripts/py/func/process_text_in_background.py:1494
                        result_languagetool = correct_text_by_languagetool(
                            logger,
                            active_lt_url,
                            LT_LANGUAGE,
                            new_processed_text).lstrip('\uFEFF')
                    except Exception as e:
                        logger.error(f"LanguageTool failed (DB error?), skipping correction: {e}")
                        result_languagetool = new_processed_text                        
                        
                # sys.stderr.write(f"1349 result_languagetool={result_languagetool}\n")
                # sys.stderr.flush()

                if getattr(settings, "DEV_MODE_memory", False):
                    from scripts.py.func.log_memory_details import log_memory_details
                    log_memory_details("last correct_text_by_languagetool:", logger)


            # scripts/py/func/process_text_in_background.py:1080 (process_text_in_background)
            # Step 2: Slower, fuzzy replacements on the result
            # logger.info(f"DEBUG: Starting fuzzy match for: '{processed_text}'")

            best_score = 0
            best_replacement = None


            # --- NEW HYBRID MATCHING LOGIC ---

            # Pass 1: Prioritize and check for exact REGEX matches first.
            # A regex match is considered definitive and will stop further processing.

            if not privacy_taint_occurred:

                log4DEV(f"SkipList: {skip_list} "
                        f" regex_pre_is_replacing_all:{regex_pre_is_replacing_all} "
                        f" processed_text:{processed_text} "
                        f" new_processed_text:{new_processed_text}"
                        f" 📚📚result_languagetool📚📚:{result_languagetool} ",logger)
            # 477: SkipList: ['LanguageTool'] regex_pre_is_replacing_all:True processed_text:git at new_processed_text:git add .

            regex_match_found = False
            # log4DEV(f'regex_pre_is_replacing_all:{regex_pre_is_replacing_all} ',logger)
            # log4DEV(f"skip_list: {skip_list}", logger)
            skip_list_backup = skip_list
            options_dict = None
            log4DEV(f"skip_list_backup: {skip_list_backup}", logger)
            if not regex_pre_is_replacing_all and not is_only_number:
                log4DEV(f'in fuzzy_map: regex_pre_is_replacing_all:{regex_pre_is_replacing_all} ',logger)
                for replacement, match_phrase, threshold, options_dict in new_fuzzy:
                    replacement = resolve_file_replacement(replacement, options_dict, logger)

                    if not privacy_taint_occurred:
                        log4DEV(f'for {replacement}, {match_phrase} … in fuzzy_map:', logger)

                    # logger.info(
                    #     f'process_text_in_background.py:549 in fuzzy_map:'
                    #     f' regex_pre_is_replacing_all:{regex_pre_is_replacing_all}'
                    #     f' replacement:{replacement}'
                    #     f' match_phrase:{match_phrase}'
                    #     f' threshold:{threshold}')

                    command_flags = options_dict.get('command_flags', 0)  # Standardwert ist 0, wenn kein Flag angegeben
                    #log4DEV(f"skip_list: {skip_list}", logger)
                    skip_list = options_dict.get('skip_list', [])

                    if SEQUENCE_LOCK.execute_only_event.is_set():
                        SEQUENCE_LOCK.execute_only_event.clear()
                        # execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
                        # print(f'1684: execute_only={execute_only}')

                        return '20260708_1937 no text after replacement'

                    #log4DEV(f"skip_list: {skip_list}", logger)

                    # logger.info(f"Flags: {flags}, Skip List: {skip_list}")
                    if skip_list:
                        log4DEV(f"Skip List:{skip_list} ==> sys.exit(1)",logger)
                        sys.exit(1)

                    log4DEV(f"is_regex_pattern({match_phrase})",logger)
                    # is_regex_pattern seems useless here. we also can replace with normal text. must not look like a regex. 8.11.'25
                    if True or is_regex_pattern(match_phrase):
                        # logger.info(f"516 in fuzzy_map: '👀 -->{match_phrase}<-- 👀")
                        if not privacy_taint_occurred:
                            log4DEV(f"re.search({match_phrase}, {result_languagetool}..):",logger)

                        try:
                            log4DEV(f"DEBUG FUZZY: Starting fuzzy loop with text: '{processed_text}'", logger)

                            if result_languagetool is None:
                                log4DEV("Skipping regex matching because result_languagetool is None.", logger)
                                continue

                            if not re.search(match_phrase, result_languagetool, flags=command_flags):
                                continue
                            if not privacy_taint_occurred:
                                log4DEV(f"🔁Regex in: '{result_languagetool}' --> '{replacement}' based on pattern '{match_phrase}'",logger)

                            new_text = re.sub(
                                match_phrase,
                                replacement.strip(),
                                result_languagetool,
                                flags=command_flags
                            )

                            if new_text != result_languagetool:
                                if not privacy_taint_occurred:
                                    log4DEV(
                                        f"Regex match: '{result_languagetool}' -> '{new_text}' (Pattern: '{match_phrase}')",logger)
                                processed_text = new_text
                                result_languagetool = new_text # TODO: lazy programming

                            regex_match_found = True
                            break  # Found a definitive match, stop this loop

                        except re.error as e:
                            logger.warning(f"704: Invalid regex pattern in FUZZY_MAP: '{match_phrase}'. Error: {e}")
                            continue # Skip this invalid rule
                        except Exception as e:
                            logger.warning(f"❌ 707: FUZZY_MAP: '{match_phrase}'. Error: {e}")

            # Pass 2: If no regex matched, perform the FUZZY search as before.

            if (not regex_pre_is_replacing_all
                    and not regex_pre_is_replacing_all_maybe
                    and not regex_match_found
                    and not is_only_number):

                if not privacy_taint_occurred:
                    log4DEV(f"No regex match. Proceeding to fuzzy search for: '{processed_text}'",logger)
                best_score = 0
                best_replacement = None

                log4DEV(f"skip_list_backup: {skip_list_backup}", logger)
                skip_list=skip_list_backup

                # for replacement, match_phrase, threshold in fuzzy_map:
                for replacement, match_phrase, threshold, *_ in new_fuzzy:
                    # Skip regex patterns in this pass
                    if is_regex_pattern(match_phrase):
                        continue

                    score = fuzz.token_set_ratio(processed_text.lower(), match_phrase.lower())

                    # DEBUG:
                    # if "marmela" in match_phrase.lower():
                    #     log4DEV(
                    #         f"DEBUG FUZZY CHECK: Input='{processed_text}' vs Rule='{match_phrase}' -> Score={score} (Threshold={threshold})",
                    #         logger)

                    if score >= threshold and score > best_score:
                        best_score = score
                        best_replacement = replacement

                if best_replacement:
                    if global_state.LOGGING_ENABLED:
                        logger.info(f"🎊{best_score}% Fuzzy found: Replacing '{processed_text}' with '{best_replacement}'")
                    processed_text = best_replacement.strip()
                else:
                    if global_state.LOGGING_ENABLED:
                        logger.info(f"👎best fuzzy score:{best_score}% for '{processed_text}'")


        # print(f':st: \nprocess_text_in_background:1447 raw_text:{raw_text}')



        # if new_processed_text:
        #     log4DEV(f"SkipList: {skip_list} regex_match_found_prev:{regex_match_found_prev} regex_pre_is_replacing_all_maybe:{regex_pre_is_replacing_all_maybe} processed_text:{processed_text} "
        #             f"new_processed_text:{new_processed_text}",logger)
        # 477: SkipList: ['LanguageTool'] regex_pre_is_replacing_all:True processed_text:git at new_processed_text:git add .


        # if re.match(r"^\w", processed_text) and time.time() - recording_time < 20:
        #     processed_text = ' ' + processed_text
        #     if settings.ADD_TO_SENCTENCE:
        #         if len(processed_text)> 70 and re.match(r"\w\s*$", processed_text):
        #             processed_text +=  settings.ADD_TO_SENCTENCE

        # Sentence punctuation/spacing is applied after final text selection below.
                    
        recording_time = time.time()

        # file: scripts/py/func/process_text_in_background.py

        if not privacy_taint_occurred:
            log4DEV(
                f"SkipList:{skip_list} "
                f" processed_text:{processed_text} "
                f" new_processed_text:{new_processed_text}"
                f" result_languagetool:{result_languagetool} ",logger)
        # SkipList: ['LanguageTool'] regex_pre_is_replacing_all:True processed_text:git at new_processed_text:git add .
        # SkipList:[]  processed_text: mit nachnamen Lauffer  new_processed_text:False result_languagetool:Mit Nachnamen lauf er



        if not new_processed_text:
            if not privacy_taint_occurred:
                log4DEV(f"Empty results are allowed not |||  SkipList:{skip_list}"
                    f" new_processed_text:{new_processed_text}"
                    f" result_languagetool:{result_languagetool}"
                    f" processed_text:{processed_text} ",logger)

        #     flag_path = TMP_DIR / "sl5_aura" / "aura_vosk_suspended.flag"

        # scripts/py/func/process_text_in_background.py:1394 process_text_in_background(...)
        suspend_flag = (Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")) / "sl5_aura" / "aura_vosk_suspended.flag"
        is_suspended = suspend_flag.exists()

        # Suspend live microphone input only; allow CLI/API and overrides.
        is_live_speech_request = (
            input_source == 'mic' and output_dir_override is None
        )
        
        if is_suspended and is_live_speech_request:
            
            log4DEV("is_suspended -> dont execute -> ty sleep and wait for active command", logger)
            print("is_suspended -> dont execute -> ty sleep and wait for active command", logger)
            return ''


        if (new_processed_text and new_processed_text != '0' and new_processed_text is not None) and new_processed_text != processed_text:
            if not privacy_taint_occurred:
                log4DEV(f'new_processed_text != processed_text | {new_processed_text} != {processed_text} ==> processed_text = new_processed_text',logger)
            processed_text = new_processed_text

            if not privacy_taint_occurred:
                log4DEV(f"SkipList:{skip_list}"
                    f" new_processed_text:{new_processed_text}"
                    f" result_languagetool:{result_languagetool}"
                    f" processed_text:{processed_text} ",logger)

            #processed_text = (result_languagetool) ? result_languagetool : processed_text


            # log4DEV(f'{result_languagetool} {processed_text}', logger)

            # her now fixed at 4.12.'25 15:55 Thu 'Null'->0 replacement was not recognized correctly:
            # All 88tested of 97 tests(all lang) passed! Great no test failed
            # 15:55:30,922 - INFO     - ----------------------------------------
            # 15:55:30,922 - INFO     - ⌚ self_test_readable_duration: 0:00:37.181278

        processed_text = result_languagetool if result_languagetool else new_processed_text if new_processed_text else processed_text

        if getattr(settings, "REMOVE_SPACES_BETWEEN_NUMBERS", False):
            processed_text = re.sub(r'(?<=\d)\s+(?=\d)', '', processed_text)

        if (
            is_live_speech_request
            and os.getenv("AURA_SELF_TEST_RUNNING") != "1"
            and not regex_pre_is_replacing_all_maybe
            and isinstance(processed_text, str)
            and processed_text
        ):
            end_char = getattr(settings, "ADD_TO_SENCTENCE", "")
            if end_char and re.search(r"\w$", processed_text):
                processed_text += end_char
            if re.search(r"[\w.!?]$", processed_text):
                processed_text += " "
                
        if not privacy_taint_occurred:
            log4DEV(f"SkipList:{skip_list}"
                f" new_processed_text:{new_processed_text}"
                f" result_languagetool:{result_languagetool}"
                f" processed_text:{processed_text} ",logger)


        script_result = processed_text  # Wir starten mit dem Originaltext

        # new_current_text will be the final result

        if not privacy_taint_occurred:
            log4DEV(f'processed_text={processed_text}', logger)
        new_current_text = None
        # lang_for_tts startet mit der Originalsprache
        lang_for_tts = LT_LANGUAGE

        # --- This is where the magic will happen ---
        # (Your code that calls the plugin and populates script_result is missing here, but the result is clear)
        # Let's assume script_result is now the dictionary from the translator

        if isinstance(script_result, str):
            new_current_text = script_result
            # lang_for_tts bleibt die Standardsprache

        elif isinstance(script_result, dict):
            new_current_text = script_result.get("text")
            lang_for_tts = script_result.get("lang", LT_LANGUAGE)  # Fallback auf Originalsprache

        # scripts/py/func/process_text_in_background.py:1440

        # print(f':st: \nprocess_text_in_background:1563 raw_text:{raw_text}')

        if new_current_text:

            # print(f':st: \nprocess_text_in_background:1567 raw_text:{raw_text}')

            # scripts/py/func/process_text_in_background.py:1443
            if options_dict: # If it exists, no sub-module will be output. they have may its own signature.
                # e.g. the translating modules have their own signature
                log4DEV(f"options_dict={options_dict}",logger)

                # scripts/py/func/process_text_in_background.py:1448


                if hasattr(settings, 'SIGNATURE_MAPPING'):
                    if type(new_current_text) is str and len(new_current_text) >= 11:

                        current_time = time.time()
                        active_sig = ""
                        active_cooldown = 3600  # Globaler Fallback

                        # 1. Finde das passende Pattern
                        for pattern, config in settings.SIGNATURE_MAPPING.items():
                            if re.search(pattern, str(_active_window_title), re.IGNORECASE):
                                active_sig, active_cooldown = config
                                break

                        # if active_sig == active_sig_default:
                        log4DEV(f'🔵 window_title: {_active_window_title}',logger)


                        if active_sig:
                            with SEQUENCE_LOCK.lock:
                                # 2. Use the specific cooldown for this window
                                last_time = SIGNATURE_TIMES.get(_active_window_title, 0)

                                if current_time - last_time > active_cooldown:
                                    new_current_text += f"{active_sig}"
                                    SIGNATURE_TIMES[_active_window_title] = current_time
                            # scripts/py/func/process_text_in_background.py:1566

            new_current_text = sanitize_transcription_start(new_current_text)

            
            if custom_rules is None:
                if os.getenv("AURA_SELF_TEST_RUNNING") != "1" and custom_rules is None:
                    
                    # scripts/py/func/process_text_in_background.py:1885 

                    # Bypass Scratchpad for CLI/test requests that provide output_dir_override
                    if (output_dir_override is None
                            and not regex_pre_is_replacing_all_maybe
                            and getattr(settings, "SCRATCHPAD_REVIEW_MODE_ENABLED", False)
                            and route_to_scratchpad(new_current_text, active_lt_url, LT_LANGUAGE)):                        
                        return

                if not SEQUENCE_LOCK.execute_only_event.is_set():
                    unique_output_file.write_text(new_current_text, encoding="utf-8-sig")

            # print(f':st: \nprocess_text_in_background:1672 raw_text:{raw_text}')



            execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
            if (
                not execute_only
                and custom_rules is None
                and os.getenv("AURA_SELF_TEST_RUNNING") != "1"
                and raw_text != "Program loaded"
                and len(new_current_text.split()) >= 3
            ):
                with SEQUENCE_LOCK.lock:
                    global_state.LAST_DICTATION_TS = time.time()
            if not privacy_taint_occurred and custom_rules is None and not execute_only:
                handle_tts_fallback(new_current_text, lang_for_tts, logger)


                log4DEV(f"handle_tts_fallback({new_current_text}, {lang_for_tts})",logger)

            # CORRECTION 2: Log the text that was ACTUALLY written

            # process_text_in_background.py:1453 (process_text_in_background)
            # …{str(unique_output_file)[-30:]}
            if privacy_taint_occurred:
                if global_state.LOGGING_ENABLED:
                    logger.info(f"✅ 💾 THREAD: Successfully wrote to  …{str(unique_output_file)[-30:]} '***'")
            else:
                if global_state.LOGGING_ENABLED:
                    logger.info(f"✅ 💾 THREAD: Successfully wrote to …{str(unique_output_file)[-30:]} '{new_current_text}'")


            # Auto-Zip Smoke Test
            if settings.DEV_MODE:
                try:
                    trigger_aura_maintenance(logger)
                except ImportError as e:
                    logger.warning(f"Auto-Zip: error {e} trigger_aura_maintenance ")

            # Hm ist gewünscht
            # print(f'{Tem}')

        else:
            logger.warning("Nach der Plugin-Verarbeitung gab es keinen Text zum Ausgeben.")
            log4DEV("new_current_text={new_current_text} . Nach der Plugin-Verarbeitung gab es keinen Text zum Ausgeben.",logger)


        # notify("Transcribed", duration=700, urgency="low")

        notify("Transcribed", "", "low", duration=1000, replace_tag="transcription_status")


        # print(f':st: \nprocess_text_in_background:1696 raw_text:{raw_text}')



    except Exception as e:
        logger.error(f"FATAL: Error in processing thread: {e}", exc_info=True)
        print(f"FATAL: Error in processing thread: {e}")

        logger.error("scripts/py/func/process_text_in_background.py:1167  (process_text_in_background)")
        notify("FATAL: Error in processing thread", duration=4000, urgency="low")
    finally:
        # file: scripts/py/func/process_text_in_background.py
        if settings.DEV_MODE:
            if not privacy_taint_occurred:
                log4DEV(f"✅ Background processing for '{raw_text[:20]}…' finished. ",logger)
            notify(f" Background processing for '{raw_text[:20]}…' finished. ", duration=700, urgency="low")

        # scripts/py/func/process_text_in_background.py:433 TODO fallback:
        max_model_memory_footprint_mb_not_calculate =  5000

        # 21:05:34,680 - INFO     - Attempting to load missing model: 'vosk-model-en-us-0.22'
        # 21:05:43,987 - INFO     - Learned new max model footprint: ~4.4GB

        # print(f':st: \nprocess_text_in_background:1730 raw_text:{raw_text}')

        process = psutil.Process(os.getpid())
        mem_info = process.memory_info()
        rss_mb = mem_info.rss / (1024 * 1024)

        # print(f':st: \nprocess_text_in_background:1737 raw_text:{raw_text}')

        if (rss_mb*0.4) > max_model_memory_footprint_mb_not_calculate:

            # print(f':st: \nprocess_text_in_background:1735 raw_text:{raw_text}')


            # restart your script is a very common and effective fallback workaround for managing excessive memory usage
            if global_state.LOGGING_ENABLED:
                logger.info(f"Fallback restart script: rss_mb={rss_mb}*2.5 > max_model_memory_footprint={max_model_memory_footprint_mb_not_calculate}")
            # restart script
            time.sleep(0.02)
            os.execv(sys.executable, ['python'] + sys.argv + ['restarted'])

        if not os.getenv("AURA_SELF_TEST_RUNNING"):
            auto_reload_modified_maps(logger,run_mode_override)

        # print(f':st: \nprocess_text_in_background:1753 raw_text:{raw_text}')

    if SEQUENCE_LOCK.execute_only_event.is_set():
        return '20260708_1940 no text after replacement'

    # return new_current_text if new_current_text else processed_text
    try:
        return new_current_text if new_current_text else processed_text
    finally:
        # Clear execute_only lock when finishing text processing session
        SEQUENCE_LOCK.execute_only_event.clear()


def _write_active_maps_cache(lang_code, fuzzy_map_pre, fuzzy_map, punctuation_map, was_reloaded=False):
    """
    Writes currently loaded and filtered maps to a JSON cache.
    Read by scripts/search_rules/filter_maps_by_reality.py.
    """
    if not was_reloaded:
        return 
    import json
    # 
    # tmp_dir = Path("C:/tmp") if os.name == "nt" else Path("/tmp")
    # cache_dir = tmp_dir / "sl5_aura"
    # cache_dir.mkdir(parents=True, exist_ok=True)
    # cache_file = cache_dir / "active_maps_cache.json"

    cache_dir = SL5NET_AURA_PROJECT_ROOT / "data" / "_privat_no_zip" / "cache" / "maps"
    cache_dir.mkdir(parents=True, exist_ok=True)
    safe_lang = lang_code.replace('/', '_').strip() if lang_code else "default"
    cache_file = cache_dir / f"active_maps_cache_{safe_lang}.json"

    active_maps_cache_dict = {
        "language": lang_code,
        "timestamp": time.time(),
        "files": {}
    }

    def _extract_rule_info(entry):
        if len(entry) < 4:
            return None
        replacement, match_phrase, threshold, options_dict = entry
        source_path = options_dict.get('source_path', '')
        source_modname = options_dict.get('source_modname', '')

        line_num = 1
        if source_path and os.path.exists(source_path):
            try:
                with open(source_path, 'r', encoding='utf-8', errors='ignore') as f:
                    for i, line in enumerate(f, 1):
                        if match_phrase in line:
                            line_num = i
                            break
            except Exception:
                pass

        return {
            "line": line_num,
            "match_phrase": match_phrase,
            "replacement": str(replacement) if replacement else "",
            "threshold": threshold,
            "options": {
                "only_in_windows": options_dict.get('only_in_windows', []),
                "exclude_windows": options_dict.get('exclude_windows', []),
                "skip_list": options_dict.get('skip_list', []),
                "command_flags": options_dict.get('command_flags', 0),
                "is_private": options_dict.get('is_private', False),
                "source_modname": source_modname,
                "source_path": source_path,
            }
        }

    all_entries = list(fuzzy_map_pre) + list(fuzzy_map)
    file_rules = {}

    for entry in all_entries:
        rule_info = _extract_rule_info(entry)
        if not rule_info:
            continue
        source_path = rule_info["options"].get("source_path", "")
        if not source_path:
            continue
        if source_path not in file_rules:
            file_rules[source_path] = []
        file_rules[source_path].append(rule_info)

    active_maps_cache_dict["files"] = file_rules

    try:
        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(active_maps_cache_dict, f, indent=2, ensure_ascii=False)
    except Exception:
        pass

    

# scripts/py/func/process_text_in_background.py:2163
def sanitize_transcription_start(raw_text: str) -> str:
    """
    cost: ~ 1 Microsecond (µs)

    Removes leading junk characters from a string, preserving any language.

    It iterates through the string to find the first alphanumeric character
    (respecting Unicode, so it works for Cyrillic, CJK, etc.) and returns

    the substring from that point onward. Also cleans BOM and ZWSP,
    preserving trailing whitespace (e.g. from ADD_TO_SENCTENCE).
    """
    #logging.info(f"Sanitizing raw text: '{raw_text[:50]}…'")

    start_index = -1
    for i, char in enumerate(raw_text):
        # isalnum() is Unicode-aware and checks for letters or numbers
        if char.isalnum() or char == '/' or char == '~': # <-- MODIFICATION HERE
            start_index = i
            #logging.info(f"Found first valid character '{char}' at index {i}.")
            break

    #if start_index == -1:
        #logging.info("No alphanumeric characters found. Returning empty string.")
    #    return raw_text  # Or return raw_text if that's preferred

    # Slice from the first valid character and then perform other cleanup
    clean_text = raw_text[start_index:]
    clean_text = clean_text.lstrip('\uFEFF')

    # Use lstrip() only; strip() would remove trailing sentence spaces.
    clean_text = clean_text.replace('\u200b', '').lstrip()

    #logging.info(f"Returning sanitized text: '{clean_text[:50]}…'")
    return clean_text




def apply_all_rules_until_stable(text, rules_map, logger_instance, interface, run_pipeline_callback=None, is_inner_rule=False, lang_code=None, window_title=None):
    win_title = window_title if window_title is not None else _active_window_title

    """
    Applies all rules from the given rules_map iteratively to the text until the text no longer changes after a complete pass through all the rules.
    Replaces the entire match of the regex without group references with the replacement_text.

    Args:
        text (str): The input text on which the substitutions should be applied.
        rules_map (list): A list of rule tuples. Each tuple in the format:
                          (replacement_text, regex_pattern, threshold_value, optional_flags).
                          The threshold_value is ignored.
        logger_instance (logging.Logger): The logger for logging.

    Returns:
        tuple: A tuple (str, bool).
               str: The stabilized text.
               bool: True if a complete replacement of the text by a rule has taken place, indicating an early termination. False otherwise.
    """
    # log_all_changes = False and settings.DEV_MODE

    skip_list = []
    privacy_taint_occurred = False

    previous_text = ""
    current_text = text
    full_text_replaced_by_rule = False

    regex_pattern = None

    made_a_change = 0

    # --- START OF STABILITY PATCH: TIME-BASED WARNING/THROTTLE ---
    MAX_PROCESSING_SECONDS = 2.0  # Threshold for warning the user about an infinite loop
    RECURSION_LOOP_START_TIME = time.time()
    WARNING_ISSUED = False

    # We also add a simple counter for robustness in case time.time() is unreliable
    MAX_ITERATIONS_FOR_SAFETY = 50000
    current_iteration = 0
    # --- END OF STABILITY PATCH ---


    while current_text != previous_text:
        previous_text = current_text
        made_a_change_in_cycle = False
        full_text_replaced_by_rule = False

        # --- Stability Check inside the loop (Line 970 area) ---
        current_iteration += 1
        elapsed_time = time.time() - RECURSION_LOOP_START_TIME

        if elapsed_time > MAX_PROCESSING_SECONDS or current_iteration > MAX_ITERATIONS_FOR_SAFETY:
            if not WARNING_ISSUED:
                # Issue the warning to both the main log and the console
                warning_message = (
                    f"⚠️ CRITICAL WARNING: Recursive map processing exceeded {MAX_PROCESSING_SECONDS}s "
                    f"or {MAX_ITERATIONS_FOR_SAFETY} iterations. This suggests an infinite loop in your maps. "
                    f"Processing continues but check your last map change (e.g., recursive rule 'hallo')."
                )
                logger_instance.error(warning_message)
                print(warning_message, file=sys.stderr)  # Output to console/stderr
                WARNING_ISSUED = True

            # Throttle the loop by forcing a break, but ONLY if the time is exceeded (not just the iteration count)
            if elapsed_time > MAX_PROCESSING_SECONDS + 0.5:  # Give it half a second grace period after warning
                break
        # --- END OF STABILITY CHECK ---

        for rule_entry in rules_map:

            execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
            if SEQUENCE_LOCK.execute_only_event.is_set():
                print(f'1420: execute_only:{execute_only}')
                break



            # (replacement_text, regex_pattern, threshold_value, options_dict)

            # SAFETY GUARD: Skip invalid entries that are not tuples/lists
            if not isinstance(rule_entry, (tuple, list)):
                # scripts/py/func/process_text_in_background.py:1634 (apply_all_rules_until_stable)
                if not privacy_taint_occurred:
                    m = f"🚨 INVALID RULE ENTRY found while working on rule text=📃{text}📄 " \
                        f"Type {type(rule_entry)}): {rule_entry}. Please check your map files!"
                    log4DEV(m,logger_instance)
                    if global_state.LOGGING_ENABLED:
                        logger_instance.info(m)

                continue

            if len(rule_entry) < 4:
                rule_entry = normalize_fuzzy_map_rule_entry(rule_entry)


            if len(rule_entry) > 5:
                print("____________________________________________")
                print("____________________________________________")
                print("____________________________________________")
                print(f"DEBUG: Broken rule found: {rule_entry}")
                logger_instance.info(f"DEBUG: Broken rule found: {rule_entry}")
                log4DEV(f"DEBUG: Broken rule found: {rule_entry}",logger_instance)
                print("____________________________________________")
                print("____________________________________________")
                print("____________________________________________")
                time.sleep(3)
                return None, False
                # sys.exit(1)

            # 🔵

            # scripts/py/func/process_text_in_background.py -> apply_all_rules_until_stable :1471
            # scripts/py/func/process_text_in_background.py -> apply_all_rules_until_stable :1471

            replacement_text, regex_pattern, threshold, options_dict = rule_entry
            if replacement_text is None:
                continue

            from .rule_exclusion import is_rule_excluded
            if is_rule_excluded(
                options_dict,
                regex_pattern,
                getattr(settings, "RULES_EXCLUDE", ()),
            ):
                continue

            rule_is_private = options_dict.get('is_private', False)




            if regex_pattern in [r'.+', r'.*', r'^.+$', r'^.*$']:
                source_modname = options_dict.get('source_modname', '')
                m = (f"🚨 WARNING: Dangerous Catch-all '{regex_pattern}' found in {source_modname}"
                     f" =>will skip LanguageTool because not needed")
                if global_state.LOGGING_ENABLED:
                    log4DEV(m, logger_instance)
                    logger_instance.info(m)

            skip_list_temp = options_dict.get('skip_list', [])

            # source_modname = options_dict.get('source_modname', '')

            # process_text_in_background.py:1669 (apply_all_rules_until_stable)

            # 1. Check Metadata from Injection (Primary Source)
            # scripts/py/func/process_text_in_background.py:1676 (apply_all_rules_until_stable)

            # 2. Safety Fallback: Check Source Path if metadata is missing/False
            # (Only needed if rule_is_private is False)
            if not rule_is_private:
                # get path, when exist
                src = str(options_dict.get('source_modname', ''))  # oder 'source_path' je nach Benennung
                if "/_" in src or "\\_" in src:
                    rule_is_private = True

            # 3. Update Global Taint (Sticky)

            # 4. Logging (Simplified)
            # if rule_is_private:
            # if settings.DEV_MODE:
            #    logger_instance.info(f"🔒 Apply Private Rule (Source: …)")




            # skip_this_regex_pattern = False
            exclude_windows_list = options_dict.get('exclude_windows', [])
            only_in_windows_list = options_dict.get('only_in_windows', [])

            if settings.DEV_MODE_show_window_title_stuff: # or settings.DEV_MODE:

                # if not exclude_windows_list or not  only_in_windows_list :
                #     m = f"1839🔵🔵 {options_dict}"
                #     log4DEV(m, logger_instance)
                #     logger_instance.info(m)



                m_202602281126 = f"🔵 window_title: {win_title} ◀️ {regex_pattern[0:72]} …"
                if global_state.LOGGING_ENABLED:
                    logger_instance.info(m_202602281126)
                    logger_instance.info(f'🔴🔴🔴 exclude_windows_list: {exclude_windows_list}, '
                                         f'🔵🔵🔵 only_in_windows_list: {only_in_windows_list}')

            only_in_windows_list = options_dict.get('only_in_windows', [])
            exclude_windows_list = options_dict.get('exclude_windows', [])

            window_ignore_case = options_dict.get('window_ignore_case', None)

            if is_window_title_skippable(win_title, only_in_list=only_in_windows_list, exclude_list=exclude_windows_list, logger=logger_instance, ignore_case=window_ignore_case):                continue

            # --- EXCLUDE LIST CHECK ---
            # if exclude_windows_list and _active_window_title:
            #     show_debug_prints = False
            #     for pattern in exclude_windows_list:
            #
            #         compiled_p = get_compiled_regex(pattern,logger_instance)
            #
            #         if compiled_p and compiled_p.search(str(_active_window_title)):
            #             skip_this_regex_pattern = True
            #
            #             if show_debug_prints:
            #                 m_202601180206 = f"🔵 window_title: {_active_window_title} ◀️ {regex_pattern[0:72]} …"
            #                 logger_instance.info(f'{exclude_windows_list} matched: 🥳 {m_202601180206}')
            #
            #             break  # Ein Treffer reicht zum Überspringen






            # if exclude_windows_list and _active_window_title:
            #     show_debug_prints = False
            #
            #     m_202601180206=f"🔵 window_title: {_active_window_title} ◀️ {regex_pattern[0:72]} …"
            #
            #     if any(re.search(pattern, str(_active_window_title)) for pattern in exclude_windows_list):
            #         skip_this_regex_pattern = True
            #         if show_debug_prints:
            #             logger_instance.info(f'{exclude_windows_list} matched: 🥳 {m_202601180206}')

            # --- ONLY IN LIST CHECK ---
            # if not skip_this_regex_pattern and only_in_windows_list:
            #     if not _active_window_title:
            #         skip_this_regex_pattern = True
            #     else:
            #         found_match = False
            #         for pattern in only_in_windows_list:
            #             compiled_p = get_compiled_regex(pattern, logger_instance)
            #             if compiled_p and compiled_p.search(str(_active_window_title)):
            #                 found_match = True
            #                 break
            #         if not found_match:
            #             skip_this_regex_pattern = True

            # if not skip_this_regex_pattern and only_in_windows_list:
            #
            #     show_debug_prints = False
            #     m_202601180206=f"🔵 window_title: {_active_window_title} ◀️ {regex_pattern[0:72]} …"
            #
            #     skip_this_regex_pattern = True
            #     found_match = False
            #     for pattern in only_in_windows_list:
            #         compiled_p = get_compiled_regex(pattern,logger_instance)
            #         if compiled_p and compiled_p.search(str(_active_window_title)):
            #             found_match = True
            #             break
            #
            #     if found_match:
            #         skip_this_regex_pattern = False
            #         if show_debug_prints:
            #             logger_instance.info(f'{only_in_windows_list} matched: 🥳 {m_202601180206}')


            # if (not skip_this_regex_pattern
            #         and only_in_windows_list and _active_window_title):
            #     show_debug_prints = False
            #
            #     m_202601180206=f"🔵 window_title: {_active_window_title} ◀️ {regex_pattern[0:72]} …"
            #
            #     if any(re.search(pattern, str(_active_window_title)) for pattern in only_in_windows_list):
            #         skip_this_regex_pattern = False
            #         if show_debug_prints:
            #             logger_instance.info(f'{only_in_windows_list} matched: 🥳 {m_202601180206}')
            #
            #     else:
            #         skip_this_regex_pattern = True



            if should_skip_idle_rule(options_dict):
                continue

            if should_skip_idle_rule(options_dict):
                continue

            # 1. Flags extrahieren für den Cache-Key
            command_flags = options_dict.get('command_flags', re.IGNORECASE)
            # from scripts.py.func.config.regex_cache import get_cached_regex
            compiled_regex = get_cached_regex(regex_pattern, command_flags)

            # compiled_regex = REGEX_COMPILE_CACHE[cache_key]

            # 3. Nutzung des kompilierte Objekts (viel schneller!)
            # --- AURA CACHE LOOKUP ---
            # _source_path = options_dict.get('source_path', '')
            if options_dict:
                _source_path = options_dict.get('source_path', '')
            else:
                _source_path = ''

            # _cache_key_text = current_text
            # log4DEV(f"CACHE_LOOKUP: input='{current_text}' | source='{_source_path}'", logger_instance)
            # log4DEV(f"CACHE_HIT: cached='{_cached}' | changed={_cached != current_text}", logger_instance)
            _cache_hit = False
            if _source_path and not (options_dict and options_dict.get("only_when_idle")):
                _cached_res = get_cached_result(current_text, lang_code or "", _source_path, options_dict, str(win_title or ''))
                if _cached_res is not None:
                    _cached, _is_full = _cached_res if isinstance(_cached_res, tuple) else (_cached_res, False)
                    _cache_hit = True


                    if _cached != current_text:
                        from .rule_exclusion import activate_rule_exclusions
                        activate_rule_exclusions(
                            options_dict,
                            regex_pattern,
                            raw_global_rules=getattr(settings, "RULES_EXCLUDE", ()),
                        )
                        if _is_full:
                            full_text_replaced_by_rule = True
                            return _cached, full_text_replaced_by_rule, skip_list, privacy_taint_occurred
                        current_text = _cached
                        made_a_change_in_cycle = True
                    elif _is_full:
                        full_text_replaced_by_rule = True
                        return current_text, full_text_replaced_by_rule, skip_list, privacy_taint_occurred


            # --- END AURA CACHE LOOKUP ---
            if _cache_hit:
                continue
            try:
                match_obj = compiled_regex.fullmatch(current_text)

                if match_obj:
                    full_text_replaced_by_rule = True                   
                    
                    # The original text before anything is changed
                    original_text_for_script = current_text
                    # print(f"1571:🔎 🔎 🔎 original..={original_text_for_script} current_text={current_text}")
                    if not privacy_taint_occurred:
                        log4DEV(f"original..={original_text_for_script}", logger_instance)

                    # new_current_text = compiled_regex.sub(replacement_text, current_text)

                    if options_dict.get('raw_replacement', False):
                        new_current_text = compiled_regex.sub(lambda m: replacement_text, current_text)
                    else:
                        new_current_text = compiled_regex.sub(replacement_text, current_text)


                    if not privacy_taint_occurred:
                        log4DEV(f"new..={new_current_text}", logger_instance)
                    # log4DEV(f"regex_pattern:{regex_pattern}, sub_replacement_string={sub_replacement_string}", logger_instance)

                    if new_current_text != original_text_for_script:

                        # log4DEV(f"new..:'{new_current_text}' "
                        #         f"!= original..:'{original_text_for_script}'",logging)

                        match_data = {
                            'original_text': original_text_for_script,
                            'text_after_replacement': new_current_text,
                            'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
                            'rule_options': options_dict,
                            'interface': interface
                        }


                        # exclude_windows check before executing script
                        exclude_windows_list = options_dict.get('exclude_windows', [])
                        if exclude_windows_list and win_title:
                            if any(re.search(p, str(win_title), re.IGNORECASE)
                                   for p in exclude_windows_list):
                                continue


                        # scripts/py/func/process_text_in_background.py:2530
                        on_match_exec_list = options_dict.get('on_match_exec', [])

                        # scripts/py/func/process_text_in_background.py:2533
                        script_result = run_on_match_exec(on_match_exec_list, match_data, logger_instance)
                        if script_result is not None:
                            new_current_text = script_result

                        # for script_path in on_match_exec_list:
                        #     module = load_module_from_path(script_path)
                        #     if module and hasattr(module, 'execute'):
                        #         new_current_text = module.execute(match_data)
                        # log4DEV(f"module:'{module}' new_current_text='{new_current_text}'",logging)
                        # time.sleep(1)

                        new_current_text = resolve_file_replacement(new_current_text, options_dict, logger_instance)
                        resolve_execute_only(options_dict)
                        logging.info("_________________________________")
                        execute_only = SEQUENCE_LOCK.execute_only_event.is_set()
                        # logging.info(f"2489: execute_only={execute_only}")
                        logging.info("__________________________________")
                        # logging.info(f"2411: flags={flags}")

                        if SEQUENCE_LOCK.execute_only_event.is_set():
                            current_text = '20260708_1943 no text after replacement'
                            full_text_replaced_by_rule = current_text
                            return current_text, full_text_replaced_by_rule, skip_list, privacy_taint_occurred

                        # <<< HINWEIS: Dein restlicher Code kann jetzt unverändert bleiben >>>
                        # Er verwendet new_current_text, das jetzt das finale Ergebnis aus den Skripten enthält.

                        if not privacy_taint_occurred:
                            log4DEV(f"new..:'{new_current_text}' != original..:'{original_text_for_script}'",logging)

                        made_a_change_in_cycle = True

                        # scripts/py/func/process_text_in_background.py:1799 (apply_all_rules_until_stable)
                        privacy_taint_occurred = True

                        made_a_change = made_a_change + 1

                        skip_list = skip_list_temp
                        from .rule_exclusion import activate_rule_exclusions
                        activate_rule_exclusions(
                            options_dict,
                            regex_pattern,
                            raw_global_rules=getattr(settings, "RULES_EXCLUDE", ()),
                        )

                        current_text = new_current_text

                        # --- MAKRO-group-LOGIK START ---
                        group_start = options_dict.get('group_start') if isinstance(options_dict, dict) else None
                        if group_start and run_pipeline_callback:
                            current_idx = rules_map.index(rule_entry)
                            group_end_idx = -1
                            for k in range(current_idx + 1, len(rules_map)):
                                k_options = rules_map[k][3] if len(rules_map[k]) > 3 else {}
                                if isinstance(k_options, dict) and k_options.get('group_end') == group_start:
                                    group_end_idx = k
                                    break

                            if group_end_idx != -1:
                                group_rules = rules_map[current_idx + 1: group_end_idx]
                                for inner_rule in group_rules:
                                    current_text = run_pipeline_callback(current_text, inner_rule)


                        # --- MAKRO-group-LOGIK ENDE ---

                        full_text_replaced_by_rule = True  # because was full-match
                        # log4DEV(f"full_text_replaced_by_rule = {full_text_replaced_by_rule}",logger_instance)

                        # --- AURA CACHE SET ---
                        
                        if _source_path:
                            # log4DEV(f"CACHE_SET: original='{original_text_for_script}' | new='{current_text}'", logger_instance)
                            is_full = bool(full_text_replaced_by_rule)
                            set_cached_result(original_text_for_script, current_text, lang_code or "", _source_path, options_dict, str(win_title or ''), is_full_match=is_full)


                        if not privacy_taint_occurred:
                            log4DEV(f"🚀🚀 skip_list:{skip_list} 🚀🚀🚀819: made_a_change={made_a_change} '{original_text_for_script}' ----> '{current_text}' (Pattern: '{regex_pattern}') Iterative-All-Rules FULL_REPLACE:{full_text_replaced_by_rule}",logger_instance)

                        if 'fullMatchStop' not in skip_list:
                            break

                else:  # used when not full-match 

                    # NO MATCH AT ALL
                    if is_inner_rule and replacement_text:
                        original_text_for_script = current_text
                        new_current_text = f"{current_text} {replacement_text}".strip()

                        if not privacy_taint_occurred:
                            log4DEV(f"INNER_RULE APPEND: '{original_text_for_script}' -> '{new_current_text}'",
                                    logger_instance)

                        current_text = new_current_text
                        made_a_change_in_cycle = True
                        made_a_change += 1


                    # <<< CHANGE 3: We need to explicitly search for a partial match here to get the match_obj
                    # partial_match_obj = re.search(regex_pattern, current_text, flags=flags)
                    partial_match_obj = compiled_regex.search(current_text)

                    if partial_match_obj:
                        original_text_for_script = current_text

                        # new_current_text = compiled_regex.sub(replacement_text, current_text)

                        if options_dict.get('raw_replacement', False):
                            new_current_text = compiled_regex.sub(lambda m: replacement_text, current_text)
                        else:
                            new_current_text = compiled_regex.sub(replacement_text, current_text)



                        if new_current_text != original_text_for_script:

                            # Erstelle das match_data-Dictionary für den partiellen Match
                            match_data = {
                                'original_text': original_text_for_script,
                                'text_after_replacement': new_current_text,
                                'regex_match_obj': partial_match_obj,
                                'rule_options': options_dict,
                                'interface': interface
                            }



                            # exclude_windows check before executing script
                            exclude_windows_list = options_dict.get('exclude_windows', [])
                            if exclude_windows_list and win_title:
                                if any(re.search(p, str(win_title), re.IGNORECASE)
                                       for p in exclude_windows_list):
                                    continue



                            # scripts/py/func/process_text_in_background.py:2659

                            on_match_exec_list = options_dict.get('on_match_exec', [])
                            script_result = run_on_match_exec(on_match_exec_list, match_data, logger_instance)

                            if SEQUENCE_LOCK.execute_only_event.is_set():
                                new_current_text = '20260708_1944 no text after replacement'
                            else:
                                if isinstance(script_result, str):
                                    new_current_text = script_result
                                    # lang_for_tts stays default "de-DE"

                                elif isinstance(script_result, dict):
                                    # Case 2: Dictionary Metadata (translator-Plugin)
                                    new_current_text = script_result.get("text")  # Hole den Text aus dem Dictionary
                                    lang_for_tts = script_result.get("lang", "de-DE")
                                    if not privacy_taint_occurred and not execute_only:
                                        handle_tts_fallback(new_current_text, lang_for_tts, logger_instance)
                                        # if global_state.LOGGING_ENABLED:



                            made_a_change += 1
                            if not privacy_taint_occurred:
                                log4DEV(
                                    f"834🚀🚀Iterative-All-Rules made_a_change={made_a_change} : '{original_text_for_script}' -> '{new_current_text}' (Pattern: '{regex_pattern}')",logger_instance)

                            current_text = new_current_text
                            made_a_change_in_cycle = True
            except re.error as e:
                logger_instance.error(f"Invalid regex pattern in map: '{regex_pattern}' - {e}. Skipping rule.")

        if full_text_replaced_by_rule:
            made_a_change = True
            # log4DEV(f"made a_change: {made_a_change}",logger_instance)
            # logger_instance.info(f"🚀Iterative-All-Rules: full_text_replaced_by_rule='{full_text_replaced_by_rule}, skip_list='{skip_list}'")
            break

        if not made_a_change_in_cycle:
            break

        if is_inner_rule:
            break

    if not made_a_change:
        # if not privacy_taint_occurred:
        # log4DEV(f"made_a_change={made_a_change} full_text_replaced_by_rule:{full_text_replaced_by_rule} current_text:{current_text}",logger_instance)
        # e.g. "this is a test lands" here. There is also (most likely) no rule about this. So correct.
        # logging.info('sys.exit(1) 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923')
        # sys.exit(1) # 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923 # 2025-1016-1923 Test
        # log4DEV(f"🚀🚀🚀skip_list:{skip_list} made_a_change:{made_a_change} full_text_replaced_by_rule:{full_text_replaced_by_rule} current_text:{current_text}",logger_instance)

        if SEQUENCE_LOCK.execute_only_event.is_set():
            full_text_replaced_by_rule = True

        return made_a_change, full_text_replaced_by_rule, skip_list, privacy_taint_occurred
        # log4DEV(f"🚀🚀🚀skip_list:{skip_list} made_a_change:{made_a_change} full_text_replaced_by_rule:{full_text_replaced_by_rule} current_text:{current_text}",logger_instance)
    # 17:08:56,492 - INFO     - 758: made_a_change=True full_text_replaced_by_rule:False current_text:mit nachnamen Lauffer

    # 1. Calculate the Ratio
    lt_skip_ratio_threshold = settings.LT_SKIP_RATIO_THRESHOLD
    len_previous_text = len(previous_text)
    ratio = len_previous_text / made_a_change if made_a_change > 0 else float('inf')

    # 2. Check against the threshold
    # If the text is short OR the change density is high (low ratio), skip LT.
    if ratio < lt_skip_ratio_threshold and 'LT_SKIP_RATIO_THRESHOLD' not in skip_list:
        log4DEV(
            f"skip_list:{skip_list}",logger_instance)

        # Check if LanguageTool is not already marked for skipping
        if 'LanguageTool' not in skip_list:
            # explain =f'ratio:{ratio} < {lt_skip_ratio_threshold}: If the text is short OR the change density is high (low ratio), skip LT.'
            # log4DEV(f"explain:{explain}",logger_instance)
            # Add LT to the skip list
            skip_list.append('LanguageTool')
            log4DEV("skip_list.append('LanguageTool')",logger_instance)

            # 3. Add the Warning Message
            log4DEV(
                f"LT Skipped (Heuristic): Change density is too high or text too short. "
                f"Length: {len_previous_text}, Changes: {made_a_change}. "
                f"Ratio ({ratio:.2f}) is below threshold ({lt_skip_ratio_threshold})."
            ,logger_instance)


    # if made_a_change > 1:
    #     if 'LanguageTool' not in skip_list:
    #         skip_list.append('LanguageTool')
    if not privacy_taint_occurred:
        log4DEV(f"🚀🚀🚀skip_list:{skip_list} "
                f"regex_pattern={regex_pattern} made_a_change:{made_a_change} "
                f"full_text_replaced_by_rule:{full_text_replaced_by_rule} "
                f"current_text:{current_text}",logger_instance)
    # 17:08:56,492 - INFO     - 758: made_a_change=True full_text_replaced_by_rule:False current_text:mit nachnamen Lauffer

    if SEQUENCE_LOCK.execute_only_event.is_set():
        current_text = '20260708_1945 no text after replacement'
        full_text_replaced_by_rule = current_text

    return current_text, full_text_replaced_by_rule, skip_list, privacy_taint_occurred



# scripts/py/func/process_text_in_background.py:1282
def clear_global_maps(logger):
    """
    Clears all global map dictionaries to release references before a full reload.
    This prevents memory leaks from unreferenced old map functions.
    """
    # logger.info("Starting CLEAR of global Map Registries.")
    # Clearing the dictionaries explicitly breaks the reference to old functions.
    GLOBAL_PUNCTUATION_MAP.clear()
    GLOBAL_FUZZY_MAP_PRE.clear()
    GLOBAL_FUZZY_MAP.clear()

    # logger.info("Global Map Registries successfully cleared.")





