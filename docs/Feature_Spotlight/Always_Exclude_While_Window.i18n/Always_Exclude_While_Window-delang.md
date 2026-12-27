> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# Durch Fenster ausgelöste Ausschlüsse

Zwei Attribute auf Modulebene ermöglichen die Deklaration der eigenen Regeldatei eines Plugins
Ausschlüsse, die ausschließlich über den **Fensterfokus** aktiviert werden – keine Stimme
Der Befehl muss zuerst ausgelöst werden. Damit wird eine Lücke geschlossen, die durch die Regel entstanden ist
Die Option `exclude_rules` hat: `exclude_rules` aktiviert sich erst, wenn es aktiviert ist
Trageregel tatsächlich übereinstimmt (z. B. eine „Spiel starten“-Stimme).
Befehl), also Wechsel in ein bereits laufendes Fenster (Alt-Tab,
(Mausklick) aktiviert es niemals.

Typischer Anwendungsfall: Plugins zum Schweigen bringen, die private Daten auslesen würden
(Telefonnummern, Postleitzahlen, Adressen) als wörtliche Ziffern, während a
Ein bestimmtes Fenster – zum Beispiel ein Spiel mit öffentlichem In-Game-Chat – hat
Fokus, unabhängig davon, wie dieses Fenster erreicht wurde.

## Die beiden Attribute

| Attribut | Ziel | Syntax |
|---|---|---|
| `ALWAYS_EXCLUDE_WHILE_WINDOW` | Nur das deklarierende Plugin selbst | Liste der Fenstertitel-Regexes |
| `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` | Jedes Plugin, über glob/regex + `!`-negation | Liste der `exclude_rules`-Syntaxzeichenfolgen |

Beide können in derselben Datei deklariert werden; Sie sind unabhängig und tun es
nicht interagieren.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

Einfachste Form. Das deklarierende Plugin schließt nur sich selbst aus, während das
Der Fenstertitel entspricht einem der angegebenen regulären Ausdrücke:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Verwenden Sie dies, wenn die eigenen Regeln eines Plugins in einem bestimmten Fall nicht ausgelöst werden sollen
Fensterkontext, und nichts anderes muss beeinflusst werden.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

Allgemeine Form. Jeder Eintrag verwendet genau dieselbe Zeichenfolgensyntax wie der
`exclude_rules`-Regeloption (siehe `FuzzyMapRuleGuide.md`): eine optionale Option
`!`-Negation, ein optionales `re:`-Präfix, ein Glob- oder Regex-Ziel
Muster und ein `@while_window:<regex>`-Bereichssuffix. Nur Einträge
mit dem Bereich `while_window` werden hier berücksichtigt – andere Bereichssuffixe
(`@once`, `@timeout:…`, …) werden stillschweigend ignoriert, da es keine gibt
Regelausführung, an der sie verankert werden sollen.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

Dies schließt **jedes** Plugin aus, während ein Fenster mit dem Titel „0 A.D.“ angezeigt wird.
ist fokussiert, außer `game/0ad` selbst (negierte Ausnahme) – also ein
Zulassungsliste von genau einem Plugin, ausgedrückt als „Alles ausschließen,
dann erlaube wieder einen.

### Eine Deklaration reicht für einen ganzen Plugin-Baum

Das Zielmuster wird mit der Hierarchie jeder Regeldatei abgeglichen
Schlüssel (sein Ordnerpfad unter `plugins/`), also ein Platzhalter wie
`game/0ad*` deckt bereits jede Regeldatei in diesem Teilbaum ab. Der
Die Deklaration muss nur in **einer** Datei des Plugins erscheinen (z
Beispiel die `start`-Datei) – es muss nicht in jedem wiederholt werden
Regeldatei.

## Verhalten

- Wird bei jedem `process_text_in_background`-Anruf (Sprach- oder Sprachanruf) überprüft
  Terminal-Eingaben gleichermaßen), indem der aktuelle Fenstertitel verglichen wird
  gegen alle gesammelten Erklärungen.
- Wird sofort aktiviert: da das Fenster bereits bestätigt ist
  Erkennungszeit gibt es keine Startfrist (im Gegensatz zu a
  Durch die Regel ausgelöster `while_window`-Ausschluss, der eine kurze Frist erhält
  Zeitraum, um die Lücke zwischen der Erteilung eines Startbefehls und dem zu schließen
  Fenster tatsächlich erscheint).
- Deaktiviert sich automatisch, sobald das Fenster verlassen wird
  Dieselbe Bereinigungslogik, die durch Regeln ausgelöste `while_window` verarbeitet
  Ausschlüsse.

## Es wird überprüft, ob es ausgelöst wurde

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

Eine Zeile wie die folgende bestätigt die Aktivierung:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

## Beziehung zu `exclude_rules`

`exclude_rules` (eine Regeloption) und diese beiden Attribute teilen sich das
gleiche zugrunde liegende Ausschluss-Engine (`ACTIVE_RULE_EXCLUSIONS`,
`while_window`-Bereich, Bereinigung bei Fensterwechsel). Der Unterschied ist
Nur *wie* ein Ausschluss aktiviert wird: durch das Auslösen einer Regel oder durch ein Fenster
Konzentrieren Sie sich allein. Beide können gleichzeitig für dasselbe Plugin aktiv sein
Zeit ohne Konflikte.
