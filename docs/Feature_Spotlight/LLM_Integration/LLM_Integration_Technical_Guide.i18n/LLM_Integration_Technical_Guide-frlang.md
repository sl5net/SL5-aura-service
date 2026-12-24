> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technical_Guide.md).*

Aura: Intégration avancée hors ligne LLM

** État :** Prêt à la production
** Moteur :** Ollama (Llama 3.2 3B)
**Latence:** instant (<0.1s sur Cache Hit) / ~20s (Génération sur CPU)

1. La philosophie "Architecte et stagiaire"
Aura fonctionne sur un modèle hybride pour équilibrer **précision** et **flexibilité**:
*   **L'architecte (RegEx/Python):** Exécution déterministe et instantanée pour les commandes système (par exemple, "Open Browser", "Volume Up").
*   **Le stagiaire (LLM local):** Gérez les requêtes floues, la synthèse et les connaissances générales. Il n'est déclenché que si aucune règle stricte ne correspond ou des mots clés spécifiques sont utilisés.

---

2. Architecture de performance

Pour rendre un LLM local utilisable sur les processeurs standards sans accélération GPU, nous avons mis en œuvre une stratégie de performance **3-Layer**:

### Layer 1: Le "mode instantané" (mots clés)
*   **Trigger:** Mots comme "Instant", "Schnell", "Sofort".
*   **Logic:** contourne entièrement le LLM. Il compare les mots-clés d'entrée de l'utilisateur à la base de données SQLite locale en utilisant l'intersection définie.
*   **Latence:** ** < 0,05s**

### Couche 2 : Le Smart Cache (SQLite)
*   **Logique :** Chaque invite est hachée (SHA256). Avant de demander à Ollama, nous vérifions `llm_cache.db`.
*   **Fonction « Variation active » :** Même s'il existe un résultat dans le cache, le système génère parfois (20 % de chances) une *nouvelle* variante pour apprendre différentes formulations pour la même question. Idéalement, nous stockons environ 5 variantes par question.
*   **Fonction « Hashing sémantique » :** Pour les questions longues (> 50 caractères), nous utilisons le LLM pour extraire d'abord les mots-clés (par exemple, "guide d'installation") et les hacher au lieu de la phrase complète. Cela correspond à « Comment puis-je installer ? » avec "Instructions d'installation s'il vous plaît".
*   **Latence :** **~0,1 s**

### Couche 3 : La génération d'API (repli)
*   **Logique :** Si aucun cache n'existe, nous appelons l'API Ollama (`http://localhost:11434/api/generate`).
*   **Optimisation:**
    *   **Limites strictes :** `num_predict=150` (`AURA_TECH_PROFILE`) ou `512` (`AURA_NORMAL_PROFILE` / mode lent) limite la longueur de réponse.
    *   **Input Piping :** Les textes volumineux (README) sont transmis via STDIN pour éviter les limites d'arguments du système d'exploitation.
*   **Latence :** **~15-25 s** (en fonction du processeur)

---

## 3. Mise à la terre du système (anti-hallucination)

Les LLM génériques ont tendance à inventer des éléments GUI. `intent_router.py` utilise **`AURA_NORMAL_PROFILE`** pour les requêtes générales (`Computer`) et injecte **`AURA_TECH_PROFILE`** pour les requêtes du domaine Aura :

1.  **Pas d'interface graphique :** Aura est un service CLI sans tête.
2.  **Aucun fichier de configuration :** La logique est du code Python, pas `.json`/`.xml`.
3.  **Déclencheurs :** Le contrôle externe fonctionne via la création de fichiers (`touch /tmp/sl5_record.trigger`), et non via les API.
4.  **Installation :** Prend 10 à 20 minutes en raison des téléchargements de modèles de 4 Go (évite les mensonges "Il s'installe en 3 secondes").

---

## 4. Le pont du Presse-papiers (sécurité Linux)

Les services d'arrière-plan (systemd) ne peuvent pas accéder directement au presse-papiers X11/Wayland en raison de l'isolement de sécurité.
*   **Solution :** Un script de session utilisateur (`clipboard_bridge.sh`) reflète le contenu du presse-papiers dans un fichier de disque RAM (`/tmp/aura_clipboard.txt`).
*   **Aura :** Lit ce fichier, en contournant tous les problèmes d'autorisation.

---

## 5. Auto-apprentissage (réchauffement du cache)

Nous fournissons un script `warm_up_cache.py`.
1.  Il lit le projet `README.md`.
2.  Il demande au LLM d'inventer des questions probables des utilisateurs sur le projet.
3.  Il simule ces questions contre Aura pour pré-remplir la base de données.
