> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

Tworzenie nowych modułów wtyczek (docs / CreatingNewPluginModules.md)

Nasze ramy wykorzystują potężny system automatycznego wyszukiwania do ładowania modułów zasad. Dzięki temu dodawanie nowych zestawów poleceń jest proste i czyste, bez konieczności ręcznego rejestrowania każdego nowego komponentu. Ten przewodnik wyjaśnia jak tworzyć, tworzyć i zarządzać własnymi modułami.

Podstawowa koncepcja: moduły folderowe

Moduł jest po prostu katalogiem w katalogu `config/maps/`. System automatycznie skanuje ten katalog i traktuje każdy podfolder jako moduł do ładowania.

Step- by- Step Guide do tworzenia modułu

> * * Quick Tip (`Ctrl+N` in Interactive Rule Search): * * Na Linuksie możesz nacisnąć `Ctrl+N` w `run_rule.sh` / `search_rules.sh`, aby automatycznie wygenerować regułę planowania w oknie z Twojego bieżącego polecenia pod `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (w tym pliki `__init__.py`, `_common_meta` i `# EXAMPLE:`) i otworzyć go bezpośrednio w edytorze. Zob. [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-pllang.md).

Postępuj zgodnie z tymi krokami, aby utworzyć nowy moduł, na przykład, trzymać makra dla konkretnej gry.

* * 1. Przejdź do katalogu map * *
   Wszystkie moduły zasad znajdują się w folderze `config/maps/` projektu.

Utwórz folder modułu * *
   Utwórz nowy folder. Nazwa powinna być opisowa i używać podkreśleń zamiast spacji (np. `my_game_macros`, `custom_home_automation`).

Dodaj podfoldery językowe (krok krytyczny) * *
   W nowym folderze modułu należy utworzyć podfoldery dla każdego języka, który ma być obsługiwany.

   *   * * Konwencja nazewnictwa: * * Nazwy tych podfolderów * * muszą być poprawnymi kodami language- locale * *. System używa tych nazw do wczytania odpowiednich zasad dla aktywnego języka.
   *   * * Poprawne przykłady: * * `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   * * Ostrzeżenie: * * Jeśli użyjesz niestandardowej nazwy jak `german` lub `english_rules`, system będzie albo ignorował folder, albo traktował go jako oddzielny moduł niespecyficzny dla języka.

Dodaj pliki swoich zasad * *
   Umieść pliki zasad (np. `FUZZY_MAP_pre.py`) w odpowiednim podfolderze językowym. Najprostszym sposobem na rozpoczęcie jest skopiowanie zawartości istniejącego folderu modułu językowego do użycia jako szablon.

Przykładowa struktura katalogów

```
config/
└── maps/
    ├── standard_actions/      # An existing module
    │   ├── de-DE/
    │   └── en-US/
    │
    └── my_game_macros/        # <-- Your new custom module
        └── de-DE/             # <-- Language-specific rules
            └── FUZZY_MAP_pre.py

        ├── __init__.py        # <-- Important: This Empty File must be in every Folders!!
            
```

### Zarządzanie modułami w konfiguracji

System został zaprojektowany tak, aby wymagał minimalnej konfiguracji.

#### Włączanie modułów (domyślnie)

Moduły są **domyślnie włączone**. Tak długo, jak istnieje folder modułu w `config/maps/`, system go znajdzie i załaduje jego reguły. **Nie musisz dodawać wpisu do swojego pliku ustawień, aby włączyć nowy moduł.**

#### Wyłączanie modułów

Aby wyłączyć moduł, należy dodać jego wpis do słownika `PLUGINS_ENABLED` w pliku ustawień i ustawić jego wartość na `False`.

(Opcjonalnie) Dla wartości Prawda/Fałsz można również używać 1/0. Jednak jest to rzadkie i może zmniejszać czytelność.

**Przykład (`config/settings.py`):**
```python
# A dictionary to explicitly control the state of modules.
# The key is the path to the module relative to 'config/maps/'.
PLUGINS_ENABLED = {
    "empty_all": False,

    # This module is explicitly enabled.
    "git": True,

    # This module is also enabled. Second Parameter is per default True. Not False means True.
    # "wannweil": False,

    # This module is explicitly disabled.
    "game": False,

    # This module is disabled by other rule
    "game/game-dealers_choice": True,

    # This module is disabled by other rule
    "game/0ad": True,
}


