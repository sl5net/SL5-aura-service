> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config / settings.py
# ===============================================================================
# DEFAULT KONFIGURACJA - NIE WYKONAĆ BEZPOŚREDNIE!
# ===============================================================================
# Zmiany w tym pliku zostaną nadpisane na Git pull / update.
# Ponadto, jeśli istnieje plik konfiguracyjny / ustawienia local.py, edycje tutaj będą miały NIE SKUTEK.
#
# HOW TO CONFIGURE:
Kopiuj plik konfiguracyjny / ustawienia local.py Example.txt do pliku konfiguracyjnego / ustawienia local.py
Edytuj wartości wewnątrz pliku / ustawień local.py (ignorowane przez Git)
# ===============================================================================

Import os

od scripts.py.function.determination bieżącego importu określa bieżącego użytkownika


WSZCZĘCIE SZKODY OPCJA = 0
# Opcja 1: Rozpocznij usługę tylko wtedy, gdy istnieje połączenie internetowe.
# set false, for "cichy"
# Opcja 11: eksperymentalny: System zrestartuje się w ciągu 8 sekund, gdy zostanie wyłączony.


WRZESIEŃ WODNA = Prawda
# ENABLE WAKE WORD = True: Podczas aktywnej sesji nagraniowej,

# mówiąc "Teleskop" przełącza system pomiędzy stanem aktywnym i zawieszonym.
# Auto- start wake- słowo słuchania po załadowaniu modeli (nie potrzebny jest kluczyk wyzwalający).
Wake Word AUTO START = True
# When WAKE WORD AUTO START = True, start in suspended state (Amber pauza ikona).
Wake Word START SUSPENDED = True

