> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Ações avançadas de regras: Execução de scripts Python

Este documento descreve como estender a funcionalidade de regras de substituição de texto simples executando scripts Python personalizados. Este recurso poderoso permite que você crie respostas dinâmicas, interaja com arquivos, chame APIs externas e implemente lógica complexa diretamente dentro do seu fluxo de trabalho de reconhecimento de fala.

# # O Conceito Principal: `on_match_exec`

Em vez de apenas substituir o texto, agora você pode dizer a uma regra para executar um ou mais scripts Python quando seu padrão corresponder. Isso é feito adicionando uma chave `on_match_exec` ao dicionário de opções da regra.

A principal tarefa do Serviço é receber informações sobre o jogo:

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

E então, execute uma ação, e devolva uma string final que será usada como o novo texto.


## # Estrutura de regras

Uma regra com uma ação do script se parece com esta:

```python
# In your map file (e.g., config/maps/.../de-DE/my_rules.py)
from pathlib import Path

# It's best practice to define the directory path once at the top
CONFIG_DIR = Path(__file__).parent

FUZZY_MAP_pre = [
    (
        '',  # The replacement string is often , as the script generates the final text.
        r'what time is it', # The regex pattern to match.
        95, # The confidence threshold.
        {
            'command_flags': re.IGNORECASE,
            # The new key: a list of script files to execute.
            'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
        }
    ),
]
```
** Pontos-chave:**
- O valor `on_match_exec` deve ser uma **lista**.
- Os scripts estão localizados no mesmo diretório que o arquivo map, razão pela qual `CONFIG_DIR / 'script_name.py'` é a maneira recomendada para definir o caminho.

---

# # Criando um script executável

Para que o sistema use seu script, ele deve seguir duas regras simples:
1.  Deve ser um arquivo Python válido (por exemplo, `my_script.py`).
2.  Deve conter uma função chamada `execute(match_data)`.

A função `execute(match_data)`

Este é o ponto de entrada padrão para todos os scripts executáveis. O sistema chamará automaticamente esta função quando a regra corresponder.

- **`match_data` (dict):**Um dicionário contendo todo o contexto sobre a partida.
- **Return Value (str):**The function **must** return a string. Esta string se tornará o novo texto processado.

## O Dicionário `match_data`

Este dicionário é a ponte entre a aplicação principal e o seu script. Contém as seguintes chaves:

*   `'original_text'` (str): A string texto completo *antes* qualquer substituição da regra atual foi aplicada.
*   `'text_after_replacement'` (str): O texto *depois* a string básica de substituição da regra foi aplicada, mas *antes* seu script foi chamado. (Se a substituição for ``, this will be the same as `original text`).
*   `'regex_match_obj'` (re.Match): O objeto oficial de correspondência do regex Python. Isso é extremamente poderoso para acessar grupos de captura**. Você pode usar `match_obj.group(1)`, `match_obj.group(2)`, etc.
*   `'rule_options'` (dict): O dicionário de opções completo para a regra que acionou o script.

---

# # Exemplos

### Exemplo 1: Obtendo o Tempo atual (Resposta Dinâmica)

Este script retorna uma saudação personalizada com base na hora do dia.

**1. A Regra (no seu arquivo de mapa):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. O Programa (`get_current_time.py`):**
```python
from datetime import datetime
import random

def execute(match_data):
    """Returns a friendly, time-aware response."""
    now = datetime.now()
    hour = now.hour
    time_str = now.strftime('%H:%M')

    if hour < 12:
        greeting = "Good morning!"
    elif hour < 18:
        greeting = "Good afternoon!"
    else:
        greeting = "Good evening!"
    
    responses = [
        f"{greeting} It's currently {time_str}.",
        f"Right now, the time is {time_str}. Hope you're having a great day!",
    ]
    return random.choice(responses)
```
** Uso: **
> ** Entrada:** "que horas são"
> ** Saída:** "Boa tarde! Agora são 14:30."

## # Exemplo 2: Calculadora simples (usando grupos de captura)

Este script usa grupos de captura do regex para realizar um cálculo.

**1. A Regra (no seu arquivo de mapa):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. O Programa (`calculator.py`):**
```python
def execute(match_data):
    """Performs a simple calculation based on regex capture groups."""
    try:
        match_obj = match_data['regex_match_obj']
        
        num1 = int(match_obj.group(1))
        operator = match_obj.group(2).lower()
        num2 = int(match_obj.group(3))

        if operator == "plus":
            result = num1 + num2
        elif operator == "minus":
            result = num1 - num2
        else:
            return "I didn't understand that operator."
            
        return f"The result is {result}."
    except (ValueError, IndexError):
        return "I couldn't understand the numbers in your request."
```
** Uso: **
> ** Entrada:** "calcular 55 mais 10"
> ** Saída:** "O resultado é 65."

