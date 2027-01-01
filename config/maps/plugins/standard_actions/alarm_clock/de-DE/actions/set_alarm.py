
import uuid
from pathlib import Path
from typing import Any

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback

from ...helpers.load_alarms import load_alarms
from ...helpers.load_locale_messages import load_locale_messages
from ...helpers.parse_alarm_time import parse_alarm_time
from ...helpers.save_alarms import save_alarms


def execute(match_data: dict[str, Any]) -> str:
    """Parse and persist a de-DE alarm in data/."""
    msgs = load_locale_messages(Path(__file__).resolve().parent.parent)
    raw_text = str(match_data.get("original_text", ""))
    parsed = parse_alarm_time(raw_text, unit_prefixes=msgs.get("unit_prefixes"))
    if parsed is None:
        msg = str(msgs.get("invalid_time", "Invalid alarm time."))
        speak_inclusive_fallback(msg, "de-DE")
        return msg

    trigger_ts, label = parsed
    entry = {
        "id": uuid.uuid4().hex[:8],
        "trigger_ts": trigger_ts,
        "label": label,
        "lang": "de-DE",
        "fired": False,
    }
    with global_state.SEQUENCE_LOCK.lock:
        alarms = load_alarms()
        alarms.append(entry)
        save_alarms(alarms)

    msg = str(msgs.get("alarm_set", "Alarm set: {label}")).format(label=label)
    speak_inclusive_fallback(msg, "de-DE")
    return msg
