# config/maps/plugins/standard_actions/open_firefox/de-DE/FUZZY_MAP_pre.py
import re  # noqa: F401
from pathlib import Path
CONFIG_DIR = Path(__file__).parent
from scripts.py.func.get_project_root import get_aura_project_root
import os
SL5NET_AURA_PROJECT_ROOT = get_aura_project_root()
_common_meta = {
    'command_flags': re.IGNORECASE,
#    'only_in_windows': ['—\\ Konsole'],
    'skip_list': ['LanguageTool'],
}
FUZZY_MAP_pre = [
    # EXAMPLE: öffne Firefox
    (
        '',
        r'^(öffne Firefox|firefox|firefox öffnen|mein internet öffnen|webbrowser öffnen|browser öffnen|firefox starten|firefox einschalten|starte firefox|firefox anschalten|firefox browser|webbrowser starten)$',
        ('100', r'^100$'),
        {**_common_meta, 'on_match_exec': [CONFIG_DIR / 'open_firefox.py']},

    ),

    #################################################
    # 2. Activate this rule (place it after the rule you want to optimize)
    # (f'{str(__file__)}', r'^(.*)$', 10,
     # {'on_match_exec': [
         # SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']}),
    #################################################
]

# 