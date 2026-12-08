> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Pesquisa de Regras Interativa e Execução

Este holofote destaca o sistema interativo de busca e execução de regras, conectando comandos vocais, navegação ao vivo e execução instantânea.

# # Características Principais
[1] **Pesquisa ao vivo com dupla duração (`fzf`):** Os ficheiros de regras dos filtros do painel esquerdo; o painel direito mostra a antevisão do contexto de linha através do `preview_rule.py`.
[2] **Execuções instantâneas (`Enter` / `Ctrl+R`):** Executa o comando alvo extraído instantaneamente via `run_palette_command.py` em segundo plano.
[3] **Edição Direta (`Ctrl+E`):** Lança o editor (CudaText com `@line`, Kate/VS Code com `--line`) diretamente na linha alvo.
[4] ** Tecla de atalho da janela flutuante:** Limite para `Super+S` para um fluxo de trabalho rápido e integrado ao desktop.
[5] ** Powered Voice-Command:** Numerosos comandos de voz pré-configuram padrões de pesquisa em `search_rules.sh` para pesquisas rápidas e direcionadas.
[6] ** Criação de regras de impressão azul (`Ctrl+N`):** Cria ou adiciona uma regra de projeto `FUZZY_MAP_pre.py` (com `__init__.py`, `_common_meta`, `only_in_windows` e `# EXAMPLE:`) a partir do prompt atual sob `config/maps/_privat/quick_rules/<app>/<lang>/` e o abre em seu editor.

## Suporte Multiplataforma
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Implementação completa com rastreamento de histórico e operações de área de transferência (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Ferramenta complementar que fornece capacidades leves de busca no terminal.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




