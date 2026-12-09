# scripts/search_rules/func/common/create_blueprint_rule.py
"""Create or append a blueprint FUZZY_MAP_pre rule under config/maps/_privat."""

import logging
import re
import sys
from pathlib import Path
from typing import Tuple

from scripts.py.func.get_project_root import get_aura_project_root


def setup_logger(project_root: Path) -> logging.Logger:
    """Configure file logger at PROJECT_ROOT/log/create_blueprint_rule.log."""
    log_path = project_root / "log" / "create_blueprint_rule.log"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("create_blueprint_rule")
    if not logger.handlers:
        handler = logging.FileHandler(log_path, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        )
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


# def extract_app_name(window_title: str) -> str:
#     """Extract the trailing application name from a window title."""
#     cleaned = " ".join(window_title.split())
#     if not cleaned:
#         return ""
#     for sep in (" — ", " - "):
#         if sep in cleaned:
#             candidate = cleaned.rsplit(sep, 1)[-1].strip()
#             if candidate:
#                 return candidate
#     return cleaned


def slugify_app_name(app_name: str) -> str:
    """Convert an application name into a safe Python package directory slug."""
    slug = re.sub(r"[^a-z0-9]+", "_", app_name.lower()).strip("_")
    if not slug:
        return "global"
    return f"app_{slug}" if slug[0].isdigit() else slug


def sanitize_lang_code(lang_code: str) -> str:
    """Validate language folder code (e.g. de-DE) with de-DE fallback."""
    cleaned = lang_code.strip()
    if re.fullmatch(r"[a-z]{2}-[A-Z]{2}", cleaned):
        return cleaned
    return "de-DE"

def normalize_window_title(raw_title: str) -> str:
    if raw_title is None:
        return ""
    cleaned = " ".join(str(raw_title).split())
    return cleaned

def build_blueprint_header(app_name: str, full_title: str) -> str:
    """Build initial FUZZY_MAP_pre.py module content with _common_meta.

    Use the full window title (escaped) in 'only_in_windows' so the exact title
    is available for disambiguation and pattern matching.
    """
    
    escaped_full = repr(re.escape(full_title)) if full_title else ""
    win_entry = f"    'only_in_windows': [{escaped_full}],\n" if escaped_full else ""
    title_note = f"# Detected window: {full_title}\n" if full_title else ""
    return (
        "import re  # noqa: F401\n\n"
        f"{title_note}"
        "_common_meta = {\n"
        "    'command_flags': re.IGNORECASE,\n"
        f"{win_entry}"
        "    'skip_list': ['LanguageTool'],\n"
        "}\n\n"
        "FUZZY_MAP_pre = [\n"
        "]\n"
    )

import re

def _to_multiline_literal(s: str, use_double_quotes: bool = False) -> str:
    """
    Convert string s into a triple-quoted literal that can be pasted into Python source.
    Each original line is encoded via repr() (without the surrounding quotes) to preserve escapes,
    and joined with real newlines inside the triple quotes.
    """
    quote = '"""' if use_double_quotes else "'''"
    # splitlines preserves lines without adding an extra trailing empty line
    parts = [repr(line)[1:-1] for line in s.splitlines()]
    # if original string ended with a trailing newline, keep that by adding an empty final part
    if s.endswith('\n'):
        parts.append('')
    return quote + "\n".join(parts) + quote

def build_rule_block(query: str) -> str:
    """Build a safe blueprint rule block with # EXAMPLE header and dict copy.
    Use triple-quoted literal for the replacement field.
    """
    clean_query = " ".join(query.split()) or "example"
    original = query or "example"
    # use_triple = "\n" in original
    # if use_triple:
    label_lit = _to_multiline_literal(original, use_double_quotes=False)
    # else:
        # safe single-line repr
        # label_lit = repr(clean_query)
    pattern_lit = repr(f"^{re.escape(clean_query)}$")
    return (
        f"    # EXAMPLE: {clean_query}\n"
        f"    ({label_lit}, {pattern_lit}, 100, {{**_common_meta}}),  "
        "# TODO: edit replacement\n"
    )

