
from datetime import datetime
from pathlib import Path
from typing import Any

from scripts.py.func.audio_manager import speak_inclusive_fallback

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_locale_messages import (
    load_locale_messages,
)


def execute(match_data: dict[str, Any]) -> str:
    """Announce current local time using de-DE messages."""
    msgs = load_locale_messages(Path(__file__).resolve().parent.parent)
    tpl = str(msgs.get("time_now", "Time: {time}"))
    msg = tpl.format(time=datetime.now().strftime("%H:%M"))
    speak_inclusive_fallback(msg, "de-DE")
    return msg
