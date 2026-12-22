> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Interaktive Regel-Suche & Ausführen

Dieser Scheinwerfer hebt das interaktive Regel-Such- und Ausführungssystem hervor, das Sprachbefehle, Live-Navigation und sofortige Ausführung verbindet.

## Kernfunktionen
[1] **Dual-Pane Live Search (`fzf`):** Linker Bereich filtert Regeldateien; Im rechten Bereich wird eine Zeilenkontextvorschau über `preview_rule.py` angezeigt.
[2] **Sofortige Ausführungen (`Enter` / `Ctrl+R`):** Führt den extrahierten Zielbefehl sofort über `run_palette_command.py` im Hintergrund aus.
[3] **Direkte Bearbeitung (`Ctrl+E`):** Startet den Editor (CudaText mit `@line`, Kate/VS Code mit `--line`) direkt in der Zielzeile.
[4] **Floating Window Hotkey:** An `Super+S` gebunden für einen schnellen, in den Desktop integrierten Arbeitsablauf.
[5] **Sprachbefehlsgesteuert:** Zahlreiche Sprachbefehle konfigurieren Suchmuster in `search_rules.sh` für schnelle, gezielte Suchvorgänge vor.
[6] **Erstellung einer Blueprint-Regel (`Ctrl+N`):** Erstellt oder hängt eine fensterbezogene `FUZZY_MAP_pre.py`-Blueprint-Regel (mit `__init__.py`, `_common_meta`, `only_in_windows` und `# EXAMPLE:`) aus der aktuellen Eingabeaufforderung unter `config/maps/_privat/quick_rules/<app>/<lang>/` an und öffnet sie in Ihrem Editor.
[7] **Kontextangeheftete Regeln (`⭐[APP]`):** In `run_rule.sh` werden bis zu drei aktive Fenster-`only_in_windows`-Regeln (priorisiert nach aktuellem Ausführungsverlauf) mit `⭐[APP]` markiert und oben angeheftet, wenn die Abfrage leer ist.

## Plattformübergreifende Unterstützung
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Vollständig funktionsfähige Implementierung mit Verlaufsspeicherung und Zwischenablage-Operationen (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Begleitwerkzeug, das leichte Terminal-Suchfunktionen bietet.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




