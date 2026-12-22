> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Pesquisa de Regras Interativa e Execução

Este holofote destaca o sistema interativo de busca e execução de regras, conectando comandos vocais, navegação ao vivo e execução instantânea.

## Recursos principais
[1] **Pesquisa ao vivo de painel duplo (`fzf`):** O painel esquerdo filtra arquivos de regras; o painel direito exibe a visualização do contexto da linha via `preview_rule.py`.
[2] **Execuções instantâneas (`Enter` / `Ctrl+R`):** Executa o comando de destino extraído instantaneamente via `run_palette_command.py` em segundo plano.
[3] **Edição Direta (`Ctrl+E`):** Inicia o editor (CudaText com `@line`, Kate/VS Code com `--line`) diretamente na linha de destino.
[4] **Tecla de atalho de janela flutuante:** Vinculada ao `Super+S` para um fluxo de trabalho de espaço de trabalho rápido e integrado à área de trabalho.
[5] **Ativado por comando de voz:** Vários comandos de voz pré-configuram padrões de pesquisa no `search_rules.sh` para pesquisas rápidas e direcionadas.
[6] **Criação de regra de blueprint (`Ctrl+N`):** Cria ou anexa uma regra de blueprint `FUZZY_MAP_pre.py` com escopo de janela (com `__init__.py`, `_common_meta`, `only_in_windows` e `# EXAMPLE:`) a partir do prompt atual em `config/maps/_privat/quick_rules/<app>/<lang>/` e abre-o em seu editor.
[7] **Regras fixadas no contexto (`⭐[APP]`):** No `run_rule.sh`, até 3 regras `only_in_windows` de janela ativa (priorizadas pelo histórico de execução recente) são marcadas com `⭐[APP]` e fixadas na parte superior quando a consulta está vazia.

## Suporte Multiplataforma
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** Implementação completa com rastreamento de histórico e operações de área de transferência (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`):** Ferramenta complementar que fornece capacidades leves de busca no terminal.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




