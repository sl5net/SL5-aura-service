# config/maps/plugins/git/de-DE/FUZZY_MAP_pre.py
import re

#from pathlib import Path as p;import os as o
#with open(('C:/tmp'if o.name=='nt'else'/tmp')+'/sl5_aura/sl5net_aura_project_root',encoding='utf-8') as f:SL5NET_AURA_PROJECT_ROOT=p(f.read().strip())
from pathlib import Path

# This map uses a hybrid approach:
# 1. Regex entries are checked first. They are powerful and can be case-insensitive.
#    Structure: ('replacement', r'regex_pattern', threshold, flags)
#    - The threshold is ignored for regex.
#    - flags: Use {'command_flags': re.IGNORECASE} for case-insensitivity, or 0 for case-sensitivity.
# 2. If no regex matches, a simple fuzzy match is performed on the remaining rules.

CONFIG_DIR = Path(__file__).parent


# EXAMPLE: version number
gitGit = r'(git|Geht|Sie geht|git|get|gitter|glitch|Gliedstaat|kids|kate|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit|kit|peach|quitt)'

# ein kit mit text in english

# EXAMPLE: stob Button
commitGit = r'(commit|Commit|Komet|Komik|Comics|Gummi|gummis|kommt|kommend|mit|hitch|komm|Kometen|kubicki|komisch|gewinnen|gromit|komme|kubis|cobit|cubic|beach|gemütlich|quitt|google)'

