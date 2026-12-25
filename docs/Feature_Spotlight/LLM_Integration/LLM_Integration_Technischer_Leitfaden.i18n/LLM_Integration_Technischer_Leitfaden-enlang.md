> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura: Advanced offline LLM integration

**Status:** Ready for production
**Engine:** Ollama (Llama 3.2 3B)
**Latency:** Instant (<0.1s on cache hit) / ~20s (generation on CPU)

## 1. The “Architect & Intern” philosophy
Aura uses a hybrid model to combine **precision** and **flexibility**:
*   **The Architect (RegEx/Python):** Deterministic, immediate execution for system commands ("open browser", "volume up").
*   **The Intern (Local LLM):** Handles fuzzy queries, summaries and general knowledge. Only becomes active if no strict rule applies.

---

## 2. Performance architecture

In order to make a local LLM usable on normal CPUs (without GPU), we rely on a **3-step strategy**:

### Stage 1: The “Instant Mode” (keywords)
*   **Trigger:** Words like "Instant", "Quick", "Immediate".
*   **Logic:** Bypasses the LLM completely. Compares input keywords directly with the SQLite database.
*   **Latency:** **< 0.05s**

### Level 2: The Intelligent Cache (SQLite)
*   **Logic:** Every prompt is hashed (SHA256). The `llm_cache.db` is checked before every request to Ollama.
*   **Feature "Active Variation":** Even with a cache hit, the system sometimes (20% chance) proactively generates a *new* answer variant. Goal: ~5 variations per question for more liveliness.
*   **Feature "Semantic Hashing":** For long questions (>50 characters), the LLM first extracts keywords (e.g. "installation instructions") and hashes them. So "How do I install it?" and “Installation help please” were recognized as identical.
*   **Latency:** **~0.1s**

### Stage 3: API generation (fallback)
*   **Logic:** If no cache exists, we call the Ollama API (`http://localhost:11434/api/generate`).
*   **Optimization:**
    *   **Hard Limits:** num_predict=150 (AURA_TECH_PROFILE) or 512 (AURA_NORMAL_PROFILE / Slow mode) limits the response length.
    *   **Input Piping:** Large texts (README) are passed via STDIN to bypass operating system argument limits.
*   **Latency:** **~15-25s** (depending on CPU)

---

## 3. System Grounding (Anti-Hallucination)

Generic LLMs often invent GUIs. intent_router.py uses AURA_NORMAL_PROFILE for general requests (computers) and injects AURA_TECH_PROFILE specifically for Aura context:

1.  **No GUI:** Aura is a headless CLI service.
2.  **No config files:** Logic is pure Python code, no `.json`/`.xml`.
3.  **Trigger:** External control occurs via file system events (`touch /tmp/sl5_record.trigger`), not via APIs.
4.  **Installation:** Really takes 10-20 minutes due to 4GB model downloads (prevents false promises).

---

## 4. The Clipboard Bridge (Linux Security)

Background services (systemd) often cannot access the clipboard (X11/Wayland) for security reasons.
*   **Solution:** A script in the user session (`clipboard_bridge.sh`) mirrors the contents into a RAM disk file (`/tmp/aura_clipboard.txt`).
*   **Aura:** Reads this file and bypasses any permissions issues.

---

## 5. Self-learning (cache warming)

We use the script `warm_up_cache.py`:
1.  It reads the project's `README.md`.
2.  It tasks the LLM with coming up with likely user questions.
3.  It asks these questions to Aura to automatically populate the database.
