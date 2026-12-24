> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

Mode hybride SL5 Aura: Intégration locale LLM & Clipboard

** État :** Stable
**Technologie:** Ollama (Llama 3.2) + Architecture des ponts de fichiers
**Confidentialité:** 100% Hors ligne

## Le concept: "Architecte et stagiaire"

Traditionnellement, Aura s'appuie sur des règles déterministes (RegEx) – rapides et précises. Voici l'Architecte**.
Le plugin local LLM** agit comme l'intérieur** : Il traite les demandes floues, résume les textes et répond aux questions générales.

Architecture: Le pont de Clipboard

En raison des restrictions de sécurité dans Linux (Wayland/X11), les processus de fond (comme Aura) ne peuvent souvent pas accéder directement au presse-papiers. Nous avons résolu cela avec une architecture **Bridge**:

1.  **Le fournisseur (session de l'utilisateur):** Un petit script shell (`clipboard_bridge.sh`) fonctionne dans la session de l'utilisateur. Il regarde le presse-papiers et reflète son contenu dans un fichier temporaire (`/tmp/aura_clipboard.txt`).
2.  **Le consommateur (Aura):** Le plugin Python lit ce fichier. Puisque l'accès aux fichiers est universel, les problèmes de permission sont contournés.

---

Guide de configuration

1. Installer Ollama
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

2. Configurez le script du pont
Créez `~/clipboard_bridge.sh` et rendez-le exécutable :

```bash
#!/bin/bash
# Mirrors clipboard to a file in RAM
FILE="/tmp/aura_clipboard.txt"
while true; do
    if command -v wl-paste &> /dev/null; then
        wl-paste --no-newline > "$FILE" 2>/dev/null
    else
        xclip -selection clipboard -o > "$FILE" 2>/dev/null
    fi
    sleep 1.5
done
```

**Important:** Ajoutez ce script à votre système Autostart !

3. Logique de connexion (`ask_ollama.py`)

Le script est situé dans `config/maps/plugins/z_fallback_llm/de-DE/`.
*   **Trigger & Modes:** `"Computer"` par défaut en mode général (`AURA_NORMAL_PROFILE`). `"Aura"`/`"Auri"` (`AURA_VARIANT_MODE` dans `config/settings.py`) et les mots-clés du domaine Aura basculent vers `AURA_TECH_PROFILE` (`intent_router.py`). En option, les modificateurs `"slow"` contournent le cache; `exclude_windows` saute les navigateurs/gestionnaires de fichiers.
*   **Mémoire:** Conserve `conversation_history.json` pour le contexte avec un délai d'inactivité automatique de 15 minutes.
*   **Ingénierie rapide:** Privilégier les données actuelles du presse-papiers sur le contexte de conversation historique afin d'éviter les hallucinations.

---

Exemples d'utilisation

1.  **Sommaire :**
    *   * Action :* Copier un long courriel ou un texte de site Web (Ctrl+C).
    *   * Commande vocale :* "Computer, résumer le texte dans le presse-papiers."

2.  **Traduction/analyse :**
    *   * Action :* Reçu un extrait de code.
    *   *Voice Command:* "Computer, que fait le code dans le presse-papiers?"

3.  **Clavardage général:**
    *   "Computer, raconte-moi une blague sur les programmeurs."

4.  **Réinitialiser la mémoire :**
    *   "Computer, tout oublier." (Clarifie l'histoire de JSON).
    
