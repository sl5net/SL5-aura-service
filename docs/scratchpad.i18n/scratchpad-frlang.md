> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# Revue AURA Scratchpad

Consultez le tampon pour inspecter et appliquer les suggestions de LanguageTool avant d'injecter du texte dicté dans la fenêtre cible.

Contrôles et raccourcis

Modes raccourcis (cycle `Tab`)
Appuyez sur `Tab` (lorsque les suggestions sont visibles) ou cliquez sur le bouton `[Tab: ...]` pour les modes de cycle :
- **Direct** (`[Tab: 0-9]`): appuyez directement sur `0`-`9`.
- **Alt** (`[Tab: Alt+0-9]`): appuyez sur `Alt+0`-`Alt+9` (`Option` sur macOS).
- **NumPad** (`[Tab: NumPad]`): appuyez sur NumPad chiffres `0`-`9`.

Les préférences `shortcut_mode` et `enter_submits` sélectionnées persistent dans `data/_scratchpad/state.json`.

### Clés de suggestions et d'action
- **`1`-`8`**: Appliquer le bouton de suggestion de LanguageTool correspondant (également cliquable par la souris; les boutons s'enveloppent automatiquement sur plusieurs lignes).
- **`9` (`All`)**: Appliquer le premier remplacement de chaque match. Montré dans la rangée d'en-tête supérieure à côté du bouton de conseils seulement lorsque plus d'une correspondance remplaçable existe.
- **`0` (`All & Inject`)**: Appliquer le premier remplacement de chaque match, injecter du texte et fermer. Si aucune correspondance n'existe, l'en-tête affiche `Alt+0: Inject` en mode `alt` ou `Inject & Close` dans d'autres modes.
- **`Enter` / `Ctrl+Enter` (`Cmd+Enter` sur macOS)**: Injecter et fermer (cliquez sur le bouton de relent supérieur gauche pour voir si `Enter` soumet ou insère une nouvelle ligne).
- **`Esc` / `Discard`**: Fermez le scratch sans injecter.

## Routage et comportement des règles
- **Paramètres**: `SCRATCHPAD_REVIEW_MODE_ENABLED` (`True`/`False`, actif même lorsque `DEV_MODE = 1`; contourné pendant `AURA_SELF_TEST_RUNNING`) et `SCRATCHPAD_INITIAL_LT_MODE` (`"sync"`) `"async"`.

- **`FUZZY_MAP_pre` Full-match**: Bypasse Scratchpad et injecte directement (utile pour les commandes et les champs de formulaire).
- **Discours normal et `FUZZY_MAP`**: Ouvre ou ajoute à Scratchpad lorsque le mode d'examen est activé.
- **CLI / API (`output_dir_override`)**: `/process_cli` requêtes contourner Scratchpad et écrire des fichiers de sortie directement.

Notes transversales
- **Les touches de modification** (`scripts/py/func/scratchpad/modifier_state.py`): Pure `is_ctrl_pressed` et `is_alt_pressed` aide la carte `Control` et `Alt` par plate-forme (Linux `Mod1` Alt, Windows `0x20000` Alt tout en ignorant NumLock `0x0008`, macOS `0x0008` Commande comme Ctrl et `0x0010` Option comme Alt).
- **Couleurs de bouton** (`scripts/py/func/scratchpad/create_action_button.py`): maintient `tk.Button` inchangé sur Linux/Windows et utilise un `tk.Label` cliquable/hoverable sur macOS afin que les couleurs de thème foncé restent lisibles sous Aqua Tk.
- **Les polices UI** (`scripts/py/func/scratchpad/ui_font.py`): Pure `resolve_ui_font_family` et `get_ui_font` aident à retourner `"Sans"` sous Linux, `"Segoe UI"` sous Windows et `"Helvetica"` sous macOS.
- Les chemins de code macOS et Windows sont séparés par un paramètre `platform` explicite pour les tests unitaires et n'ont pas encore été testés sur ces systèmes d'exploitation.

## Limites connues
- **Couleur emoji rendu sur Linux/X11**: Tcl/Tk `8.6.16` sur X11 a un rendu emoji de couleur limitée à l'intérieur de `tkinter.Text`, en fonction du repli de policeconfig. Les caractères non BMP UTF-8 (comme `U+1F5E3`) sont encore conservés en interne et injectés correctement dans la fenêtre cible.

