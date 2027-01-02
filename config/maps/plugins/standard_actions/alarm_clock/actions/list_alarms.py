
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_alarms import load_alarms


def execute(match_data: dict[str, Any]) -> str:
    """Announce all active alarms."""
    with global_state.SEQUENCE_LOCK.lock:
        active = [a for a in load_alarms() if not a.get("fired")]

    if not active:
        msg = "No active alarms."
    else:
        labels = ", ".join(str(a.get("label", "?")) for a in active)
        msg = f"Active alarms: {labels}."

    speak_inclusive_fallback(msg, "en-US")
    return msg
