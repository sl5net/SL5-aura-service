# config/maps/koans_deutsch/09_personal_signature/de-DE/FUZZY_MAP_pre.py
import re  # noqa: F401

#from pathlib import Path as p;import os as o
#with open(('C:/tmp'if o.name=='nt'else'/tmp')+'/sl5_aura/sl5net_aura_project_root',encoding='utf-8') as f:SL5NET_AURA_PROJECT_ROOT=p(f.read().strip())



#from config import settings


# ============================================================
# Koan 09: Persönliche Signatur – Dynamische Regelinhalte
# ============================================================
#
# LERNZIEL:
#   Regeln können Python-Variablen enthalten – z.B. deinen Namen
#   aus config/settings_local.py
#
# AUFGABE:
#   1. Setze USER_NAME in config/settings_local.py
#   2. Sprich: "viele Grüße" oder "beste Grüße"
#
# ERWARTETES ERGEBNIS:
#   "Mit freundlichen Grüßen, [dein Name]"
#
# NÄCHSTER SCHRITT: Koan 10
# ============================================================

# user_name = getattr(settings, "USER_NAME", "[Name fehlt]")
user_name = "Sebastian"
FUZZY_MAP_pre = [
    # EXAMPLE: viele grüße
    # (f"Mit freundlichen Grüßen, {user_name}\n", r"^(beste grüße|mit freundlichen grüßen)\w*$"),

    # Viele Gruße
    # (f"Viele Grüße {user_name}\n", r"^(viele gr.ße|jede gr.ße)$",
    # 81, {'command_flags': re.IGNORECASE}),

    # TASK: dynamic time-based greeting (reusable plugin)
    # 1. Uncomment lines 4-5 (SL5NET_AURA_PROJECT_ROOT).
    # 2. Keep 'cache': False so output refreshes on each match.
    # 3. For an f-string (e.g. with {user_name}), escape {{greeting}}.
    # 4. Customize greeting_slots and trigger regex as needed.
    # (r"""
    # {greeting},
    # Best regards
    # """,
    # r'^(dynamic greeting|email greeting)$',
    # 85, {
    #     'command_flags': re.IGNORECASE,
    #     'cache': False,
    #     'on_match_exec': [
    #         SL5NET_AURA_PROJECT_ROOT
    #         / 'config' / 'maps' / 'plugins' / 'standard_actions'
    #         / 'time_and_greetings' / 'time_greeting.py',
    #     ],
    #     'greeting_slots': (
    #         (5, 11, ('Good morning',)),
    #         (11, 18, ('Hello',)),
    #         (18, 22, ('Good evening',)),
    #         (22, 5, ('Good night',)),
    #     ),
    # }),
]
