> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# Heartbeat Watchdog & Incident Snapshots

Objet

Détecte quand le processus principal d'Aura cesse de répondre et enregistre automatiquement des informations diagnostiques pour une analyse ultérieure.

Comment fonctionne le rythme cardiaque

- `aura_engine.py` écrit l'horodatage Unix à `/tmp/sl5_aura/aura_engine.heartbeat` toutes les 5 secondes (Loop principale dans `scripts/py/func/main.py`)
- Le wrapper de démarrage `scripts/activate-venv_and_run-server.sh` lit également ce fichier pour décider si un redémarrage est nécessaire

Script du chien de garde

- Lieu: `scripts/monitoring/heartbeat/watchdog_check.sh`
- Exécute chaque minute via cron
- Comparer l'heure actuelle à l'horodatage du rythme cardiaque
- Seuil d'écriture : 30 secondes (6x l'intervalle d'écriture normal)
- L'état est suivi dans `scripts/monitoring/state/heartbeat_status` (`ok` ou `stale`) pour déclencher un snapshot uniquement sur la transition ok to stale, pas sur chaque vérification stale

Table des matières

Lors de la transition vers stale, `scripts/monitoring/snapshot/collect_snapshot.sh` écrit un fichier horodaté vers `incidents/` :

- État du processus (`pgrep -af`)
- Les 200 dernières lignes de `log/aura_engine.log`
- Mémoire (`free -h`) et disque (`df -h`)
- `dmesg` queue (peut échouer avec une erreur de permission en fonction de la configuration du système)
- `uptime`

Rotation

`scripts/monitoring/snapshot/rotate_snapshots.sh` conserve les 10 instantanés les plus récents, en supprimant les plus anciens.

Ajuster le seuil

Modifier `STALE_THRESHOLD_SECONDS` dans `scripts/monitoring/heartbeat/watchdog_check.sh`.

## Limite connue

`dmesg` peut nécessiter des autorisations élevées sur certains systèmes. Si oui, la section dmesg de l'instantané affiche une erreur d'autorisation au lieu de la sortie de log du noyau.

## Related

`docs/TROUBLESHOOTING.md` a les étapes orientées vers l'utilisateur pour un battement de coeur obstiné.
