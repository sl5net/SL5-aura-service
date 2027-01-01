
import os
import time
from pathlib import Path

from . import global_state


def run_tick_hooks(logger, tmp_dir: Path, min_interval_sec: float = 5.0) -> None:
    """Execute registered plugin on_tick() hooks safely at most once per interval."""
    if os.getenv("AURA_SELF_TEST_RUNNING") == "1":
        return

    self_test_marker = Path(tmp_dir) / "sl5_aura" / "core_logic_self_test_FILE_is_running"
    if self_test_marker.exists():
        return

    now = time.monotonic()
    with global_state.SEQUENCE_LOCK.lock:
        if now - global_state.LAST_TICK_RUN < min_interval_sec:
            return
        global_state.LAST_TICK_RUN = now
        hooks = list(global_state.TICK_HOOKS.items())

    for modname, hook_fn in hooks:
        try:
            hook_fn()
        except Exception as exc:
            logger.error(f"Error in on_tick() for '{modname}': {exc}")
