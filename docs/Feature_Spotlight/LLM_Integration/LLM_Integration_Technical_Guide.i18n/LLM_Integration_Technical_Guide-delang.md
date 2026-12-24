> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technical_Guide.md).*

# 🧠 SL5 Aura: Advanced Offline LLM Integration

**Status:** Produktionsbereit
**Motor:** Ollama (Llama 3.2 3B)
**Latenz:** Instant (<0.1s auf Cache Hit) / ~20s (Generation auf CPU)

## 1. Die "Architect & Intern" Philosophie
Aura arbeitet mit einem Hybridmodell, um **Präzision** und **Flexibilität** auszugleichen:
*   **Der Architekt (RegEx/Python):** Deterministische, sofortige Ausführung für Systembefehle (z. B. "Open Browser", "Volume Up").
*   **The Intern (Local LLM):** Behandelt unscharfe Abfragen, Zusammenfassung und Allgemeinwissen. Sie wird nur ausgelöst, wenn keine strikten Regelübereinstimmungen oder bestimmte Keywords verwendet werden.

---

## 2. Performance Architektur

Um ein lokales LLM auf Standard-CPUs ohne GPU-Beschleunigung nutzbar zu machen, haben wir eine **3-Layer Performance Strategy** implementiert:

### Schicht 1: Der "Instant Mode" (Keywords)
*   **Trigger:** Wörter wie "Instant", "Schnell", "Sofort".
*   **Logic:** Umgeht den LLM vollständig. Es vergleicht die schlüsselwörter der benutzereingabe mit der lokalen sqlite-datenbank mit einem festgelegten schnittpunkt.
*   **Latenz:** **< 0,05s**

### Layer 2: Der Smart Cache (SQLite)
*   **Logik:** Jede Aufforderung wird gehasht (SHA256). Bevor wir Ollama fragen, überprüfen wir `llm_cache.db`.
*   **Feature "Aktive Variation":** Selbst wenn ein Cache-Hit existiert, generiert das System manchmal (20% Chance) eine *neue* Variante, um verschiedene Phrasierungen für die gleiche Frage zu lernen. Im Idealfall speichern wir ~5 Varianten pro Frage.
*   **Feature "Semantic Hashing":** Bei langen Fragen (>50 Zeichen) verwenden wir das LLM, um zuerst Schlüsselwörter zu extrahieren (z. B. "Installationshandbuch") und diese anstelle des vollständigen Satzes zu hashen. Dies entspricht "Wie installiere ich?" mit "Installationsanweisungen bitte".
*   **Latenz:** **~0.1s**

### Layer 3: Die API Generation (Fallback)
*   **Logik:** Wenn kein Cache existiert, rufen wir die Ollama API (`http://localhost:11434/api/generate`) auf.
*   **Optimierung:**
    *   **Hard Limits: ** `num_predict=150` (`AURA_TECH_PROFILE`) oder `512` (`AURA_NORMAL_PROFILE` / Slow Mode) begrenzen die Antwortlänge.
    *   **Input Piping:** Große Texte (README) werden über STDIN übergeben, um OS-Argumentgrenzen zu vermeiden.
*   ** Latenz:** **~15-25s** (CPU abhängig)

---

System Grounding (Anti-Hallucination)

Generische LLMs neigen dazu, GUI-Elemente zu erfinden. `intent_router.py` verwendet **`AURA_NORMAL_PROFILE`** für allgemeine Abfragen (`Computer`) und injiziert **`AURA_TECH_PROFILE`** für Aura-Domain-Abfragen:

1.  **Keine GUI:** Aura ist ein Headless CLI Service.
2.  **Keine Config-Dateien:** Logik ist Python-Code, nicht `.json`/`.xml`.
3.  **Trigger:** Externe Steuerung funktioniert über Dateierstellung (`touch /tmp/sl5_record.trigger`), nicht APIs.
4.  **Installation:** Dauert 10-20 Minuten aufgrund von 4 GB Modell-Downloads (verhindert, dass "Es installiert in 3 Sekunden" liegt).

---

## 4. Die Clipboard Bridge (Linux Security)

Hintergrunddienste (systemd) können aufgrund der Sicherheitsisolierung nicht direkt auf die X11/Wayland-Zwischenablage zugreifen.
*   **Lösung:** Ein User-Session-Skript (`clipboard_bridge.sh`) spiegelt Zwischenablageinhalte in eine RAM-Disk-Datei (`/tmp/aura_clipboard.txt`).
*   **Aura:** Lesen Sie diese Datei und umgehen Sie alle Berechtigungsprobleme.

---

## 5. Selbstlernen (Cache Warming)

Wir bieten ein `warm_up_cache.py` Skript.
1.  Es liest das Projekt `README.md`.
2.  Es fordert das LLM auf, wahrscheinliche Benutzerfragen zum Projekt zu erfinden.
3.  Es simuliert diese Fragen gegen Aura, um die Datenbank vorzufüllen.
