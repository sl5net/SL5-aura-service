> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Interaktive Regel-Suche & Ausführen

Dieser Scheinwerfer hebt das interaktive Regel-Such- und Ausführungssystem hervor, das Sprachbefehle, Live-Navigation und sofortige Ausführung verbindet.

## Kernmerkmale
[1] **Dual-Pane Live Search (`fzf`):** Linksbereich filtert Regeldateien; rechtsbereich zeigt die Zeilenkontextvorschau über `preview_rule.py` an.
[2] ** Sofortige Ausführung (`Enter` / `Ctrl+R`):** Führt den extrahierten Zielbefehl sofort über `run_palette_command.py` im Hintergrund aus.
[3] **Direct Editing (`Ctrl+E`):** Startet den Editor (CudaText mit `@line`, Kate/VS Code mit `--line`) direkt an der Ziellinie.
[4] **Floating Window Hotkey:** Gebunden an `Super+S` für einen schnellen, desktop-integrierten Workspace-Workflow.
[5] **Voice-Command Powered:** Zahlreiche Sprachbefehle vorkonfigurieren Suchmuster in `search_rules.sh` für schnelle, zielgerichtete Lookups.
[6] **Blueprint Rule Creation (`Ctrl+N`):** Erstellt oder fügt eine fenstergesteuerte `FUZZY_MAP_pre.py`-Blueprint-Regel (mit `__init__.py`, `_common_meta`, `only_in_windows` und `# EXAMPLE:`) aus der aktuellen Eingabeaufforderung unter `config/maps/_privat/quick_rules/<app>/<lang>/` an und öffnet sie in Ihrem Editor.

## Plattformübergreifende Unterstützung
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Vollständig funktionsfähige Implementierung mit Verlaufsspeicherung und Zwischenablage-Operationen (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Begleitwerkzeug, das leichte Terminal-Suchfunktionen bietet.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




