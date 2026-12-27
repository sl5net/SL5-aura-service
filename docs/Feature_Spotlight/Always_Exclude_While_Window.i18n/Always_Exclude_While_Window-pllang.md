> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# Window- Wyłączenia z gry

Dwa atrybuty modulelelelelelevel pozwalają na deklarowanie własnego pliku zasad
wyłączeń, które aktywują wyłącznie z * * focus okna * * - bez głosu
Dowódca musi strzelić pierwszy. To zamyka lukę, którą wywołała zasada.
Opcja `exclude_rules` ma: `exclude_rules` broni tylko raz
zasada noszenia rzeczywiście dopasowane (np. "start game" voice
polecenie), więc przełączanie się do już uruchomionego okna (Alt- Tab,
kliknięcie myszą) nigdy go nie uzbroić.

Typowy przypadek użycia: wtyczek milczących, które odczytywałyby prywatne dane
(numery telefonów, kody pocztowe, adresy) jako dosłowne cyfry
konkretne okno - gra z publicznym czatem in- game, na przykład - ma
skupienie się, niezależnie od tego, jak to okno zostało osiągnięte.

# # Dwa atrybuty

124; Atrybut 124; Cel 124; Składnia 124;
|---|---|---|
`ALWAYS_EXCLUDE_WHILE_WINDOW` XINLINEDE0X X124; Tylko sam plugin deklarujący 124; Lista regexów tytułu window- 124;
`WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` XINLINLINECODEX 124; Każda wtyczka, za pośrednictwem glob / regex + `!`- negacja 124; Lista łańcuchów składni `exclude_rules`- 124;

Oba mogą być zadeklarowane w tym samym pliku; są niezależne i zrobić
nie wchodzić w interakcje.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

Najprostsza forma. Name
tytuł okna pasuje do jednej z podanych kategorii:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Użyj tego, gdy własne zasady wtyczki nie powinny strzelać w określonym
kontekst okna i nic innego nie musi być naruszone.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

Formularz ogólny. Każdy wpis używa dokładnie tej samej składni łańcucha co
Opcja reguły `exclude_rules` (patrz `FuzzyMapRuleGuide.md`): opcja opcjonalna
Negacja `!`, opcjonalny prefiks `re:`, cel glob lub regex
wzór i przyrost zakresu `@while_window:<regex>`. Tylko wpisy
z zakresu `while_window` są uhonorowane tutaj - inne przyrostki zakresu
(`@once`, `@timeout:…`,...) są po cichu ignorowane, ponieważ nie ma
Zarządzić egzekucję, by ich zakotwiczyć.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

To wyklucza wtyczkę * * every * * podczas gdy okno nazwane jak "0 A.D."
jest skoncentrowany, z wyjątkiem samego `game/0ad` (negated exception) - tj.
dopuszczalna lista dokładnie jednej wtyczki, wyrażona jako "wykluczyć wszystko,
To pozwól na to ponownie ".

Jedna deklaracja wystarczy na całe drzewo plugin

Schemat docelowy jest dopasowany do hierarchii każdego pliku
klawisz (jego ścieżka folderu pod `plugins/`), więc karta typu
`game/0ad*` obejmuje już każdy plik zasad w tym poddrzewie. W
deklaracja musi pojawić się tylko w pliku * * 1 * * wtyczki (dla
przykład pliku `start`) - nie trzeba go powtarzać w każdym pliku
Plik zasad.

# Behavior

- Sprawdziłem każde połączenie `process_text_in_background` (głos lub
  wejście terminala), porównując bieżący tytuł okna
  w stosunku do wszystkich zebranych deklaracji.
- Aktywuje się natychmiast: ponieważ okno jest już potwierdzone w
  czas detekcji, nie ma okresu launch- Grace (w przeciwieństwie do
  wyłączenie `while_window` wywołane regulacją, które otrzymuje krótką łaskę
  okres na pokrycie luki między wydaniem polecenia startu a
  okienko rzeczywiście pojawiające się).
- Dezaktywuje się automatycznie po opuszczeniu okna przez
  ta sama logika przycinania, która obsługuje `while_window`
  Wyłączenia.

# # Verifying it fired

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

Linia taka jak:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

Związek z `exclude_rules`

`exclude_rules` (opcja reguły) i te dwa atrybuty dzielą
ten sam podstawowy silnik wykluczenia (`ACTIVE_RULE_EXCLUSIONS`,
Zakres `while_window`, przycinanie przy zmianie okna). Różnica jest taka, że
Tylko * jak * wykluczenie staje się uzbrojone: przez zasady strzelanie, lub przez okno
Skup się. Oba mogą być aktywne dla tej samej wtyczki w tym samym
czas bez konfliktu.
