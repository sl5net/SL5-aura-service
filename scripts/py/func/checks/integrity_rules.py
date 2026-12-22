# scripts/py/func/checks/integrity_rules.py

"""
This file defines critical code fragments that must exist in specific files.
The integrity checker will verify their presence on startup in DEV_MODE.
If a check fails, the application will exit to prevent running with broken logic.

Format:
{
    "path/to/file_relative_to_project_root.py": [
        "exact_code_fragment_to_find",
        "another_fragment_for_the_same_file"
    ]
}
"""

UNSAFE_LINE_STARTS = [
    "from config.settings_local import",
    "from config.settings import",
    "from config import",
    "import config.settings_local",
]



# 11:05:48,817 - CRITICAL - FATAL SECURITY CHECK FAILED!
# 11:05:48,817 - CRITICAL -   File: /home/seeh/projects/py/STT/.venv/lib/python3.13/site-packages/websockets/version.py:34
# 11:05:48,817 - CRITICAL - ❌ Forbidden Pattern detected: 'pathlib.Path'
FORBIDDEN_PATTERNS = [
    ".../",
    # "}...",
    "...{",
    '..."',
    "if settings.DEV_MODE_memory:",
    "subprocess.run(['dotool'], input=command, text=True)",
    # "pathlib.Path",
    "if settings.DEV_MODE_all_processing:",
    "= getattr(SEQUENCE_LOCK, 'execute_only', False)",
    'AutoHotkey.exe" "%',
    "sudo pacman -Syu",
    "apt-get upgrade -y",
    "apt full-upgrade -y",
    # macOS / Homebrew related forbidden patterns:
    "brew update",
    "brew upgrade",
    "brew upgrade --casks",
    "brew upgrade --all",
    # system software updates / macOS installer:
    "softwareupdate -i -a",
    "softwareupdate --install --all",
    "sudo softwareupdate -i -a",
    "sudo /usr/sbin/softwareupdate -i -a",
    "sudo installer -pkg",
    "|)",
    "(|",
]



