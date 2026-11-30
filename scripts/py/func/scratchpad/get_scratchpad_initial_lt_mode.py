
from typing import Any

VALID_INITIAL_LT_MODES = frozenset({"sync", "async", "skip"})


def get_scratchpad_initial_lt_mode(settings_obj: Any) -> str:
    """Return normalized initial LanguageTool mode for Scratchpad."""
    raw_mode = getattr(settings_obj, "SCRATCHPAD_INITIAL_LT_MODE", "sync")
    normalized = str(raw_mode).strip().lower()
    if normalized in VALID_INITIAL_LT_MODES:
        return normalized
    return "async"
