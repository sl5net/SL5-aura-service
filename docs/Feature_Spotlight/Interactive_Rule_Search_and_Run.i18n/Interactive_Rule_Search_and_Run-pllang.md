> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Interaktywne Wyszukiwanie i Uruchamianie Reguł

Ten reflektor podkreśla interaktywny system wyszukiwania i wykonywania reguł, łączący polecenia głosowe, nawigację na żywo i natychmiastowe wykonanie.

## Podstawowe funkcje
[1] **Wyszukiwanie na żywo w dwóch panelach (`fzf`):** Lewe okienko filtruje pliki reguł; prawy panel wyświetla podgląd kontekstu liniowego za pomocą `preview_rule.py`.
[2] **Natychmiastowe wykonanie (`Enter` / `Ctrl+R`):** Natychmiast uruchamia wyodrębnione polecenie docelowe za pośrednictwem `run_palette_command.py` w tle.
[3] **Edycja bezpośrednia (`Ctrl+E`):** Uruchamia edytor (CudaText z `@line`, Kate/VS Code z `--line`) bezpośrednio w docelowej linii.
[4] **Klawisz skrótu do pływającego okna:** Powiązany z `Super+S` w celu zapewnienia szybkiego przepływu pracy w obszarze roboczym zintegrowanym z komputerem stacjonarnym.
[5] **Obsługa poleceń głosowych:** Liczne polecenia głosowe wstępnie konfigurują wzorce wyszukiwania w `search_rules.sh` w celu szybkiego, ukierunkowanego wyszukiwania.
[6] **Tworzenie reguły planu działania (`Ctrl+N`):** Tworzy lub dołącza regułę planu `FUZZY_MAP_pre.py` o zasięgu okna (z `__init__.py`, `_common_meta`, `only_in_windows` i `# EXAMPLE:`) z bieżącego monitu pod `config/maps/_privat/quick_rules/<app>/<lang>/` i otwiera ją w edytorze.
[7] **Reguły przypięte kontekstowo (`⭐[APP]`):** W `run_rule.sh` maksymalnie 3 reguły `only_in_windows` aktywnego okna (z priorytetem według najnowszej historii wykonywania) są oznaczone `⭐[APP]` i przypięte u góry, gdy zapytanie jest puste.

## Wsparcie wieloplatformowe
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** W pełni funkcjonalna implementacja z możliwością śledzenia historii i operacjami na schowku (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Narzędzie towarzyszące zapewniające lekkie możliwości wyszukiwania w terminalu.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




