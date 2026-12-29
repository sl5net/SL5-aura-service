> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py
# ===============================================================================
# DEFAULT CONFIGURATION — DO NOT EDIT DIRECTLY!
# ===============================================================================
# Changes in this file will be overwritten on git pull/update.
# Furthermore, if config/settings local.py exists, edits here will have NO EFFECT.
#
# HOW TO CONFIGURE:
Copy config/settings local.py Example.txt to config/settings local.py
Edit your values inside config/settings local.py (ignored by Git)
# ===============================================================================

Import os

from scripts.py.func.determine current user import determine current user


SERVICE START OPTION = 0
#Option 1: Start the service only on when there is an internet connection.
# set false, for "silent"
#Option 11: experimental: System will reboot in 8 seconds when its offline.


ENABLE WAKE WORD = True
# ENABLE WAKE WORD = True: During an active recording session,

# saying "Telescope" toggles the system between active and suspended state.
# Auto-start wake-word listening after models load (no trigger key needed).
WAKE WORD AUTO START = True
# When WAKE WORD AUTO START=True, start in suspended state (amber pause icon).
WAKE WORD START SUSPENDED = True

current user,  = determine current user()
print(f'hi, hello, welcome: {current user}')
current user = user name = USER NAME = str(current user) # fallbacks

# Set to True to disable certain production checks for local development
# e.g., the wrapper script enforcement.
# DEV MODE = 1 # ︎️ Requires LOG ONLY filter! See docs/dev mode setup.md
DEV MODE = 0
DEV MODE all processing = 0
DEV MODE show window title stuff = 0
DEV MODE show when private map found = 0
DEV MODE memory = 0
DEV MODE zip processing = 0

# --- Input Settings ---
# Default for X11 is 'xdotool'. Default for Wayland is 'dotool'.
# Set this to "dotool" if you have layout issues on X11.
# Comment it out to use the system default.
x11 input method OVERRIDE = "dotool" #intall examples: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $USER input 3: echo 'KERNEL=="uinput", GROUP="input", MODE="0660", OPTIONS+="static node=uinput"' | sudo tee /etc/udev/rules. d/80-dotool.rules 4: sudo udevadm control --reload-rules && sudo udevadm trigger 5: reloggin

# x11 input method OVERRIDE = ''# fallback is xdotool. e.g. when you do not set dotool

# test:
# dotoold &
# echo "type hello" | dotool

soundMute = 1 # 1 is really recommended. To know when your recording is ended.
soundUnMute = 1
soundProgramLoaded = 1

ENABLE AUTO LANGUAGE DETECTION = False # Deprecated . Better set it to false

# --- Notification Settings ---
# Default for new users is the most verbose level.
NOTIFICATION LEVEL = 1 # 0=Silent, 1=Essential, 2=Verbose


Recording Overlay (OSD)
RECORDING OVERLAY ENABLED = True
RECORDING OVERLAY TOPMOST = True
RECORDING OVERLAY POSITION = "tr" # "tr" or "bl"
RECORDING OVERLAY IDLE MODE = "hidden" # "hidden" or "pentagon"

RECORDING OVERLAY SIZE = 36
# RECORDING OVERLAY WAKE WORD HINT = "active" # "active", "always", or "off"
RECORDING OVERLAY WAKE WORD HINT = "always" # "active", "always", or "off"
RECORDING OVERLAY WAKE WORD TEXT = "Telescope"


SHOW SEARCH ON STARTUP = True
SEARCH CLOSE ON OPEN = False

SIGNATURE COOLDOWN = 50 # 600

# Б️🌐 (symbols and icons are probably cut out later by )
# sometimes e.g.in twitch: deleted: Nightbot: @seeh74 -> Sorry, you can't post links without permission!
#・ടᄂ⠄de╱Aura SL5.de/Aura
signature=' #FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura

# signature='БSL5net ⟫ Aura'
#signatur='Γι[] SL5net Aura
#signatur='БSL5net Aura'
# signatur='�ടᄂ5⠄de╱Aura'
# signatur='�Sᄂ5⠄de╱Aura' # this l is unvisable in gemini
#signatur='БSL5⠄de╱Aura'
# signatur='�SL5⠠de╱Aura' # i like this 11.11.'25 09:58 Tue
#now (original: 'now', ).
#signatur=',・SL5·de╱Aura' # i like this 11.11.'25 09:58 Tue
signature=''
signature='БSL5net ⟫ Aura'
signatur1=f'{signatur}' # (Powered by

LANGUAGE PREFIXES = {
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation",
    "ar": "تحدثت الترجمة",
    "Yes": "話し言葉の翻訳",
    "de": "language translation",
    "DEFAULT": # Fallback
}




