# config/maps/plugins/standard_actions/open_firefox/de-DE/FUZZY_MAP_pre.py:1
import re  # noqa: F401
from pathlib import Path
CONFIG_DIR = Path(__file__).parent
_common_meta = {
    'command_flags': re.IGNORECASE,
#    'only_in_windows': ['—\\ Konsole'],
    'skip_list': ['LanguageTool'],
}
FUZZY_MAP_pre = [
    # EXAMPLE: öffne Firefox
    (
        '',
        r'^öffne Firefox$',
        100,
        {**_common_meta, 'on_match_exec': [CONFIG_DIR / 'open_firefox.py']},
    ),    
]