### Exemplo 3: Lista de compras persistente (Arquivo I/O)

Este exemplo mostra como um script pode lidar com vários comandos (adicionando, mostrando) inspecionando o texto original do usuário, e como ele pode persistir dados escrevendo em um arquivo.

**1. As Regras (no seu arquivo de mapa):**
```python
# Rule for adding items
('', r'add (.*) to the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),

# Rule for showing the list
('', r'show the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),
```

**2. O Programa (`shopping_list.py`):**
```python
from pathlib import Path

LIST_FILE = Path(__file__).parent / "shopping_list.txt"

def execute(match_data):
    """Manages a shopping list stored in a text file."""
    original_text = match_data['original_text'].lower()
    
    # --- Add Item Command ---
    if "add" in original_text:
        item = match_data['regex_match_obj'].group(1).strip()
        with open(LIST_FILE, "a", encoding="utf-8") as f:
            f.write(f"{item}\n")
        return f"Okay, I've added '{item}' to the shopping list."
    
    # --- Show List Command ---
    elif "show" in original_text:
        if not LIST_FILE.exists() or LIST_FILE.stat().st_size == 0:
            return "The shopping list is empty."
        with open(LIST_FILE, "r", encoding="utf-8") as f:
            items = f.read().strip().splitlines()
        
        item_str = ", ".join(items)
        return f"On the list you have: {item_str}."
        
    return "I'm not sure what to do with the shopping list."
```
** Uso: **
> ** Entrada 1:** "Adicionar leite à lista de compras"
> ** Saída 1:** "Ok, eu adicionei 'leite' à lista de compras."
>
> ** Entrada 2:** "mostrar a lista de compras"
> ** Saída 2:** "Na lista você tem: leite."

---

# # Melhores Práticas

-   ** Uma tarefa por script:** Mantenha os scripts focados em uma única tarefa (por exemplo, `calculator.py` apenas calcula).
-   ** Manuseamento de erros: ** Enrole sempre a lógica do seu script em um bloco `try...except` para evitar que ele quebre toda a aplicação. Retorna uma mensagem de erro amigável do bloco `except`.
-   ** Bibliotecas Externas:** Você pode usar bibliotecas externas (como `requests` ou `wikipedia-api`), mas você deve garantir que elas sejam instaladas em seu ambiente Python (`pip install <library-name>`).
-   ** Segurança:** Esteja ciente de que este recurso pode executar qualquer código Python. Somente usar scripts de fontes confiáveis.
-   **Module Lifecycle & State Persistence:** Os scripts registrados em `on_match_exec` são carregados via `spec.loader.exec_module` (`load_module_from_path`), portanto as variáveis de nível de módulo não persistem de forma confiável entre gatilhos. Persista estado no disco (por exemplo, via JSON em `Path(__file__).resolve().parent / "state.json"`), como mostrado no exemplo `shopping_list.py` e no plugin `random_reminder_loop`.

## Exemplo reutilizável: saudações baseadas em tempo (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` é um plugin `on_match_exec` independente de idioma que resolve um espaço reservado de saudação em `match_data['text_after_replacement']` usando a hora atual (`0–23`). Se o espaço reservado estiver ausente, ele retorna diretamente a saudação selecionada.

-   **`cache`:** Defina `'cache': False` para que as saudações dinâmicas sejam reavaliadas em cada partida (consulte `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder`:** Sequência opcional, o padrão é `"{greeting}"`. Usa `str.replace`, portanto, chaves literais em outras partes do modelo são seguras. Dentro das strings `f` do Python, escape como `{{greeting}}`.
-   **`greeting_slots`:** Tupla/lista opcional de entradas `(start_hour, end_hour, candidates)`. O wrap-around da meia-noite (por exemplo, `(22, 5, ...)`) é suportado. `candidates` pode ser uma única string ou uma sequência de variantes (escolhidas aleatoriamente).

```python
# ---
(r"""
{greeting},
Best regards
""",
r'^(dynamic greeting|email greeting)$',
85, {
    'command_flags': re.IGNORECASE,
    'cache': False,
    'on_match_exec': [
        SL5NET_AURA_PROJECT_ROOT
        / 'config' / 'maps' / 'plugins' / 'standard_actions'
        / 'time_and_greetings' / 'time_greeting.py',
    ],
    'greeting_slots': (
        (5, 11, ('Good morning',)),
        (11, 18, ('Hello',)),
        (18, 22, ('Good evening',)),
        (22, 5, ('Good night',)),
    ),
}),
```