def build_rule_block_version20261209_1302(query: str) -> str:
    """Build a safe blueprint rule block with # EXAMPLE header and dict copy."""
    clean_query = " ".join(query.split()) or "example"
    label_lit = repr(clean_query)
    pattern_lit = repr(f"^{re.escape(clean_query)}$")
    return (
        f"    # EXAMPLE: {clean_query}\n"
        f"    ({label_lit}, {pattern_lit}, 100, {{**_common_meta}}),  "
        "# TODO: edit replacement\n"
    )


def insert_rule_into_content(content: str, rule_block: str) -> Tuple[str, int]:
    """Insert rule_block before the closing bracket of FUZZY_MAP_pre."""
    map_idx = content.find("FUZZY_MAP_pre")
    close_idx = content.rfind("]", max(map_idx, 0))
    if close_idx == -1:
        raise ValueError("Closing bracket for FUZZY_MAP_pre not found.")
    prefix = content[:close_idx]
    if prefix and not prefix.endswith("\n"):
        prefix += "\n"
    tuple_line = prefix.count("\n") + 2
    updated = f"{prefix}{rule_block}{content[close_idx:]}"
    return updated, tuple_line


def ensure_package_inits(base_dir: Path, leaf_dir: Path) -> None:
    """Create leaf_dir and ensure __init__.py exists in every package level."""
    leaf_dir.mkdir(parents=True, exist_ok=True)
    current = leaf_dir
    while True:
        init_file = current / "__init__.py"
        if not init_file.exists():
            init_file.write_text("", encoding="utf-8")
        if current == base_dir or current == current.parent:
            break
        current = current.parent

def extract_title_parts(window_title: str) -> tuple[str, str]:
    """Return (title_prefix, app_name) where title_prefix is the left part before the separator."""
    cleaned = " ".join(window_title.split())
    if not cleaned:
        return "", ""
    for sep in (" — ", " - "):
        if sep in cleaned:
            left, right = cleaned.rsplit(sep, 1)
            return left.strip(), right.strip()
    return cleaned, ""

def slugify_folder(name: str, maxlen: int = 100) -> str:
    # base = re.sub(r"\.[a-zA-Z0-9]+$", "", name)
    # slug = re.sub(r"[^a-z0-9]+", "_", base.lower()).strip("_")
    slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return slug or "untitled"

def create_or_append_blueprint_rule(
    project_root: Path,
    query: str,
    lang_code: str,
    window_title: str,
    logger: logging.Logger,
) -> Tuple[Path, int]:
    """Ensure package/file exists, append blueprint rule, and return path/line."""
    
    # app_name = extract_app_name(window_title)
    # app_slug = slugify_app_name(app_name)

    title_prefix, app_name = extract_title_parts(window_title)
    app_slug = slugify_app_name(app_name)
    title_slug = slugify_folder(title_prefix)
    
    
    
    safe_lang = sanitize_lang_code(lang_code)

    private_root = project_root / "config" / "maps" / "_privat"
    # target_dir = private_root / "quick_rules" / app_slug / safe_lang

    target_dir = private_root / "quick_rules" / app_slug / title_slug / safe_lang
    
    ensure_package_inits(private_root, target_dir)

    target_file = target_dir / "FUZZY_MAP_pre.py"
    if target_file.exists():
        content = target_file.read_text(encoding="utf-8")
    else:
        full_title = normalize_window_title(window_title)
        content = build_blueprint_header(app_name, full_title)
        # content = build_blueprint_header(app_name, " ".join(window_title.split()))

    updated_content, rule_line = insert_rule_into_content(
        content, build_rule_block(query)
    )
    target_file.write_text(updated_content, encoding="utf-8")
    logger.info("Created blueprint rule at %s:%d", target_file, rule_line)
    return target_file, rule_line


def main(argv: list[str]) -> int:
    """CLI entrypoint: <query> <lang_code> <active_window_title>."""
    project_root = get_aura_project_root()
    logger = setup_logger(project_root)
    query = argv[1] if len(argv) > 1 else ""
    lang_code = argv[2] if len(argv) > 2 else "de-DE"
    window_title = argv[3] if len(argv) > 3 else ""
    try:
        target_file, rule_line = create_or_append_blueprint_rule(
            project_root, query, lang_code, window_title, logger
        )
    except (OSError, ValueError) as exc:
        logger.error("Failed to create blueprint rule: %s", exc)
        return 1
    print(f"{target_file}\t{rule_line}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

