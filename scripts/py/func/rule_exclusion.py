# scripts/py/func/rule_exclusion.py
from dataclasses import dataclass, replace
from functools import lru_cache

import fnmatch
import gc
import json
import logging
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Iterable, Optional

from . import global_state


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent
LOG_DIR = PROJECT_ROOT / "log"
LOG_FILE = LOG_DIR / "rule_exclusion.log"
TMP_DIR = Path("C:/tmp") if os.name == "nt" else Path("/tmp")
SHARED_EXCLUSIONS_FILE = TMP_DIR / "sl5_aura" / "active_rule_exclusions.json"
_SHARED_SYNC_STATE = {"mtime_ns": -1}


def _get_logger() -> logging.Logger:
    module_logger = logging.getLogger(__name__)
    if not module_logger.handlers:
        try:
            LOG_DIR.mkdir(parents=True, exist_ok=True)
            handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
            formatter = logging.Formatter(
                "%(asctime)s [%(levelname)s] %(message)s"
            )
            handler.setFormatter(formatter)
            module_logger.addHandler(handler)
            module_logger.setLevel(logging.INFO)
        except OSError:
            pass
    return module_logger


_module_logger = _get_logger()



RESERVED_SKIP_LIST_TOKENS = frozenset({
    "LanguageTool",
    "fullMatchStop",
    "LT_SKIP_RATIO_THRESHOLD",
})



DEFAULT_WHILE_WINDOW_LAUNCH_GRACE_SECONDS = 60.0
_ALWAYS_EXCLUDE_WHILE_WINDOW_ORIGIN = ("always_exclude_while_window", "", "")


@dataclass(frozen=True)
class ExclusionSpec:
    pattern: str
    is_regex: bool = False
    negated: bool = False
    scope: str = "session"
    expires_at: Optional[float] = None
    event_name: Optional[str] = None
    origin_signature: Optional[tuple[str, str, str]] = None
    window_seen: bool = False


@lru_cache(maxsize=256)
def _compile_regex(pattern: str, ignore_case: bool = False) -> Optional[re.Pattern]:
    flags = re.IGNORECASE if ignore_case else 0
    try:
        return re.compile(pattern, flags)
    except re.error as err:
        _module_logger.warning("Invalid exclusion regex '%s': %s", pattern, err)
        return None


def _matches_window_pattern(window_title: Optional[str], pattern: Optional[str]) -> bool:
    if not window_title or not pattern:
        return False
    compiled = _compile_regex(pattern, ignore_case=True)
    return bool(compiled and compiled.search(str(window_title)))

def _parse_scope_suffix(raw_scope: str, now: float) -> tuple[str, Optional[float], Optional[str]]:
    scope_clean = raw_scope.strip()
    if scope_clean == "session" or not scope_clean:
        return "session", None, None
    if scope_clean == "once":
        return "once", None, None
    if scope_clean.startswith("timeout:"):
        value = scope_clean.split(":", 1)[1].rstrip("sS").strip()
        try:
            seconds = max(0.0, float(value))
            return "timeout", now + seconds, None
        except ValueError:
            _module_logger.warning("Invalid timeout scope '%s'; using session.", raw_scope)
            return "session", None, None

    if scope_clean.startswith("event:"):
        event_name = scope_clean.split(":", 1)[1].strip()
        if event_name:
            return "event", None, event_name
    if scope_clean.startswith("until_window:"):
        win_pattern = scope_clean.split(":", 1)[1].strip()
        if win_pattern:
            return "until_window", None, win_pattern

    if scope_clean.startswith("while_window:"):
        win_pattern = scope_clean.split(":", 1)[1].strip()
        if win_pattern:
            return "while_window", now + DEFAULT_WHILE_WINDOW_LAUNCH_GRACE_SECONDS, win_pattern
        
    _module_logger.warning("Unknown exclusion scope '%s'; using session.", raw_scope)
    return "session", None, None


def _spec_to_dict(spec: ExclusionSpec) -> dict[str, Any]:
    return {
        "pattern": spec.pattern,
        "is_regex": spec.is_regex,
        "negated": spec.negated,
        "scope": spec.scope,
        "expires_at": spec.expires_at,
        "event_name": spec.event_name,
        "origin_signature": list(spec.origin_signature) if spec.origin_signature else None,
        "window_seen": spec.window_seen,
    }


