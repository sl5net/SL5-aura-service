> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura : Intégration LLM hors ligne avancée

**Statut :** Prêt pour la production
**Moteur :** Ollama (Llama 3.2 3B)
**Latence :** Instantanée (<0,1 s en cas d'accès au cache) / ~ 20 s (génération sur CPU)

## 1. La philosophie « Architecte & Stagiaire »
Aura utilise un modèle hybride pour combiner **précision** et **flexibilité** :
*   **The Architect (RegEx/Python) :** Exécution déterministe et immédiate des commandes système ("ouvrir le navigateur", "augmenter le volume").
*   **Le stagiaire (Local LLM) :** Gère les requêtes floues, les résumés et les connaissances générales. Ne devient actif que si aucune règle stricte ne s’applique.

---

## 2. Architecture performante

Afin de rendre un LLM local utilisable sur des CPU normaux (sans GPU), nous nous appuyons sur une **stratégie en 3 étapes** :

### Étape 1 : Le « Mode Instantané » (mots clés)
*   **Déclencheur :** Des mots comme "Instantané", "Rapide", "Immédiat".
*   **Logique :** contourne complètement le LLM. Compare les mots-clés d'entrée directement avec la base de données SQLite.
*   **Latence :** **< 0,05 s**

### Niveau 2 : Le cache intelligent (SQLite)
*   **Logique :** Chaque invite est hachée (SHA256). Le `llm_cache.db` est vérifié avant chaque demande à Ollama.
*   **Fonction « Variation active » :** Même en cas d'accès au cache, le système génère parfois (20 % de chances) de manière proactive une *nouvelle* variante de réponse. Objectif : ~5 variantes par question pour plus de vivacité.
*   **Fonction « Hashing sémantique » :** Pour les questions longues (> 50 caractères), le LLM extrait d'abord les mots-clés (par exemple "instructions d'installation") et les hache. Alors "Comment puis-je l'installer ?" et « Aide à l'installation s'il vous plaît » ont été reconnus comme identiques.
*   **Latence :** **~0,1 s**

### Étape 3 : génération d'API (repli)
*   **Logique :** Si aucun cache n'existe, nous appelons l'API Ollama (`http://localhost:11434/api/generate`).
*   **Optimisation:**
    *   **Limites strictes :** num_predict=150 (AURA_TECH_PROFILE) ou 512 (AURA_NORMAL_PROFILE / Mode lent) limite la longueur de réponse.
    *   **Input Piping :** Les textes volumineux (README) sont transmis via STDIN pour contourner les limites d'arguments du système d'exploitation.
*   **Latence :** **~15-25 s** (selon le processeur)

---

## 3. Mise à la terre du système (anti-hallucination)

Les LLM génériques inventent souvent des interfaces graphiques. intent_router.py utilise AURA_NORMAL_PROFILE pour les requêtes générales (ordinateurs) et injecte AURA_TECH_PROFILE spécifiquement pour le contexte Aura :

1.  **Pas d'interface graphique :** Aura est un service CLI sans tête.
2.  **Aucun fichier de configuration :** Logic est du code Python pur, pas de `.json`/`.xml`.
3.  **Déclencheur :** Le contrôle externe s'effectue via les événements du système de fichiers (`touch /tmp/sl5_record.trigger`), et non via les API.
4.  **Installation :** Prend vraiment 10 à 20 minutes en raison des téléchargements de modèles de 4 Go (évite les fausses promesses).

---

## 4. Le pont du Presse-papiers (sécurité Linux)

Les services d'arrière-plan (systemd) ne peuvent souvent pas accéder au presse-papiers (X11/Wayland) pour des raisons de sécurité.
*   **Solution :** Un script dans la session utilisateur (`clipboard_bridge.sh`) reflète le contenu dans un fichier de disque RAM (`/tmp/aura_clipboard.txt`).
*   **Aura :** Lit ce fichier et contourne tout problème d'autorisation.

---

## 5. Auto-apprentissage (réchauffement du cache)

Nous utilisons le script `warm_up_cache.py` :
1.  Il lit le `README.md` du projet.
2.  Il charge le LLM de répondre aux questions probables des utilisateurs.
3.  Il pose ces questions à Aura pour remplir automatiquement la base de données.
