
import re
from pathlib import Path

ACTIONS_DIR = Path(__file__).resolve().parent.parent / "actions"

FUZZY_MAP_pre = [
    ("", r"^(what time is it|tell me the time|current time)$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "speak_time.py"],
        "execute_only": True,
    }),
    ("", r"^set (an )?alarm\b.*$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "set_alarm.py"],
        "execute_only": True,
    }),
    ("", r"^(list alarms|what alarms are set|show alarms)$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "list_alarms.py"],
        "execute_only": True,
    }),
    ("", r"^(clear|cancel|delete) (all )?alarms$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "clear_alarms.py"],
        "execute_only": True,
    }),
]
