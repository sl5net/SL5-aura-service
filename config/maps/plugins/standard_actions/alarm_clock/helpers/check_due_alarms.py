
import time

from scripts.py.func import global_state
from scripts.py.func.audio_manager import speak_inclusive_fallback


from config.maps.plugins.standard_actions.alarm_clock.helpers.load_alarms import (
    load_alarms,
)
from config.maps.plugins.standard_actions.alarm_clock.helpers.save_alarms import (
    save_alarms,
)

def check_due_alarms() -> None:
    """Trigger spoken alerts for any due unfired alarms."""
    now_ts = time.time()
    due_alerts: list[tuple[str, str]] = []

    with global_state.SEQUENCE_LOCK.lock:
        alarms = load_alarms()
        changed = False
        for alarm in alarms:
            if not alarm.get("fired") and float(alarm.get("trigger_ts", 0)) <= now_ts:
                alarm["fired"] = True
                changed = True
                label = str(alarm.get("label", ""))
                lang = str(alarm.get("lang", "en-US"))
                due_alerts.append((label, lang))
        if changed:
            remaining = [a for a in alarms if not a.get("fired")]
            save_alarms(remaining)

    for label, lang in due_alerts:
        msg = f"Alarm: {label}" if label else "Alarm!"
        speak_inclusive_fallback(msg, lang)
