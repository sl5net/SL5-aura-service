
import os
import tempfile
import time
from pathlib import Path
from typing import Any

from . import global_state
from .config.dynamic_settings import settings


def should_skip_idle_rule(options_dict: dict[str, Any] | None) -> bool:
    """Return True if an idle-only rule must be skipped right now."""
    if not options_dict or not options_dict.get("only_when_idle"):
        return False

    if os.getenv("AURA_SELF_TEST_RUNNING") == "1":
        return True

    self_test_marker = (
        Path(tempfile.gettempdir()) / "sl5_aura" / "core_logic_self_test_FILE_is_running"
    )
    if self_test_marker.exists():
        return True

    mode = str(getattr(settings, "ALARM_PREFIX_MODE", "auto")).lower()
    if mode == "always":
        return True
    if mode == "never":
        return False

    timeout_sec = float(getattr(settings, "ALARM_IDLE_TIMEOUT_SEC", 120))
    with global_state.SEQUENCE_LOCK.lock:
        last_ts = global_state.LAST_DICTATION_TS

    if last_ts <= 0.0:
        return False
    return (time.time() - last_ts) < timeout_sec
