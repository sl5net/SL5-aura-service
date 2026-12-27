> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../FuzzyMapRuleGuide.md).*

# FUZZY _ MAP Rule Guide

# # Rule Format

```python
('replacement', r'regex_pattern', threshold, {'command_flags': re.IGNORECASE})
```

Nazwa 124; Opis 124;
|---|---|---|
124; 1 124; zamiana 124; Tekst wyjściowy po regule pasuje do Xi124;
Xi124; 2 Xi124; wzorzec Xi124; Regex lub puszysty ciąg pasujący do Xi124;
Dla zasad regex: ignorowane. Dla niejasnych zasad: minimalny wynik meczu (0- 100) 124;
Xion124; 4 Xion124; opcje Xion124; słownik opcjonalny (patrz "Opcje odniesienia" poniżej). Użyj `0` lub pomiń dla domyślnych wartości 124;


* * File- Based Replacements *
Jeśli `replacement` zaczyna się od przedrostka skonfigurowanego w `FILE4REPLACEMENT_ALLOWED_PREFIXES`
(domyślnie: `-` lub `.`), Aura traktuje go jak nazwę pliku i sprawdza jego zawartość w
katalog plugin zamiast używania dosłownie łańcucha. To trzyma tajemnice (hasła,
Klucze API) poza kodem źródłowym.
Szczegóły można znaleźć w [File_Based_Replacement.md](../Feature_Spotlight/Secure_Private_Maps/File_Based_Replacement.i18n/File_Based_Replacement-pllang.md).

# # Surowe zamiany
Domyślnie (`False`), struny zamienne są przetwarzane przez `re.sub()` firmy Python, który obsługuje użycie regex backreferences takich jak `\1` lub `\2` do wstawiania grup przechwyconych (na przykład `(r'\1', r'(\d)\s+(?=\d)', 95)`).
Jeśli Twój zamiennik jest ciągiem wieloliniowym lub zawiera nieusuwalne ukośniki (takie jak szablony kodu lub ścieżki) i powinien być zachowany dokładnie jako -is, włącz `'raw_replacement': True` w słowniku opcji:
```python
(System_Instructions, r'^(system instructions)$', 10, {'command_flags': re.IGNORECASE, 'raw_replacement': True})
```

### Dostępne opcje konfigurowane przez użytkownika:

*   **`command_flags`** (liczba całkowita): flagi wyrażeń regularnych używane podczas kompilacji wzorca.
    *Przykład:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`** (boolean): W przypadku `True` tekst zastępczy jest traktowany jako czysty literał łańcuchowy i pomijany przez analizę składniową ukośnika odwrotnego `re.sub` w języku Python. Ma kluczowe znaczenie w przypadku podpowiedzi wielowierszowych lub ciągów znaków z ukośnikami odwrotnymi bez ucieczki (`\`).
    *Przykład:* `{'raw_replacement': True}`
*   **`cache`** (boolean): Przełącza pamięć podręczną wyników AURA. Ustaw na `False` dla reguł generujących dynamiczne dane wyjściowe (np. bieżący czas, losowe dowcipy), aby mieć pewność, że są one oceniane na nowo przy każdym meczu.
    *Przykład:* `{'cache': False}`
*   **`skip_list`** (lista ciągów): Określa moduły potoku przetwarzania końcowego, które mają zostać pominięte w przypadku dopasowania tej reguły.
    *Przykład:* `{'skip_list': ['LanguageTool']}` (pomija sprawdzanie gramatyki)
*   **`only_in_windows`** (lista ciągów wyrażeń regularnych): Ogranicza regułę do uruchomienia tylko wtedy, gdy tytuł aktywnego okna pasuje do jednego z określonych wzorców.
    *Przykład:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`** (lista ciągów wyrażeń regularnych): zapobiega uruchomieniu reguły, jeśli tytuł aktywnego okna pasuje do jednego z określonych wzorców.
    *Przykład:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`** (boolean): Określa, czy dopasowywanie okna (`only_in_windows` / `exclude_windows`) jest oceniane bez uwzględniania wielkości liter (`True`) czy z uwzględnianiem wielkości liter (`False`). Jeśli zostanie pominięty, powraca do ustawienia globalnego `LOWERCASE_WINDOW_TITLES` w `config/settings.py`.
    *Przykład:* `{'window_ignore_case': False}`
*   **`on_match_exec`** (lista obiektów Path/string): Ścieżki do skryptów/wtyczek, które powinny zostać wykonane, gdy ta reguła zostanie dopasowana (często używane przez reguły catch-all i fallback).
    *Przykład:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`** (ciąg opcjonalny, domyślny `"{greeting}"`): Symbol zastępczy zastąpiony przez `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`. Ustaw `'cache': False`, aby powitanie było aktualizowane dynamicznie. Aby uzyskać szczegółowe informacje, zobacz `docs/advanced-scripting.md`.
*   **`greeting_slots`** (opcjonalna krotka/lista `(start_hour, end_hour, candidates)`): zakresy godzin (0–23, obsługuje zawijanie o północy, np. `(22, 5, ...)`). `candidates` może być pojedynczym ciągiem lub sekwencją do losowego wyboru.
*   **`exclude_rules`** (lista ciągów znaków/dykt): Tymczasowo wyłącza inne reguły (identyfikowane na podstawie ścieżki ich folderu wtyczek), objęte warunkiem (sesja, limit czasu, zdarzenie, oparte na oknie). Zobacz „Zasady wykluczeń” poniżej.
    *Przykład:* `{'exclude_rules': [r'!game/0ad*@while_window:0\s+A\.?D']}`

## Reguły wykluczeń (`exclude_rules`)

