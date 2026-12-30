> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

## Problème: Aura arrête de répondre / Heartbeat Goes Stale

**Symptôme:** Aura travaillait, puis s'arrêtait silencieusement. Pas de dialogue de crash, pas d'erreur évidente.

**Vérifier l'âge du rythme cardiaque:**
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
Une valeur supérieure à 30 signifie que le battement du cœur est obscène (Aura probablement pendu ou mort).

**Vérifier si le processus est toujours en cours :**
```bash
pgrep -af aura_engine.py
```

**Photographies d'incident automatique:**

Un chien de garde vérifie le rythme cardiaque chaque minute via Cron. Lorsqu'il est en panne, un instantané est automatiquement enregistré sur `incidents/` (log tail, process status, memory, disk, uptime), en conservant les 10 derniers incidents.
```bash
ls -la incidents/
```

**Redémarrer s'il n'est pas lancé:**
```bash
scripts/restart_venv_and_run-server.sh
```

**Source du chien de garde:** `scripts/monitoring/heartbeat/watchdog_check.sh`


# Dépannage SL5 Aura

Diagnostic rapide

Commencez toujours ici :

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## Problème: Aura ne commence pas

**Symptôme:** Pas de son de démarrage, pas de processus visible dans `pgrep`.

**Vérifier le journal:**
```bash
tail -30 log/aura_engine.log
```

** Causes communes :**

Erreur dans log
|---|---|
Exécuter à nouveau le script de configuration : `bash setup/manjaro_arch_setup.sh`
`No module named 'objgraph'`.`.venv` a été recréé — réinstaller: `pip install -r scripts/infra/requirements/requirements.txt`.
`Address already in use`
`Model not found`
`pygame.mixer not available`

---

## Problème: Pas de son sur Startup (pygame.mixer)

**Symptôme:** Avertissement ou erreur concernant `pygame.mixer` non disponible. Aura commence
mais ne joue aucun son.

** Parce que :** La construction pygame de votre système n'inclut pas le support audio, ni SDL2
les bibliothèques audio manquent.

**Fix sur Arch/Manjaro:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

**Fix sur Ubuntu/Debian:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura continuera à fonctionner sans son — ce n'est pas une erreur fatale.

---

## Problème: Aura craque après la première dictée

**Symptôme:** Fonctionne une fois, puis meurt silencieusement.

**Check stderr:**
```bash
cat /tmp/aura_stderr.log | tail -30
```

**Si vous voyez `Segmentation Fault` ou `double free`:**

C'est un problème connu sur les systèmes avec glibc 2.43+ (CachyOS, plus récent Arch).

```bash
sudo pacman -S mimalloc
```

milalloc est automatiquement utilisé par le script de démarrage si installé. Confirmez qu'il est actif — vous devriez le voir au démarrage:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

Problème : La clé de déclenchement ne fait rien

**Symptôme:** Vous appuyez sur la touche chaude mais rien ne se passe — pas de son, pas de texte.

**Vérifier si le moniteur de fichiers est en cours d'exécution:**
```bash
pgrep -a type_watcher
```

Si rien n'apparaît, redémarrez Aura :
```bash
./scripts/restart_venv_and_run-server.sh
```

**Vérifier si le fichier de déclenchement est créé :**
```bash
ls -la /tmp/sl5_record.trigger
```

Si le fichier n'est jamais créé, votre hotkey ne fonctionne pas — voir ci-dessous.

---

Problème : Hotkey ne travaille pas sur Wayland

**Symptôme:** CopyQ est installé et configuré, mais en appuyant sur la touche
rien sur une session de Wayland.

** Parce que:** CopyQ touches mondiales ne fonctionnent pas de façon fiable sur Wayland sans
configuration supplémentaire. Cela affecte KDE Plasma, GNOME et autres
Compositeurs de Wayland.

Option 1: Paramètres du système KDE (Recommandé pour KDE Plasma)