def _spec_from_dict(data: dict[str, Any]) -> Optional[ExclusionSpec]:
    try:
        origin = data.get("origin_signature")
        origin_sig = (str(origin[0]), str(origin[1]), str(origin[2])) if origin and len(origin) == 3 else None
        return ExclusionSpec(
            pattern=str(data["pattern"]),
            is_regex=bool(data.get("is_regex", False)),
            negated=bool(data.get("negated", False)),
            scope=str(data.get("scope", "session")),
            expires_at=float(data["expires_at"]) if data.get("expires_at") is not None else None,
            event_name=str(data["event_name"]) if data.get("event_name") is not None else None,
            origin_signature=origin_sig,
            window_seen=bool(data.get("window_seen", False)),
        )
    except (KeyError, TypeError, ValueError):
        return None


def _write_shared_exclusions(specs: Iterable[ExclusionSpec]) -> None:
    try:
        SHARED_EXCLUSIONS_FILE.parent.mkdir(parents=True, exist_ok=True)
        payload = [_spec_to_dict(s) for s in specs]
        tmp_path = SHARED_EXCLUSIONS_FILE.with_suffix(f".{os.getpid()}.tmp")
        tmp_path.write_text(json.dumps(payload), encoding="utf-8")
        os.replace(tmp_path, SHARED_EXCLUSIONS_FILE)
        _SHARED_SYNC_STATE["mtime_ns"] = SHARED_EXCLUSIONS_FILE.stat().st_mtime_ns
    except OSError as err:
        _module_logger.warning("Failed writing shared exclusions: %s", err)


def _sync_from_shared_file() -> bool:
    if not SHARED_EXCLUSIONS_FILE.exists():
        if _SHARED_SYNC_STATE["mtime_ns"] != -1 and global_state.ACTIVE_RULE_EXCLUSIONS:
            global_state.ACTIVE_RULE_EXCLUSIONS.clear()
            _SHARED_SYNC_STATE["mtime_ns"] = -1
            return True
        return False
    try:
        mtime_ns = SHARED_EXCLUSIONS_FILE.stat().st_mtime_ns
        if mtime_ns == _SHARED_SYNC_STATE["mtime_ns"]:
            return False
        raw_list = json.loads(SHARED_EXCLUSIONS_FILE.read_text(encoding="utf-8"))
        if not isinstance(raw_list, list):
            return False
        loaded = [spec for item in raw_list if isinstance(item, dict) and (spec := _spec_from_dict(item))]
        previous = list(global_state.ACTIVE_RULE_EXCLUSIONS)
        global_state.ACTIVE_RULE_EXCLUSIONS[:] = loaded
        _SHARED_SYNC_STATE["mtime_ns"] = mtime_ns
        return len(loaded) < len(previous) or any(spec not in loaded for spec in previous)
    except (OSError, ValueError, TypeError) as err:
        _module_logger.warning("Failed reading shared exclusions: %s", err)
        return False


def _strip_plugins_segment(pattern: str) -> str:
    """Allow 'plugins/' to be written or omitted in glob patterns.

    extract_hierarchical_key_from_relative_path() always strips the
    leading 'plugins' segment from the target key (same convention as
    process_text_in_background.py's modname.split('.plugins.', 1)),
    so a pattern like '*plugins/game/0ad*' would otherwise never
    match. This removes a 'plugins/' segment sitting at a path
    boundary (start of string, or right after '*', '^', '/').
    Known limitation: a real nested folder literally named 'plugins'
    deeper in the tree would also be stripped here, unlike the
    target-key extraction, which only strips the leading one.
    """
    return re.sub(r'(^|[*^/])plugins/', r'\1', pattern)

