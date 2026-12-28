# AURA Review Scratchpad

Review buffer for inspecting and applying LanguageTool suggestions before injecting dictated text into the target window.

## Controls & Shortcuts

### Shortcut Modes (`Tab` cycle)
Press `Tab` (when suggestions are visible) or click the `[Tab: ...]` button to cycle modes:
- **Direct** (`[Tab: 0-9]`): press `0`-`9` directly.
- **Alt** (`[Tab: Alt+0-9]`): press `Alt+0`-`Alt+9` (`Option` on macOS).
- **NumPad** (`[Tab: NumPad]`): press NumPad digits `0`-`9`.

The selected `shortcut_mode` and `enter_submits` preference are persisted in `data/_scratchpad/state.json`.

### Suggestion & Action Keys
- **`1`-`8`**: Apply the corresponding LanguageTool suggestion button (also clickable by mouse; buttons wrap automatically across multiple rows).
- **`9` (`All`)**: Apply the first replacement of each match. Shown in the top header row next to the hint button only when more than one replaceable match exists.
- **`0` (`All & Inject`)**: Apply the first replacement of each match, inject text, and close. When no matches exist, the header displays `Alt+0: Inject` in `alt` mode or `Inject & Close` in other modes.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` on macOS)**: Inject and close (click the top-left hint button to toggle whether `Enter` submits or inserts a newline).
- **`Esc` / `Discard`**: Close the scratchpad without injecting.

## Routing & Rule Behavior
- **Settings**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, active even when `DEV_MODE = 1`; bypassed during `AURA_SELF_TEST_RUNNING`) and `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- **`FUZZY_MAP_pre` full-match**: Bypasses Scratchpad and injects directly (useful for commands and form fields).
- **Normal speech & `FUZZY_MAP`**: Opens or appends to Scratchpad when Review Mode is enabled.
- **CLI / API (`output_dir_override`)**: `/process_cli` requests bypass Scratchpad and write output files directly.

## Cross-Platform Notes
- **Modifier keys** (`scripts/py/func/scratchpad/modifier_state.py`): Pure `is_ctrl_pressed` and `is_alt_pressed` helpers map `Control` and `Alt` per platform (Linux `Mod1` Alt, Windows `0x20000` Alt while ignoring NumLock `0x0008`, macOS `0x0008` Command as Ctrl and `0x0010` Option as Alt).
- **Button colors** (`scripts/py/func/scratchpad/create_action_button.py`): Keeps `tk.Button` unchanged on Linux/Windows and uses a clickable/hoverable `tk.Label` on macOS so custom dark-theme colors stay readable under Aqua Tk.
- **UI fonts** (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` and `get_ui_font` helpers return `"Sans"` on Linux, `"Segoe UI"` on Windows, and `"Helvetica"` on macOS.
- macOS and Windows code paths are separated via an explicit `platform` parameter for unit testing and have not yet been runtime-tested on those operating systems.

## Known Limitations
- **Color emoji rendering on Linux/X11**: Tcl/Tk `8.6.16` on X11 has limited color emoji rendering inside `tkinter.Text`, depending on fontconfig fallback. Non-BMP UTF-8 characters (such as `U+1F5E3`) are still preserved internally and injected correctly into the target window.