Tymczasowo wyłącza inne grupy reguł (identyfikowane przez ich wtyczkę
ścieżka folderu), gdy warunek zakresu jest spełniony. Tu chodzi o wyłączenie
*inne* reguły, nie ograniczające własnego okna tej reguły — patrz
W tym celu `only_in_windows` / `exclude_windows`.

### Składnia wzorca

| Przedrostek / Formularz | Znaczenie |
|---|---|
| (brak) | Glob (`fnmatch`), jeśli zawiera `*`, `?` lub `[`; w przeciwnym razie dopasowanie dokładne lub przedrostek ścieżki |
| `!` | Neguje dopasowanie: wyjątek, który ponownie zezwala na klucz |, który w przeciwnym razie byłby wykluczony
| `re:` | Traktuj resztę jako wyrażenie regularne Pythona (`re.search`), a nie glob |
| Segment `plugins/` | Opcjonalnie — `game/0ad*` i `plugins/game/0ad*` są równoważne; wiodący folder `plugins/` jest zawsze usuwany wewnętrznie |


### Sufiks zakresu (`@...`)

| Zakres | Klawisz dyktowania | Znaczenie |
|---|---|---|
| `session` (domyślnie) | `scope: "session"` | Aktywny przez całą sesję Aury |
| `once` | `scope: "once"` | Stosuje się raz, a następnie odrzuca |
| `timeout:<seconds>` | `timeout: <seconds>` | Wygasa po N sekundach |
| `event:<name>` | `event: "<name>"` | Wygasa w następnym pasującym zdarzeniu |
| `until_window:<regex>` | `until_window: "<regex>"` | Wygasa, gdy tytuł aktywnego okna odpowiada `<regex>` |
| `while_window:<regex>` | `while_window: "<regex>"` | Aktywne tylko wtedy, gdy tytuł okna jest zgodny z `<regex>` |

Wykluczenie `while_window` otrzymuje krótki okres karencji (obecnie 60 s)
zaraz po stworzeniu, więc przetrwa, zanim Aura potwierdzi
okno docelowe jest faktycznie aktywne. Po potwierdzeniu jest on usuwany
tylko wtedy, gdy odejdziesz od tego okna.

### Przykład

```python
{
    'exclude_rules': [
        r'!game/0ad*@while_window:0\s+A\.?D',
    ],
}
```

Wyłącza grupę reguł `game/0ad`, gdy okno ma tytuł podobny
„0 AD” jest skupiony i włącza go ponownie, gdy się przełączysz.

⚠️ Wyrażenie regularne zakresu odpowiada **tytułowi aktywnego okna**; the
sam wzorzec wykluczenia pasuje do **klucza opartego na folderze reguły** —
nie myl tych dwóch.

# # Pipeline Logic
- Zasady są przetwarzane * * top- down * *

# # Pipeline Logic

- Zasady są przetwarzane * * top- down * *
- * * Stosuje się wszystkie * * zasady dopasowania (skumulowane)
- A * * fullmatch * * (`^...$`) natychmiast zatrzymuje rurociąg
- Wcześniejsze przepisy mają pierwszeństwo przed późniejszymi przepisami

# Common Patterns

# # # Match a single word (word border)
```python
('Python', r'\bpython\b', 0, {'command_flags': re.IGNORECASE})
```

# # # Dopasować wiele wariantów
```python
('OpenAI', r'\bopen\s*ai\b', 0, {'command_flags': re.IGNORECASE})
```

# # Fullmatch - zatrzymuje rurociąg
```python
('hello koan', r'^.*$', 0, {'command_flags': re.IGNORECASE})
```
To pasuje do wszystkiego. Gazociąg zatrzymuje się tutaj. Wcześniejsze przepisy nadal mają pierwszeństwo.

# # # Match start of input
```python
('Note: ', r'^notiz\b', 0, {'command_flags': re.IGNORECASE})
```

# # Dopasuj dokładną frazę
```python
('New York', r'\bnew york\b', 0, {'command_flags': re.IGNORECASE})
```

# # Lokalizacje plików

124; Plik 124; Faza 124; Opis 124;
|---|---|---|
`FUZZY_MAP_pre.py` XINLINEDE0X X124; Pre- LanguageTool X124; Applied before spell checking X124;
`FUZZY_MAP.py` XINLINEDE1X X124; Post- LanguageTool X124; Applied after spell checking X124;
`PUNCTUATION_MAP.py` `PUNCTUATION_MAP.py` X124; Pre- LanguageTool X124; Reguły punktualizacji 124;


# # Porady

- Wstaw * * szczegółowe zasady * * przed * * ogólne * * te
- Użyj `^...$` fullmatch tylko wtedy, gdy chcesz zatrzymać wszystkie dalsze przetwarzanie
- `FUZZY_MAP_pre.py` jest idealny do korekty przed sprawdzaniem pisowni
- Zasady badania z: `s your test input` w konsoli Aura
- Kopie są tworzone automatycznie jako `.peter_backup`

Przykłady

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

# Your First Rule - Step by Step

1. Otwórz `config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py`
2. Dodaj regułę wewnątrz `FUZZY_MAP_pre = [...]`
3. Zapisz - Aura przeładowuje się automatycznie, nie trzeba ponownie uruchomić
4. Dyktate swoje frazy wyzwalające i patrzeć, jak ogień


# # Rekomendowane struktury plików

Umieść swoje zasady * * przed * * długie komentarze bloki:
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

Dlaczego? Autofix Aury skanuje tylko pierwsze ~ 1KB pliku.
Jeśli Twoje zasady pojawiają się po długim nagłówku, Auto- Fix nie może ich znaleźć ani naprawić.
Komentarz ścieżki na linii 1 jest również zalecane - pomaga ludziom szybko zidentyfikować plik.

