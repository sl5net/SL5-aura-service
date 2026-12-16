
import re
from pathlib import Path

CONFIG_DIR = Path(__file__).resolve().parent

_meta_product_search = {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'product_search.py'],
    'skip_list': ['LanguageTool'],
}

FUZZY_MAP_pre = [
    # EXAMPLE: bergfreunde Gore-Tex jacket
    (
        'bergfreunde_product_search',
        r'^(?:bergfreunde|product\s+lookup|catalog\s+search)\s+(.+)$',
        95,
        _meta_product_search,
    ),
]