1. Ouvrir **Paramètres du système → Raccourcis → Raccourcis personnalisés**
2. Créer un nouveau raccourci de type **Commande/URL**
3. Définissez la commande à :
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. Assignez votre combinaison de clés préférée (par exemple `F9` ou `Ctrl+Alt+Space`)

Option 2: dotool (travaille sur n'importe quel compositeur Wayland)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

Ensuite, utilisez le gestionnaire de raccourcis de votre bureau pour exécuter:
```bash
touch /tmp/sl5_record.trigger
```

Option 3: Ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

Configurez ensuite votre raccourci pour exécuter :
```bash
touch /tmp/sl5_record.trigger
```

Option 4: GNOME (en utilisant les paramètres dconf / GNOME)

1. Ouvrir **Paramètres → clavier → Raccourcis personnalisés**
2. Ajoutez un nouveau raccourci avec la commande & #160;:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. Attribuer une combinaison de clés

Option 5: CopierQ avec la correction Wayland

Certains compositeurs Wayland permettent à CopyQ de fonctionner si commencé avec :
```bash
QT_QPA_PLATFORM=xcb copyq
```

Cela force CopyQ à utiliser XWayland, qui prend en charge les touches mondiales.

---

## Problème : Le texte apparaît mais sans corrections

**Symptôme:** La dictation fonctionne mais tout reste en minuscules, aucune correction de grammaire.

**Vérifier si LanguageTool fonctionne :**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

Si cela renvoie une erreur, LanguageTool ne s'exécute pas. Aura devrait commencer.
automatiquement — vérifiez le journal des erreurs liées à LanguageTool:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

**Cochez le journal des outils linguistiques:**
```bash
cat log/languagetool_server.log | tail -20
```

---

## Problème: Aura tient dans DEV MODE

**Symptôme:** Avec `DEV_MODE = 1`, Aura s'accroche après le premier déclenchement et s'arrête
répondre.

** Parce que :** Le volume de log élevé de plusieurs threads surcharge le système de log.

**Fixation:** Ajouter un filtre journal dans `config/filters/settings_local_log_filter.py`:

```python
LOG_ONLY = [
    r"Successfully",
    r"CRITICAL",
    r"📢📢📢 #",
    r"window_title",
    r":st:",
]
LOG_EXCLUDE = []
```

Enregistrer le fichier — Aura recharge automatiquement le filtre. Pas besoin de redémarrer.

---

Problème : plugins.zip Grandit sans fin / CPU élevé

**Symptôme:** 100% CPU, ventilateurs à pleine vitesse, `plugins.zip` pousse sans s'arrêter.

** Parce que :** L'emballeur sécurisé réemballe les fichiers dans une boucle infinie.

**Fixation:** Assurez-vous que les fichiers `.blob` et `.zip` sont exclus de l'horodatage.
Vérifiez `scripts/py/func/secure_packer_lib.py` autour de la ligne 86:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

Si cette ligne manque, ajoutez-la.

---

## Problème: Règles non firing

**Symptôme:** Vous dictez une phrase de déclenchement mais la règle ne fait rien.

**Checklist:**

1. La règle est-elle dans le bon fichier ? (`FUZZY_MAP_pre.py` = avant LanguageTool,
   `FUZZY_MAP.py` = après)
2. Le fichier map est-il enregistré ? Aura recharge lors de l'enregistrement — vérifier le journal pour
   `Successfully reloaded`.
3. Est-ce que le motif correspond à ce que Vosk transcrit en fait ? Vérifiez le journal
   la transcription brute:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. `only_in_windows` est-il réglé et la mauvaise fenêtre est active ?
5. Une règle plus générale correspond-elle en premier? Les règles sont traitées de haut en bas —
   mettre des règles spécifiques avant les règles générales.

---

## Collecte de journaux pour les rapports de bogue

Pour signaler un problème, veuillez inclure :

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

Post to: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