```
Ważne notatki projektowe

*   * * Domyślne zachowanie: brak wartości wejścia `True` * *
    Jeśli moduł nie jest wymieniony w słowniku `PLUGINS_ENABLED`, domyślnie jest uznawany za * * aktywny * *. Ten projekt utrzymuje plik konfiguracyjny czysty, ponieważ trzeba tylko wymienić wyjątki.

*   Skrót do włączenia * *
    Twój system konfiguracyjny rozumie również, że wyświetlanie klucza modułu bez wartości oznacza, że jest on włączony. Na przykład dodanie `"wannweil"` do słownika jest takie samo jak dodanie `"wannweil": True`. Zapewnia to wygodny skrót dla modułów wspomagających.
    
    (Opcjonalnie) Dla True / False można również użyć 1 / 0. Jest to jednak niezbyt częste i może zmniejszyć czytelność.

*   * * Wyłączanie modułów rodzicielskich: * * Planowane zachowanie jest to, że wyłączenie modułu rodzicielskiego powinno          
    automatycznie wyłączyć wszystkie moduły dziecięce i podfoldery językowe. Na przykład ustawienie `"standard_actions": False` powinno uniemożliwić załadowanie zarówno `de-DE`, jak i `en-US`. (27.10. '25 Mon)
    
*   * * gol * *
    Celem jest dalsze wzmocnienie tego systemu. Na przykład, zapewnienie sposobu, aby ustawienia modułu dziecięcego były przestrzegane, nawet jeśli rodzic jest wyłączony, lub wprowadzenie bardziej złożonych zasad dziedziczenia. (27.10. '25 Mon)


    
    
    
t1- W tej sekcji dokumentacji [1] podświetlenie sterowania za pomocą poleceń głosowych jest znacznie bardziej przyjazne dla użytkownika i wygodne.

t2- Rozszerzamy projekt z jasnym opisem poleceń sterowania kluczami lub głosem (takich jak "Aura, włączyć / wyłączyć tryb uczenia się") i krótko wyjaśnić, jak `toggle_learning.py` automatyzuje off i dochodów zwierząt [2].


Włączenie trybu uczenia się (niezrównane szkolenie)

Aby umożliwić użytkownikowi własnego modułu automatyczne uczenie się nierozpoznanych zwrotów, gdy "Learning Mode" jest aktywny, można dołączyć regułę catch- all na * * bardzo dolnej * * liście `FUZZY_MAP_pre`.

Ta reguła wywołuje niedopasowaną wtyczkę treningową, gdy nie ma innej konkretnej reguły w Twoim pliku:

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

Wtyczka treningowa używa `f'{str(__file__)}'`, aby zlokalizować Twój plik i automatycznie dołączyć nierozpoznaną frazę do pierwszej dostępnej grupy zasad (jak Twoja główna grupa poleceń).

Włączanie trybu uczenia się poprzez komendy głosowe

Zamiast ręcznie edytować pliki, najbardziej wygodnym sposobem zarządzania tą funkcją są polecenia built- in voice:

*   * * To Enable: * * Say * "Aura, learning mode on" * or * "Aura, start learning mode" *.
*   * * Aby wyłączyć: * * Say * "Aura, learning mode off" * lub * "Aura, stop learning mode" *.

Polecenia te uruchamiają `toggle_learning.py` za kulisami, które automatycznie komentują lub nie komentują wszystkich linii w aktywnych plikach map.
    
    
    
    
Wskazówka: Po zdefiniowaniu wzorców regex, uruchom `python3 tools/map_tagger.py`, aby automatycznie generować przykłady do wyszukiwania dla narzędzi CLI. Szczegóły znajdują się w [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-pllang.md). *

