# config/maps/plugins/test_20261226_1258/de-DE/FUZZY_MAP_pre.py
import re # noqa: F401
FUZZY_MAP_pre = [
    # EXAMPLE: jacke
    (
        'jacke2', r'^(jacke)$', 95, {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'], 'exclude_rules': ['*@event:window_change', '!test_20261226_1258@event:window_change']}
    ),
    # Tests:

    # EXAMPLE: pferd
    (
        'pferd2', r'^(pferd)$', 95,{'command_flags': re.IGNORECASE,'skip_list': ['LanguageTool'], 'exclude_rules': ['*@timeout:300']}
    ),


]
