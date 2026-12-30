> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

# # Problem: Aura Stops Responding / Heartbeat Goes Stale

* * Symptom: * Aura pracowała, a potem przestała po cichu. Żadnego okna awaryjnego, żadnego oczywistego błędu.

* * Sprawdź wiek bicia serca: * *
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
Wartość powyżej 30 oznacza, że bicie serca jest nieregularne (Aura prawdopodobnie powieszony lub zmarł).

* * Sprawdź, czy proces jest nadal uruchomiony: * *
```bash
pgrep -af aura_engine.py
```

* * Automatyczne migawki incydentów: * *

Strażnik co minutę sprawdza bicie serca przez cron. Kiedy jest nieświeży, migawka jest zapisywana automatycznie do `incidents/` (log ogon, stan procesu, pamięć, dysk, czas trwania), zachowując ostatnie 10 zdarzeń.
```bash
ls -la incidents/
```

* * Przywróć jeśli nie uruchomisz: * *
```bash
scripts/restart_venv_and_run-server.sh
```

* * Źródło Watchdoga: * * `scripts/monitoring/heartbeat/watchdog_check.sh`


# Troubleshooting SL5 Aura

## Szybka diagnoza

Zawsze zaczynaj tutaj:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## Problem: Aura nie uruchamia się

**Objaw:** Brak dźwięku uruchamiania, brak widocznego procesu w `pgrep`.

**Sprawdź dziennik:**
```bash
tail -30 log/aura_engine.log
```

**Częste przyczyny:**

| Błąd w logu | Napraw |
|---|---|
| `ModuleNotFoundError` | Uruchom ponownie skrypt instalacyjny: `bash setup/manjaro_arch_setup.sh` |
| `No module named 'objgraph'` | `.venv` został odtworzony — zainstaluj ponownie: `pip install -r scripts/infra/requirements/requirements.txt` |
| `Address already in use` | Zabij stary proces: `pkill -9 -f aura_engine` |
| `Model not found` | Uruchom ponownie instalację, aby pobrać brakujące modele |
| `pygame.mixer not available` | Zobacz „Brak dźwięku podczas uruchamiania” poniżej |

---

## Problem: Brak dźwięku podczas uruchamiania (pygame.mixer)

**Objaw:** Ostrzeżenie lub błąd dotyczący `pygame.mixer` jest niedostępny. Zaczyna się aura
ale nie odtwarza żadnych dźwięków.

**Przyczyna:** Kompilacja pygame w Twoim systemie nie obsługuje dźwięku ani SDL2
brakuje bibliotek audio.

**Poprawka w Arch/Manjaro:**
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

**Poprawka w Ubuntu/Debianie:**
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura będzie nadal działać bez dźwięku — nie jest to błąd krytyczny.

---

## Problem: Aura ulega awarii po pierwszym dyktowaniu

**Objaw:** Działa raz, a następnie cicho gaśnie.

**Sprawdź stderr:**
```bash
cat /tmp/aura_stderr.log | tail -30
```

**Jeśli widzisz `Segmentation Fault` lub `double free`:**

Jest to znany problem w systemach z glibc 2.43+ (CachyOS, nowszy Arch).

```bash
sudo pacman -S mimalloc
```

mimalloc jest automatycznie używany przez skrypt startowy, jeśli jest zainstalowany. Potwierdź, że jest aktywny — powinieneś zobaczyć to przy uruchomieniu:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

## Problem: Klawisz spustowy nic nie robi

**Objaw:** Naciskasz klawisz skrótu, ale nic się nie dzieje — brak dźwięku, brak tekstu.

**Sprawdź, czy przeglądarka plików jest uruchomiona:**
```bash
pgrep -a type_watcher
```

Jeśli nic się nie pojawi, uruchom ponownie Aurę:
```bash
./scripts/restart_venv_and_run-server.sh
```

**Sprawdź, czy tworzony jest plik wyzwalacza:**
```bash
ls -la /tmp/sl5_record.trigger
```

Jeśli plik nigdy nie zostanie utworzony, oznacza to, że klawisz skrótu nie działa — patrz poniżej.

---

## Problem: Klawisz skrótu nie działa w Waylandzie

**Objaw:** CopyQ jest zainstalowany i skonfigurowany, ale naciśnięcie klawisza skrótu działa
nic na sesji Waylanda.

