
import uuid
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_alarms import load_alarms
from config.maps.plugins.standard_actions.alarm_clock.helpers.parse_alarm_time import parse_alarm_time
from config.maps.plugins.standard_actions.alarm_clock.helpers.save_alarms import save_alarms


def execute(match_data: dict[str, Any]) -> str:
    """Parse and persist a new alarm in data/."""
    raw_text = str(match_data.get("original_text", ""))
    parsed = parse_alarm_time(raw_text)
    if parsed is None:
        msg = "Could not understand the alarm time."
        speak_inclusive_fallback(msg, "en-US")
        return msg

    trigger_ts, label = parsed
    entry = {
        "id": uuid.uuid4().hex[:8],
        "trigger_ts": trigger_ts,
        "label": label,
        "lang": "en-US",
        "fired": False,
    }
    with global_state.SEQUENCE_LOCK.lock:
        alarms = load_alarms()
        alarms.append(entry)
        save_alarms(alarms)

    msg = f"Alarm set for {label}."
    speak_inclusive_fallback(msg, "en-US")
    return msg
