# Window-Triggered Exclusions

Two module-level attributes let a plugin's own rule file declare
exclusions that activate purely from **window focus** — no voice
command has to fire first. This closes a gap that the rule-triggered
`exclude_rules` option has: `exclude_rules` only arms once its
carrying rule has actually matched (e.g. a "start game" voice
command), so switching into an already-running window (Alt-Tab,
mouse click) never arms it.

Typical use case: silence plugins that would read out private data
(phone numbers, postal codes, addresses) as literal digits while a
specific window — a game with public in-game chat, for example — has
focus, regardless of how that window was reached.

## The two attributes

| Attribute | Target | Syntax |
|---|---|---|
| `ALWAYS_EXCLUDE_WHILE_WINDOW` | Only the declaring plugin itself | List of window-title regexes |
| `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` | Any plugin, via glob/regex + `!`-negation | List of `exclude_rules`-syntax strings |

Both can be declared in the same file; they are independent and do
not interact.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

Simplest form. The declaring plugin excludes only itself while the
window title matches one of the given regexes:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Use this when a plugin's own rules should not fire in a specific
window context, and nothing else needs to be affected.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

General form. Each entry uses the exact same string syntax as the
`exclude_rules` rule option (see `FuzzyMapRuleGuide.md`): an optional
`!` negation, an optional `re:` prefix, a glob or regex target
pattern, and a `@while_window:<regex>` scope suffix. Only entries
with scope `while_window` are honored here — other scope suffixes
(`@once`, `@timeout:…`, …) are silently ignored, since there is no
rule execution to anchor them to.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

This excludes **every** plugin while a window titled like "0 A.D."
is focused, except `game/0ad` itself (negated exception) — i.e. an
allowlist of exactly one plugin, expressed as "exclude everything,
then re-allow one."

### One declaration is enough for a whole plugin tree

The target pattern is matched against each rule file's hierarchical
key (its folder path under `plugins/`), so a wildcard like
`game/0ad*` already covers every rule file in that subtree. The
declaration only needs to appear in **one** file of the plugin (for
example its `start` file) — it does not need to be repeated in every
rule file.

## Behavior

- Checked on every `process_text_in_background` call (voice or
  terminal input alike), by comparing the current window title
  against all collected declarations.
- Activates immediately: since the window is already confirmed at
  detection time, there is no launch-grace period (unlike a
  rule-triggered `while_window` exclusion, which gets a short grace
  period to cover the gap between issuing a launch command and the
  window actually appearing).
- Deactivates automatically once the window is left, through the
  same pruning logic that handles rule-triggered `while_window`
  exclusions.

## Verifying it fired

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

A line like the following confirms activation:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

## Relationship to `exclude_rules`

`exclude_rules` (a rule option) and these two attributes share the
same underlying exclusion engine (`ACTIVE_RULE_EXCLUSIONS`,
`while_window` scope, pruning on window change). The difference is
only *how* an exclusion gets armed: by a rule firing, or by window
focus alone. Both can be active for the same plugin at the same
time without conflict.
