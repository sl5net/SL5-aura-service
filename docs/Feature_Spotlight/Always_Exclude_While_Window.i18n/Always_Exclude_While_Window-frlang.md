> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# Exclusions de fenêtre

Deux attributs de niveau module permettent à un plugin de déclarer son propre fichier de règles
exclusions qui activent uniquement à partir de **beinture focus** — pas de voix
Le commandement doit tirer d'abord. Cela comble une lacune que la règle a déclenchée
`exclude_rules` option a: `exclude_rules` seulement une fois son
règle de portage a en fait égalé (par exemple un "jeu de démarrage" voix
commande), donc passer dans une fenêtre déjà en cours d'exécution (Alt-Tab,
clic de souris) ne jamais l'armer.

Cas d'utilisation typique: plugins silencieux qui liront les données privées
(numéros de téléphone, codes postaux, adresses)
fenêtre spécifique — un jeu avec chat public dans le jeu, par exemple — a
se concentrer, peu importe comment cette fenêtre a été atteinte.

## Les deux attributs

Attribut de la cible Syntaxe
|---|---|---|
uniquement le plugin déclarant lui-même.
`WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`: Tout plugin, via glob/regex + `!`-négation.

Les deux peuvent être déclarés dans le même dossier; ils sont indépendants et font
ne pas interagir.

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

Forme la plus simple. Le plugin déclarant exclut seulement lui-même pendant que le
le titre de la fenêtre correspond à l'un des regexes donnés:

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

Utilisez ceci quand les propres règles d'un plugin ne doivent pas tirer dans un spécifique
contexte de fenêtre, et rien d'autre ne doit être affecté.

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

Forme générale. Chaque entrée utilise exactement la même syntaxe de chaîne que la
Option de règle `exclude_rules` (voir `FuzzyMapRuleGuide.md`): une option
`!` négation, préfixe optionnel `re:`, cible glob ou régex
et un suffixe de portée `@while_window:<regex>`. Seulement entrées
avec scope `while_window` sont honorés ici — autres suffixes de scope
(`@once`, `@timeout:…`, ...) sont silencieusement ignorés, car il n'y a pas
la règle exécution pour les ancrer.

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

Ceci exclut **chaque** plugin alors qu'une fenêtre intitulée comme "0 A.D."
est concentré, sauf `game/0ad` lui-même (exception refusée) — c'est-à-dire
allowlist de exactement un plugin, exprimé comme "exclus tout,
puis re-confirmer une."

### Une déclaration suffit pour un arbre de plugin entier

Le modèle cible est comparé à la hiérarchie de chaque fichier de règles
clé (son chemin de dossier sous `plugins/`), donc une wildcard comme
`game/0ad*` couvre déjà tous les fichiers de règles de ce sous-arbre. Les
la déclaration doit uniquement apparaître dans le fichier **one** du plugin (pour
exemple son fichier `start`) — il n'a pas besoin d'être répété dans chaque
fichier de règles.

Comportement

- Vérification de chaque appel `process_text_in_background` (voix ou
  en comparant le titre actuel de la fenêtre
  contre toutes les déclarations collectées.
- Active immédiatement : puisque la fenêtre est déjà confirmée à
  temps de détection, il n'y a pas de période de lancement
  exclusion `while_window` déclenchée par la règle, qui obtient une courte grâce
  période pour couvrir l'écart entre la délivrance d'une commande de lancement
  fenêtre apparaissant réellement).
- Désactive automatiquement une fois que la fenêtre est laissée, à travers la
  la même logique de taille qui gère `while_window`
  les exclusions.

Vérifier qu'il a tiré

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

Une ligne comme la suivante confirme l'activation:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

## Relation avec `exclude_rules`

`exclude_rules` (une option de règle) et ces deux attributs partagent la
le même moteur d'exclusion sous-jacent (`ACTIVE_RULE_EXCLUSIONS`,
Portée `while_window`, taille sur changement de fenêtre). La différence est de
Uniquement *comment* une exclusion s'arme: par une règle tir, ou par fenêtre
Concentrez-vous seul. Les deux peuvent être actifs pour le même plugin en même temps
temps sans conflit.
