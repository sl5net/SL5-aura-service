
"""Emit top context-matching only_in_windows rules for fzf."""
import logging
import os
import sys
from pathlib import Path

from scripts.py.func.get_current_language import get_current_language
from scripts.search_rules.filter_maps_by_reality import (
    SL5NET_AURA_PROJECT_ROOT,
    get_active_window_title,
    is_window_title_skippable,
    read_cache,
)

LOG_FILE = SL5NET_AURA_PROJECT_ROOT / "log" / f"{Path(__file__).stem}.log"
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler(LOG_FILE, encoding="utf-8")],
)
logger = logging.getLogger(__name__)
RECENT_FILE = (
    SL5NET_AURA_PROJECT_ROOT
    / "data"
    / "_search_rules_state"
    / ".search_rules_recent_rules"
)


def load_recent_ranks(recent_file: Path) -> dict[str, int]:
    """Return recency index per 'file:line' key (higher means newer)."""
    if not recent_file.exists():
        return {}
    try:
        lines = recent_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError as exc:
        logger.warning("Failed to read recent rules: %s", exc)
        return {}
    return {line.strip(): idx for idx, line in enumerate(lines) if line.strip()}


def is_in_scope(file_path: str, scope_dir: str) -> bool:
    """Check whether file_path resides inside scope_dir."""
    if not scope_dir:
        return True
    try:
        real_file = os.path.realpath(file_path)
        real_scope = os.path.realpath(scope_dir)
        return os.path.commonpath([real_file, real_scope]) == real_scope
    except ValueError:
        return False


def format_short_path(file_path: str, project_root: Path) -> str:
    """Mirror run_rule.sh icon substitutions for display."""
    norm_root = str(project_root).replace("\\", "/")
    short = file_path.replace("\\", "/").replace(norm_root, "⬟")
    for src, dst in (
        ("config/maps/", "🗺️"),
        ("plugins/", "🧩"),
        ("FUZZY_MAP_pre.py", "⚙️"),
        ("FUZZY_MAP.py", "📄"),
        ("PUNCTUATION_MAP.py", "※"),
    ):
        short = short.replace(src, dst)
    return short


def read_display_content(file_path: str, line_num: int, fallback: str) -> str:
    """Prefer nearby # EXAMPLE: comment, else source line or match phrase."""
    try:
        lines = Path(file_path).read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return fallback
    start = min(line_num - 1, len(lines) - 1)
    for idx in range(start, max(-1, start - 6), -1):
        text = lines[idx].strip()
        if "# EXAMPLE:" in text:
            return text
    if 0 <= start < len(lines) and lines[start].strip():
        return lines[start].strip()
    return fallback


def collect_top_rules(
    cache_data: dict,
    active_title: str,
    scope_dir: str,
    recent_ranks: dict[str, int],
    limit: int,
) -> list[tuple[str, int, str]]:
    """Collect and rank matching only_in_windows rules."""
    matches = []
    seen = set()
    for file_path, file_info in cache_data.get("files", {}).items():
        if not is_in_scope(file_path, scope_dir):
            continue
        rules = file_info if isinstance(file_info, list) else file_info.get("rules", [])
        for rule in rules:
            opts = rule.get("options", {})
            only_in = opts.get("only_in_windows", [])
            if not only_in:
                continue
            exclude = opts.get("exclude_windows", [])
            if is_window_title_skippable(
                active_title, only_in_list=only_in, exclude_list=exclude
            ):
                continue
            line_num = int(rule.get("line", 1) or 1)
            key = f"{file_path}:{line_num}"
            if key in seen:
                continue
            seen.add(key)
            matches.append((file_path, line_num, rule.get("match_phrase", "")))
    matches.sort(key=lambda item: -recent_ranks.get(f"{item[0]}:{item[1]}", -1))
    return matches[:limit]


def main() -> int:
    scope_dir = sys.argv[1] if len(sys.argv) > 1 else ""
    lang_code = (
        sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else get_current_language()
    )
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    active_title = get_active_window_title().strip()
    if not active_title:
        return 0
    cache_data = read_cache(lang_code)
    if not cache_data:
        return 0
    recent_ranks = load_recent_ranks(RECENT_FILE)
    for file_path, line_num, phrase in collect_top_rules(
        cache_data, active_title, scope_dir, recent_ranks, limit
    ):
        short_path = format_short_path(file_path, SL5NET_AURA_PROJECT_ROOT)
        content = read_display_content(file_path, line_num, phrase).replace("\t", " ")
        print(f"⭐[APP] {short_path}:{line_num} | {content}\t{file_path}\t{line_num}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
