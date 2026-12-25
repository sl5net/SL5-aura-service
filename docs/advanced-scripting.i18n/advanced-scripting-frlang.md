> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Actions avancées de la règle: Exécution des scripts Python

Ce document décrit comment étendre la fonctionnalité des règles de remplacement de texte simple en exécutant des scripts Python personnalisés. Cette fonctionnalité puissante vous permet de créer des réponses dynamiques, d'interagir avec des fichiers, d'appeler des API externes et de mettre en œuvre une logique complexe directement dans votre flux de travail de reconnaissance vocale.

## Le concept de base : `on_match_exec`

Au lieu de simplement remplacer le texte, vous pouvez maintenant dire à une règle d'exécuter un ou plusieurs scripts Python lorsque son motif correspond. Ceci est fait en ajoutant une clé `on_match_exec` au dictionnaire des options de la règle.

Le principal travail du Service consiste à recevoir des renseignements sur le match :

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

Puis, exécutez une action et retournez une chaîne finale qui sera utilisée comme nouveau texte.


Structure des règles

Une règle avec une action de script ressemble à ceci:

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
** Points clés:**
- La valeur `on_match_exec` doit être une **list**.
- Les scripts sont situés dans le même répertoire que le fichier map, c'est pourquoi `CONFIG_DIR / 'script_name.py'` est la manière recommandée pour définir le chemin.

---

Créer un script exécutable

Pour que le système utilise votre script, il doit suivre deux règles simples:
1.  Il doit être un fichier Python valide (par exemple, `my_script.py`).
2.  Il doit contenir une fonction nommée `execute(match_data)`.

La fonction `execute(match_data)`

C'est le point d'entrée standard pour tous les scripts exécutables. Le système appelle automatiquement cette fonction lorsque la règle correspond.

- **`match_data` (dict):** Un dictionnaire contenant tout le contexte de la correspondance.
- **Valeur de retour (str):** La fonction **must** retourne une chaîne. Cette chaîne deviendra le nouveau texte traité.

Le dictionnaire `match_data`

Ce dictionnaire est le pont entre l'application principale et votre script. Il contient les clés suivantes:

*   `'original_text'` (str): La chaîne de texte complète *avant* tout remplacement de la règle actuelle a été appliqué.
*   `'text_after_replacement'` (str) : Le texte *après* la chaîne de remplacement de base de la règle a été appliqué, mais *avant* votre script a été appelé. (Si le remplacement est ``, this will be the same as `original text`).
*   `'regex_match_obj'` (re.Match): L'objet de correspondance officiel de Python regex. C'est extrêmement puissant pour accéder à ** groupes de capture**. Vous pouvez utiliser `match_obj.group(1)`, `match_obj.group(2)`, etc.
*   `'rule_options'` (dict): Le dictionnaire des options complètes pour la règle qui a déclenché le script.

---

Exemples

### Exemple 1: Obtenir l'heure actuelle (Réponse dynamique)

Ce script renvoie une salutation personnalisée basée sur l'heure de la journée.

**1. La règle (dans votre fichier cartographique):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. Le Script (`get_current_time.py`):**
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
**Utilisation:**
> **Input:** "quelle heure est-il"
> **Output:** "Bon après-midi! Il est actuellement 14h30."

Exemple 2: Calculatrice simple (utilisation des groupes de capture)

Ce script utilise des groupes de capture du regex pour effectuer un calcul.

**1. La règle (dans votre fichier cartographique):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. Le Script (`calculator.py`):**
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
**Utilisation:**
> **Input:** "calculer 55 plus 10"
> **Output:** "Le résultat est 65."

Exemple 3 : Liste d'achats persistants (dossier E/S)

Cet exemple montre comment un script peut gérer plusieurs commandes (ajout, affichage) en inspectant le texte original de l'utilisateur, et comment il peut persister les données en écrivant dans un fichier.

**1. Les Règles (dans votre fichier cartographique):**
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

**2. Le Script (`shopping_list.py`):**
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
**Utilisation:**
> **Input 1:** "Ajouter du lait à la liste des achats"
> ** Sortie 1:** "D'accord, j'ai ajouté "lait" à la liste des courses."
>
> **Input 2:** "montrer la liste des achats"
> ** Sortie 2:** "Sur la liste que vous avez: lait."

---

## Meilleures pratiques

-   **Un emploi par scénario:** Gardez les scripts concentrés sur une seule tâche (par exemple, `calculator.py` calcule seulement).
-   **Manipulation d'erreurs :** Enveloppez toujours la logique de votre script dans un bloc `try...except` pour l'empêcher de planter toute l'application. Retourne un message d'erreur convivial du bloc `except`.
-   **Bibliothèques extérieures** Vous pouvez utiliser des bibliothèques externes (comme `requests` ou `wikipedia-api`), mais vous devez vous assurer qu'elles sont installées dans votre environnement Python (`pip install <library-name>`).
-   **Sécurité** Soyez conscient que cette fonctionnalité peut exécuter n'importe quel code Python. Utilisez seulement des scripts de sources de confiance.
-   **Module Lifecycle & State Persistence:** Les scripts enregistrés dans `on_match_exec` sont chargés via `spec.loader.exec_module` (`load_module_from_path`), de sorte que les variables de niveau module ne persistent pas de façon fiable sur les déclencheurs. État persiste sur disque (par exemple via JSON dans `Path(__file__).resolve().parent / "state.json"`), comme indiqué dans l'exemple `shopping_list.py` et le plugin `random_reminder_loop`.

## Exemple réutilisable : messages d'accueil basés sur le temps (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` est un plugin `on_match_exec` indépendant de la langue qui résout un espace réservé de message d'accueil dans `match_data['text_after_replacement']` en utilisant l'heure actuelle (`0–23`). Si l'espace réservé est absent, il renvoie directement le message d'accueil sélectionné.

-   **`cache` :** Définissez `'cache': False` pour que les salutations dynamiques soient réévaluées à chaque correspondance (voir `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder` :** Chaîne facultative, la valeur par défaut est `"{greeting}"`. Utilise `str.replace`, donc les accolades littérales ailleurs dans le modèle sont sûres. Dans les chaînes Python `f`, échappez-le en tant que `{{greeting}}`.
-   **`greeting_slots` :** Tuple/liste facultative d'entrées `(start_hour, end_hour, candidates)`. Le bouclage de minuit (par exemple, `(22, 5, ...)`) est pris en charge. `candidates` peut être une chaîne unique ou une séquence de variantes (choisies au hasard).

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



