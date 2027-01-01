
import json
from typing import Any

from config.maps.plugins.standard_actions.alarm_clock.helpers.get_alarms_file import (
    get_alarms_file,
)


def load_alarms() -> list[dict[str, Any]]:
    """Load persisted alarms from JSON storage."""
    alarms_file = get_alarms_file()
    if not alarms_file.is_file():
        return []
    try:
        data = json.loads(alarms_file.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []
