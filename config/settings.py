# config/settings.py
# ===============================================================================
# DEFAULT CONFIGURATION — DO NOT EDIT DIRECTLY!
# ===============================================================================
# Changes in this file will be overwritten on git pull / update.
# Furthermore, if config/settings_local.py exists, edits here will have NO EFFECT.
#
# HOW TO CONFIGURE:
#   1. Copy config/settings_local.py_Example.txt to config/settings_local.py
#   2. Edit your values inside config/settings_local.py (ignored by Git)
# ===============================================================================

import os

from scripts.py.func.determine_current_user import determine_current_user


SERVICE_START_OPTION = 0
# Option 1: Start the service only on when there is an internet connection.
# set False, for "silent"
# Option 11: experimental: System will reboot in 8 seconds when its offline.


ENABLE_WAKE_WORD = True
# ENABLE_WAKE_WORD = True: During an active recording session,

# saying "Teleskop" toggles the system between active and suspended state.
# Auto-start wake-word listening after models load (no trigger key needed).
WAKE_WORD_AUTO_START = True
# When WAKE_WORD_AUTO_START=True, start in suspended state (amber pause icon).
WAKE_WORD_START_SUSPENDED = True

current_user,_ = determine_current_user()
print(f'hi, hallo, welcome: {current_user}')
current_user = user_name = USER_NAME = str(current_user) # fallbacks

# Set to True to disable certain production checks for local development,
# e.g., the wrapper script enforcement.
# DEV_MODE = 1  # ⚠️ Requires LOG_ONLY filter! See docs/dev_mode_setup.md
DEV_MODE = 0
DEV_MODE_all_processing = 0
DEV_MODE_show_window_title_stuff = 0
DEV_MODE_show_when_private_map_found = 0
DEV_MODE_memory = 0
DEV_MODE_zip_processing = 0

# --- Input Settings ---
# Default for X11 is 'xdotool'. Default for Wayland is 'dotool'.
# Set this to "dotool" if you have layout issues on X11.
# Comment it out to use the system default.
x11_input_method_OVERRIDE = "dotool" # intall examples: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $USER input 3: echo 'KERNEL=="uinput", GROUP="input", MODE="0660", OPTIONS+="static_node=uinput"' | sudo tee /etc/udev/rules.d/80-dotool.rules 4: sudo udevadm control --reload-rules && sudo udevadm trigger 5: reloggin

# x11_input_method_OVERRIDE = '' # fallback is xdotool. e.g. when you not set dotool

# test:
# dotoold &
# echo "type Hallo" | dotool

soundMute = 1  # 1 is really recommended. to know when your recording is ended.
soundUnMute = 1
soundProgramLoaded = 1

ENABLE_AUTO_LANGUAGE_DETECTION = False # Deprecated . Better set it to False

# --- Notification Settings ---
# Default for new users is the most verbose level.
NOTIFICATION_LEVEL = 1 # 0=Silent, 1=Essential, 2=Verbose


# Recording Overlay (OSD)
RECORDING_OVERLAY_ENABLED = True
RECORDING_OVERLAY_TOPMOST = True
RECORDING_OVERLAY_POSITION = "tr"  # "tr" or "bl"
RECORDING_OVERLAY_IDLE_MODE = "hidden"  # "hidden" or "pentagon"

RECORDING_OVERLAY_SIZE = 36
# RECORDING_OVERLAY_WAKE_WORD_HINT = "active"  # "active", "always", or "off"
RECORDING_OVERLAY_WAKE_WORD_HINT = "always"  # "active", "always", or "off"
RECORDING_OVERLAY_WAKE_WORD_TEXT = "Teleskop"


SHOW_SEARCH_ON_STARTUP = True
SEARCH_CLOSE_ON_OPEN = False

SIGNATURE_COOLDOWN = 50 # 600

# 🗣️🌐 (symbols and icons are probably cut out later by )
# sometimes e.g.in twitch: gelöscht: Nightbot: @seeh74 -> Sorry, you can't post links without permission!
#🗣ടㄴ⠄de╱Aura SL5.de/Aura
signatur=' #FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura'

# signatur='🗣SL5net ⟫ Aura'
# signatur='🗣[ SL5net Aura ]'
# signatur='🗣SL5net Aura'
# signatur='🗣ടㄴ5⠄de╱Aura'
# signatur='🗣Sㄴ5⠄de╱Aura' # this l is unvisable in gemini
#signatur='🗣SL5⠄de╱Aura'
# signatur='🗣SL5⠠de╱Aura' # i like this 11.11.'25 09:58 Tue
#now (original:'jetzt', ).
#signatur=',🗣SL5。de╱Aura' # i like this 11.11.'25 09:58 Tue
signatur=''
signatur='🗣SL5net ⟫ Aura'
signatur1=f'{signatur}' # (Powered by

LANGUAGE_PREFIXES = {
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation",
    "ar": "تحدثت الترجمة",
    "ja": "話し言葉の翻訳",
    "de": "Sprachübersetzung",
    "DEFAULT": "" # Fallback
}




# Format: { "Regex-Pattern": ( "Signatur-Text", Cooldown_in_Sekunden ) }
SIGNATURE_MAPPING = {
    r"0 a\.d\.": ("SL5net >> Aura", 14401),        # 14401 = 4 h + 1 sec :D autocivp/moddata/autocivP_IconNames_README.txt
    r"Matrix|Discord": ("🗣SL5net ⟫ Aura", 3600),   # 1 Stunde für Chat
    r"Outlook|Mail": ("-- Sent via Aura --", 86400), # 1 Tag für E-Mails
    r"\|gmail": ("", 86400), # 1 Tag für E-Mails
    r"\.py|Konsole|kate|commander|Google AI Studio|google ai studio|google ai studio": ("", 999999),
    r".*": ("🗣[ SL5net Aura ]", 1800)             # 30 Min Fallback

}

TRANSLATION_ENGINE = "trans"  # "trans" (online) or "argos" (offline)
TRANSLATION_SHOW_TOOL_NOTE = True

# --- Update Configuration (if DEV_MODE = 0) ---
# Options:
#   "commits"  - Check for every new commit on your branch (nightly/development)
#   "releases" - Check only for official GitHub releases (stable)
#   False      - Disable update checks (offline default)
CHECK_FOR_UPDATES_ON_STARTUP = "commits"

# --- Language Model Preloading ---
# A list of Vosk model folder names to preload at startup if memory allows.

PRELOAD_MODELS = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD_MODELS = ["vosk-model-de-0.21"]
#PRELOAD_MODELS = ["vosk-model-de-tuda-0.6-900k"]

if current_user == 'SL5.de':
    PRELOAD_MODELS = ["vosk-model-de-0.21"]


if os.environ.get('CI') == 'true':
    # In CI alwais use the smaller english Modell
    PRELOAD_MODELS = ["vosk-model-small-en-us-0.15"]


LOWERCASE_WINDOW_TITLES = True  # Set to False to enable case-sensitive window matching


# config/settings.py

# ============================================================
# --- Text-to-Speech (TTS) Configuration ---
# ============================================================
# Master toggle for TTS subsystem (0 = disabled, 1 = enabled)
PLUGIN_HELPER_TTS_ENABLED = 1

# PRIMARY ENGINE SELECTION: 'Piper' or 'espeak'
USE_AS_PRIMARY_SPEAK = 'Piper'

# --- Piper Server Connection (optional: used when USE_AS_PRIMARY_SPEAK = 'Piper') ---
PIPER_SERVER_PATH = "~/projects/py/TTS"
PIPER_SERVER_HOST = "127.0.0.1"
PIPER_SERVER_PORT = 5002
PIPER_SERVER_URL = f"https://{PIPER_SERVER_HOST}:{PIPER_SERVER_PORT}/speak"
# PIPER_SERVER_URL = f"https://{PIPER_SERVER_HOST}:{PIPER_SERVER_PORT}/speak"
# Timeout Server-answer (in Sec):
PIPER_SERVER_TIMEOUT = 2.0

# Secondary Piper provider fallback (Wyoming protocol)

WYOMING_PIPER_HOST = "127.0.0.1"
WYOMING_PIPER_PORT = 10200

# --- General Fallback ---
# Fallback to espeak if Piper cannot be reached (0 = disabled, 1 = enabled)
USE_ESPEAK_FALLBACK = 1
ESPEAK_FALLBACK_AMPLITUDE = 80


AUDIO_GUIDANCE_ENABLED=True

INPUT_METHOD="dotool"

TRINO_ENABLED = False

# Admin Gateway: lightweight FastAPI service on ADMIN_GATEWAY_PORT.
# When enabled, stays always-on and spawns the Streamlit admin UI on demand.
# Allows cold-start access via browser bookmark without manual startup.
ADMIN_GATEWAY_ENABLED = True
ADMIN_GATEWAY_PORT = 8830

# text results that are stored on your computer can maybe read by other users on your computer.
# Where would you like to store unencrypted cache? For example, under Linux you can use the temporary directory, which is automatically deleted if the computer was rebooted (original:'unter linux können sie zum beispiel das temporäre verzeichnis verwenden welches automatisch gelöscht wird wenn der computer neu started' ).

# It is possible to keep the data encrypted if you put an encrypted folder config/maps/_yourdata in it, which is then only encrypted in a encrypted zip and not in a open copy there.
# This folder is automatically unpacked in before using (original:'dieser ordner wird automatisch ausgepackt' ). If you don't want them for a while, you have to delete them yourself (original:'eine zeitlang nicht wollen müssen sie sie selber löschen' ).
path_unencrypted_cash = 'data'




# --- LanguageTool Server ---
# Set to True to use an existing LT server. AT YOUR OWN RISK!
# The application will not start its own server and will not stop the external one.
USE_EXTERNAL_LANGUAGETOOL = False # Default: False

# URL for the external server if the option above is True.
EXTERNAL_LANGUAGETOOL_URL = "http://127.0.0.1:8081"

# config/settings.py
# Settings for our internal server (if used)


# --- Text Correction Settings ---
# This dictionary controls which categories of LanguageTool rules are enabled.
# The application will use these settings to enable/disable rule categories
# when checking text. Set a category to False to ignore its suggestions.

# if true call iteratively all rules
default_mode_is_all = True

# LT_SKIP_RATIO_THRESHOLD = 20
LT_SKIP_RATIO_THRESHOLD = 4
"""
Explanation of the Ratio Logic:
ratio = original_text_length / made_a_change: Calculates how many characters (on average) correspond to one change.

if ratio < lt_skip_ratio_threshold: If the ratio is low (less than the safe threshold), we skip LanguageTool.
"""

show_PLUGINS_ENABLED = True

show_PLUGINS_DISABLED = True



PLUGINS_ENABLED = {
    "standard_actions/count_loud": False,
    "standard_actions/wikipedia_local": False,
    "game": True,
    "empty_all": False,
    "1_collect_unmatched_training": True,
}

# Optional global rule/plugin exclusions (wildcards, 're:...', '!' allow overrides, '@timeout:Ns', '@event:...')
RULES_EXCLUDE = []


# count_loud▉



# needs restart. implemented in the python part:
ADD_TO_SENCTENCE = ". "
# set ADD_TO_SENCTENCE = "" when you dont want it.

FILE4REPLACEMENT_USE = True
FILE4REPLACEMENT_ALLOW_PATH_TRAVERSAL = False
FILE4REPLACEMENT_ALLOWED_PREFIXES = ('-', '.') # empty list/None = allow any non-alpha leading char. Default is ('-', '.')
FILE4REPLACEMENT_DENY_PREFIXES = (
    "/etc",
    "/proc",
    "/dev",
    "/var/lib",
    "/root",
    "C:\\Windows",
    "C:\\Program Files",
)

REMOVE_SPACES_BETWEEN_NUMBERS = 0
# or check the rules at the bottom: # config/maps/plugins/numbers_to_digits/de-DE/FUZZY_MAP_pre.py

# Recording & Transcription
SUSPICIOUS_TIME_WINDOW = 90
SUSPICIOUS_THRESHOLD = 3


# Default is SYSTEM_DEFAULT, can be set to an integer (device index)
# or a string

# Select the audio input source for the STT engine:
# ------------------------------------------------
# None:
# Standard mode. Uses the system's default input device (e.g., your headset).
#
# 'UNIFIED_AUDIO_INPUT':
# Advanced Linux-only mode. Captures both the microphone AND the desktop
# audio (extern use of Aura, system, Radio, TV … sounds) simultaneously.
# It creates a virtual "Unified_Sink" and manages routing automatically
# via 'pactl' (PulseAudio/PipeWire).
# Note: 🐧 On Linux, this will temporarily bridge your audio sources.

PRE_RECORDING_TIMEOUT = 12
# SPEECH_PAUSE_TIMEOUT = 0.6


# INITIAL_WAIT_TIMEOUT = initial_silence_timeout
# SPEECH_PAUSE_TIMEOUT = 2.0 # Standardwert
SPEECH_PAUSE_TIMEOUT = 1
# SPEECH_PAUSE_TIMEOUT = 999999
# Default value: 2


AUDIO_INPUT_DEVICE = 'SYSTEM_DEFAULT'
# AUDIO_INPUT_DEVICE = 'MIC_AND_DESKTOP'
# PRE_RECORDING_TIMEOUT = 12
# SPEECH_PAUSE_TIMEOUT = 5

# may set if you want to have permanent recording
# Safety limit (seconds) for standard mode (ignored if ENABLE_WAKE_WORD=True).
MAX_RECORDING_TIMEOUT = 60.0

# Hard limit (seconds) for wake-word/persistent mode (6h); 0 or None disables.
WAKE_WORD_MAX_RECORDING_TIMEOUT = MAX_RECORDING_TIMEOUT * 60 * 6



# SPEECH_PAUSE_TIMEOUT
# Lever to noticeably speed up Aura:
# Response time (key lever): Lower SPEECH_PAUSE_TIMEOUT in settings_local.py
# (e.g. 0.5 or 0.8). Aura starts processing sooner after a sentence, feeling
# immediately "snappy".



SAMPLE_RATE = 16000

# System
CRITICAL_THRESHOLD_MB = 1024 * 2

LANGUAGETOOL_PORT = 8082

# 8081 is for eg. used for LG by Eloquent. before it was 8082

# LanguageTool Server Configuration
LANGUAGETOOL_BASE_URL = f"http://127.0.0.1:{LANGUAGETOOL_PORT}"
LANGUAGETOOL_CHECK_URL = f"{LANGUAGETOOL_BASE_URL}/v2/check"
LANGUAGETOOL_RELATIVE_PATH = "LanguageTool-6.6/languagetool-server.jar"

# Bypassed during AURA_SELF_TEST_RUNNING or CLI/test output_dir_override (works with DEV_MODE = 1)
# Full-match rules in FUZZY_MAP_pre bypass Scratchpad and inject directly (e.g. commands/forms).
# Normal dictation, FUZZY_MAP rules, and non-fullmatch text route to Scratchpad.
# CLI/API requests with output_dir_override always bypass Scratchpad.
SCRATCHPAD_REVIEW_MODE_ENABLED = True
# SCRATCHPAD_REVIEW_MODE_ENABLED = False

# Initial LanguageTool mode for Scratchpad: "sync" | "async" | "skip"
SCRATCHPAD_INITIAL_LT_MODE = "async"

# Optional SQLite history suggestions in Scratchpad
SCRATCHPAD_HISTORY_ENABLED = True
# SCRATCHPAD_HISTORY_ENABLED = False
SCRATCHPAD_HISTORY_MAX_ENTRIES = 500
SCRATCHPAD_HISTORY_MIN_SIMILARITY = 55


NOTIFY_SEND_PATH = "/usr/bin/notify-send"
XDOTOOL_PATH = "/usr/bin/xdotool"

TRIGGER_FILE_PATH = "/tmp/sl5_record.trigger"

# Auto-detected Java path
# JAVA_EXECUTABLE_PATH = r"/usr/bin/java"

# needs NO restart. implemented in the sh part. TODO implemt for windows:
# use . for all Windows. Other examples:
# AUTO_ENTER_AFTER_DICTATION_REGEX_APPS = "."
AUTO_ENTER_AFTER_DICTATION_REGEX_APPS = "(ExampleAplicationThatNotExist)"
# TODO implement for windows


# Auto-detected Java path
JAVA_EXECUTABLE_PATH = r"/usr/bin/java"

LOG_delete_on_startup = True
LOG_in_selftest = False

# Trigger variant mode: "aura_and_auri" | "auri_only"
AURA_VARIANT_MODE = "aura_and_auri"

