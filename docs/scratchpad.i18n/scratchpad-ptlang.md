> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# Tab-Toggle:

# Alt: 1-9
# # Alt+9 ativa todos os botões

# Tab: 1-9
## 9 aciona todos os botões

# NumPad: 1-9
# # NumPad+9 ativa todos os botões

# # Comportamento de Rotação e Regra
- **Configurações**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, ativo mesmo quando `DEV_MODE = 1`; bypassed durante `AURA_SELF_TEST_RUNNING`) e `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"` (`"async"` ).

- **`FUZZY_MAP_pre` full-match**: Bypass Scratchpad e injeta diretamente (útil para comandos e campos de formulário).
- ** Discurso normal & `FUZZY_MAP`**: Abre ou adiciona ao Scratchpad quando o Modo de Revisão estiver ativado.
- ** CLI / API (`output_dir_override`)**: `/process_cli` requisições ignorar Scratchpad e gravar arquivos de saída diretamente.

