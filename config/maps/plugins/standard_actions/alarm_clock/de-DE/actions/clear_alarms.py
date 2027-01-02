
from pathlib import Path
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_locale_messages import load_locale_messages
from config.maps.plugins.standard_actions.alarm_clock.helpers.save_alarms import save_alarms


def execute(match_data: dict[str, Any]) -> str:
    """Clear all active alarms for de-DE."""
    msgs = load_locale_messages(Path(__file__).resolve().parent.parent)
    with global_state.SEQUENCE_LOCK.lock:
        save_alarms([])
    msg = str(msgs.get("alarms_cleared", "Alarms cleared."))
    speak_inclusive_fallback(msg, "de-DE")
    return msg
