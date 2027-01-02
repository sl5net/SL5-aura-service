
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.save_alarms import save_alarms


def execute(match_data: dict[str, Any]) -> str:
    """Clear all active alarms."""
    with global_state.SEQUENCE_LOCK.lock:
        save_alarms([])
    msg = "All alarms cleared."
    speak_inclusive_fallback(msg, "en-US")
    return msg
