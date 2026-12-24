> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Local_LLM_Integration.md).*

# XionSL5 Aura Hybrid Tryb: Lokalna integracja LLM i schowka

/ Stan: Stabilny
* * Technologia: * * Ollama (Llama 3.2) + Architektura mostu plików
* * Prywatność: * * 100% Offline

# # The Concept: "Architect & Intern"

Tradycyjnie Aura opiera się na zasadach deterministycznych (RegEx) - szybko i precyzyjnie. To jest * * "Architect" * *.
Wtyczka * * Local LLM * * działa jako * * "Intern" * *: Zajmuje się rozmytymi żądaniami, podsumowuje teksty i odpowiada na ogólne pytania.

Architektura: most schowka

Ze względu na ograniczenia bezpieczeństwa w Linuksie (Wayland / X11) procesy w tle (jak Aura) często nie mają bezpośredniego dostępu do schowka. Rozwiązaliśmy to dzięki architekturze mostów.

1.  * * The Provider (Sesja użytkowników): * * Mały skrypt powłoki (`clipboard_bridge.sh`) działa w sesji użytkownika. Ogląda schowek i odbija jego zawartość do pliku tymczasowego (`/tmp/aura_clipboard.txt`).
2.  * * Konsument (Aura): * * Wtyczka Python czyta ten plik. Ponieważ dostęp do plików jest uniwersalny, problemy z pozwoleniami są pomijane.

---

# # AddiSetup Guide

Zainstaluj Ollamę
```bash
sudo pacman -S ollama xclip wl-clipboard
sudo systemctl enable --now ollama
ollama run llama3.2
```

# # # 2. Ustaw skrypt Bridge
Utwórz `~/clipboard_bridge.sh` i uczyń go wykonywalnym:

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

/ Ważne: Dodaj ten skrypt do Autostartu systemu!

# # # 3. Wtyczka Logic (`ask_ollama.py`)

Skrypt znajduje się w `config/maps/plugins/z_fallback_llm/de-DE/`.
*   * * Trigger & Modes: * * `"Computer"` domyślne do trybu ogólnego (`AURA_NORMAL_PROFILE`). `"Aura"` / `"Auri"` (`AURA_VARIANT_MODE` in `config/settings.py`) i słowa kluczowe domeny Aura- przełącz na `AURA_TECH_PROFILE` (`intent_router.py`). Opcjonalne modyfikatory `"slow"` omijają pamięć podręczną; `exclude_windows` pomija przeglądarki / menedżerów plików.
*   * * Memory: * * Keeps `conversation_history.json` for context with an automatic 15- minute inactivity timeout.
*   * * Szybka inżynieria: * * Prioritizes aktualne dane schowka nad kontekstem historycznych rozmów, aby zapobiec halucynacjom.

---

- Przykłady zastosowania

1.  * * Summaryze Text: * *
    *   * Akcja: * Skopiuj długą wiadomość e-mail lub tekst strony internetowej (Ctrl + C).
    *   * Voice Command: * "Computer, streszczenie tekstu w schowku".

2.  Tłumaczenie / analiza: * *
    *   * Akcja: * Skopiuj kod.
    *   * Voice Command: * "Komputer, co robi kod w schowku?"

3.  * * General Chat: * *
    *   * Voice Command: * "Computer, tell me a joke about programmers".

4.  * * Reset Memory: * *
    *   * Voice Command: * "Computer, zapomnij o wszystkim"..
    