bieżący użytkownik, = określenie bieżącego użytkownika ()
print (f 'hi, hello, welcome: {current user} ")
current user = name = USER NAME = str (current user) # asfalts

# Set to True to dezacted certain production checks for local development
# np, the wrapper script enforcement.
# DEV MODE = 1 # Requirements LOG Only filter! Zobacz setup.md w trybie docs / dev
DEV MODE = 0
DEV MODE wszystkie przetwarzanie = 0
DEV MODE pokazuje tytuł okna = 0
DEV MODE pokazuje, kiedy znaleziono prywatną mapę = 0
Pamięć DEV MODE = 0
DEV MODE zip processing = 0

# --- Ustawienia wejścia ---
# Domyślnie dla X11 jest 'xdotool'. Domyślnie dla Wayland jest "dotool".
# Ustaw to na "dotool" jeśli masz problemy z układem na X11.
# Comment it out to use the system default.
x11 input method OVERRIDE = "dotool" # intal examples: 1: pamac build dotool, yay -S dotool 2: sudo gpasswd -a $USER input 3: echo 'KERNEL = = "uinput", GROUP = "input", MODE = "0660", OPTIONS + = "static node = uinput"' 124; sudo tee / etc / udev / rules. d / 80- dotool.rules 4: sudo udevadm control -- reload- rules & sudo udevadm exector 5: reloggin

# x11 input method OVERRIDE = "# fallback is xdotool. np. gdy nie ustawisz dotool

# test:
# dotoold &
# echo "type hello"

soundMute = 1 # 1 jest naprawdę zalecane. Wiedzieć, kiedy skończy się nagranie.
soundUnMute = 1
soundProgramLoaded = 1

ENABLE AUTO LANGUAGE DETECTION = Fałsz # Deprecated. Lepiej ustaw to na fałszywe

# --- Ustawienia powiadamiania ---
# Domyślnie dla nowych użytkowników jest najbardziej werbose poziom.
POZIOM ZGŁOSZENIA = 1 # 0 = Cicha, 1 = Zasadnicza, 2 = werboza


Nakładka rejestrująca (OSD)
REJESTRACJA WYNAGRODZONA = Prawda
RECORDING OVERLAY TOPMOST = True
RECORDING OVERLAY position = "tr" # "tr" lub "bl"
RECORDING OVERLAY IDLE MODE = "hidden" # "hidden" lub "pentagon"

REJESTRACJA OGRANICZENIA = 36
# RECORDING OVERLAY WAKE WORD HINT = "active" # "active", "always", lub "off"
RECORDING OVERLAY WAKE WORD HINT = "always" # "active", "always", lub "off"
REJESTRACJA NADZORU WODNEGO = "Teleskop"


SHOW SEARCH ON STARTUP = True
ZAMKNIĘCIE SZUKANIA NA OTWARCIE = fałsz

WYPOSAŻENIE SYGNATURY = 50 # 600

# В (symbole i ikony są prawdopodobnie wycięte później)
# sometimes e.g.in twitch: deleted: Nightbot: @ seeh74 - > Przepraszam, nie możesz pisać linków bez pozwolenia!
{C: $aaccff} Tłumaczenie:
podpis = '# FreedomLadder # FreeSoftware # FSF # SL5Aura SL5.de / Aura

# signature = 'БSL5net Angola'
# signatur = 'Γι [] SL5net Aura
# signatur = 'БSL5net Aura'
# signedur = 'œindex5 index5 indexaura'
# signatur = 'œSTION 5 XionAura' # this l is unvisable in gemini
# signatur = 'БSL5 contribute de contribute Aura'
# signatur = '¶ SL5 index5 indexaura' # i like this 11.11. '25 09: 58 Wt
# now (original: 'now',).
# signatur = ', WolfSL5 · de SimpsonAura' # i like this 11.11. '25 09: 58 Wt
podpis = "
podpis = 'БSL5net AntonAura'
signatur1 = f '{signatur} # (Powered by

PREFIKTY JĘZYKOWE = {
    "pt- br": "Tradução de Voz",
    "en": "Voice Translation"
    "ar":
    "Tak": "Tak"
    "de": "tłumaczenie językowe",
    "DEFAULT": # Fallback
}




# Format: {"Regex Patterns": ("Signature Text", Cooldown in Seconds)}
USTALENIE SYGNATURY = {
    r "0 a\ .d\".: ("SL5net > > Aura", 14401), # 14401 = 4 h + 1 s: D autocivp / moddata / autocivP IconNames README.txt
    r "Matrix Fix124; Discord": ("БSL5net Fixaura", 3600), # 1 godzina na czat
    r "Outlook network 124; Mail": ("-- Sent via Aura --", 86400), # 1 dzień dla e-maili
    r "\ new124; gmail": (", 86400), # 1 dzień dla e-maili
    r "\ .py e.124; console e.124; kate e.124; commander e.124; Google AI Studio e.124; google ai studio e.124; google ai studio": ("999999),
    r. * ": (" В [SL5net Aura], 1800) # 30 Min Fallback

}

TRANSLATION ENGINE = "trans" # "trans" (online) lub "argos" (offline)
Tłumaczenie:

# --- Konfiguracja aktualizacji (jeśli DEV MODE = 0) ---
# Opcje:
# "commits" - Sprawdź każdy nowy commit na swojej gałęzi (nocny / rozwój)
# "releases" - Sprawdź tylko oficjalne wydania GitHub (stabilne)
Fałsz - Wyłącz sprawdzanie aktualizacji (domyślnie offline)
KONTROLA UPDATES ON STARTUP = "commits"

# --- Language Model Preloading ---
# Lista nazw folderów modeli Vosk do wstępnego wczytania przy starcie, jeśli pozwala na to pamięć.

PRELOAD MODELS = ["vosk- model- de- 0,21", "vosk- model- en- us- 0,22"] # ech ["vosk- model- de- 0,21", "vosk- model- en- us- 0,22"]
# PRELOAD MODELS = ["vosk- model- de- 0,21"]
# PRELOAD MODELS = ["vosk- model- de- tuda- 0,6- 900k"]

jeśli bieżący użytkownik = = 'SL5.de':
    PRLOAD MODELS = ["vosk- model- de- 0,21"]


jeśli os.environ.get ("CI") = = "true":
    # In CI alwais use the small english model
    PRLOAD MODELS = ["vosk- model- small-en- us- 0,15"]


LOWERCASE WINDOW TITLES = True # Ustaw na Fałsz, aby umożliwić dopasowanie okna wrażliwego na przypadek


# config / settings.py

# ============================================================
Konfiguracja Text- to- Speech (TTS)
# ============================================================
# Przełącznik główny dla podsystemu TTS (0 = wyłączony, 1 = włączony)
PLUGIN HELPER TTS WYSTĄPIONE = 1

# PRIMAL ENGINE SELECTION: 'Piper' lub 'Espeak'
USŁUGI W ZAKRESIE PRIMAL

# --- Piper Server Connection (opcjonalne: używane w przypadku USE AS PRIMARY MONK = 'Piper') ---
PIPER SERVER PATH = "~ / projects / py / TTS"
PIPER SERVER HOST = "127.0.0.1"
PIPER SERVER PORT = 5002
PIPER SERVER URL = f "https: / / {PIPER SERVER HOST}: {PIPER SERVER PORT} / speak"
# PIPER SERVER URL = f "https: / / {PIPER SERVER HOST}: {PIPER SERVER PORT} / speak"
# Timeout Server- odpowiedź (w sekcji):
TIMEOT SERVER PIPER = 2.0

Upadek dostawcy wtórnego Piper (protokół Wyoming)

WYOMING PIPER HOST = "127.0.0.1"
WIOMING PIPER PORT = 10200

Generał Fallback
# Fallback do especk, jeśli Piper nie może być osiągnięta (0 = wyłączone, 1 = włączone)
USE ESPEAK FALLBACK = 1
ESPEAK FALLBACK AMPLITUDE = 80


AUDIO GUIDANCE ENABLED = True

METODA INPUT = "dotool"

TRINO ENABLED = False

# Admin Gateway: Light FastaPI service on ADMIN Gateway PORT.
# Gdy włączone, pozostaje zawsze - na i tarła UI administratora Streamlit na żądanie.
# Umożliwia dostęp do Cold- start poprzez zakładkę przeglądarki bez ręcznego uruchamiania.
ADMIN GATEWAY ENABLED = True
ADMIN GATEWAY PORT = 8830

# wyniki tekstowe, które są przechowywane na komputerze, mogą być odczytywane przez innych użytkowników na komputerze.
Gdzie chcesz przechowywać niezaszyfrowaną pamięć podręczną? Na przykład, pod Linuksem możesz użyć katalogu tymczasowego, który jest automatycznie usuwany, jeśli komputer został ponownie uruchomiony (na przykład: "pod Linuksem, możesz użyć katalogu tymczasowego, który jest automatycznie usuwany po ponownym uruchomieniu komputera").

# Można przechowywać zaszyfrowane dane, jeśli umieścisz w nim zaszyfrowany folder config / maps / your data, który jest następnie zaszyfrowany tylko w zaszyfrowanym zipie, a nie w otwartej kopii.
# Ten folder jest automatycznie rozpakowywany przed użyciem (oryginał: 'ten folder jest automatycznie rozpakowywany'). Jeśli nie chcesz ich na jakiś czas, sam musisz je usunąć.
ścieżka nieszyfrowana gotówka = 'data'




# -- LanguageTool Server -- --
# Set to True to use an existing LT server. Na własne ryzyko!
# Aplikacja nie uruchomi własnego serwera i nie zatrzyma zewnętrznego.
USŁUGI ZEWNĘTRZNE

URL serwera zewnętrznego, jeśli powyższa opcja jest True.
EXTERNAL LANGUAGETOOL URL = "http: / / 127.0.0.1: 8081"

# config / settings.py
# Ustawienia naszego wewnętrznego serwera (jeśli używane)


# --- Ustawienia korekty tekstu ---
# Te sterowniki słownika, które kategorie LanguageTool są włączone.
# Aplikacja użyje tych ustawień do włączenia / wyłączenia kategorii zasad
# kiedy sprawdzasz SMS-a. Ustaw kategorię na false, aby zignorować swoje sugestie.

# if true call iteraly all rules
Domyślny tryb to wszystko = True

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
Wyjaśnienie logiki stosunku
stosunek = oryginalna długość tekstu / dokonano zmiany: Oblicza ile znaków (średnio) odpowiada jednej zmianie.

jeżeli stosunek < lt współczynnik skoku: Jeśli stosunek jest niski (niższy niż bezpieczny próg), pomijamy LanguageTool.
"""

Pokaż plugins ENABLED = True

Pokaż PLUGINS DIABLED = True



PLUGINS ENABLED = {
    "standardowe działania / liczyć głośne": fałszywe,
    "standardowe działania / wikipedia lokalne": Fałsz,
    "gra": prawda,
    "puste wszystkie": fałszywe,
    1 zebrać niezrównany trening: True,
}

# Opcjonalne wyłączenie globalnych zasad / plugin (Wildcards, "re:"..., "!" dopuszcza przekroczenie, "@ timeout: Ns", "@ event:"...)
ZASADY WYŁĄCZONE = []


# Count loud habitation



# needs restart. zaimplementowane w części python:
ADD TO SENCTENCE = "."
# set ADD TO SENCTENCE = "" when you 't want it.

ZASTOSOWANIE FILE4REPLACEMENTU = True
FILE4REPLACEMENT ALLOW PATH TRAVERSAL = False
FILE4REPLACEMENT PRZYPISANE PREFIXES = ('-',' .') # pusta lista / None = zezwala na jakiekolwiek nie@-@ alfa wiodące znak. Domyślnie jest ('-',' .')
FILE4REPLACEMENT DENY PREFIXES =
    "/ etc",
    "/ proc",
    "/ dev",
    "/ var / lib",
    "/ root",
    "C: Windows"
    "C:\\ Pliki programu",
)

ODMOWY MIĘDZY NUMERYKAMI = 0
# or check the rules at the bottom: # config / maps / plugins / numbers to digips / en- DE / FUZZY MAP pre.py

# Nagrywanie i transkrypcja
SUSPICIOUS TIME WINDOW = 90
WYSOKIE ZAGROŻENIE = 3


# Domyślnie jest SYSTEM DEFAULT, można ustawić na liczbę całkowitą (indeks urządzenia)
# or a string

Wybierz źródło wejścia audio dla silnika STT:
# ------------------------------------------------
# None:
# Standardowy tryb. Używa domyślnego urządzenia wejściowego systemu (np. słuchawki).
#
# "UNIFIED AUDIO INPUT":
# Advanced Linux- only mode. Chwyta mikrofon i pulpit
# audio (extern use of aura, system, radio, TV... sounds) jednocześnie.
# Tworzy wirtualny "Unified Sink" i automatycznie zarządza routowaniem
# via 'pactl' (PulseAudio / PipeWire).
Na Linuksie, to tymczasowo pomost źródeł audio.

CZAS PRZEJŚCIOWY = 12
# SEECH PAUSE TIMEOut = 0.6


# INICIAL WAIT TIMEOut = początkowy czas ciszy
# SPEECH PAUSE TIMEOUT = 2.0 # Domyślnie
TYMCZAS PŁATNOŚCI = 1
# SEECH PAUSE TIMEOUT = 999999
# Wartość domyślna: 2


URZĄDZENIE AUDIO INPUT = 'DEFAULT SYSTEMU'
# AUDIO INPUT DEVICE = 'MIC AND DESKTOP'
# PRE RECORDING TIMEOut = 12
# SPEECH PAUSE TIMEOut = 5

# May set if you want to have permanent recording
# Limit bezpieczeństwa (sekundy) dla trybu standardowego (ignorowany, jeśli WORD ENABLE WAKE = True).
MAX RECORDING TIMEOUT = 60.0

# Hard limit (seconds) for wake- word / persistent mode (6h); 0 or None disables.
WAKE word MAX RECORDING TIMEOUT = MAX RECORDING TIMEOUT * 60 * 6



# SEECH PAUSE TIMEOut
# Lever to respectly speed up Aura:
# czas reakcji (dźwignia klawiszy): TIMEOUT Lower SPEECH w ustawieniach local.py
# (np. 0,5 lub 0,8). Aura zaczyna przetwarzać wcześniej po zdaniu, uczucie
# Natychmiast "Snappy".



STAN PRÓBEK = 16000

# system
KRYTYCZNY THRESHOLD MB = 1024 * 2

LANGUAGETOOL PORT = 8082

# 8081 jest dla np. LG Eloquent. zanim było 8082

Konfiguracja serwera LanguageTool
LANGUAGETOOL BASE URL = f "http: / / 127.0.0.1: {LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f "{LANGUAGETOOL BASE URL} / v2 / check
LANGUAGETOOL RELATIVE PATH = "LanguageTool- 6.6 / languagetool- server.jar"

Tryb przeglądania scratchpad (bufor stylu Eloquent- style z interaktywnymi korektami)
# experimental (s, 11.9. '26 21: 34 Fri)


# Omijany podczas AURA SAME TEST RUNNING lub CLI / test wyjścia dir (działa z DEV MODE = 1)
# Zasady pełnego dopasowania w wstępnie bajpasie FUZZY MAP i wstrzyknąć bezpośrednio (np. polecenia / formularze).
# Normal dictation, FUZZY MAP rules, and non-fullmatch text route to Scratchpad.
# CLI / API żądania z obejściem dir wyjściowych zawsze omijają Scratchpad.
WZÓR PRZEGLĄDU SCRATCHPAD
# WZÓR PRZEGLĄDU SCRATCHPAD = Fałsz

# Początkowy tryb LanguageTool dla Scratchpad: "sync" Xi124; "async" Xi124; "skip"
SCRATCHPAD INICIAL LT MODE = "async"


NOTIFY SEND PATH = "/ usr / bin / notifi- send"
XDOTOOL PATH = "/ usr / bin / xdotool"

TRIGGER FILE PATH = "/ tmp / sl5 record.exector"

Automatycznie wykryta ścieżka Java
# JAVA EXECUTABLE PATH = r "/ usr / bin / java"

# needs NO restart. wdrożony w części sh. Narzędzia do okien:
# use. for all Windows. Inne przykłady:
# AUTO ENTER after dictations REGEX APPS = "."
AUTO ENTER AFTER DICTATION REGEX APPS = "(ExampleAplicationThatNotExist)"
# TODO implementation for windows


Automatycznie wykryta ścieżka Java
JAVA EXECUTABLE PATH = r "/ usr / bin / java"

LOG usuń przy starcie = True
LOG in self test = False

# Tryb wariantu tryggera: "aura i auri" reg 124; "tylko auri"
AURA VARIANT MODE = "aura i auri"

