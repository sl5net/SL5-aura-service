> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Advanced Rule Actions: Executing Python Scripts

Este documento describe cómo ampliar la funcionalidad de reglas simples de reemplazo de texto ejecutando scripts Python personalizados. Esta potente característica le permite crear respuestas dinámicas, interactuar con archivos, llamar API externas e implementar lógica compleja directamente dentro de su flujo de trabajo de reconocimiento del discurso.

## The Core Concept: `on_match_exec`

En lugar de simplemente reemplazar texto, ahora puedes decir una regla para ejecutar uno o más scripts Python cuando su patrón coincide. Esto se hace agregando una clave `on_match_exec` al diccionario de opciones de la regla.

El trabajo primario del Servicio es recibir información sobre el partido:

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

Y luego, realizar una acción, y devolver una cadena final que se utilizará como el nuevo texto.


### Rule Structure

Una regla con una acción de script se ve así:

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
*Puntos clave*
- El valor `on_match_exec` debe ser una lista **.
- Los scripts están ubicados en el mismo directorio que el archivo de mapa, por lo que `CONFIG_DIR / 'script_name.py'` es la forma recomendada para definir la ruta.

---

## Creando un script ejecutable

Para que el sistema use su script, debe seguir dos reglas simples:
1.  Debe ser un archivo Python válido (por ejemplo, `my_script.py`).
2.  Debe contener una función llamada `execute(match_data)`.

### The `execute(match_data)` Function

Este es el punto de entrada estándar para todos los scripts ejecutables. El sistema llamará automáticamente esta función cuando la regla coincida.

- **`match_data` (dict):** Un diccionario que contiene todo el contexto del partido.
- ** Valor de retorno (str):** La función ** debe devolver una cadena. Esta cadena se convertirá en el nuevo texto procesado.

### The `match_data` Dictionary

Este diccionario es el puente entre la aplicación principal y su script. Contiene las siguientes teclas:

*   `'original_text'` (str): Se aplicó la cadena completa de texto *antes* cualquier sustitución de la norma actual.
*   `'text_after_replacement'` (str): El texto *después de* se aplicó la cadena de reemplazo básica de la regla, pero *antes* su script fue llamado. (Si el reemplazo es '`, this will be the same as `original text`).
*   `'regex_match_obj'` (re.Match): El objeto de partido oficial Python regex. Esto es extremadamente poderoso para acceder a grupos **captura**. Puede utilizar `match_obj.group(1)`, `match_obj.group(2)`, etc.
*   `'rule_options'` (dict): El diccionario de opciones completas para la regla que activa el script.

---

## Ejemplos

### Ejemplo 1: Consiguiendo el tiempo actual (Respuesta Dinámica)

Este script devuelve un saludo personalizado basado en el tiempo del día.

**1. La Regla (en su archivo del mapa):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. El Script (`get_current_time.py`):**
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
**Usage:**
> **Introducción: * ¿Qué hora es?
> ¡Buenas tardes! Actualmente son las 14:30".

### Ejemplo 2: Calculadora simple (Usando grupos de captura)

Este script utiliza grupos de captura del regex para realizar un cálculo.

**1. La Regla (en su archivo del mapa):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. El Script (`calculator.py`):**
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
**Usage:**
> ** Entrada:** "calculado 55 más 10"
> **Resultado:** "El resultado es 65".

### Ejemplo 3: Lista de Compras Persistentes (File I/O)

Este ejemplo muestra cómo un script puede manejar múltiples comandos (cerrar, mostrar) inspeccionando el texto original del usuario, y cómo puede persistir datos escribiendo a un archivo.

**1. The Rules (in your map file):**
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

**2. El Script (`shopping_list.py`):**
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
**Usage:**
> **Introducción 1:** "Lleva leche a la lista de compras"
> Producto 1: Bien, he añadido "leche" a la lista de compras.
>
> ** Entrada 2:** "Mostrar la lista de compras"
> Producto 2: En la lista que tienes: leche.

---

## Best Practices

-   *Un trabajo por guión* Mantenga los scripts enfocados en una sola tarea (por ejemplo, `calculator.py` solo calcula).
-   **Manejo del espejo:** Envuelve siempre la lógica de tu script en un bloque `try...except` para evitar que se estrelle toda la aplicación. Devuelve un mensaje de error fácil de usar del bloque `except`.
-   * Bibliotecas externas* Puede utilizar bibliotecas externas (como `requests` o `wikipedia-api`), pero debe asegurarse de que están instaladas en su entorno Python (`pip install <library-name>`).
-   *Seguridad* Tenga en cuenta que esta característica puede ejecutar cualquier código Python. Sólo use scripts de fuentes de confianza.
-   **Persistencia del ciclo de vida del usuario:** Los scripts registrados en `on_match_exec` se cargan a través de `spec.loader.exec_module` (`load_module_from_path`), por lo que las variables de nivel del módulo no persisten fiablemente en los desencadenantes. Estado persista en disco (por ejemplo a través de JSON en `Path(__file__).resolve().parent / "state.json"`), como se muestra en el ejemplo `shopping_list.py` y el plugin `random_reminder_loop`.

## Ejemplo reutilizable: saludos basados en tiempo (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` es un complemento `on_match_exec` independiente del idioma que resuelve un marcador de posición de saludo en `match_data['text_after_replacement']` usando la hora actual (`0–23`). Si el marcador de posición está ausente, devuelve el saludo seleccionado directamente.

-   **`cache`:** Configure `'cache': False` para que los saludos dinámicos se reevalúen en cada partido (consulte `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder`:** Cadena opcional, el valor predeterminado es `"{greeting}"`. Utiliza `str.replace`, por lo que las llaves literales en otras partes de la plantilla son seguras. Dentro de las cadenas `f` de Python, escápelas como `{{greeting}}`.
-   **`greeting_slots`:** Tupla/lista opcional de entradas `(start_hour, end_hour, candidates)`. Se admite el ajuste envolvente de medianoche (por ejemplo, `(22, 5, ...)`). `candidates` puede ser una sola cadena o una secuencia de variantes (elegidas al azar).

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