def parse_exclusion_entry(
    raw_entry: Any,
    now: Optional[float] = None,
) -> Optional[ExclusionSpec]:
    current_time = time.time() if now is None else now
    scope = "session"
    expires_at: Optional[float] = None
    event_name: Optional[str] = None

    if isinstance(raw_entry, dict):
        raw_pattern = str(raw_entry.get("pattern", "")).strip()
        if "timeout" in raw_entry and raw_entry["timeout"] is not None:
            try:
                seconds = max(0.0, float(raw_entry["timeout"]))
                scope = "timeout"
                expires_at = current_time + seconds
            except (TypeError, ValueError):
                _module_logger.warning("Invalid dict timeout in exclusion: %r", raw_entry)

        elif raw_entry.get("event"):
            scope = "event"
            event_name = str(raw_entry["event"]).strip()
        elif raw_entry.get("until_window"):
            scope = "until_window"
            event_name = str(raw_entry["until_window"]).strip()

        elif raw_entry.get("while_window"):
            scope = "while_window"
            event_name = str(raw_entry["while_window"]).strip()
            expires_at = current_time + DEFAULT_WHILE_WINDOW_LAUNCH_GRACE_SECONDS
            
        elif raw_entry.get("scope"):
            scope, expires_at, event_name = _parse_scope_suffix(
                str(raw_entry["scope"]), current_time
            )
    elif isinstance(raw_entry, str):
        parts = raw_entry.strip().rsplit("@", 1)
        raw_pattern = parts[0].strip()
        if len(parts) == 2:
            scope, expires_at, event_name = _parse_scope_suffix(parts[1], current_time)
    else:
        return None

    if not raw_pattern:
        return None

    negated = raw_pattern.startswith("!")
    if negated:
        raw_pattern = raw_pattern[1:].strip()

    is_regex = raw_pattern.startswith("re:")
    if is_regex:
        raw_pattern = raw_pattern[3:].strip()
    else:
        raw_pattern = _strip_plugins_segment(raw_pattern)

    if not raw_pattern:
        return None

    return ExclusionSpec(
        pattern=raw_pattern,
        is_regex=is_regex,
        negated=negated,
        scope=scope,
        expires_at=expires_at,
        event_name=event_name,
    )


def matches_target(target: str, spec: ExclusionSpec) -> bool:
    if not target:
        return False
    if spec.is_regex:
        compiled = _compile_regex(spec.pattern)
        return bool(compiled and compiled.search(target))
    if any(ch in spec.pattern for ch in ("*", "?", "[")):
        return fnmatch.fnmatchcase(target, spec.pattern)
    return target == spec.pattern or target.startswith(spec.pattern + "/")


def is_target_excluded(
    target: str,
    raw_rules: Iterable[Any],
    active_specs: Iterable[ExclusionSpec] = (),
    now: Optional[float] = None,
) -> bool:
    current_time = time.time() if now is None else now
    parsed_static = (
        spec for raw in (raw_rules or ()) if (spec := parse_exclusion_entry(raw, current_time))
    )
    all_specs = tuple(
        spec
        for spec in (*parsed_static, *(active_specs or ()))
        if spec.expires_at is None or current_time < spec.expires_at
    )
    if not all_specs:
        return False
    excluded = any(not spec.negated and matches_target(target, spec) for spec in all_specs)
    if not excluded:
        return False
    allowed = any(spec.negated and matches_target(target, spec) for spec in all_specs)
    return not allowed


def get_active_runtime_exclusions() -> tuple[ExclusionSpec, ...]:
    with global_state.SEQUENCE_LOCK.lock:
        _sync_from_shared_file()
        return tuple(global_state.ACTIVE_RULE_EXCLUSIONS)


