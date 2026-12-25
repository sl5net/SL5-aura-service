> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../LLM_Integration_Technischer_Leitfaden.md).*

# 🧠 SL5 Aura: Zaawansowana integracja LLM offline

**Stan:** Gotowy do produkcji
**Silnik:** Ollama (Lama 3.2 3B)
**Opóźnienie:** Natychmiastowe (<0,1 s przy trafieniu w pamięć podręczną) / ~20 s (generowanie na procesorze)

## 1. Filozofia „Architekt i stażysta”.
Aura wykorzystuje model hybrydowy, aby połączyć **precyzję** i **elastyczność**:
*   **Architekt (RegEx/Python):** Deterministyczne, natychmiastowe wykonanie poleceń systemowych („otwórz przeglądarkę”, „zwiększ głośność”).
*   **Stażysta (lokalny LLM):** Obsługuje niejasne zapytania, podsumowania i wiedzę ogólną. Staje się aktywny tylko wtedy, gdy nie ma zastosowania żadna ścisła reguła.

---

## 2. Architektura wydajnościowa

Aby lokalny LLM mógł być używany na normalnych procesorach (bez GPU), polegamy na **strategii 3-etapowej**:

### Etap 1: „Tryb natychmiastowy” (słowa kluczowe)
*   **Wyzwalacz:** Słowa takie jak „Natychmiastowy”, „Szybki”, „Natychmiastowy”.
*   **Logika:** Całkowicie omija LLM. Porównuje wejściowe słowa kluczowe bezpośrednio z bazą danych SQLite.
*   **Opóźnienie:** **< 0,05 s**

### Poziom 2: Inteligentna pamięć podręczna (SQLite)
*   **Logika:** każdy monit jest zaszyfrowany (SHA256). `llm_cache.db` jest sprawdzany przed każdym żądaniem skierowanym do Ollama.
*   **Funkcja „Aktywna odmiana”:** Nawet w przypadku trafienia w pamięć podręczną system czasami (20% szans) aktywnie generuje *nowy* wariant odpowiedzi. Cel: ~5 odmian na pytanie dla większej żywotności.
*   **Funkcja „Hashing semantyczny”:** W przypadku długich pytań (> 50 znaków) LLM najpierw wyodrębnia słowa kluczowe (np. „Instrukcje instalacji”) i miesza je. Zatem „Jak to zainstalować?” i „Proszę o pomoc w instalacji” zostały uznane za identyczne.
*   **Opóźnienie:** **~0,1 s**

### Etap 3: Generowanie API (awaryjne)
*   **Logika:** Jeśli nie istnieje pamięć podręczna, wywołujemy API Ollama (`http://localhost:11434/api/generate`).
*   **Optymalizacja:**
    *   **Twarde limity:** num_predict=150 (AURA_TECH_PROFILE) lub 512 (AURA_NORMAL_PROFILE / tryb wolny) ogranicza długość odpowiedzi.
    *   **Potoki wejściowe:** Duże teksty (README) są przesyłane przez STDIN w celu ominięcia limitów argumentów systemu operacyjnego.
*   **Opóźnienie:** **~15-25s** (w zależności od procesora)

---

## 3. Uziemienie systemu (antyhalucynacja)

Ogólne LLM często wymyślają GUI. intent_router.py używa AURA_NORMAL_PROFILE do ogólnych żądań (komputery) i wstrzykuje AURA_TECH_PROFILE specjalnie dla kontekstu Aura:

1.  **Brak GUI:** Aura to bezgłowa usługa CLI.
2.  **Brak plików konfiguracyjnych:** Logika to czysty kod Pythona, a nie `.json`/`.xml`.
3.  **Wyzwalacz:** Kontrola zewnętrzna odbywa się poprzez zdarzenia systemu plików (`touch /tmp/sl5_record.trigger`), a nie poprzez interfejsy API.
4.  **Instalacja:** Naprawdę zajmuje 10–20 minut ze względu na pobranie modelu o pojemności 4 GB (zapobiega fałszywym obietnicom).

---

## 4. Most schowka (zabezpieczenia systemu Linux)

Usługi działające w tle (systemd) często nie mogą uzyskać dostępu do schowka (X11/Wayland) ze względów bezpieczeństwa.
*   **Rozwiązanie:** Skrypt w sesji użytkownika (`clipboard_bridge.sh`) odzwierciedla zawartość w pliku na dysku RAM (`/tmp/aura_clipboard.txt`).
*   **Aura:** Odczytuje ten plik i omija wszelkie problemy z uprawnieniami.

---

## 5. Samouczenie się (ogrzewanie pamięci podręcznej)

Używamy skryptu `warm_up_cache.py`:
1.  Odczytuje `README.md` projektu.
2.  Zadaniem LLM jest wymyślenie prawdopodobnych pytań użytkowników.
3.  Zadaje te pytania firmie Aura, aby automatycznie zapełniła bazę danych.
