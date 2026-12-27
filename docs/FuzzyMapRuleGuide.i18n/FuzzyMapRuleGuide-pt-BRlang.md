> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../FuzzyMapRuleGuide.md).*

# Guia de Regras FUZZY MAP

# # Formato de Regra

```python
('replacement', r'regex_pattern', threshold, {'command_flags': re.IGNORECASE})
```

Posição , Nome , Descrição
|---|---|---|
Substituição de 1 O texto de saída após a regra corresponde .
2 padrão Regex ou string fuzzy para combinar com
Para regras de regex: ignorado. Para regras fuzzy: pontuação mínima de correspondência (0–100)
(ver "Referência de Opções" abaixo). Usar o `0` ou omitir para predefinições


## # Substituições baseadas em arquivos
Se o `replacement` começar com um prefixo configurado no `FILE4REPLACEMENT_ALLOWED_PREFIXES`
(padrão: `-` ou `.`), Aura trata-o como um nome de arquivo e procura o seu conteúdo no
diretório do plugin em vez de usar a string literal. Isto guarda segredos.
Chaves API) fora do código fonte.
Veja [File_Based_Replacement.md](../Feature_Spotlight/Secure_Private_Maps/File_Based_Replacement.i18n/File_Based_Replacement-pt-BRlang.md) para mais detalhes.

Substituições brutas
Por padrão (`False`), strings de substituição são processadas pelo `re.sub()` do Python, que suporta usando regex backreferences como `\1` ou `\2` para inserir grupos capturados (por exemplo: `(r'\1', r'(\d)\s+(?=\d)', 95)`).
Se a sua substituição for uma cadeia de multilinhas ou contiver inescapáveis (como modelos de código ou caminhos) e deve ser preservada exatamente como está, habilite `'raw_replacement': True` no dicionário de opções:
```python
(System_Instructions, r'^(system instructions)$', 10, {'command_flags': re.IGNORECASE, 'raw_replacement': True})
```

### Opções configuráveis pelo usuário disponíveis:

*   **`command_flags`** (inteiro): sinalizadores Regex usados durante a compilação do padrão.
    *Exemplo:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`** (booleano): Quando `True`, o texto de substituição é tratado como uma string literal pura e ignorado pela análise de barra invertida `re.sub` do Python. Crucial para prompts multilinhas ou strings com barras invertidas sem escape (`\`).
    *Exemplo:* `{'raw_replacement': True}`
*   **`cache`** (booleano): Alterna o cache de resultados do AURA. Defina como `False` para regras que geram saída dinâmica (por exemplo, hora atual, piadas aleatórias) para garantir que sejam avaliadas de forma atualizada em cada partida.
    *Exemplo:* `{'cache': False}`
*   **`skip_list`** (lista de strings): especifica módulos de pipeline de pós-processamento a serem ignorados quando esta regra corresponder.
    *Exemplo:* `{'skip_list': ['LanguageTool']}` (ignora a verificação gramatical)
*   **`only_in_windows`** (lista de strings regex): Restringe a regra para ser acionada apenas se o título da janela ativa corresponder a um dos padrões especificados.
    *Exemplo:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`** (lista de strings regex): Impede que a regra seja acionada se o título da janela ativa corresponder a um dos padrões especificados.
    *Exemplo:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`** (booleano): controla se a correspondência de janela (`only_in_windows`/`exclude_windows`) é avaliada sem distinção entre maiúsculas e minúsculas (`True`) ou com distinção entre maiúsculas e minúsculas (`False`). Se omitido, retorna à configuração global `LOWERCASE_WINDOW_TITLES` em `config/settings.py`.
    *Exemplo:* `{'window_ignore_case': False}`
*   **`on_match_exec`** (lista de objetos Path/string): Caminhos para scripts/plugins que devem ser executados quando esta regra corresponder (muito usado por regras catch-all e fallback).
    *Exemplo:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`** (string opcional, padrão `"{greeting}"`): espaço reservado substituído por `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`. Defina `'cache': False` para que a saudação seja atualizada dinamicamente. Consulte `docs/advanced-scripting.md` para obter detalhes.
*   **`greeting_slots`** (tupla/lista opcional de `(start_hour, end_hour, candidates)`): intervalos de horas (0–23, suporta meia-noite, como `(22, 5, ...)`). `candidates` pode ser uma única string ou uma sequência para seleção aleatória.
*   **`exclude_rules`** (lista de strings/dictos): Desativa temporariamente outras regras (identificadas pelo caminho da pasta do plugin), com escopo definido por uma condição (sessão, tempo limite, evento, baseado em janela). Consulte "Regras de exclusão" abaixo.
    *Exemplo:* `{'exclude_rules': [r'!game/0ad*@while_window:0\s+A\.?D']}`

## Regras de exclusão (`exclude_rules`)

Desativa temporariamente outros grupos de regras (identificados pelo seu plugin
caminho da pasta) enquanto uma condição de escopo for mantida. Trata-se de desativar
*outras* regras, não restringindo a própria janela desta regra - consulte
`only_in_windows` / `exclude_windows` para isso.

### Sintaxe do padrão

