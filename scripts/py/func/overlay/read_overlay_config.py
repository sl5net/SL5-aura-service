
from typing import Any, Dict


def read_overlay_config(settings_obj: Any) -> Dict[str, Any]:
    """Read current overlay and wake-word settings."""
    wake_word_enabled = bool(getattr(settings_obj, "ENABLE_WAKE_WORD", False))
    wake_word_text = (
        str(getattr(settings_obj, "RECORDING_OVERLAY_WAKE_WORD_TEXT", "Teleskop"))
        if wake_word_enabled
        else ""
    )
    return {
        "enabled": bool(getattr(settings_obj, "RECORDING_OVERLAY_ENABLED", False)),
        "idle_mode": str(
            getattr(settings_obj, "RECORDING_OVERLAY_IDLE_MODE", "hidden")
        ),
        "topmost": bool(getattr(settings_obj, "RECORDING_OVERLAY_TOPMOST", True)),
        "wake_word_text": wake_word_text,
        "wake_word_hint": str(
            getattr(settings_obj, "RECORDING_OVERLAY_WAKE_WORD_HINT", "active")
        ),
    }
