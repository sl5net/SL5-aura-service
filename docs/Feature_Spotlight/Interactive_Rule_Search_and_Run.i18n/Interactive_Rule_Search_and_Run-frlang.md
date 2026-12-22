> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# Recherche et exécution de règles interactives

Ce projecteur met en lumière le système interactif de recherche et d'exécution de règles, reliant les commandes vocales, la navigation en direct et l'exécution instantanée.

## Fonctionnalités principales
[1] **Recherche en direct à double volet (`fzf`) :** Le volet de gauche filtre les fichiers de règles ; le volet de droite affiche un aperçu du contexte de ligne via `preview_rule.py`.
[2] **Exécutions instantanées (`Enter` / `Ctrl+R`) :** Exécute instantanément la commande cible extraite via `run_palette_command.py` en arrière-plan.
[3] **Édition directe (`Ctrl+E`) :** Lance l'éditeur (CudaText avec `@line`, Kate/VS Code avec `--line`) directement sur la ligne ciblée.
[4] **Touche de raccourci de fenêtre flottante :** Lié à `Super+S` pour un flux de travail d'espace de travail rapide et intégré au bureau.
[5] **Propulsé par commande vocale :** De nombreuses commandes vocales préconfigurent les modèles de recherche dans `search_rules.sh` pour des recherches rapides et ciblées.
[6] **Création d'une règle de plan (`Ctrl+N`) :** Crée ou ajoute une règle de plan `FUZZY_MAP_pre.py` à l'échelle de la fenêtre (avec `__init__.py`, `_common_meta`, `only_in_windows` et `# EXAMPLE:`) à partir de l'invite actuelle sous `config/maps/_privat/quick_rules/<app>/<lang>/` et l'ouvre dans votre éditeur.
[7] **Règles épinglées par contexte (`⭐[APP]`) :** Dans `run_rule.sh`, jusqu'à 3 règles `only_in_windows` de fenêtre active (priorisées par l'historique d'exécution récent) sont marquées avec `⭐[APP]` et épinglées en haut lorsque la requête est vide.

## Support multiplateforme
- **Linux Bash (`run_rule.sh` / `search_rules.sh`) :** Implémentation complète avec suivi de l'historique et opérations de presse-papiers (`Ctrl+X` / `Ctrl+A`).
- **Windows PowerShell (`search_rules.ps1`) :** Outil compagnon offrant des capacités de recherche légère dans le terminal.

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




