
from pathlib import Path
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_alarms import load_alarms
from config.maps.plugins.standard_actions.alarm_clock.helpers.load_locale_messages import load_locale_messages


def execute(match_data: dict[str, Any]) -> str:
    """Announce active de-DE alarms."""
    msgs = load_locale_messages(Path(__file__).resolve().parent.parent)
    with global_state.SEQUENCE_LOCK.lock:
        active = [a for a in load_alarms() if not a.get("fired")]

    if not active:
        msg = str(msgs.get("no_alarms", "No active alarms."))
    else:
        labels = ", ".join(str(a.get("label", "?")) for a in active)
        msg = str(msgs.get("active_alarms", "Alarms: {labels}")).format(labels=labels)

    speak_inclusive_fallback(msg, "de-DE")
    return msg
