# config/maps/plugins/game/0ad/start/de-DE/FUZZY_MAP_pre.py
import re
from pathlib import Path

ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']


WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]

# ALWAYS_EXCLUDE_WHILE_WINDOW = [
#     r'*@while_window:0\s+A\.?D',
#     r'!game/0ad*@while_window:0\s+A\.?D',
# ]

CONFIG_DIR = Path(__file__).parent

zad_variants = [
    "0ad", "zad", "aed", "chihuahua", "cio", "cyra", "d", "di", "die", "dir",
    "februar", "fever", "fewo", "fiera", "fira", "führer", "give",
    "hier mal", "hierbei", "in", "it", "joa", "rohrer", "seo", "sie",
    "sie war", "sie wollen", "silva", "syrer", "tyrannei", "über",
    "weberei", "wieweit", "zebra", "zero", "zero ein"
]
zad_variants.sort(key=len, reverse=True)
zad = rf"({'|'.join(zad_variants)})"
FUZZY_MAP_pre = [

    # EXAMPLE: 0ad configuration
    (r'tilde/.config/0ad/config/',
     rf'^{zad}\s+[ck]onf\w+$',
     ('90', r'^90$'),
     {'flags': re.IGNORECASE, 'skip_list': ['LanguageTool']}),

    # EXAMPLE: 0ad mods
    (r'tilde/.local/share/0ad/mods',
     rf'^{zad}\s+mod[s]?$',
     ('90', r'^90$'),
     {'flags': re.IGNORECASE, 'skip_list': ['LanguageTool']}),

    # EXAMPLE: 0ad voice
    (r'do you know you can play 0ad by voice?',
     rf'^{zad}\s+vo\w+$',
     ('90', r'^90$'),
     {'flags': re.IGNORECASE, 'skip_list': ['LanguageTool']}),

    # EXAMPLE: 0ad AppImage
    (r'tilde/Apps/0ad-0.28.0-x86_64.AppImage',
     rf'^{zad}\s+App\w+$',
     ('90', r'^90$'),
     {
         'flags': re.IGNORECASE,
         'skip_list': ['LanguageTool'],
         'exclude_rules': [
             r'*@while_window:0\s+A\.?D',
             r'!*game/0ad*@while_window:0\s+A\.?D',
         ],
     }),    
]
