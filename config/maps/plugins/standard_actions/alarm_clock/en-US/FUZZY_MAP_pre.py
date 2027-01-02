
import re
import runpy
from pathlib import Path

from scripts.py.func.get_project_root import get_aura_project_root

ACTIONS_DIR = Path(__file__).resolve().parent / "actions"
ACP = get_aura_project_root() / "config" / "maps" / "plugins" / "internals" / "en-US" / "aura_constants.py"
AURA_VARIANTS = runpy.run_path(ACP)["AURA_VARIANTS"]

_RULES = [
    (r"(what time is it|tell me the time|current time)", "speak_time.py"),
    (r"(list alarms|what alarms are set|show alarms)", "list_alarms.py"),
    (r"(clear|cancel|delete) (all )?alarms", "clear_alarms.py"),
    (r"set (an )?alarm\b.*", "set_alarm.py"),
]

FUZZY_MAP_pre = []
for _pat, _script in _RULES:
    FUZZY_MAP_pre.append(("", fr"^{AURA_VARIANTS}\s+{_pat}$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / _script],
        "execute_only": True,
    }))
    FUZZY_MAP_pre.append(("", fr"^{_pat}$", 95, {
        "command_flags": re.IGNORECASE,
        "on_match_exec": [ACTIONS_DIR / _script],
        "execute_only": True,
        "only_when_idle": True,
    }))
