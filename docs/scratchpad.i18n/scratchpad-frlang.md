> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# Onglet-Bascule :

# Alt : 1-9
## Alt+9 déclenche tous les boutons

# Onglet : 1-9
## 9 active tous les boutons

# Pavé numérique : 1-9
## NumPad+9 active tous les boutons

## Routage et comportement des règles
- **Paramètres**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, actif même lorsque `DEV_MODE = 1`; contourné pendant `AURA_SELF_TEST_RUNNING`) et `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"`) `"async"`.

- **`FUZZY_MAP_pre` Full-match**: Bypasse Scratchpad et injecte directement (utile pour les commandes et les champs de formulaire).
- **Discours normal et `FUZZY_MAP`**: Ouvre ou ajoute à Scratchpad lorsque le mode d'examen est activé.
- **CLI / API (`output_dir_override`)**: `/process_cli` requêtes contourner Scratchpad et écrire des fichiers de sortie directement.

