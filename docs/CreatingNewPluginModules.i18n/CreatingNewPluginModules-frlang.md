> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

## Création de nouveaux modules de plugin ( docs/CreatingNewPluginModules.md )

Notre cadre utilise un système puissant d'auto-découverte pour charger les modules de règles. Cela rend l'ajout de nouveaux ensembles de commandes simple et propre, sans avoir besoin d'enregistrer manuellement chaque nouveau composant. Ce guide explique comment créer, structurer et gérer vos propres modules personnalisés.

### Le concept central : modules basés sur des dossiers

Un module est simplement un dossier dans le répertoire `config/maps/`. Le système scanne automatiquement ce répertoire et considère chaque sous-dossier comme un module pouvant être chargé.

Guide étape par étape pour la création d'un module

> **Conseil rapide (`Ctrl+N` dans la recherche interactive des règles):** Sous Linux, vous pouvez appuyer sur `Ctrl+N` dans `run_rule.sh` / `search_rules.sh` pour générer automatiquement une règle de plan à champ de fenêtre à partir de votre invite actuelle sous `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (y compris les fichiers `__init__.py`, `_common_meta` et `# EXAMPLE:`) et l'ouvrir directement dans votre éditeur. Voir [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-frlang.md).

Suivez ces étapes pour créer un nouveau module, par exemple, pour tenir des macros pour un jeu spécifique.

**1. Naviguer dans le répertoire des cartes * *
   Tous les modules de règles résident dans le dossier `config/maps/` du projet.

Créer votre dossier de module * *
   Créer un nouveau dossier. Le nom doit être descriptif et utiliser des accents au lieu d'espaces (p. ex. `my_game_macros`, `custom_home_automation`).

Ajouter des sous-dossiers linguistiques (étape critique)**
   Dans votre nouveau dossier module, vous devez créer des sous-dossiers pour chaque langue que vous souhaitez prendre en charge.

   *   **Convention de Naming :** Les noms de ces sous-dossiers **doivent être des codes linguistiques et locaux valides**. Le système utilise ces noms pour charger les règles correctes pour la langue active.
   *   ** Exemples de corrections :** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   **Attention :** Si vous utilisez un nom non standard comme `german` ou `english_rules`, le système ignorera le dossier ou le traitera comme un module distinct, non spécifique à la langue.

Ajouter vos fichiers de règles * *
   Placez vos fichiers de règles (par exemple `FUZZY_MAP_pre.py`) dans le sous-dossier de langue approprié. La façon la plus simple de commencer est de copier le contenu d'un dossier de module de langue existant à utiliser comme modèle.

### Exemple de structure de répertoire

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

### Gestion des modules dans la configuration

Le système est conçu pour nécessiter une configuration minimale.

#### Activation des modules (par défaut)

Les modules sont **activés par défaut**. Tant qu'un dossier de module existe dans `config/maps/`, le système le trouvera et chargera ses règles. **Vous n'avez pas besoin d'ajouter une entrée dans votre fichier de configuration pour activer un nouveau module.**

#### Désactivation des modules

Pour désactiver un module, vous devez ajouter une entrée pour celui-ci dans le dictionnaire `PLUGINS_ENABLED` de votre fichier de paramètres et définir sa valeur sur `False`.

(Optionnel) Pour Vrai/Faux, vous pouvez également utiliser 1/0. Cependant, cela est peu courant et peut réduire la lisibilité.

**Exemple (`config/settings.py`) :**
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
Notes de conception importantes

*   **Comportement par défaut: aucune entrée n'est égale à `True`* *
    Si un module n'est pas listé dans le dictionnaire `PLUGINS_ENABLED`, il est considéré **actif** par défaut. Cette conception maintient le fichier de configuration propre, car vous devez seulement lister les exceptions.

*   Shorthand pour activer * *
    Votre système de configuration comprend également que l'inscription d'une clé de module sans valeur implique qu'elle est activée. Par exemple, ajouter `"wannweil"` au dictionnaire est le même que d'ajouter `"wannweil": True`. Cela fournit un raccourci pratique pour permettre des modules.
    
    (Facultatif) Pour True/False, vous pouvez également utiliser 1/0. Cependant, cela est rare et peut réduire la lisibilité.

*   **Modules parent invalidants :** Le comportement prévu est qu'il faut désactiver un module parent          
    désactiver automatiquement tous ses modules pour enfants et sous-dossiers de langue. Par exemple, le réglage de `"standard_actions": False` devrait empêcher le chargement de `de-DE` et `en-US`. (27.10.'25 Mon)
    
*   **Objectif * *
    L'objectif est d'améliorer encore ce système. Par exemple, fournir un moyen de respecter les paramètres du module enfant même si le parent est handicapé, ou introduire des règles de succession plus complexes. (27.10.'25 Mon)


    
    
    
t1- Il est en effet beaucoup plus convivial et pratique de mettre en évidence le contrôle via les commandes vocales directement dans cette section de documentation [1].

t2- Nous étendons le brouillon avec une description claire des commandes de la clé ou de la commande vocale (telles que : Aura, allumer / désactiver le mode d'apprentissage) et nous expliquons brièvement comment `toggle_learning.py` automatise l'animal hors et revenu [2].


Permettre le mode d'apprentissage (formation non assortie)

Pour permettre à votre module personnalisé d'apprendre automatiquement des phrases non reconnues lorsque le "mode d'apprentissage" est actif, vous pouvez ajouter une règle de capture-all au **très bas** de votre liste `FUZZY_MAP_pre`.

Cette règle invoque le plugin de formation inégalé quand aucune autre règle spécifique dans votre fichier ne correspond:

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

Le plugin de formation utilise `f'{str(__file__)}'` pour localiser votre fichier et ajouter automatiquement la phrase non reconnue au premier groupe de règles disponible (comme votre groupe de commande principal).

Basculer le mode d'apprentissage via les commandes vocales

Au lieu d'éditer les fichiers manuellement, la façon la plus confortable de gérer cette fonctionnalité est via des commandes vocales intégrées:

*   **Pour activer :** Dites *"Aura, mode d'apprentissage sur"* ou *"Aura, mode d'apprentissage de démarrage"*.
*   **Pour désactiver :** Dites *"Aura, mode d'apprentissage désactivé"* ou *"Aura, mode d'apprentissage arrêté"*.

Ces commandes déclenchent `toggle_learning.py` dans les coulisses, qui commente ou décommente automatiquement les lignes de capture sur vos fichiers de cartes actifs.
    
    
    
    
Astuce : Après avoir défini vos modèles de regex, lancez `python3 tools/map_tagger.py` pour générer automatiquement des exemples de recherche pour les outils CLI. Voir [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-frlang.md) pour plus de détails. *

