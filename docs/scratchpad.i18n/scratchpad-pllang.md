> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# Tab- Toggle:

# Alt: 1- 9
Alt + 9 uruchamia wszystkie przyciski

# Tab: 1- 9
# # 9 uruchamia wszystkie przyciski

# NumPad: 1- 9
NumPad + 9 uruchamia wszystkie przyciski

# # Routing & Rule Behavior
- * * Ustawienia * *: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True` / `False`, aktywny nawet wtedy, gdy `DEV_MODE = 1`; pominięty podczas `AURA_SELF_TEST_RUNNING`) i `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` 124; `"async"` 124; `"skip"`).

- * * `FUZZY_MAP_pre` full-match * *: Bypass Scratchpad i injects directly (przydatne do komend i pól formularza).
- * * Normalna mowa & `FUZZY_MAP` * *: Otwiera lub dołącza do Scratchpad, gdy tryb przeglądu jest włączony.
- * * CLI / API (`output_dir_override`) * *: `/process_cli` żąda bajpasu Scratchpad i zapisu plików wyjściowych bezpośrednio.

