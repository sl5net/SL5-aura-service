
import re
import runpy
from pathlib import Path

from config.maps.plugins.standard_actions.alarm_clock.helpers.load_locale_messages import (
    load_locale_messages,
)
from scripts.py.func.get_project_root import get_aura_project_root

LOCALE_DIR = Path(__file__).resolve().parent
ACTIONS_DIR = LOCALE_DIR / "actions"
ACP = get_aura_project_root() / "config" / "maps" / "plugins" / "internals" / "de-DE" / "aura_constants.py"
AURA_VARIANTS = runpy.run_path(ACP)["AURA_VARIANTS"]
_MSGS = load_locale_messages(LOCALE_DIR)
_PATS = _MSGS.get("patterns", {})

_RULE_DEFS = [
    (_PATS.get("speak_time", ""), "speak_time.py"),
    (_PATS.get("list_alarms", ""), "list_alarms.py"),
    (_PATS.get("clear_alarms", ""), "clear_alarms.py"),
    (_PATS.get("set_alarm", ""), "set_alarm.py"),
]

FUZZY_MAP_pre = []
for _pat, _script in _RULE_DEFS:
    if not _pat:
        continue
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