FUZZY_MAP_pre = [

    # EXAMPLE: punkt chemnitz
    ('git describe --tags --abbrev=0', r'^(version number|versionsnummer)$',
     90,
     {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],
        'only_in_windows':['Konsole', 'konsole', 'Console', 'console',
        'Terminal', 'terminal', 'gnome-terminal', 'mate-terminal', 'xfce4-terminal',
        'tilix', 'alacritty', 'kitty', 'terminator', 'xterm',
        'fish', 'bash', 'zsh',
        r'.*@.*:.*',
        r'^~.*',
        r'cmd\.exe', 'PowerShell', 'Eingabeaufforderung',
        'double', 'Double Commander', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty'],
      }),

    # EXAMPLE: no verify
    ('n --no-verify', r'^(no|nur|nö|nur|novell|Numeri) (frei|verify|fall|very far|fein)$', 80,    {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],
'only_in_windows': ['Konsole', 'konsole', 'Console',
        r'cmd\.exe', 'PowerShell', 'Terminal', 'Eingabeaufforderung', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']
    }),

    #no-verifyno-verifyl --no-verifyNumeri fein


    # EXAMPLE: b punkt chemnitz b
    ('PUNCTUATION_MAP ', r'\b(punkt chemnitz)\b', 80, {'command_flags': re.IGNORECASE}),

    # EXAMPLE: releas protokoll pulltern komet
    ('git commit ', rf'^\s*{gitGit}\s+{commitGit}\s*$', 80,    {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],}),
    # here only_in_windows is romoved becouse its tested in the sel-test, and we maybe in some other windows 17.4.'26 15:08 Fri


    # happens very seldem :D 18.11.'25 17:53 Tue
    # EXAMPLE: git commit
    ('git commit message ', r'\bQuarzwerk gibt komm Mitmensch\b ', 80, {'command_flags': re.IGNORECASE}),


    # EXAMPLE: gibt kaum mit
    ('git commit ', r'\bgibt kaum mit\w*', 80,   {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],
'only_in_windows': ['Konsole', 'konsole', 'Console',
        r'cmd\.exe', 'PowerShell', 'Terminal', 'Eingabeaufforderung', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']
    }),


    # EXAMPLE: git commit
    ('git commit ', r'\bgit commit\b\s*', 80, {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],
'only_in_windows': ['Konsole', 'konsole', 'Console',
        r'cmd\.exe', 'PowerShell', 'Terminal', 'Eingabeaufforderung', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']
    }),

    # EXAMPLE: git commit
    ('git commit ', r'\bgittern komet\b\s*', 80, {'command_flags': re.IGNORECASE}),

    # EXAMPLE: geht kommen mit text
    ('please short Raw Commit-Message(no CLI) for uncommitted changes in English. Keep subjects under ~50 characters when possible. Use imperative mood (e.g., "Add", "Fix", "Respect").', rf'^{gitGit}\b\s*\b{commitGit} text in english$', 80, {'command_flags': re.IGNORECASE}),


    # EXAMPLE: git clone
    ('git clone ', rf'^\s*{gitGit}\s+(klar|klon|clone)\s*$', 80,    {'command_flags': re.IGNORECASE, 'skip_list': ['LanguageTool'],
'only_in_windows': ['Konsole', 'konsole', 'Console',
        r'cmd\.exe', 'PowerShell', 'Terminal', 'Eingabeaufforderung', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']
    }),


    # git@github.com:kiwix/kiwix-tools.git
    #


    # === General Terms (Case-Insensitive) ===
    # Using word boundaries (\b) and grouping (|) to catch variations efficiently.
    # Importing to know:
    # - it stops with first full-match. Examples: ^...$ = Full Match = Stop Criterion! 
    # - first is read first imported, lower rules maybe not get read.

    # EXAMPLE: kitschiger
    ('pull requests', r'^\s*(pull\s*requests?|Pullover\s*Quest)\s*$', 82, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Kot abschnittt
    ('pull requests', r'\b(null|pull) requests\b', 82, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: er brach
    ('er branch', r'er\b (brach|Prime)\b', 82, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Feature prince
    ('feature branch ', r'\bFeature\s*prince\b', 82, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Feature prince
    ('feature branch ', r'\bFeature\s*(prince|ranch)\b', 82, # min_accuracy
   {'command_flags': re.IGNORECASE}),


    # EXAMPLE: Ranch Namen
    ('git checkout ', r'^\s*(git|geht)\s+(Git Checkout|Check-out)\s*$', 80, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Ranch Namen
    ('git checkout ', r'^\s*(kitschiger|Geht Tscheka)\s*$', 80, # min_accuracy
 {'command_flags': re.IGNORECASE}),

    # EXAMPLE: komm mit
    ('git branch -d', r'\b(Branch|Prince)\s*löschen\b', 82, # min_accuracy
 {'command_flags': re.IGNORECASE}),
    # EXAMPLE: kommen mit Message
    ('Branch Name', r'\bRanch\s*Namen\b', 82, # min_accuracy
 {'command_flags': re.IGNORECASE}),
    # EXAMPLE: stob Button
    (' Commit ', r'\bkomm\s*mit\b\s*', 82, # min_accuracy
           {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: neues Verlies
    (' Commit Message ', r'\bkommen\s*mit\s*Message\b', 82, # min_accuracy
           {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: neues Release
    ('neues Release ', r'\bneues\s*(Release|Verlies)\b', 82, # min_accuracy
           {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),



    # === Git Commands (Consolidated & Case-Insensitive) ===

    # --- git status ---
    # This one regex replaces 5 old entries.
    # geht's starte Gliedstaat ist
    # Geht Staat git status git status Jetzt startet

    # EXAMPLE: Gliedstaat
    ('git status ', r'^\s*(Geht|Sie geht|git|get|gitter|glitch|Gliedstaat|kids|kate)\s+(status|Staat|staates|statisch|staatlich|start|startet|starten|stadel|dates)\s*$', 82, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Gliedstaaten
    ('git status ', r'^\s*(Gliedstaat|Gliedstaaten|Jetzt Stadt|Geht Staat ist|geht status)\s+(ist)\s*$', 80, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Gliedstaat
    ('git status ', r'^\s*(Gliedstaat|Kickstarter|Jetzt startet)\s*$', 80, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: git
    ('git status', r'^\s*(gitschtal|glitschte|quatscht hatte|quitscht|quitscht werden|Quatscht hatte|Geht tat uns)\s+$', 80, # min_accuracy
   {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    #geht statisch


    # --- git add . --- git add .
    # Gitta hat
    # EXAMPLE: kate bush
    ('git add .', r'^\s*(git|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit)\s+(add|at|tat|dad|hat|duett|rutsch|es|jetzt|App|er hat)\s*(\.|\bpunkt\b)?\s*$', 82, # min_accuracy
           {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Gitterbett
    ('git add .', r'^\s*(Gitterbett|Geht er hin|kredit|quitte hat)\s*$', 78, # min_accuracy
     {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # Geht er hat



    ############################################
    # too powerful a feature I would like to temporarily deactivate it (original:'ein zu mächtiges feature ich möchte das vorübergehend deaktivieren', SL5.de/Aura ).

    # if you not have enabled "git wip   " or you may want use:
    # say: git add quick
    #gehtHat quickGeht schnell
    #git add . && git commit -m "WIP" && git push; && git

    # EXAMPLE: womit
    ('!git add . && git commit -m "WIP" && git push', r'^\s*(git|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit)\s+(add|at|tat|dad|hat|duett|rutsch|es|jetzt|App)\s*(quick|schnell|dirty|wip)?\s*$', 82,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


    # EXAMPLE: kate bush
    ('!git add . && git commit -m "WIP" && git push; && git ', r'^\s*(git|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit)\s*(quick|schnell|dirty|wip)?\s*$', 82,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    ############################################

    # (f'cd {CONFIG_DIR}/../../../../../; !git add . && git commit -m "WIP" && git push', r'^\s*(git|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit)\s+(add|at|tat|dad|hat|duett|rutsch|es|jetzt|App)\s*(quick|schnell|dirty|wip)?\s*$', 82,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # (f'cd {CONFIG_DIR}/../../../../../; !git add . && git commit -m "WIP" && git push', r'^\s*(git|geht[^\s]*|geh|gitter|Gitta|kate|käthe|kitte|fiat|mit)\s*(quick|schnell|dirty|wip)?\s*$', 82,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git commit ---
    # EXAMPLE: Klitschko mit
    ('git commit ', r'^\s*Klitschko mit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: kate Commit
    ('git commit ', r'^\s*kate Commit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Einen Kometen
    ('git commit ', r'^\s*Einen Kometen\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Geht Commit
    ('git commit ', r'^\s*(Geht Commit|Geht womit|petkovic)\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Geht komm Commit
    ('git commit ', r'^\s*Geht komm Commit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: gehst du mit
    ('git commit ', r'^\s*(gehst du mit)\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: womit
    ('git commit ', r'^\s*womit\s*$', 85, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: geht cobit einen
    ('git commit ', r'^geht cobit einen$', 85, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: git pull
    ('git push ', r'^\s*(git|big|geht|gitter)\s*(busch|push|pushen|prüfen|futsch)\s*$', 85, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: kate bush
    ('git push ', r'^\s*kate\s+bush\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: pitbull
    ('git push ', r'^\s*pitbull\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git pull ---
    # EXAMPLE: git pull
    ('git pull ', r'^\s*(git|geht|quiet|gitter)\s*(pull|pohl|pool)\s*$', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Vergleich mit vorletztem Commit
    ('git pull ', r'^\s*git\s*pull\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git diff ---
    # EXAMPLE: Letzter Commit mit Diff
    ('git diff ', r'^\s*(kit|git|geht|peach)\s*(diff|tief|tiff|tüv|juice|tipps|geht\'s|kittys|dies|die)\s*$', 75,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


    # EXAMPLE: Zeigt staged aber nicht committed changes
    ('git diff HEAD~1', r'^Vergleich mit vorletztem Commit\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Letzter Commit mit Diff s
    ('git log -p -1', r'^Letzter Commit mit Diff\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Zeigt staged aber nicht committed changes s
    ('git diff --cached', r'^Zeigt staged (aber nicht committed) changes\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),



    # EXAMPLE: Feature prince
    ('git switch ', r'^\s*(git|geht|peach)\s*(switch|Schmidt)\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: git pull
    ('git fetch; git pull"', r'^\s*(git|Gilt|geht) (pull|fett)\s*$"', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

##################################################################

    # EXAMPLE: pull requests
    ('pull requests', r'^\s*(pull\s*requests?|Pullover\s*Quest)\s*$', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: pull requests
    ('pull requests', r'\b(null|pull) requests\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

# bitte schreib mir denn geht kommen mit text'
    # EXAMPLE: geht kommen mit text
    ('git commit text', r'\b(geht kommen mit text)\b', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


    # EXAMPLE: Feature prince
    ('feature branch', r'\bFeature\s*prince\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: komm mit
    ('git branch -d', r'\b(Branch|Prince)\s*löschen\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Ranch Namen
    ('Branch Name', r'\bRanch\s*Namen\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: neues Verlies
    (' Commit', r'\bkomm\s*mit\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: kommen mit Message
    (' Commit Message', r'\bkommen\s*mit\s*Message\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: neues Release
    ('neues Release', r'\bneues\s*(Verlies|Release)\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: lobt Case
    ('Code Abschnitt', r'\bKot\s*abschnittt\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: stop button
    ('StopButton', r'\bstob\s*Button\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: lobt Case
    ('lowerCase', r'\blobt\s*Case\b', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git status ---
    # This one regex replaces 5 old entries.
    # EXAMPLE: Klitschko mit
    ('git status', r'^\s*(git|geht|gitter|kids)\s+(status|staates|dates)\s*$', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git add . ---
    # EXAMPLE: kate Commit
    ('git add .', r'^\s*(git|geht|geh|gitter|kate|fiat|mit)\s+(add|ab|at|ritt|tat|dad|hat|duett|es)\s*(\.|\bpunkt\b)?\s*$', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git commit ---
    #  Kate Commit einen  git commit

    # EXAMPLE: Geht Commit
    ('git commit ', r'^\s*Klitschko mit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Einen Kometen
    ('git commit ', r'^\s*kate Commit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Geht Commit
    ('git commit ', r'^\s*Geht (Komet|kommend|Commit)\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Geht komm Commit
    ('git commit ', r'^\s*Einen Kometen\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Geht Commit
    ('git commit ', r'^\s*Geht Commit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Geht komm Commit s
    ('git commit ', r'^\s*Geht komm Commit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: Geht
    ('git commit ', r'^\s*(Geht|git|mit) (komm|Kometen|Commit)\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: womit
    ('commit ', r'\s+Komet\s+', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: git
    ('git commit ', r'^\s*(git|mit) komm\s*mit\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: womit s
    ('git commit ', r'^\s*womit\s*$', 85, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: git
    ('git commit -m "', r'^\s*(git|geht) komm?\s*mit\s*$"', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: git
    ('git commit -m "', r'^\s*(git|Gilt|geht) (Komet|komme)\s*$"', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git push ---
    # EXAMPLE: git
    ('git push', r'^\s*(git|geht|gitter)\s*(busch|push)\s*$', 85, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git pull ---
    # EXAMPLE: git
    ('git pull', r'^\s*(git|geht|gitter)\s*(pohl|pool)\s*$', 82, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),
    # EXAMPLE: Zeige was im letzten Commit geändert wurde
    ('git pull', r'^\s*git\s*pull\s*$', 80, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # --- git diff ---
    # EXAMPLE: git
    ('git diff', r'^\s*(git|geht|peach)\s*(diff|tief|juice)\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


    # EXAMPLE: gibt Knorr
    ('git show HEAD > gitDiff.txt; kate gitDiff.txt', r'^\s*Zeige was im letzten Commit geändert wurde\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


    # EXAMPLE: Kritik knurren
    ('.gitignore', r'^\s*(Kritik knurren|Kritik Noah|Kritiken|kitte Knorr|Kritik Knorr)\s*$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: gibt Knorr
    ('.gitignore', r'\b(gibt Knorr)\b$', 75, # min_accuracy
      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),

    # EXAMPLE: neues release
    ("alias release_protokoll='gh release list --limit 100 | awk \"{print $1}\" | while read tag; do if [ -n \"$tag\" ]; then echo -e \"\n\n--- RELEASE: $tag ---\n\"; gh release view \"$tag\"; fi; done > all_releases.txt && kate all_releases.txt'", r'\b(releas\w* protokoll\w*|Relais\w* Protokolle|alle releases|releas\w* export\w*|frites Protokolle)\b$', 75,      {'command_flags': re.IGNORECASE, 'only_in_windows': ['Konsole', 'konsole', 'Terminal', 'Console', 'gnome-terminal', 'xterm', 'tilix', 'terminator', 'iTerm2', 'iTerm', 'Alacritty', 'kitty', 'Warp', 'Ghostty']}),


]
