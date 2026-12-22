
"""Filter rg rule-stream lines by active caller window constraints."""
import ast
import json
import logging
import os
import re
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
RG_LINE_RE = re.compile(r"^((?:[A-Za-z]:)?[^:]+):(\d+):")


def load_merged_cache(lang_code: str, include_all_langs: bool) -> dict:
    """Load cache files for the active language or all cached languages."""
    merged_files: dict = {}
    primary = read_cache(lang_code)
    if primary and "files" in primary:
        merged_files.update(primary["files"])
    if not include_all_langs:
        return merged_files
    cache_dir = SL5NET_AURA_PROJECT_ROOT / "data" / "_privat_no_zip" / "cache" / "maps"
    if not cache_dir.exists():
        return merged_files
    for cache_path in cache_dir.glob("active_maps_cache_*.json"):
        try:
            data = json.loads(cache_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            logger.warning("Failed reading cache %s: %s", cache_path, exc)
            continue
        for file_path, file_info in data.get("files", {}).items():
            merged_files.setdefault(file_path, file_info)
    return merged_files


def extract_rule_spans(file_path: str) -> list[tuple[int, int, int]]:
    """Return (top_comment_line, tuple_start_line, tuple_end_line) spans."""
    try:
        source = Path(file_path).read_text(encoding="utf-8", errors="ignore")
        tree = ast.parse(source)
    except (OSError, SyntaxError) as exc:
        logger.warning("AST parse fallback for %s: %s", file_path, exc)
        return []
    lines = source.splitlines()
    raw_spans = []
    for node in ast.walk(tree):
        if isinstance(node, ast.List):
            for elt in node.elts:
                if isinstance(elt, ast.Tuple) and len(elt.elts) >= 3:
                    end_ln = getattr(elt, "end_lineno", elt.lineno) or elt.lineno
                    raw_spans.append((elt.lineno, end_ln))
    raw_spans.sort()
    expanded = []
    prev_end = 0
    for start_ln, end_ln in raw_spans:
        top_ln = start_ln
        idx = start_ln - 2
        while idx >= 0 and (idx + 1) > prev_end:
            if lines[idx].strip().startswith("#"):
                top_ln = idx + 1
                idx -= 1
            else:
                break
        expanded.append((top_ln, start_ln, end_ln))
        prev_end = end_ln
    return expanded


def find_blocked_lines(
    file_path: str, skipped_lines: list[int]
) -> set[int]:
    """Map skipped rule lines to full tuple and attached comment line numbers."""
    spans = extract_rule_spans(file_path)
    blocked: set[int] = set()
    for rule_line in skipped_lines:
        matched = False
        for top_ln, start_ln, end_ln in spans:
            if start_ln <= rule_line <= end_ln:
                blocked.update(range(top_ln, end_ln + 1))
                matched = True
                break
        if not matched:
            blocked.add(rule_line)
    return blocked


def build_window_blocklist(
    files_map: dict, active_title: str
) -> tuple[set[str], dict[str, set[int]]]:
    """Build sets of fully blocked files and per-file blocked line numbers."""
    blocked_files: set[str] = set()
    blocked_lines: dict[str, set[int]] = {}
    for file_path, file_info in files_map.items():
        rules = file_info if isinstance(file_info, list) else file_info.get("rules", [])
        if not rules:
            continue
        has_constraints = any(
            r.get("options", {}).get("only_in_windows")
            or r.get("options", {}).get("exclude_windows")
            for r in rules
        )
        if not has_constraints:
            continue
        allowed_count = 0
        skipped_lines: list[int] = []
        for rule in rules:
            opts = rule.get("options", {})
            only_in = opts.get("only_in_windows", [])
            exclude = opts.get("exclude_windows", [])
            if is_window_title_skippable(
                active_title, only_in_list=only_in, exclude_list=exclude
            ):
                skipped_lines.append(int(rule.get("line", 1) or 1))
            else:
                allowed_count += 1
        if not skipped_lines:
            continue
        norm_path = os.path.realpath(file_path)
        if allowed_count == 0:
            blocked_files.add(norm_path)
        else:
            blocked_lines[norm_path] = find_blocked_lines(file_path, skipped_lines)
    return blocked_files, blocked_lines



def has_executable_rules(file_path: str) -> bool:
    """Return False for comment-only or empty Python map files."""
    if not file_path.endswith(".py"):
        return True
    try:
        source = Path(file_path).read_text(encoding="utf-8", errors="ignore")
        tree = ast.parse(source)
    except (OSError, SyntaxError):
        return True
    nodes = list(ast.walk(tree))
    if any(isinstance(n, ast.List) and len(n.elts) > 0 for n in nodes):
        return True
    if "PUNCTUATION" in Path(file_path).name and any(
        isinstance(n, ast.Dict) and len(n.keys) > 0 for n in nodes
    ):
        return True
    return any(isinstance(n, (ast.ListComp, ast.DictComp, ast.FunctionDef)) for n in nodes)


def main() -> int:
    lang_code = (
        sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else get_current_language()
    )
    lang_filter_flag = sys.argv[2] if len(sys.argv) > 2 else "0"
    active_title = get_active_window_title().strip()
    files_map = load_merged_cache(lang_code, include_all_langs=(lang_filter_flag != "1"))
    cached_paths = {os.path.realpath(p) for p in files_map}
    blocked_files, blocked_lines = (
        build_window_blocklist(files_map, active_title) if files_map else (set(), {})
    )
    norm_cache: dict[str, str] = {}

    for raw_line in sys.stdin:
        if "# EXAMPLE:" not in raw_line:
            continue
        match = RG_LINE_RE.match(raw_line)
        if match:
            raw_path, line_str = match.group(1), match.group(2)
            norm_path = norm_cache.get(raw_path)
            if norm_path is None:
                norm_path = os.path.realpath(raw_path)
                norm_cache[raw_path] = norm_path
            if norm_path in blocked_files:
                continue
            if norm_path not in cached_paths:
                if has_executable_rules(raw_path):
                    cached_paths.add(norm_path)
                else:
                    blocked_files.add(norm_path)
                    continue
            if norm_path in blocked_lines and int(line_str) in blocked_lines[norm_path]:
                continue
        sys.stdout.write(raw_line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
