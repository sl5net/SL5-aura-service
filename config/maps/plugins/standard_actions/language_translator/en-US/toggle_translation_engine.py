
from pathlib import Path

from config.maps.plugins.standard_actions.language_translator._shared.execute_toggle_engine import (
    execute_toggle_engine,
)


def execute(match_data: dict) -> str:
    """Switches between online (trans) and offline (argos) translation."""
    return execute_toggle_engine(match_data, Path(__file__).parent)
