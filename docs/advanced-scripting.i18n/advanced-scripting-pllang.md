> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Advanced Rule Actions: Wykonanie skryptów Pythona

Niniejszy dokument opisuje, jak rozszerzyć funkcjonalność prostych zasad wymiany tekstu, wykonując własne skrypty Pythona. Ta potężna funkcja pozwala na tworzenie dynamicznych odpowiedzi, interakcję z plikami, wywołanie zewnętrznych API i implementację złożonej logiki bezpośrednio w procesie rozpoznawania mowy.

# # The Core Concept: `on_match_exec`

Zamiast po prostu zastąpić tekst, można teraz powiedzieć regułę do wykonania jednego lub więcej skryptów Pythona, gdy jego wzór pasuje. Jest to wykonywane poprzez dodanie klawisza `on_match_exec` do słownika opcji reguły.

Podstawowym zadaniem Serwisu jest otrzymywanie informacji o meczu:

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

Następnie wykonaj akcję i zwróć ostatni ciąg, który będzie użyty jako nowy tekst.


Struktura zasad

Zasada ze skryptem wygląda tak:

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
* * Kluczowe punkty: * *
- Wartość `on_match_exec` musi być listą * *.
- Skrypty znajdują się w tym samym katalogu co plik mapy, dlatego `CONFIG_DIR / 'script_name.py'` jest zalecanym sposobem definiowania ścieżki.

---

# # Tworzenie skryptu wykonywalnego

Aby system mógł korzystać ze skryptu, musi on stosować dwie proste zasady:
1.  Musi to być poprawny plik Pythona (np. `my_script.py`).
2.  Musi zawierać funkcję o nazwie `execute(match_data)`.

# # # Funkcja `execute(match_data)`

Jest to standardowy punkt wejścia dla wszystkich skryptów wykonywalnych. System automatycznie wywołał tę funkcję, gdy reguła będzie pasować.

- * * `match_data` (dict): * * Słownik zawierający cały kontekst meczu.
- * * Return Value (str): * * Funkcja * * musi * * zwrócić ciąg znaków. Ten ciąg znaków stanie się nowym przetworzonym tekstem.

Słownik XINLINECODEX

Ten słownik jest mostem pomiędzy główną aplikacją a Twoim skryptem. Zawiera następujące klucze:

*   `'original_text'` (str): Zastosowano pełny ciąg tekstowy * przed * jakimkolwiek zastąpieniem bieżącej reguły.
*   `'text_after_replacement'` (str): Tekst * po * został zastosowany podstawowy ciąg zastępczy reguły, ale * przed * Twój skrypt został wywołany. (Jeżeli zamiennikiem jest '`, this will be the same as `original _ text').
*   `'regex_match_obj'` (re.Match): Oficjalny obiekt regex Pythona. Jest to niezwykle skuteczne w dostępie do grup * * przechwytywania * *. Możesz użyć `match_obj.group(1)`, `match_obj.group(2)` itp.
*   `'rule_options'` (dict): Kompletny słownik opcji dla reguły, która uruchomiła skrypt.

---

Przykłady

# # # Przykład 1: Bieżący czas (Dynamiczna odpowiedź)

Ten skrypt zwraca spersonalizowane powitanie na podstawie pory dnia.

* * 1. Zasada (w pliku mapy): * *
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

* * 2. Skrypt (`get_current_time.py`): * *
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
* * Usage: * *
> * * Input: * * "What time is it"
> Dzień dobry! Obecnie jest 14: 30 ".

# # # Przykład 2: Prosty Kalkulator (Using Capture Group)

Ten skrypt wykorzystuje grupy przechwytywania z regeksu do wykonania obliczeń.

* * 1. Zasada (w pliku mapy): * *
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

* * 2. Skrypt (`calculator.py`): * *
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
* * Usage: * *
> * * Wejście: * * "obliczyć 55 plus 10"
> * * Wyjście: * * "Wynik to 65".

# # # Przykład 3: Trwała lista zakupów (Plik I / O)

Ten przykład pokazuje, jak jeden skrypt może obsługiwać wiele poleceń (dodawanie, pokazywanie) poprzez kontrolowanie oryginalnego tekstu użytkownika i jak może on utrzymywać dane poprzez zapisywanie do pliku.

* * 1. Zasady (w pliku mapy): * *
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

* * 2. Skrypt (`shopping_list.py`): * *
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
* * Usage: * *
> * * Wejście 1: * * "Dodaj mleko do listy zakupów"
> * * Wyjście 1: * * "Dobra, dodałem 'mleko' do listy zakupów".
>
> * * Wejście 2: * * "Pokaż listę zakupów"
> * * Wyjście 2: * * "Na liście masz: mleko".

---

Najlepsze praktyki

-   * * One Job Per Script: * * Zachować skrypty skoncentrowane na jednym zadaniu (np., `calculator.py` oblicza tylko).
-   * * Błąd w obsłudze: * * Zawsze zawijaj logikę skryptu w blok `try...except`, aby zapobiec awarii całej aplikacji. Zwróć wiadomość o błędzie przyjaznym użytkownikowi z bloku `except`.
-   * * Zewnętrzne biblioteki: * * Możesz używać zewnętrznych bibliotek (takich jak `requests` lub `wikipedia-api`), ale musisz zapewnić ich zainstalowanie w środowisku Pythona (`pip install <library-name>`).
-   * * Bezpieczeństwo: * * Pamiętaj, że ta funkcja może wykonać dowolny kod Pythona. Używaj tylko skryptów z zaufanych źródeł.
-   * * Moduł Lifecycle & State Persistence: * * Skrypty zarejestrowane w `on_match_exec` są ładowane za pośrednictwem `spec.loader.exec_module` (`load_module_from_path`), więc zmienne na poziomie modulelele- nie utrzymują się niezawodnie pomiędzy wyzwalaczami. Stan Persist na dysku (na przykład przez JSON w `Path(__file__).resolve().parent / "state.json"`), jak pokazano w przykładzie `shopping_list.py` i wtyczce `random_reminder_loop`.

## Przykład wielokrotnego użytku: pozdrowienia zależne od czasu (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` to niezależna od języka wtyczka `on_match_exec`, która rozpoznaje symbol zastępczy powitania w `match_data['text_after_replacement']` przy użyciu bieżącej godziny (`0–23`). Jeśli symbol zastępczy jest nieobecny, zwraca bezpośrednio wybrane powitanie.

-   **`cache`:** Ustaw `'cache': False`, aby dynamiczne powitania były ponownie oceniane przy każdym dopasowaniu (patrz `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder`:** Opcjonalny ciąg znaków, domyślnie `"{greeting}"`. Używa `str.replace`, więc nawiasy klamrowe w innych miejscach szablonu są bezpieczne. Wewnątrz ciągów Pythona `f` należy uciec jako `{{greeting}}`.
-   **`greeting_slots`:** Opcjonalna krotka/lista wpisów `(start_hour, end_hour, candidates)`. Obsługiwane jest zawijanie o północy (np. `(22, 5, ...)`). `candidates` może być pojedynczym ciągiem znaków lub sekwencją wariantów (wybieranych losowo).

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



