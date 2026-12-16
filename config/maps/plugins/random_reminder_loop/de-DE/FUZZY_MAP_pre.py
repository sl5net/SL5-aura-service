
import re
from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parent

_meta = {
    'command_flags': re.IGNORECASE,
    'only_in_windows': [r'Google Messages Web: Unterhaltungen — Mozilla Firefox'],
    'on_match_exec': [CONFIG_DIR / 'random_reminder.py'],
    'skip_list': ['LanguageTool'],
    'cache': False,
}

FUZZY_MAP_pre = [
    
    # EXAMPLE: random reminder loop
    ( '', r'^random reminder loop$', 99, _meta),

]



