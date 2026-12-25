> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Erweiterte Regelaktionen: Ausführen von Python-Skripten

In diesem Dokument wird beschrieben, wie Sie die Funktionalität einfacher Textersetzungsregeln durch die Ausführung benutzerdefinierter Python-Skripte erweitern können. Mit dieser leistungsstarken Funktion können Sie dynamische Antworten erstellen, mit Dateien interagieren, externe APIs aufrufen und komplexe Logik direkt in Ihren Spracherkennungs-Workflow implementieren.

## Das Kernkonzept: `on_match_exec`

Anstatt nur Text zu ersetzen, können Sie jetzt eine Regel anweisen, ein oder mehrere Python-Skripte auszuführen, wenn ihr Muster übereinstimmt. Dies erfolgt durch Hinzufügen eines `on_match_exec`-Schlüssels zum Optionswörterbuch der Regel.

Die Hauptaufgabe des Dienstes besteht darin, Informationen über das Spiel zu erhalten:

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

Führen Sie dann eine Aktion aus und geben Sie eine endgültige Zeichenfolge zurück, die als neuer Text verwendet wird.


### Regelstruktur

Eine Regel mit einer Skriptaktion sieht folgendermaßen aus:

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
**Wichtige Punkte:**
- Der `on_match_exec`-Wert muss eine **Liste** sein.
- Skripte liegen im selben Verzeichnis wie die Map-Datei, weshalb `CONFIG_DIR / 'script_name.py'` die empfohlene Methode zur Pfadangabe ist.

---

## Erstellen eines ausführbaren Skripts

Damit das System Ihr Skript verwenden kann, muss es zwei einfache Regeln befolgen:
1.  Es muss eine gültige Python-Datei sein (z. B. `my_script.py`).
2.  Es muss eine Funktion namens `execute(match_data)` enthalten.

### Die `execute(match_data)`-Funktion

Dies ist der Standard-Einstiegspunkt für alle ausführbaren Skripte. Das System ruft diese Funktion automatisch auf, wenn die Regel übereinstimmt.

- **`match_data` (dict):** Ein Wörterbuch, das den gesamten Kontext zur Übereinstimmung enthält.
- **Rückgabewert (str):** Die Funktion **muss** einen String zurückgeben. Diese Zeichenfolge wird zum neuen verarbeiteten Text.

### Das `match_data`-Wörterbuch

Dieses Wörterbuch ist die Brücke zwischen der Hauptanwendung und Ihrem Skript. Es enthält die folgenden Schlüssel:

*   `'original_text'` (str): Die vollständige Textzeichenfolge *bevor* eine Ersetzung aus der aktuellen Regel angewendet wurde.
*   `'text_after_replacement'` (str): Der Text *nach* der grundlegenden Ersetzungszeichenfolge der Regel angewendet wurde, aber *bevor* Ihr Skript aufgerufen wurde. (Wenn der Ersatz „`, this will be the same as `original_text“ ist).
*   `'regex_match_obj'` (re.Match): Das offizielle Python-Regex-Match-Objekt. Dies ist äußerst leistungsstark für den Zugriff auf **Erfassungsgruppen**. Sie können `match_obj.group(1)`, `match_obj.group(2)` usw. verwenden.
*   `'rule_options'` (dict): Das vollständige Optionswörterbuch für die Regel, die das Skript ausgelöst hat.

---

## Beispiele

### Beispiel 1: Die aktuelle Zeit erhalten (dynamische Antwort)

Dieses Skript gibt eine personalisierte Begrüßung basierend auf der Tageszeit zurück.

**1. Die Regel (in Ihrer Kartendatei):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. Das Skript (`get_current_time.py`):**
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
**Verwendung:**
> **Input:** "Wie spät ist es"
> **Output:** "Guten Tag!" Derzeit ist es 14:30.

### Beispiel 2: Einfacher Rechner (Verwendung von Capture Groups)

Dieses Skript verwendet Capture-Gruppen aus dem Regex, um eine Berechnung durchzuführen.

**1. Die Regel (in Ihrer Kartendatei):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. Das Skript (`calculator.py`):**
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
**Verwendung:**
> **Input:** "Berechnen 55 plus 10"
> **Output:** "Das Ergebnis ist 65."

### Beispiel 3: Persistente Einkaufsliste (File I/O)

Dieses Beispiel zeigt, wie ein Skript mehrere Befehle verarbeiten kann (Hinzufügen, Zeigen), indem es den Originaltext des Benutzers überprüft und wie es Daten durch Schreiben in eine Datei beibehalten kann.

**1. Die Regeln (in Ihrer Kartendatei):**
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

**2. Das Skript (`shopping_list.py`):**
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
**Verwendung:**
> **Input 1:** "Milch zur Einkaufsliste hinzufügen"
> ** Ausgabe 1:** "Okay, ich habe 'Milch' zur Einkaufsliste hinzugefügt."
>
> **Input 2:** "Einkaufsliste anzeigen"
> ** Ausgabe 2:** "Auf der Liste haben Sie: Milch."

---

## Best Practices

-   **Ein Job pro Skript:** Halten Sie Skripte auf eine einzelne Aufgabe fokussiert (z. B. berechnet `calculator.py` nur).
-   **Fehlerbehandlung:** Schließen Sie die Logik Ihres Skripts immer in einen `try...except`-Block ein, um zu verhindern, dass die gesamte Anwendung abstürzt. Geben Sie eine benutzerfreundliche Fehlermeldung aus dem `except`-Block zurück.
-   **Externe Bibliotheken:** Sie können externe Bibliotheken (wie `requests` oder `wikipedia-api`) verwenden, müssen jedoch sicherstellen, dass sie in Ihrer Python-Umgebung (`pip install <library-name>`) installiert sind.
-   **Sicherheit:** Beachten Sie, dass diese Funktion jeden Python-Code ausführen kann. Verwenden Sie nur Skripte aus vertrauenswürdigen Quellen.
-   **Modul Lifecycle & State Persistence: Scripts, die in `on_match_exec` registriert sind, werden über `spec.loader.exec_module` (`load_module_from_path`) geladen, so dass Variablen auf Modulebene nicht zuverlässig über Trigger hinweg bestehen bleiben. Persist-Zustand auf der Festplatte (zum Beispiel über JSON in `Path(__file__).resolve().parent / "state.json"`), wie im Beispiel `shopping_list.py` und dem Plugin `random_reminder_loop` gezeigt.

## Wiederverwendbares Beispiel: Zeitbasierte Begrüßungen (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` ist ein sprachunabhängiges `on_match_exec`-Plugin, das einen Begrüßungsplatzhalter in `match_data['text_after_replacement']` anhand der aktuellen Stunde (`0–23`) auflöst. Fehlt der Platzhalter, wird die ausgewählte Begrüßung direkt zurückgegeben.

-   **`cache`:** Legen Sie `'cache': False` fest, damit dynamische Begrüßungen bei jeder Übereinstimmung neu ausgewertet werden (siehe `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder`:** Optionale Zeichenfolge, standardmäßig `"{greeting}"`. Verwendet `str.replace`, sodass literale Klammern an anderer Stelle in der Vorlage sicher sind. Escapen Sie es in Python-`f`-Strings als `{{greeting}}`.
-   **`greeting_slots`:** Optionales Tupel/Liste von `(start_hour, end_hour, candidates)`-Einträgen. Mitternachts-Wrap-Around (z. B. `(22, 5, ...)`) wird unterstützt. `candidates` kann eine einzelne Zeichenfolge oder eine Folge von Varianten (zufällig ausgewählt) sein.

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