def prune_runtime_exclusions(
    window_title: Optional[str] = None,
    lang_code: Optional[str] = None,
    now: Optional[float] = None,
) -> bool:
    """Remove expired/triggered runtime exclusions.

    while_window specs start with a launch-grace expires_at
    (DEFAULT_WHILE_WINDOW_LAUNCH_GRACE_SECONDS). They are only
    pruned by the generic TTL check while window_seen is False
    is NOT true for while_window specs, since otherwise the grace
    period would silently drop them before the target window was
    ever observed. Once window_seen becomes True, expires_at is
    cleared, and the spec is instead pruned when the window is left.
    """
    current_time = time.time() if now is None else now
    changed = False
    state_updated = False
    triggered_events: set[str] = set()

    with global_state.SEQUENCE_LOCK.lock:
        if _sync_from_shared_file():
            changed = True
        ctx = global_state.EXCLUSION_EVENT_CONTEXT
        if window_title is not None:
            prev_win = ctx.get("window_title")
            if prev_win is not None and prev_win != window_title:
                triggered_events.add("window_change")
            ctx["window_title"] = window_title
        if lang_code is not None:
            prev_lang = ctx.get("lang_code")
            if prev_lang is not None and prev_lang != lang_code:
                triggered_events.add("language_change")
            ctx["lang_code"] = lang_code

        kept: list[ExclusionSpec] = []
        for spec in global_state.ACTIVE_RULE_EXCLUSIONS:

            if (
                spec.expires_at is not None
                and current_time >= spec.expires_at
                # Do not prune a while_window spec via the generic TTL path
                # while it is still waiting for its first window match.
                and not (spec.scope == "while_window" and not spec.window_seen)
            ):
                changed = True
                continue

            if spec.scope == "event" and spec.event_name in triggered_events:
                changed = True
                continue
            if spec.scope == "until_window" and _matches_window_pattern(
                window_title, spec.event_name
            ):
                changed = True
                continue
            if spec.scope == "while_window" and window_title is not None:
                if _matches_window_pattern(window_title, spec.event_name):
                    if not spec.window_seen or spec.expires_at is not None:
                        spec = replace(spec, window_seen=True, expires_at=None)
                        state_updated = True
                elif spec.window_seen:
                    changed = True
                    continue
            kept.append(spec)

        if changed or state_updated:
            global_state.ACTIVE_RULE_EXCLUSIONS[:] = kept
            _write_shared_exclusions(kept)
        if changed:
            _module_logger.info(
                "Pruned expired/event exclusions (events=%s, remaining=%d).",
                sorted(triggered_events),
                len(kept),
            )
    return changed


def sync_always_exclude_while_window(window_title: Optional[str]) -> bool:
    """Auto-activate while_window exclusions declared via a plugin's
    own ALWAYS_EXCLUDE_WHILE_WINDOW attribute (collected into
    global_state.ALWAYS_EXCLUDE_WHILE_WINDOW_RULES by
    load_maps_for_language()), independent of any rule match.

    Unlike activate_rule_exclusions(), this fires on window focus
    alone, so the window is already confirmed: window_seen=True is
    set immediately, with no launch-grace period. Removal on window
    change is handled by the existing while_window branch in
    prune_runtime_exclusions().
    """
    if not window_title:
        return False

    changed = False
    with global_state.SEQUENCE_LOCK.lock:
        _sync_from_shared_file()
        existing_keys = {
            spec.pattern
            for spec in global_state.ACTIVE_RULE_EXCLUSIONS
            if spec.scope == "while_window"
            and spec.origin_signature == _ALWAYS_EXCLUDE_WHILE_WINDOW_ORIGIN
        }
        for hierarchical_key, patterns in global_state.ALWAYS_EXCLUDE_WHILE_WINDOW_RULES.items():
            if hierarchical_key in existing_keys:
                continue
            matched_pattern = next(
                (p for p in patterns if _matches_window_pattern(window_title, p)),
                None,
            )
            if matched_pattern is None:
                continue
            global_state.ACTIVE_RULE_EXCLUSIONS.append(
                ExclusionSpec(
                    pattern=hierarchical_key,
                    is_regex=False,
                    negated=False,
                    scope="while_window",
                    expires_at=None,
                    event_name=matched_pattern,
                    origin_signature=_ALWAYS_EXCLUDE_WHILE_WINDOW_ORIGIN,
                    window_seen=True,
                )
            )
            changed = True
        if changed:
            _write_shared_exclusions(global_state.ACTIVE_RULE_EXCLUSIONS)
            _module_logger.info(
                "Auto-activated ALWAYS_EXCLUDE_WHILE_WINDOW exclusion(s) for window '%s'.",
                window_title,
            )
    return changed


_ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_ORIGIN = ("while_window_always_exclude_rules", "", "")