**Przyczyna:** Globalne skróty klawiszowe CopyQ nie działają niezawodnie na Waylandzie bez
dodatkowa konfiguracja. Dotyczy to KDE Plasma, GNOME i innych
Kompozytorzy Waylanda.

### Opcja 1: Ustawienia systemu KDE (zalecane dla plazmy KDE)

1. Otwórz **Ustawienia systemu → Skróty → Skróty niestandardowe**
2. Utwórz nowy skrót typu **Polecenie/URL**
3. Ustaw polecenie na:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. Przypisz preferowaną kombinację klawiszy (np. `F9` lub `Ctrl+Alt+Space`)

### Opcja 2: dotool (działa na każdym kompozytorze Waylanda)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

Następnie użyj menedżera skrótów na pulpicie, aby uruchomić:
```bash
touch /tmp/sl5_record.trigger
```

### Opcja 3: ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

Następnie skonfiguruj skrót do uruchomienia:
```bash
touch /tmp/sl5_record.trigger
```

### Opcja 4: GNOME (przy użyciu ustawień dconf / GNOME)

1. Otwórz **Ustawienia → Klawiatura → Skróty niestandardowe**
2. Dodaj nowy skrót za pomocą polecenia:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. Przypisz kombinację klawiszy

### Opcja 5: CopyQ z poprawką Waylanda

Niektóre kompozytorzy Waylanda umożliwiają działanie CopyQ, jeśli zostaną uruchomione z:
```bash
QT_QPA_PLATFORM=xcb copyq
```

Zmusza to CopyQ do korzystania z XWayland, który obsługuje globalne skróty klawiszowe.

---

## Problem: Tekst pojawia się, ale bez poprawek

**Objaw:** Dyktowanie działa, ale wszystko pozostaje zapisane małymi literami, bez poprawek gramatycznych.

**Sprawdź, czy LanguageTool jest uruchomiony:**
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

Jeśli zwróci błąd, oznacza to, że LanguageTool nie działa. Aura powinna to rozpocząć
automatycznie — sprawdź dziennik pod kątem błędów związanych z LanguageTool:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

**Sprawdź dziennik LanguageTool:**
```bash
cat log/languagetool_server.log | tail -20
```

---

## Problem: Aura zawiesza się w trybie DEV_MODE

**Objaw:** W przypadku `DEV_MODE = 1` Aura zawiesza się po pierwszym uruchomieniu i zatrzymuje się
odpowiadanie.

**Przyczyna:** Duża liczba logów z wielu wątków przeciąża system rejestrowania.

**Poprawka:** Dodaj filtr dziennika w `config/filters/settings_local_log_filter.py`:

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

Zapisz plik — Aura automatycznie przeładuje filtr. Nie ma potrzeby ponownego uruchamiania.

---

## Problem: plik plugins.zip rośnie w nieskończoność / Wysoki procesor

**Objaw:** 100% procesora, wentylatory pracują na pełnych obrotach, `plugins.zip` rośnie bez przerwy.

**Przyczyna:** Bezpieczny program pakujący przepakowuje pliki w nieskończonej pętli.

**Poprawka:** Upewnij się, że pliki `.blob` i `.zip` są wykluczone ze skanowania znacznika czasu.
Sprawdź `scripts/py/func/secure_packer_lib.py` wokół linii 86:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

Jeśli brakuje tej linii, dodaj ją.

---

# # Problem: zasady nie zwalniają

* * Symptom: * Dyktuje pan zdanie, ale zasada nic nie robi.

* * Lista kontrolna:

1. Czy reguła jest w odpowiednim pliku? (`FUZZY_MAP_pre.py` = przed LanguageTool,
   `FUZZY_MAP.py` = po)
2. Czy plik mapy został zapisany? Aura reloads on save - sprawdź dziennik
   `Successfully reloaded`.
3. Czy wzór pasuje do tego, co Vosk faktycznie transkrybuje? Sprawdź dziennik
   transkrypcja surowa:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. Czy ustawiono `only_in_windows` i czy jest aktywne niewłaściwe okno?
5. Czy bardziej ogólna zasada pasuje najpierw? Zasady są przetwarzane od góry do dołu -
   stawiać szczególne zasady przed zasadami ogólnymi.

---

# # Zbieranie dzienników dla raportów błędów

Przy zgłaszaniu danej kwestii proszę podać:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

Poczta do: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
