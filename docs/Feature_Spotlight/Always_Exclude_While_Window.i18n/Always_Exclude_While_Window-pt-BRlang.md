> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

Exclusões por Janela

Dois atributos de nível de módulo permitem declarar o próprio ficheiro de regras de um plugin
Exclusões que se ativam puramente de **foco na janela** — sem voz
O comando tem de disparar primeiro. Isto fecha uma lacuna que as regras desencadearam.
`exclude_rules` opção tem: `exclude_rules` apenas braços uma vez seu
A regra de transporte correspondeu (por exemplo, uma voz de "jogo inicial"
comando), então mudando para uma janela já em execução (Alt-Tab,
clique no mouse) nunca arma.

Caso de uso típico: plugins de silêncio que leriam dados privados
(números de telefone, códigos postais, endereços)
janela específica — um jogo com chat público no jogo, por exemplo — tem
Foco, independentemente de como essa janela foi alcançada.

# # Os dois atributos

□ Atributo
|---|---|---|
`ALWAYS_EXCLUDE_WHILE_WINDOW` Apenas o plugin declarando-se próprio
Qualquer plugin, via glob/regex + `!`-negação

Ambos podem ser declarados no mesmo arquivo; eles são independentes e fazem
não interagir.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

A forma mais simples. O plugin declarando exclui apenas a si mesmo enquanto o
O título da janela corresponde a uma das regras indicadas:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Use isto quando as próprias regras de um plugin não devem disparar em um específico
contexto da janela, e nada mais precisa ser afetado.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

Forma geral. Cada entrada usa exatamente a mesma sintaxe de texto que a
Opção de regra `exclude_rules` (ver `FuzzyMapRuleGuide.md`): uma opção
`!` negação, um prefixo opcional `re:`, um alvo glob ou regex
padrão, e um sufixo `@while_window:<regex>` escopo. Apenas entradas
com escopo `while_window` são honrados aqui — outros sufixos de escopo
(`@once`, `@timeout:…`, ...) são silenciosamente ignorados, uma vez que não há
regra execução para ancorá-los.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

Isso exclui **every** plugin enquanto uma janela intitulada como "0 A.D.".
está focado, exceto o próprio `game/0ad` (exceção negada) — ou seja,
allowlist de exatamente um plugin, expresso como "excluir tudo,
Então, repermita um."

## # Uma declaração é suficiente para uma árvore inteira de plugins

O padrão de destino é comparado com o hierárquico de cada arquivo de regras
chave (seu caminho de pasta sob `plugins/`), então um curinga como
O `game/0ad*` já cobre cada arquivo de regras nessa subárvore. A
a declaração só precisa aparecer em ** um arquivo** do plugin (para
exemplo seu arquivo `start`) — ele não precisa ser repetido em cada
ficheiro de regras.

# # Comportamento

- Verificado em cada chamada `process_text_in_background` (voz ou
  entrada de terminal similar), comparando o título da janela atual
  contra todas as declarações recolhidas.
- Ativa imediatamente: uma vez que a janela já está confirmada em
  tempo de detecção, não há período de lançamento-grace (ao contrário de
  Exclusão `while_window` desencadeada por regras, que recebe uma graça curta
  período para cobrir a lacuna entre a emissão de um comando de lançamento e o
  janela realmente aparecendo).
- Desactiva automaticamente assim que a janela for deixada, através da
  mesma lógica de poda que lida com `while_window` desencadeado por regras
  Exclusões.

# # Verificando o disparo

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

Uma linha como a seguinte confirma a activação:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

# # Relação com `exclude_rules`

`exclude_rules` (uma opção de regra) e estes dois atributos compartilham o
mesmo motor de exclusão subjacente (`ACTIVE_RULE_EXCLUSIONS`,
`while_window` escopo, poda na mudança de janela). A diferença é
somente * como * uma exclusão fica armada: por uma regra disparando, ou pela janela
Concentra-te sozinho. Ambos podem estar ativos para o mesmo plugin ao mesmo tempo
tempo sem conflito.