def sync_always_exclude_rules_while_window(window_title: Optional[str]) -> bool:
    """Auto-activate while_window exclusions declared via a plugin's
    own WHILE_WINDOW_ALWAYS_EXCLUDE_RULES attribute (collected into
    global_state.ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_BY_SOURCE by
    load_maps_for_language()), independent of any rule match.

    Each declared entry uses the same string syntax as exclude_rules
    (optional '!' negation, optional 're:' prefix, '@while_window:'
    scope suffix) and is parsed with parse_exclusion_entry(), so one
    declaration can target an entire subtree via a wildcard (e.g.
    'game/0ad*') — it only needs to appear in one rule file of that
    plugin, not in every file.

    Unlike activate_rule_exclusions(), this fires on window focus
    alone, so the window is already confirmed: window_seen=True is
    set immediately, with no launch-grace period. Removal on window
    change is handled by the existing while_window branch in
    prune_runtime_exclusions(). Fully independent of, and does not
    modify, sync_always_exclude_while_window().
    """
    if not window_title:
        return False

    changed = False
    with global_state.SEQUENCE_LOCK.lock:
        _sync_from_shared_file()
        existing = {
            (spec.pattern, spec.negated, spec.event_name)
            for spec in global_state.ACTIVE_RULE_EXCLUSIONS
            if spec.origin_signature == _ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_ORIGIN
        }
        for _source_key, raw_entries in global_state.ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_BY_SOURCE.items():
            for raw_entry in raw_entries:
                spec = parse_exclusion_entry(raw_entry)
                if spec is None or spec.scope != "while_window":
                    continue
                if not _matches_window_pattern(window_title, spec.event_name):
                    continue
                dedup_key = (spec.pattern, spec.negated, spec.event_name)
                if dedup_key in existing:
                    continue
                global_state.ACTIVE_RULE_EXCLUSIONS.append(
                    replace(
                        spec,
                        window_seen=True,
                        expires_at=None,
                        origin_signature=_ALWAYS_EXCLUDE_RULES_WHILE_WINDOW_ORIGIN,
                    )
                )
                existing.add(dedup_key)
                changed = True
        if changed:
            _write_shared_exclusions(global_state.ACTIVE_RULE_EXCLUSIONS)
            _module_logger.info(
                "Auto-activated WHILE_WINDOW_ALWAYS_EXCLUDE_RULES exclusion(s) for window '%s'.",
                window_title,
            )
    return changed



def extract_hierarchical_key_from_relative_path(relative_path: Path) -> Optional[str]:
    parts = relative_path.parts
    if len(parts) >= 4 and parts[0] == "plugins":
        return "/".join(parts[1:-2])
    return None


def _extract_hierarchical_key_from_modname(modname: str) -> Optional[str]:
    if ".plugins." not in modname:
        return None
    parts = modname.split(".plugins.", 1)[1].split(".")
    if len(parts) >= 3:
        return "/".join(parts[:-2])
    return None


def get_rule_signature(options_dict: dict[str, Any], pattern: str = "") -> tuple[str, str, str]:
    return (
        str(options_dict.get("source_modname", "")),
        str(options_dict.get("source_path", "")),
        str(pattern or ""),
    )


def get_rule_targets(options_dict: dict[str, Any], pattern: str = "") -> tuple[str, ...]:
    source_modname = str(options_dict.get("source_modname", "") or "")
    source_path = str(options_dict.get("source_path", "") or "")
    targets: list[str] = []
    hier_key = _extract_hierarchical_key_from_modname(source_modname)
    if hier_key:
        targets.append(hier_key)
    elif "config.maps." in source_modname:
        targets.append(source_modname.split("config.maps.", 1)[-1].replace(".", "/"))
    if source_path:
        targets.append(source_path)
    if source_modname:
        targets.append(source_modname)
    if pattern:
        targets.append(str(pattern))
    return tuple(dict.fromkeys(t for t in targets if t))


def extract_rule_exclusion_entries(options_dict: dict[str, Any]) -> list[Any]:
    entries: list[Any] = []
    raw_exclude = options_dict.get("exclude_rules")
    if isinstance(raw_exclude, (list, tuple)):
        entries.extend(raw_exclude)

    raw_skip = options_dict.get("skip_list")
    if isinstance(raw_skip, (list, tuple)):
        for item in raw_skip:
            if isinstance(item, dict):
                entries.append(item)
            elif isinstance(item, str):
                cleaned = item.strip()
                if not cleaned or cleaned in RESERVED_SKIP_LIST_TOKENS:
                    continue
                if cleaned.startswith("rule:"):
                    cleaned = cleaned[5:].strip()
                if cleaned:
                    entries.append(cleaned)
    return entries


