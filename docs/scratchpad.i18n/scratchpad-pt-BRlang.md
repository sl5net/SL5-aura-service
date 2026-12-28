> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURA Review Scratchpad

Reveja buffer para inspecionar e aplicar sugestões do LinguageTool antes de injetar texto ditado na janela de destino.

# # Controla & Atalhos

## # Modos de atalho (ciclo `Tab`)
Pressione `Tab` (quando as sugestões são visíveis) ou clique no botão `[Tab: ...]` para modos de ciclo:
- **Direto** (`[Tab: 0-9]`): pressione `0`-`9` diretamente.
- **Alt** (`[Tab: Alt+0-9]`): pressione `Alt+0`-`Alt+9` (`Option` em macOS).
- **NumPad** (`[Tab: NumPad]`): pressione NumPad dígitos `0`-`9`.

As preferências `shortcut_mode` e `enter_submits` selecionadas são mantidas em `data/_scratchpad/state.json`.

## # Sugestões & Chaves de Ação
- **`1`-`8`**: Aplicar o botão de sugestão correspondente do LinguageTool (também clicável pelo rato; os botões envolvem automaticamente várias linhas).
- **`9` (`All`)**: Aplicar a primeira substituição de cada jogo. Mostrado na linha do cabeçalho superior ao lado do botão de dica apenas quando existir mais de uma correspondência substituível.
- **`0` (`All & Inject`)**: Aplicar a primeira substituição de cada combinação, injetar texto e fechar. Quando não existem correspondências, o cabeçalho exibe `Alt+0: Inject` no modo `alt` ou `Inject & Close` em outros modos.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` em macOS)**: Injecte e feche (clique no botão de sugestão superior esquerdo para alternar se `Enter` envia ou insere uma nova linha).
- **`Esc` / `Discard`**: Feche o raspador sem injetar.

# # Comportamento de Rotação e Regra
- **Configurações**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, ativo mesmo quando `DEV_MODE = 1`; bypassed durante `AURA_SELF_TEST_RUNNING`) e `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` (`"async"` ).

- **`FUZZY_MAP_pre` full-match**: Bypass Scratchpad e injeta diretamente (útil para comandos e campos de formulário).
- ** Discurso normal & `FUZZY_MAP`**: Abre ou adiciona ao Scratchpad quando o Modo de Revisão estiver ativado.
- ** CLI / API (`output_dir_override`)**: `/process_cli` requisições ignorar Scratchpad e gravar arquivos de saída diretamente.

# # Notas de plataforma cruzada
- ** Teclas modificadoras** (`scripts/py/func/scratchpad/modifier_state.py`): `is_ctrl_pressed` puro e `is_alt_pressed` auxiliares mapa `Control` e `Alt` por plataforma (Linux `Mod1` Alt, Windows `0x20000` Alt enquanto ignora o Numlock `0x0008`, o comando macOS `0x0008` como Ctrl e `0x0010` Opção como Alt).
- **Cores de botão** (`scripts/py/func/scratchpad/create_action_button.py`): Mantém `tk.Button` inalterado em Linux/Windows e usa um `tk.Label` clicável/hoverável em macOS para que as cores de tema escuro personalizadas permaneçam legíveis em Aqua Tk.
- ** Fontes UI** (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` e `get_ui_font` helpers retornam `"Sans"` no Linux, `"Segoe UI"` no Windows e `"Helvetica"` no macOS.
- os caminhos de código macOS e Windows são separados através de um parâmetro `platform` explícito para testes unitários e ainda não foram testados em tempo de execução nesses sistemas operacionais.

# # Limitações conhecidas
- ** Emoji de cores em Linux/X11**: Tcl/Tk `8.6.16` no X11 tem renderização emoji de cores limitadas dentro do `tkinter.Text`, dependendo da fonteconfig fallback. Os caracteres UTF-8 não-BMP (como `U+1F5E3`) ainda são preservados internamente e injetados corretamente na janela alvo.

