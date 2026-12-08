> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Interaktywne Wyszukiwanie i Uruchamianie Reguł

Ten reflektor podkreśla interaktywny system wyszukiwania i wykonywania reguł, łączący polecenia głosowe, nawigację na żywo i natychmiastowe wykonanie.

# # Główne cechy
[1] * * Dual- Pane Live Search (`fzf`): * * Lewa płyta filtruje pliki reguły; prawy panel wyświetla podgląd kontekstu line- poprzez `preview_rule.py`.
[2] * * Natychmiastowe egzekucje (`Enter` / `Ctrl+R`): * * Prowadzi ekstrahowane polecenie docelowe natychmiast poprzez `run_palette_command.py` w tle.
[3] * * Edycja bezpośrednia (`Ctrl+E`): * * Otwiera edytor (CudaText z `@line`, kod Kate / VS z `--line`) bezpośrednio na linii docelowej.
[4] * * Pływający klucz do okna: * * Związany z `Super+S` zapewnia szybki, zintegrowany z pulpitem obieg roboczy.
[5] * * Voice- Command powered: * * Liczne komendy głosowe prekonfigurują wzorce wyszukiwania w `search_rules.sh` dla szybkich, ukierunkowanych przeglądów.
[6] * * Stworzenie zasady planu (`Ctrl+N`): * * Tworzy lub uzupełnia okienny schemat `FUZZY_MAP_pre.py` (z `__init__.py`, `_common_meta`, `only_in_windows` i `# EXAMPLE:`) z bieżącego impulsu pod `config/maps/_privat/quick_rules/<app>/<lang>/` i otwiera go w edytorze.

## Wsparcie wieloplatformowe
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** W pełni funkcjonalna implementacja z możliwością śledzenia historii i operacjami na schowku (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Narzędzie towarzyszące zapewniające lekkie możliwości wyszukiwania w terminalu.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




