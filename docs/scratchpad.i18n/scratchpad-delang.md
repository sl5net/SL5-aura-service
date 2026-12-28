> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

#AURA Review Scratchpad

Überprüfen Sie den Puffer zum Überprüfen und Anwenden von LanguageTool-Vorschlägen, bevor Sie diktierten Text in das Zielfenster einfügen.

## Kontrollen & Abkürzungen

### Shortcut Modes (`Tab` Zyklus)
Drücken Sie `Tab` (wenn Vorschläge sichtbar sind) oder klicken Sie auf die Schaltfläche `[Tab: ...]`, um den Zyklusmodus zu aktivieren:
- **Direkt** (`[Tab: 0-9]`): drücken Sie direkt `0`-`9`.
- **Alt** (`[Tab: Alt+0-9]`): drücken Sie `Alt+0`-`Alt+9` (`Option` auf macOS).
- **NumPad** (`[Tab: NumPad]`): NumPad-Ziffern `0`-`9` drücken.

Die ausgewählten Präferenzen `shortcut_mode` und `enter_submits` werden in `data/_scratchpad/state.json` beibehalten.

### Suggestion & Action Keys
- **`1`-`8`**: Wenden Sie die entsprechende LanguageTool-Vorschlagsschaltfläche an (auch mit der Maus anklickbar; Schaltflächen werden automatisch über mehrere Zeilen hinweg gewickelt).
- **`9` (`All`)**: Wenden Sie den ersten Ersatz für jedes Spiel an. In der oberen Kopfzeile neben der Hinweistaste nur angezeigt, wenn mehr als eine austauschbare Übereinstimmung vorhanden ist.
- **`0` (`All & Inject`)**: Wenden Sie den ersten Ersatz für jedes Match an, injizieren Sie Text und schließen Sie. Wenn keine Übereinstimmungen vorhanden sind, zeigt der Header `Alt+0: Inject` im `alt`-Modus oder `Inject & Close` in anderen Modi an.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` auf macOS)**: Injizieren und schließen (klicken Sie auf den oberen linken Hinweis-Button, um umzuschalten, ob `Enter` eine neue Zeile sendet oder einfügt).
- **`Esc` / `Discard`**: Schließen Sie das Scratchpad ohne Injektion.

Routing & Regelverhalten
- **Einstellungen**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, aktiv, auch wenn `DEV_MODE = 1`; während `AURA_SELF_TEST_RUNNING` umgangen) und `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` | `"async"` | `"skip"`).

- **`FUZZY_MAP_pre` Full-Match**: Umgeht Scratchpad und injiziert direkt (nützlich für Befehle und Formularfelder).
- **Normale Rede & `FUZZY_MAP`**: Öffnet oder fügt Scratchpad hinzu, wenn der Überprüfungsmodus aktiviert ist.
- **CLI / API (`output_dir_override`)**: `/process_cli` fordert, Scratchpad zu umgehen und Ausgabedateien direkt zu schreiben.

## Cross-Platform Notes
- **Modifier Keys** (`scripts/py/func/scratchpad/modifier_state.py`): Reine `is_ctrl_pressed`- und `is_alt_pressed`-Helfer kartieren `Control` und `Alt` pro Plattform (Linux `Mod1` Alt, Windows `0x20000`) Alt, während Sie NumLock `0x0008`, macOS `0x0008` Command als Strg und `0x0010` Option als Alt ignorieren.
- **Knopffarben** (`scripts/py/func/scratchpad/create_action_button.py`): Behält `tk.Button` unter Linux/Windows unverändert und verwendet ein anklickbares/hoverables `tk.Label` unter macOS, so dass benutzerdefinierte Farben mit dunklem Thema unter Aqua Tk lesbar bleiben.
- **UI-Schriften** (`scripts/py/func/scratchpad/ui_font.py`): Reine `resolve_ui_font_family` und `get_ui_font` Helfer geben `"Sans"` unter Linux, `"Segoe UI"` unter Windows und `"Helvetica"` unter macOS zurück.
- macOS- und Windows-Codepfade werden über einen expliziten `platform`-Parameter für Unit-Tests getrennt und wurden auf diesen Betriebssystemen noch nicht laufzeitgetestet.

## Bekannte Grenzen
- **Farb-Emoji-Rendering unter Linux/X11**: Tcl / Tk `8.6.16` auf X11 hat eine begrenzte Farb-Emoji-Rendering in `tkinter.Text`, je nach fontconfig Fallback. Nicht-BMP-UTF-8-Zeichen (wie `U+1F5E3`) bleiben intern erhalten und werden korrekt in das Zielfenster eingespeist.

