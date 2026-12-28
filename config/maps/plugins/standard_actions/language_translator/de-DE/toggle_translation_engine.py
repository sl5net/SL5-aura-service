
import logging
import os
import subprocess
from pathlib import Path

from scripts.py.func.config.dynamic_settings import settings

if settings.TRINO_ENABLED:
    from scripts.py.func.db.trino_client import (
        get_feature_state,
        set_feature_state,
    )

logger = logging.getLogger(__name__)

VALID_ENGINES = ("trans", "argos")
ENGINE_STATE_FILE = Path(__file__).parent / "translation_engine.state"


def speak(text: str) -> None:
    """Outputs short spoken feedback via espeak."""
    try:
        subprocess.run(["espeak", text], check=True)
    except Exception as exc:
        logger.warning("TTS feedback skipped: %s", exc)


def get_current_engine(interface: str) -> str:
    """Reads the active translation engine from Trino or local state."""
    default_engine = getattr(settings, "TRANSLATION_ENGINE", "trans")
    if settings.TRINO_ENABLED:
        try:
            state = get_feature_state(
                interface=interface,
                feature="translation_engine",
            )
            if state in VALID_ENGINES:
                return state
        except Exception as exc:
            logger.warning("Trino read failed, using file fallback: %s", exc)

    if ENGINE_STATE_FILE.exists():
        file_state = ENGINE_STATE_FILE.read_text(encoding="utf-8").strip().lower()
        if file_state in VALID_ENGINES:
            return file_state

    return default_engine if default_engine in VALID_ENGINES else "trans"


def save_engine_state(interface: str, engine: str) -> None:
    """Persists the active translation engine locally and in Trino."""
    ENGINE_STATE_FILE.write_text(engine, encoding="utf-8")
    if settings.TRINO_ENABLED:
        try:
            set_feature_state(
                interface=interface,
                feature="translation_engine",
                state=engine,
            )
        except Exception as exc:
            logger.warning("Trino write failed, saved locally: %s", exc)


def execute(match_data: dict) -> str:
    """Switches between online (trans) and offline (argos) translation."""
    requested = match_data.get("text_after_replacement", "").strip().lower()
    interface = os.getenv("INTERFACE", "speech")
    current_engine = get_current_engine(interface)

    if requested in VALID_ENGINES:
        new_engine = requested
    else:
        new_engine = "argos" if current_engine == "trans" else "trans"

    save_engine_state(interface, new_engine)
    logger.info("Translation engine set to '%s' (interface=%s)", new_engine, interface)

    if new_engine == "argos":
        speak("Offline translation with Argos enabled")
    else:
        speak("Online translation enabled")

    return " "
