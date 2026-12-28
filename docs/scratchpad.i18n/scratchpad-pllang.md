> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURA Review Scratchpad

Przegląd bufora do kontroli i stosowania sugestii LanguageTool przed wstrzyknięciem dyktowanego tekstu do okna docelowego.

# # Sterowanie i skróty

# # # Tryby skrótu (cykl `Tab`)
Naciśnij `Tab` (gdy widoczne są sugestie) lub kliknij przycisk `[Tab: ...]`, aby wybrać tryb cyklu:
- * * Direct * * (`[Tab: 0-9]`): naciśnij `0`- `9` bezpośrednio.
- * * Alt * * (`[Tab: Alt+0-9]`): naciśnij `Alt+0`- `Alt+9` (`Option` na MacOS).
- * * NumPad * * (`[Tab: NumPad]`): naciśnij NumPad cyfry `0`- `9`.

Wybrane preferencje `shortcut_mode` i `enter_submits` utrzymują się w `data/_scratchpad/state.json`.

# # # Sugestion & Action Keys
- * * `1`- `8` * *: Zastosuj odpowiedni przycisk sugestii LanguageTool (także można kliknąć myszką; przyciski zwijają się automatycznie w wielu wierszach).
- * * `9` (`All`) * *: Zastosuj pierwszą wymianę każdego meczu. Pokazane w górnym wierszu nagłówka obok przycisku podpowiedzi tylko wtedy, gdy istnieje więcej niż jeden wymienny mecz.
- * * `0` (`All & Inject`) * *: Zastosować pierwszą wymianę każdego dopasowania, tekst wstrzyknięcia i zamknąć. Gdy nie ma dopasowań, nagłówek wyświetla `Alt+0: Inject` w trybie `alt` lub `Inject & Close` w innych trybach.
- * * `Enter` / `Ctrl+Enter` (`Cmd+Enter` na MacOS) * *: Wstrzykiwać i zamykać (kliknij górny lewy przycisk wskazujący, aby przełączyć czy `Enter` przedstawia lub wprowadza nową linię).
- * * `Esc` / `Discard` * *: Zamknąć podkładkę bez wstrzykiwania.

# # Routing & Rule Behavior
- * * Ustawienia * *: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True` / `False`, aktywny nawet wtedy, gdy `DEV_MODE = 1`; pominięty podczas `AURA_SELF_TEST_RUNNING`) i `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` 124; `"async"` 124; `"skip"`).

- * * `FUZZY_MAP_pre` full-match * *: Bypass Scratchpad i injects directly (przydatne do komend i pól formularza).
- * * Normalna mowa & `FUZZY_MAP` * *: Otwiera lub dołącza do Scratchpad, gdy tryb przeglądu jest włączony.
- * * CLI / API (`output_dir_override`) * *: `/process_cli` żąda bajpasu Scratchpad i zapisu plików wyjściowych bezpośrednio.

# # Cross- Platform Notes
- * * Modifier keys * * (`scripts/py/func/scratchpad/modifier_state.py`): Pure `is_ctrl_pressed` and `is_alt_pressed` helps map `Control` and `Alt` per platform (Linux `Mod1` Alt, Windows `0x20000` Alt podczas ignorowania NumLock `0x0008`, MacOS `0x0008` Polecenie jako Ctrl i `0x0010` Opcja jako Alt).
- * * Kolory przycisków * * (`scripts/py/func/scratchpad/create_action_button.py`): Keeps `tk.Button` bez zmian na Linuksie / Windows i używa klikalnego / podnośnego `tk.Label` na MacOS tak więc niestandardowe kolory ciemnego motywu pozostają czytelne pod Aqua Tk.
- * * UI fonts * * (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` and `get_ui_font` helps return `"Sans"` on Linux, `"Segoe UI"` on Windows oraz `"Helvetica"` on macOS.
- Ścieżki kodu MacOS i Windows są oddzielone wyraźnym parametrem `platform` do testowania jednostek i nie zostały jeszcze przetestowane na tych systemach operacyjnych.

Znane ograniczenia
- * * Color emoji rendering on Linux / X11 * *: Tcl / Tk `8.6.16` na X11 ma ograniczony kolor emoji renderowania wewnątrz `tkinter.Text`, w zależności od fontconfig fallback. Non-BMP UTF- 8 znaków (takich jak `U+1F5E3`) są nadal konserwowane wewnętrznie i prawidłowo wstrzykiwane do okna docelowego.

