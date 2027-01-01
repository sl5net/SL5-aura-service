
import json
import os
from typing import Any

from config.maps.plugins.standard_actions.alarm_clock.helpers.get_alarms_file import (
    get_alarms_file,
)


def save_alarms(alarms: list[dict[str, Any]]) -> None:
    """Atomically persist alarms to JSON storage."""
    alarms_file = get_alarms_file()
    tmp_file = alarms_file.with_suffix(".tmp")
    tmp_file.write_text(
        json.dumps(alarms, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    os.replace(tmp_file, alarms_file)
