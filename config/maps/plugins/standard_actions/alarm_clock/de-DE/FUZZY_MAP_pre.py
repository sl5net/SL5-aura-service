
import re
from pathlib import Path

ACTIONS_DIR = Path(__file__).resolve().parent / "actions"

FUZZY_MAP_pre = [
    ("speak time", r"^(aktuelle uhrzeit|wieviel uhr ist es|uhrzeit ansagen)$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "speak_time.py"],
        "execute_only": True,
    }),
    ("list alarms", r"^(welche wecker sind gestellt|wecker anzeigen|alle wecker)$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "list_alarms.py"],
        "execute_only": True,
    }),
    ("clear alarms", r"^((alle )?wecker (löschen|aus|abbrechen|stoppen))$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "clear_alarms.py"],
        "execute_only": True,
    }),
    ("set alarm", r"^(stelle |setze )?(einen |mir )?(wecker|lecker|becker)\s+(in|um|auf)\b.*$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / "set_alarm.py"],
        "execute_only": True,
    }),
]
