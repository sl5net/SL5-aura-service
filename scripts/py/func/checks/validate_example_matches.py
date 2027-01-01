
import re
import importlib.util
from pathlib import Path

from scripts.py.func.get_project_root import get_aura_project_root

EXAMPLE_PREFIX = "# EXAMPLE:"


def _load_repair_function(logger):
    project_root = get_aura_project_root()
    tagger_path = Path(project_root) / "tools" / "map_tagger.py"
    if not tagger_path.is_file():
        logger.debug(f"map_tagger.py not found at {tagger_path}, skipping example repair")
        return None, None
    try:
        spec = importlib.util.spec_from_file_location("map_tagger_for_health_check", tagger_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return (
            getattr(module, "validate_and_cleanup_example", None),
            getattr(module, "get_smart_suggestion", None),
        )

    except (Exception, SystemExit) as e:
        logger.debug(f"Could not import map_tagger.py ({e}), skipping example repair")
        return None, None


def _extract_command_flags(entry):
    if len(entry) > 3 and isinstance(entry[3], dict):
        return entry[3].get("command_flags", 0)
    return 0


def _iter_example_texts(content):
    lines = content.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith(EXAMPLE_PREFIX):
            continue
        # Only count this EXAMPLE if it actually precedes a rule tuple
        # (skipping blank lines in between). This keeps stray comments
        # above helper variables (e.g. "gitGit = ...") from being
        # counted, which previously shifted the positional pairing
        # with active_entries in check_example_matches().
        next_idx = idx + 1
        while next_idx < len(lines) and not lines[next_idx].strip():
            next_idx += 1
        if next_idx >= len(lines) or not lines[next_idx].strip().startswith("("):
            continue
        yield stripped[len(EXAMPLE_PREFIX):].strip()

def check_example_matches(file_path, content, map_entries, logger):
    examples = list(_iter_example_texts(content))
    active_entries = [e for e in map_entries if isinstance(e, (tuple, list)) and len(e) >= 2]

    if len(examples) > len(active_entries):
        for orphan_text in examples[len(active_entries):]:
            logger.warning(
                f"Orphaned EXAMPLE in {file_path.name}: '{orphan_text}' has no rule after it"
            )

    cleanup_fn = None
    suggest_fn = None
    repair_fn_loaded = False
    new_content = content
    changed = False

    for example_text, entry in zip(examples, active_entries):
        regex_str = str(entry[1])
        command_flags = _extract_command_flags(entry)

        try:
            matched = bool(re.search(regex_str, example_text, flags=command_flags))
        except re.error as e:
            logger.warning(f"Invalid regex in {file_path.name} for EXAMPLE '{example_text}': {e}")
            continue

        if matched:
            continue

        logger.warning(
            f"EXAMPLE mismatch 🔴 in {file_path.name}: 🔴'{example_text}'🔴 does not match rule "
            f"{entry[0]!r} pattern {regex_str!r}"
        )

        if not repair_fn_loaded:
            cleanup_fn, suggest_fn = _load_repair_function(logger)
            repair_fn_loaded = True

        suggested = None
        if cleanup_fn:
            candidate = str(cleanup_fn(example_text, regex_str, str(file_path)) or "").strip()
            if (
                candidate
                and candidate != example_text
                and re.search(regex_str, candidate, flags=command_flags)
            ):
                suggested = candidate

        if not suggested and suggest_fn:
            candidate = str(suggest_fn(regex_str) or "").strip()
            if (
                candidate
                and candidate != example_text
                and re.search(regex_str, candidate, flags=command_flags)
            ):
                suggested = candidate

        if suggested:   
            old_line = f"{EXAMPLE_PREFIX} {example_text}"
            new_line = f"{EXAMPLE_PREFIX} {suggested}"
            if old_line in new_content:
                new_content = new_content.replace(old_line, new_line, 1)
                changed = True
                logger.info(f"Repaired EXAMPLE in {file_path.name}: '{example_text}' -> '{suggested}'")
                continue

        logger.warning(
            f"No automatic fix found for EXAMPLE '{example_text}' in {file_path.name}. "
            f"Run tools/map_tagger.py manually to repair it."
        )

    return new_content, changed