INTEGRITY_CHECKS = {

    'config/maps/plugins/game/0ad/0ad_actions.py': [
        "subprocess.run(['dotool'], input=command, text=True, check=True)",
        # "raise Exception('",
    ],

    'config/maps/plugins/1_collect_unmatched_training/collect_unmatched.py': [
        "sys.path.insert(0, str(Path(__file__).parent / 'helpers'))",
        "{__name__}.log",
        "raise Exception('",
    ],

    '.gitignore': [
        'data/**/_*',
        'config/maps/**/_*',
        'config/maps/**/.*',
    ],

    'aura_engine.py': [
        'from scripts.py.bootstrap_venv import bootstrap_hello',
        'bootstrap_hello()',
        'atexit.register(stop_audio_manager)'
    ],


    'README.md': [
        'setup/windows11_setup.ps1',
        'https://www.autohotkey.com/',
        './scripts/restart_venv_and_run-server.sh',
        'start_aura.bat',
        'https://github.com/hluk/CopyQ',
        'touch /tmp/sl5_record.trigger',
        'c:/tmp/sl5_record.trigger',
        'config/settings_local.py_Example.txt',
        'config/settings_local.py',
        'config/settings.py',
        'setup/setup.bat',
        'https://github.com/sl5net/SL5-aura-service/actions/workflows/windows11_setup_bat.yml',
        'update.bat',
        'aura_engine.py',
        'get_suggestions.py',
        'type_watcher.ahk',
        'trigger-hotkeys.ahk',
        '![pydeps -v -o dependencies.svg scripts/py/func/main.py](doc_sources/dependencies.svg)',
        'https://github.com/sl5net/SL5-aura-service/releases/tag/v0.2.0.1',
        '[![ko-fi](https://storage.ko-fi.com/cdn/useruploads/C0C445TF6/qrcode.png?v=5151393b-8fbb-4a04-82e2-67fcaea9d5d8?v=2)](https://ko-fi.com/C0C445TF6)',
        '`mv vosk-model-*.zip models/`'
    ],

    # Enable pipefail so failed downloads via curl do not report false success with BSD tar on macOS (s,27.9.26 17:51 Sun)
    'web_install.sh': [
        "set -eo pipefail",
    ],

    # scripts/py/func/checks/integrity_rules.py:53
    'setup/install_ahk_copyq.ps1': [
        "AuraDictation_Hotkeys",
    ],

    'start_aura.bat': [
        r".venv\Scripts\activate",
        "start_aura.ps1",
        r"log\aura_engine.log",
        '"%CI%"=="true"',
        'start "" "%AHK_EXE%" "%~dp0',
        "AuraDictation_Hotkeys",
        "trigger-hotkeys.ahk",
        "type_watcher.ahk",
        "notification_watcher.ahk",
        'powershell -Command "Start-Process cmd -ArgumentList \'/c, """%~f0"""\' -Verb RunAs"',
        r'call .venv\Scripts\activate',
    ],




    # 'start_aura.bat': [
    #     "start_aura.ps1",
    #     "log\\aura_engine.log",
    #     '"%CI%"=="true"',
    #     'start "" "%AHK_EXE%" "%~dp0',
    #     "AuraDictation_Hotkeys",
    #     "trigger-hotkeys.ahk",
    #     "type_watcher.ahk",
    #     "notification_watcher.ahk",
    #     'powershell -Command "Start-Process cmd -ArgumentList \'/c, """%~f0"""\' -Verb RunAs"',
    # ],

    'scripts/infra/requirements/requirements.txt': [

        "comtypes==1.4.11; sys_platform == 'win32'",
        "pycaw==20240210; sys_platform == 'win32'",
        
        "fasttext-wheel==0.9.2; sys_platform == 'win32'",
        "fasttext==0.9.3; sys_platform != 'win32'",
    ],

    'tools/download_all_packages.py': [
        "nargs='*'",
        'default=[]',
    ],

    # don't use . notation in this settings part. if we don't hava s settings part we need delete following checks:
    'config/settings.py': [
        "game",
        '"standard_actions/wikipedia_local": False,',
        '"empty_all": False,'
    ],

    # don't use . notation in this settings part. if we don't hava s settings part we need delete following checks:
    'config/settings_local.py': [
        "game",
        '"standard_actions/wikipedia_local": True,',
    ],

    'scripts/search_rules/search_rules.sh': [
        r'--bind="ctrl-g',
    ],
    'scripts/search_rules/run_rule.sh': [
        r'--bind="ctrl-backspace:backward-kill-word"',
        r'--bind="ctrl-delete:kill-word"',
        r'--bind="ctrl-left:backward-word"',
        r'--bind="ctrl-right:forward-word"',
        r'--bind="right-click:execute-silent',
        r'--bind="ctrl-up:up+up+up+up+up"',
        r'--bind="ctrl-down:down+down+down+down+down"',
        r'--bind="home:beginning-of-line"',
        r'--bind="end:end-of-line"',
        r'--bind="double-click:execute-silent',
        r'--bind="alt-i:execute-silent',
        r'--bind="ctrl-g:execute-silent',
    ],

    'scripts/search_rules/func/common/preview_rule.py': [
        r"{COLOR_RED}⚠ EXAMPLE '{example}' not match Regex{COLOR_RESET}",
        r'print(f"🗺️ …/{get_proot_display()} | Alt+E: +EXAMPLE")',
        # 'print("📜 ※.punct ⚙️pre 📄post | 〃same")',
        r'print(f"📜 F1📜 Alt+G{icon_g} Alt+F{icon_f} Alt+I{icon_i} Alt+U{icon_u} Ctrl+L{icon_l}',
        'print("📜 Alt+R:ResetPROOT 2xClick:SetPROOT RClick:Up")',
        # r'print("Ctrl+E:Edit | Ctrl+R:RunPrompt | Ctrl+G:GitHub | Ctrl+Z/Y:History")',
        r'print(f"🔴{active_win}',
        'print("F1: show 📜 Legend")',
    ],

    #     logger.info(f"Using timeouts: Initial Wait={INITIAL_WAIT_TIMEOUT}s, Speech Pause={SPEECH_PAUSE_TIMEOUT}s")
#         'logger.info(f"initial_timeout , timeout: {initial_silence_timeout} , {SPEECH_PAUSE_TIMEOUT}")',
#         'logger.info(f"⏹️ Loop finished (timeout of {current_timeout:.1f}s reached).")',
    "scripts/py/func/transcribe_audio_with_feedback.py": [
        'logger.info(f"initial_timeout , timeout: {initial_silence_timeout} , {SPEECH_PAUSE_TIMEOUT}")',
        'f"⏹️ Loop finished (timeout of {current_timeout:.1f}s reached)."',
        '        return audio_np[::3, 0].tobytes()',
        '        audio_np = np.frombuffer(raw_data, dtype=np.int16)',
        'device_id = get_device_id(device_name,logger)',
        # "blocksize=4000"
    ],

    "scripts/py/func/audio_manager.py": [
        "if not settings.PLUGIN_HELPER_TTS_ENABLED:",
        "buffer=512",
    ],



    'scripts/py/func/handle_trigger.py': [
        'info("🎬🏁 Trigger received',
        '🎬⏹️ Manual 🛑 stop trigger detected. Signaling session to end.',
        "Processing chunk:",
        "Gracefully exiting recording loop.",
        "Finalizing recording session:",
    ],



    "scripts/type_watcher/type_watcher.sh": [
        "printf 'type %s",
        "LC_ALL=C.UTF-8 timeout 1 xdotool key --delay 100 Return"
    ],

    "scripts/py/func/checks/self_tester.py": [
        "{failed_count} Tests",
    ],

    "scripts/py/func/model_manager.py": [
        "Reactive Loading" ,
        'Memory Monitoring' ,
        'Proactive Unloading'
    ],

    "scripts/py/func/get_active_window_title.py": [
        "0o600)"
    ],
    # Path(X11_CACHE_FILE).chmod(0o600)
    # or
    # os.chmod(X11_CACHE_FILE, 0o600)


    # Protects the regex substitution logic in the main processing function.
    # germen umlauts needs this to could read correct for e.g. from script like autokey
    # Ensures critical text processing logic is present.
    "scripts/py/func/process_text_in_background.py": [
        ".config.dynamic_settings import settings",
        "new_text = re.sub(",
        'encoding="utf-8-sig"',
        'f"✅ Background processing for',
        'f"✅ 💾 THREAD: Successfully wrote to '
    ],
    # settings import is important! check the first rule in self_tester and try to change it'

    "config/maps/plugins/z_fallback_llm/de-DE/radio_deep_dive.py": [
        'espeak-ng',
        'lstrip("/docs/',
    ],


    # --- Start of Ensures language selection is included ---

    "scripts/activate-venv_and_run-server.sh": [
        'if [ -f "$HOME/.Xauthority" ]; then export XAUTHORITY="$HOME/.Xauthority"; else XAUTH_TMP=$(ls -t /tmp/xauth_* 2>/dev/null | head -n 1); [ -n "$XAUTH_TMP" ] && export XAUTHORITY="$XAUTH_TMP"',
        '$HOME/.Xauthority',
        '/tmp/xauth_* 2',
        '$XAUTH_TMP',
        'export XAUTHORITY="$XAUTH_TMP"',
    ],

    # should_remove_zips_after_unpack=true It's eventually useful to have it sometimes longer but maybe not online and not at costumers

    # Ensures language selection is included in the macOS setup.
    # "setup/macos_setup.sh": [
    #     'source "scripts/sh/get_lang.sh"',
    # ], 

    "setup/helpers/linux_mac/distros/macos_setup.sh": [
         'venv/bin/python scripts/py/setup_config.py ||',
    ],


    # Ensures language selection is included in the Ubuntu setup.
    # "setup/ubuntu_setup.sh": [
    #     'source "scripts/sh/get_lang.sh"',
    # ],

    # Ensures language selection is included in the Ubuntu setup.
     "setup/helpers/linux_mac/distros/ubuntu_setup.sh": [
         'venv/bin/python scripts/py/setup_config.py ||',
    ],


    # Ensures language selection is included in the Manjaro/Arch setup.
    # "setup/manjaro_arch_setup.sh": [
    #     'source "scripts/sh/get_lang.sh"',
    # ],

    # Ensures language selection is included in the Manjaro/Arch setup.
    "setup/helpers/linux_mac/distros/manjaro_arch_setup.sh": [
         'venv/bin/python scripts/py/setup_config.py ||',
     ],


    # Ensures language selection is included in the Windows setup.
    "setup/windows11_setup.ps1": [
        'setup_initial_model.py',
    ],

    # --- End of Ensures language selection is included ---

}
