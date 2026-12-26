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

## # Opções disponíveis configuráveis pelo usuário:

*   **`command_flags`** (inteiro): Bandeiras Regex usadas durante a compilação de padrões.
    * Exemplo:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`** (booleano): Quando `True`, o texto de substituição é tratado como uma cadeia pura literal e contornada pela análise de `re.sub`. Crucial para prompts ou strings de multilinhas com contraplacas não escalonadas (`\`).
    * Exemplo:* `{'raw_replacement': True}`
*   **`cache`** (booleano): Alterna o cache de resultados da AURA. Defina `False` para regras que geram saída dinâmica (por exemplo, tempo atual, piadas aleatórias) para garantir que eles sejam avaliados novos em cada partida.
    * Exemplo:* `{'cache': False}`
*   **`skip_list`** (lista de strings): Especifica os módulos de tubulação pós- processamento a saltar quando esta regra corresponder.
    * Exemplo:* `{'skip_list': ['LanguageTool']}` (checking gramatical skips)
*   **`only_in_windows`** (lista de cadeias regex): Restringe a regra para apenas activar se o título da janela activa corresponder a um dos padrões indicados.
    * Exemplo:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`** (lista de cadeias regex): Impede que a regra desencadeie se o título da janela activa corresponder a um dos padrões indicados.
    * Exemplo:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`** (booleano): Controla se a correspondência de janelas (`only_in_windows` / `exclude_windows`) é avaliada de forma insensível ao caso (`True`) ou sensível ao caso (`False`). Se omitido, cai de volta para a configuração global `LOWERCASE_WINDOW_TITLES` em `config/settings.py`.
    * Exemplo:* `{'window_ignore_case': False}`
*   **`on_match_exec`** (lista de objetos Path/string): Caminhos para scripts/plugins que devem ser executados quando esta regra combina (usada fortemente por regras catch-all e fallback).
    * Exemplo:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`** (texto opcional, padrão `"{greeting}"`): Placeholder substituído por `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`. Defina `'cache': False` para que a saudação seja atualizada dinamicamente. Ver `docs/advanced-scripting.md` para mais detalhes.
*   **`greeting_slots`** (tupla opcional / lista de `(start_hour, end_hour, candidates)`): Intervalos de horas (0–23, suporta meia-noite envoltório, como `(22, 5, ...)`). `candidates` pode ser uma única string ou uma sequência para seleção aleatória.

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

