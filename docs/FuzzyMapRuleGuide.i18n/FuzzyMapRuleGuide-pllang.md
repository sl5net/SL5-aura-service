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

# # # Dostępne opcje konfiguracyjne użytkownika:

*   * * `command_flags` * * (liczba całkowita): flagi Regex używane podczas kompilacji wzorów.
    * Przykład: * `{'command_flags': re.IGNORECASE}`
*   * * `raw_replacement` * * * (boolean): Kiedy `True`, zastępczy tekst jest traktowany jako czysty ciąg literacki i pomijany przez `re.sub` XINLINECODEX backslash parsing. Klucz do multiline prompts lub strun z nieusuwalnymi ukośnikami wstecznymi (`\`).
    * Przykład: * `{'raw_replacement': True}`
*   * * `cache` * * (boolean): Włącza bufora wyników AURA. Ustaw na `False` zasady generujące dynamiczne wyjście (np. bieżący czas, przypadkowe dowcipy), aby upewnić się, że są one oceniane świeżo na każdym meczu.
    * Przykład: * `{'cache': False}`
*   * * `skip_list` * * (lista ciągów): Określa moduły rurociągów postprocesowych do pominięcia, gdy ta zasada pasuje.
    * Przykład: * `{'skip_list': ['LanguageTool']}`
*   * * `only_in_windows` * * (lista strun regex): Zwraca regułę tylko wtedy, gdy aktywny tytuł okna pasuje do jednego z podanych wzorów.
    * Przykład: * `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   * * `exclude_windows` * * (lista strun regex): Zapobiega uruchomieniu reguły, jeśli aktywny tytuł okna pasuje do jednego z podanych wzorów.
    * Przykład: * `{'exclude_windows': [r'Terminal', r'Claude']}`
*   * * `window_ignore_case` * * * (boolean): Kontroluje, czy dopasowanie okna (`only_in_windows` / `exclude_windows`) jest oceniane w sposób nieczuły (`True`) lub wrażliwy w zależności od przypadku (`False`). Jeśli pominięto, wraca do globalnego ustawienia `LOWERCASE_WINDOW_TITLES` w `config/settings.py`.
    * Przykład: * `{'window_ignore_case': False}`
*   * * `on_match_exec` * * (lista obiektów Path / string): Ścieżki do skryptów / wtyczek, które powinny być wykonywane, gdy ta reguła pasuje (używane mocno przez catch- all i zasady awaryjne).
    * Przykład: * `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   * * `greeting_placeholder` * * (opcjonalny ciąg znaków, domyślnie `"{greeting}"`): Placeholder zastąpiony `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`. Ustaw `'cache': False` tak aby powitanie dynamicznie aktualizowało. Szczegóły znajdują się w `docs/advanced-scripting.md`.
*   * * `greeting_slots` * * (opcjonalna krotka / lista `(start_hour, end_hour, candidates)`): Przedziały godzinne (0- 23, obsługuje obroty o północy, takie jak `(22, 5, ...)`). `candidates` może być pojedynczym łańcuchem lub sekwencją losowego wyboru.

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