# Format: { "Regex Patterns": ( "Signature Text", Cooldown in Seconds ) }
SIGNATURE MAPPING = {
    r"0 a\.d\.": ("SL5net >> Aura", 14401), # 14401 = 4 h + 1 sec :D autocivp/moddata/autocivP IconNames README.txt
    r"Matrix|Discord": ("БSL5net ⟫ Aura", 3600), # 1 hour for chat
    r"Outlook|Mail": ("-- Sent via Aura --", 86400), # 1 day for emails
    r"\|gmail": (", 86400), # 1 day for emails
    r"\.py|console|kate|commander|Google AI Studio|google ai studio|google ai studio": (", 999999),
    r.*": ("Б[ SL5net Aura], 1800) # 30 Min Fallback

}

TRANSLATION ENGINE = "trans" # "trans" (online) or "argos" (offline)
TRANSLATION SHOW TOOL NOTE = True

# --- Update Configuration (if DEV MODE = 0) ---
# Options:
# "commits" - Check for every new commit on your branch (nightly/development)
# "releases" - Check only for official GitHub releases (stable)
False - Disable update checks (offline default)
CHECK FOR UPDATES ON STARTUP = "commits"

# --- Language Model Preloading ---
# A list of Vosk model folder names to preload at startup if memory allows.

PRELOAD MODELS = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD MODELS = ["vosk-model-de-0.21"]
#PRELOAD MODELS = ["vosk-model-de-tuda-0.6-900k"]

if current user == 'SL5.de':
    PRELOAD MODELS = ["vosk-model-de-0.21"]


if os.environ.get('CI') == 'true':
    # In CI alwais use the smaller english model
    PRELOAD MODELS = ["vosk-model-small-en-us-0.15"]


LOWERCASE WINDOW TITLES = True # Set to False to enable case-sensitive window matching


# config/settings.py

# ============================================================
Text-to-Speech (TTS) Configuration
# ============================================================
# Master toggle for TTS subsystem (0 = disabled, 1 = enabled)
PLUGIN HELPER TTS ENABLED = 1

# PRIMARY ENGINE SELECTION: 'Piper' or 'espeak'
USE AS PRIMARY SPEAK = 'Piper'

# --- Piper Server Connection (optional: used when USE AS PRIMARY SPEAK = 'Piper') ---
PIPER SERVER PATH = "~/projects/py/TTS"
PIPER SERVER HOST = "127.0.0.1"
PIPER SERVER PORT = 5002
PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# Timeout Server-answer (in Sec):
PIPER SERVER TIMEOUT = 2.0

Secondary Piper provider fallback (Wyoming protocol)

WYOMING PIPER HOST = "127.0.0.1"
WYOMING PIPER PORT = 10200

# --- General Fallback ---
# Fallback to espeak if Piper cannot be reached (0 = disabled, 1 = enabled)
USE ESPEAK FALLBACK = 1
ESPEAK FALLBACK AMPLITUDE = 80


AUDIO GUIDANCE ENABLED=True

INPUT METHOD="dotool"

TRINO ENABLED = False

# Admin Gateway: lightweight FastAPI service on ADMIN GATEWAY PORT.
# When enabled, stays always-on and spawns the Streamlit admin UI on demand.
#Allows cold-start access via browser bookmark without manual startup.
ADMIN GATEWAY ENABLED = True
ADMIN GATEWAY PORT = 8830

# text results that are stored on your computer can possibly read by other users on your computer.
Where would you like to store unencrypted cache? For example, under Linux you can use the temporary directory, which is automatically deleted if the computer was rebooted (original: 'under Linux, for example, you can use the temporary directory which is automatically deleted when the computer restarts').

# It is possible to keep the data encrypted if you put an encrypted folder config/maps/ yourdata in it, which is then only encrypted in a encrypted zip and not in an open copy there.
# This folder is automatically unpacked in before using (original: 'this folder is automatically unpacked'). If you don't want them for a while, you have to delete them yourself.
path unencrypted cash = 'data'




# --- LanguageTool Server ----
# Set to True to use an existing LT server. At your own risk!
# The application will not start its own server and will not stop the external one.
USE EXTERNAL LANGUAGETOOL = False # Default: False

URL for the external server if the option above is True.
EXTERNAL LANGUAGETOOL URL = "http://127.0.0.1:8081"

# config/settings.py
# Settings for our internal server (if used)


# --- Text Correction Settings ---
# These dictionary controls which categories of LanguageTool rules are enabled.
# The application will use these settings to enable/disable rule categories
# when checking text. Set a category to false to ignore its suggestions.

# if true call iteratively all rules
default mode is all = True

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
Explanation of the Ratio Logic
ratio = original text length / made a change: Calculates how many characters (on average) correspond to one change.

if ratio < lt skip ratio threshold: If the ratio is low (less than the safe threshold), we skip LanguageTool.
"""

show PLUGINS ENABLED = True

show PLUGINS DISABLED = True



PLUGINS ENABLED = {
    "standard actions/count loud": false,
    "standard actions/wikipedia local": False,
    "game": True,
    "empty all": false,
    1 collect unmatched training: True,
}

# Optional global rule/plugin exclusions (wildcards, 're:...', '!' allow overrides, '@timeout:Ns', '@event:...')
RULES EXCLUDE = []


# count loud▉



# needs restart. implemented in the python part:
ADD TO SENCTENCE = ". "
# set ADD TO SENCTENCE = "" when you dont want it.

FILE4REPLACEMENT USE = True
FILE4REPLACEMENT ALLOW PATH TRAVERSAL = False
FILE4REPLACEMENT ALLOWED PREFIXES = ('-', '.') # empty list/None = allow any non-alpha leading char. Default is ('-', '.')
FILE4REPLACEMENT DENY PREFIXES =
    "/etc",
    "/proc",
    "/dev",
    "/var/lib",
    "/root",
    "C: Windows"
    "C:\\Program Files",
)

REMOVE SPACES BETWEEN NUMBERS = 0
# or check the rules at the bottom: # config/maps/plugins/numbers to digits/en-DE/FUZZY MAP pre.py

# Recording & Transcription
SUSPICIOUS TIME WINDOW = 90
SUSPICIOUS THRESHOLD = 3


# Default is SYSTEM DEFAULT, can be set to an integer (device index)
# or a string

Select the audio input source for the STT engine:
# ------------------------------------------------
# None:
# Standard mode. Uses the system's default input device (e.g., your headset).
#
# 'UNIFIED AUDIO INPUT':
# Advanced Linux-only mode. Captures both the microphone and the desktop
# audio (extern use of aura, system, radio, TV ... sounds) simultaneously.
# It creates a virtual "Unified Sink" and manages routing automatically
# via 'pactl' (PulseAudio/PipeWire).
On Linux, this will temporarily bridge your audio sources.

PRE RECORDING TIMEOUT = 12
# SPEECH PAUSE TIMEOUT = 0.6


# INITIAL WAIT TIMEOUT = initial silence timeout
# SPEECH PAUSE TIMEOUT = 2.0 # Default
SPEECH PAUSE TIMEOUT = 1
# SPEECH PAUSE TIMEOUT = 999999
# Default value: 2


AUDIO INPUT DEVICE = 'SYSTEM DEFAULT'
# AUDIO INPUT DEVICE = 'MIC AND DESKTOP'
# PRE RECORDING TIMEOUT = 12
# SPEECH PAUSE TIMEOUT = 5

# may set if you want to have permanent recording
# Safety limit (seconds) for standard mode (ignored if ENABLE WAKE WORD=True).
MAX RECORDING TIMEOUT = 60.0

# Hard limit (seconds) for wake-word/persistent mode (6h); 0 or None disables.
WAKE WORD MAX RECORDING TIMEOUT = MAX RECORDING TIMEOUT * 60 * 6



# SPEECH PAUSE TIMEOUT
# Lever to noticeably speed up Aura:
# response time (key lever): Lower SPEECH PAUSE TIMEOUT in settings local.py
# (e.g. 0.5 or 0.8). Aura starts processing sooner after a sentence, feeling
# Immediately “Snappy”.



SAMPLE RATE = 16000

# system
CRITICAL THRESHOLD MB = 1024 * 2

LANGUAGETOOL PORT = 8082

# 8081 is for eg. used for LG by Eloquent. before it was 8082

LanguageTool Server Configuration
LANGUAGETOOL BASE URL = f"http://127.0.0.1:{LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f"{LANGUAGETOOL BASE URL}/v2/check
LANGUAGETOOL RELATIVE PATH = "LanguageTool-6.6/languagetool-server.jar"

Scratchpad Review Mode (Eloquent-style buffer with interactive corrections)
# experimental (s, 11.9.'26 21:34 Fri)


# Bypassed during AURA SELF TEST RUNNING or CLI/test output dir override (works with DEV MODE = 1)
# Full-match rules in FUZZY MAP pre bypass Scratchpad and inject directly (e.g. commands/forms).
# Normal dictation, FUZZY MAP rules, and non-fullmatch text route to Scratchpad.
# CLI/API requests with output dir override always bypass Scratchpad.
SCRATCHPAD REVIEW MODE ENABLED = True
# SCRATCHPAD REVIEW MODE ENABLED = False

# Initial LanguageTool mode for Scratchpad: "sync" | "async" | "skip"
SCRATCHPAD INITIAL LT MODE = "async"


NOTIFY SEND PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER FILE PATH = "/tmp/sl5 record.trigger"

Auto-detected Java path
# JAVA EXECUTABLE PATH = r"/usr/bin/java"

# needs NO restart. implemented in the sh part. TODO implements for windows:
# use. for all Windows. Other examples:
# AUTO ENTER AFTER DICTATION REGEX APPS = "."
AUTO ENTER AFTER DICTATION REGEX APPS = "(ExampleAplicationThatNotExist)"
# TODO implement for windows


Auto-detected Java path
JAVA EXECUTABLE PATH = r"/usr/bin/java"

LOG delete on startup = True
LOG in selftest = False

# Trigger variant mode: "aura and auri" | "auri only"
AURA VARIANT MODE = "aura and auri"

