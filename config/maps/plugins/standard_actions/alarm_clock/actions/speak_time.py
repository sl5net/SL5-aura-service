
from datetime import datetime
from typing import Any

from scripts.py.func.audio_manager import speak_inclusive_fallback


def execute(match_data: dict[str, Any]) -> str:
    """Announce the current local time via TTS."""
    time_str = datetime.now().strftime("%H:%M")
    msg = f"It is {time_str}."
    speak_inclusive_fallback(msg, "en-US")
    return msg