| Prefixo/Formulário | Significado |
|---|---|
| (nenhum) | Glob (`fnmatch`) se contiver `*`, `?` ou `[`; caso contrário, correspondência exata ou de prefixo de caminho |
| `!` | Nega a correspondência: uma exceção que permite novamente uma chave excluída |
| `re:` | Trate o resto como um regex Python (`re.search`), não um glob |
| Segmento `plugins/` | Opcional — `game/0ad*` e `plugins/game/0ad*` são equivalentes; a pasta `plugins/` principal é sempre removida internamente |


### Sufixo de escopo (`@...`)

| Escopo | Chave de ditado | Significado |
|---|---|---|
| `session` (padrão) | `scope: "session"` | Ativo durante toda a sessão Aura |
| `once` | `scope: "once"` | Aplica-se uma vez e depois descartado |
| `timeout:<seconds>` | `timeout: <seconds>` | Expira após N segundos |
| `event:<name>` | `event: "<name>"` | Expira no próximo evento correspondente |
| `until_window:<regex>` | `until_window: "<regex>"` | Expira quando o título da janela ativa corresponder a `<regex>` |
| `while_window:<regex>` | `while_window: "<regex>"` | Ativo apenas enquanto o título da janela corresponder a `<regex>` |

Uma exclusão `while_window` obtém um curto período de carência (atualmente 60 anos)
logo após a criação, então ele sobrevive antes que Aura confirme o
a janela de destino está realmente focada. Uma vez confirmado, ele é removido
somente quando você sai dessa janela.

### Exemplo

```python
{
    'exclude_rules': [
        r'!game/0ad*@while_window:0\s+A\.?D',
    ],
}
```

Desativa o grupo de regras `game/0ad` enquanto uma janela intitulada como
"0 d.C." está focado e o reativa quando você sai.

⚠️ O escopo regex corresponde ao **título da janela ativa**; o
o próprio padrão de exclusão corresponde à **chave baseada em pasta da regra** —
não confunda os dois.

# # Lógica da tubulação
- As regras são processadas **top-down**

# # Lógica da tubulação

- As regras são processadas **top-down**
- ** Todas as regras correspondentes são aplicadas (cumulativo)
- A ** fullmatch** (`^...$`) pára o gasoduto imediatamente
- Regras anteriores têm prioridade sobre regras posteriores

# # Padrões comuns

# # Combina uma única palavra (limite de palavra)
```python
('Python', r'\bpython\b', 0, {'command_flags': re.IGNORECASE})
```

# # Combinar várias variantes
```python
('OpenAI', r'\bopen\s*ai\b', 0, {'command_flags': re.IGNORECASE})
```

# # Fullmatch – pára o oleoduto
```python
('hello koan', r'^.*$', 0, {'command_flags': re.IGNORECASE})
```
Isto corresponde a tudo. O oleoduto pára aqui. As regras anteriores ainda têm prioridade.

# # Coincidir com o início da entrada
```python
('Note: ', r'^notiz\b', 0, {'command_flags': re.IGNORECASE})
```

# # Combinar frase exata
```python
('New York', r'\bnew york\b', 0, {'command_flags': re.IGNORECASE})
```

# # Locais dos Ficheiros

Descrição do arquivo
|---|---|---|
• `FUZZY_MAP_pre.py` • Pre-LanguageTool □ Aplicado antes de verificação ortográfica
O `FUZZY_MAP.py` O Post-LanguageTool O Aplicado após verificação ortográfica
□ `PUNCTUATION_MAP.py` □ Pre-LanguageTool


Dicas

- Colocar ** regras específicas** antes de ** gerais**
- Use `^...$` fullmatch apenas quando você quiser parar todo o processamento adicional
- `FUZZY_MAP_pre.py` é ideal para correções antes da verificação ortográfica
- Regras de teste com: `s your test input` no console Aura
- Backups são criados automaticamente como `.peter_backup`

# # Exemplos

```python
FUZZY_MAP_pre = [
    # Correct a common STT mistake
    ('Raspberry Pi', r'\braspberry\s*pie?\b', 0, {'command_flags': re.IGNORECASE}),

    # Expand abbreviation
    ('zum Beispiel', r'\bzb\b', 0, {'command_flags': re.IGNORECASE}),

    # Stop pipeline for testing
    # ('test koan', r'^.*$', 0, {'command_flags': re.IGNORECASE}),
]
```

# # Sua primeira regra — passo a passo

1. Abrir o `config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py`
2. Adicione sua regra dentro do `FUZZY_MAP_pre = [...]`
3. Salvar — Aura recarrega automaticamente, não é necessário reiniciar
4. Dicte a frase do gatilho e vê-lo disparar


# # Estrutura de arquivo recomendada

Coloque suas regras **antes** blocos de comentários longos:
```python
# config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py
import re  # noqa: F401
# too<-from
FUZZY_MAP_pre = [
    ('My Rule', r'my rule', 0, {'command_flags': re.IGNORECASE}),
]
# ============================================================
# Longer explanations, task descriptions, notes...
# can be as long as needed — they go AFTER the rules.
# ============================================================
```

Por quê? O Auto-Fix do Aura escaneia apenas o primeiro ~1KB de um arquivo.
Se suas regras aparecerem após um cabeçalho longo, o Auto-Fix não poderá encontrá-las ou repará-las.
O comentário do caminho na linha 1 também é recomendado — ajuda os humanos a identificar rapidamente o arquivo.