def is_rule_excluded(
    options_dict: dict[str, Any],
    pattern: str = "",
    raw_rules: Iterable[Any] = (),
    pass_exclusions: Iterable[ExclusionSpec] = (),
    now: Optional[float] = None,
) -> bool:
    current_time = time.time() if now is None else now
    targets = get_rule_targets(options_dict, pattern)
    if not targets:
        return False

    rule_sig = get_rule_signature(options_dict, pattern)
    parsed_static = (
        spec for raw in (raw_rules or ()) if (spec := parse_exclusion_entry(raw, current_time))
    )
    combined = (*parsed_static, *get_active_runtime_exclusions(), *(pass_exclusions or ()))
    valid_specs = tuple(
        spec
        for spec in combined
        if (spec.expires_at is None or current_time < spec.expires_at)
        and not (
            not spec.negated
            and spec.origin_signature is not None
            and spec.origin_signature == rule_sig
        )
    )
    if not valid_specs:
        return False

    excluded = any(
        not spec.negated and matches_target(target, spec)
        for spec in valid_specs
        for target in targets
    )
    if not excluded:
        return False
    allowed = any(
        spec.negated and matches_target(target, spec)
        for spec in valid_specs
        for target in targets
    )
    return not allowed


def evict_excluded_modules(raw_rules: Iterable[Any] = ()) -> int:
    active_specs = get_active_runtime_exclusions()
    if not active_specs and not raw_rules:
        return 0

    evicted = 0
    for modname in list(sys.modules.keys()):
        if not modname.startswith("config.maps."):
            continue
        hier_key = _extract_hierarchical_key_from_modname(modname)
        target = hier_key or modname.split("config.maps.", 1)[-1].replace(".", "/")
        if is_target_excluded(target, raw_rules, active_specs):
            del sys.modules[modname]
            evicted += 1
    if evicted > 0:
        gc.collect()
        _module_logger.info("Evicted %d excluded map module(s) from sys.modules.", evicted)
    return evicted


def activate_rule_exclusions(
    options_dict: dict[str, Any],
    pattern: str = "",
    pass_exclusions: Optional[list[ExclusionSpec]] = None,
    raw_global_rules: Iterable[Any] = (),
    now: Optional[float] = None,
) -> int:
    raw_entries = extract_rule_exclusion_entries(options_dict)
    if not raw_entries:
        return 0

    current_time = time.time() if now is None else now
    rule_sig = get_rule_signature(options_dict, pattern)
    persistent_specs: list[ExclusionSpec] = []

    for raw in raw_entries:
        spec = parse_exclusion_entry(raw, current_time)
        if spec is None:
            continue
        spec_with_origin = replace(spec, origin_signature=rule_sig)
        if spec_with_origin.scope == "once":
            if pass_exclusions is not None and spec_with_origin not in pass_exclusions:
                pass_exclusions.append(spec_with_origin)
        else:
            persistent_specs.append(spec_with_origin)

    if not persistent_specs:
        return 0


    def _same_rule_key(a: ExclusionSpec, b: ExclusionSpec) -> bool:
        return (
            a.pattern == b.pattern
            and a.is_regex == b.is_regex
            and a.negated == b.negated
            and a.scope == b.scope
            and a.event_name == b.event_name
            and a.origin_signature == b.origin_signature
        )

    added = 0
    modified = False
    with global_state.SEQUENCE_LOCK.lock:
        _sync_from_shared_file()
        for spec in persistent_specs:
            existing_idx = next(
                (i for i, cur in enumerate(global_state.ACTIVE_RULE_EXCLUSIONS) if _same_rule_key(cur, spec)),
                None,
            )
            if existing_idx is None:
                global_state.ACTIVE_RULE_EXCLUSIONS.append(spec)
                added += 1
                modified = True
            else:
                global_state.ACTIVE_RULE_EXCLUSIONS[existing_idx] = spec
                modified = True
        if modified:
            _write_shared_exclusions(global_state.ACTIVE_RULE_EXCLUSIONS)

    if added > 0:
        _module_logger.info("Activated %d runtime exclusion(s) from rule %s.", added, rule_sig)
        evict_excluded_modules(raw_global_rules)
    return added
