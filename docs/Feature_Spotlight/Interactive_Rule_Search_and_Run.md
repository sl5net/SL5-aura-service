# Interactive Rule Search & Run

This spotlight highlights the interactive rule-searching and execution system, bridging vocal commands, live navigation, and instant execution.

## Core Features
[1] **Dual-Pane Live Search (`fzf`):** Left pane filters rule files; right pane displays line-context preview via `preview_rule.py`.
[2] **Instant Executions (`Enter` / `Ctrl+R`):** Runs the extracted target command instantly via `run_palette_command.py` in the background.
[3] **Direct Editing (`Ctrl+E`):** Launches the editor (CudaText with `@line`, Kate/VS Code with `--line`) directly at the targeted line.
[4] **Floating Window Hotkey:** Bound to `Super+S` for a fast, desktop-integrated workspace workflow.
[5] **Voice-Command Powered:** Numerous voice commands pre-configure search patterns in `search_rules.sh` for fast, targeted lookups.
[6] **Blueprint Rule Creation (`Ctrl+N`):** Creates or appends a window-scoped `FUZZY_MAP_pre.py` blueprint rule (with `__init__.py`, `_common_meta`, `only_in_windows`, and `# EXAMPLE:`) from the current prompt under `config/maps/_privat/quick_rules/<app>/<lang>/` and opens it in your editor.
[7] **Context-Pinned Rules (`⭐[APP]`):** In `run_rule.sh`, up to 3 active-window `only_in_windows` rules (prioritized by recent execution history) are marked with `⭐[APP]` and pinned at the top when the query is empty.

## Cross-Platform Support
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Fully-featured implementation with history tracking and clipboard operations (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Companion tool providing lightweight terminal search capabilities.

![Interactive Rule Search Console](./assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](./assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](./assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




