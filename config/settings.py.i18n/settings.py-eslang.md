> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py
# ===============================================================================
# DEFAULT CONFIGURATION — NO EDIT DIRECTLY!
# ===============================================================================
# Los cambios en este archivo serán sobrescritos en git pull/update.
# Furthermore, if config/settings local.py exists, edits here will have NO EFFECT.
#
# ¿Cómo conFIGURE?
Copia config/settings local.py Ejemplo.txt para config/settings local.py
Edita tus valores dentro de config/settings local.py (ignorado por Git)
# ===============================================================================

Importación os

de scripts.py.func.determine importación de usuarios actuales determinar el usuario actual


SERVICE START OPTION = 0
#Opción 1: Comience el servicio sólo en cuando hay una conexión a Internet.
# Set false, for "silent"
#Opción 11: experimental: El sistema reiniciará en 8 segundos cuando esté fuera de línea.


WORD DE AGUA ENABLE = Verdadero
# ENABLE WAKE WORD = True: Durante una sesión de grabación activa,

# Decir "Telescopio" mueve el sistema entre estado activo y suspendido.
# Auto-start wake-word escuchando después de la carga de los modelos (no se necesita llave de disparador).
WAKE WORD AUTO START = True
# When WAKE WORD AUTO START=True, start in suspended state (amber pause icon).
WAKE WORD START SUSPENDED = True

usuario actual, = determinar el usuario actual()
print(f'hi, hola, welcome: {current user}')
usuario actual = nombre de usuario = USER NAME = str(usuario actual) # caídas

# Set to True to disable certain production checks for local development
# Por ejemplo, la aplicación del script de envoltura.
# DEV MODE = 1 # ︎ Requiere LOG ONLY filter! Ver docs/dev mode setup.md
DEV MODE = 0
DEV MODE todo el procesamiento = 0
DEV MODE mostrar el título de ventana = 0
DEV MODE show when private map found = 0
DEV memoria MODE = 0
Procesamiento de cremallera MODE DEV = 0

# --- Input Settings ---
# Default for X11 is 'xdotool'. Default for Wayland es "dotool".
Pon esto a "herramienta" si tienes problemas de diseño en X11.
# Comentalo para usar el sistema por defecto.
x11 método de entrada OVERRIDE = "dotool" #intall examples: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $USER input 3: echo 'KERNEL==="uinput", GROUP="input", MODE="0660", OPTIONS+="static node=uinput" "sudo tee/rules. d/80-dotool.rules 4: sudo udevadm control --reload-rules &quot; sudo udevadm trigger 5: reloggin

# x11 método de entrada OVERRIDE = ''# caídaback es xdotool. por ejemplo, cuando usted no establece dotool

# Test:
Dotoold
# echo "type hello" Silencio

sonidoMute = 1 # 1 es realmente recomendable. Para saber cuándo termina tu grabación.
sonidoUnMute = 1
soundProgramLoaded = 1

DETECCIÓN DEL LANGUAGE ENABLE = Falso # Deprecado. Mejor ponerlo en falso

# --- Configuración de notificaciones ---
# Default for new users is the most verbose level.
NOTIFICACIÓN LEVEL = 1 # 0=Silent, 1=Esencial, 2=Verbose


Recording Overlay (OSD)
RECORDING OVERLAY ENABLED = True
RECORDING OVERLAY TOPMOST = True
RECORDING OVERLAY POSITION = "tr" # "tr" o "bl"
RECORDING OVERLAY IDLE MODE = "hidden" # "hidden" o "pentagon"

RECORDING OVERLAY SIZE = 36
# RECORDING OVERLAY WAKE WORD HINT = "active" # "active", "always", or "off"
RECORDING OVERLAY WAKE WORD HINT = "always" # "active", "always", o "off"
RECORDING OVERLAY WAKE WORD TEXT = "Telescopio"


BÚSQUEDA EN STARTUP = Verdadero
Bloquear en el exterior = falso

COOLDOWN DE LA FRANURA = 50 # 600

# Бы🌐 (symbols e iconos son probablemente cortados más tarde por )
# sometimes e.g.in twitch: removed: Nightbot: @seeh74 - confianza ¡Lo siento, no puedes publicar enlaces sin permiso!
{\fnMicrosoft Sans Serif}
sign=' #FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura

# signature='БSL5net ⟫ Aura'
SL5net Aura
#signatur='БSL5net Aura'
# signatur=' Гᄂ5⠄deAura'
# signatur=' Sᄂ5dedeAAura' # this I is unvisable in gemini
#signatur='БSL5⠄deAAura'
# signatur=' SL5⠠deAAura' # me gusta este 11.11.'25 09:58 Tue
#now (original: 'now', ).
#signatur=',・SL5·de·Aura' # me gusta este 11.11.'25 09:58 Tue
Firma=
firma='БSL5net ⟫ Aura'
signatur1=f'{signatur}'

IDIOMAS PREFIXES = {}
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation",
    "ar": "تحد Opinionت الترجمة",
    "Sí": "quitarse"
    "de": "traducción de idiomas",
    "DEFAULT":
}




# Formato: { "Regex Patterns": (Texto de Firma, Cooldown in Seconds ) }
MAPPING DE LA FRANURA = {}
    r"0 a\.d\.": ("SL5net  confianza Aura", 14401), # 14401 = 4 h + 1 sec :D autocivp/moddata/autocivP IconNames README.txt
    r"Matrix ToddDiscord": ("БSL5net ⟫ Aura", 3600), # 1 hora para chat
    r"OutlookfortMail": ("-- Enviado vía Aura --", 86400), # 1 día para correos electrónicos
    r"\ sufrimientogmail": (", 86400), # 1 día para correos electrónicos
    r"\.py habitconsole habitkate vidascommander WordPressGoogle AI Studio toleragoogle ai studio torturagoogle ai studio": (", 999999),
    r.*": ("Б[ SL5net Aura], 1800) # 30 Min Fallback

}

TRANSLATION ENGINE = "trans" # "trans" (online) o "argos" (offline)
TRANSLATION SHOW TOOL NOTE = True

# --- Configuración de actualización (si MODE DEV = 0) ---
# Opciones:
# "commits" - Compruebe cada nuevo compromiso en su rama (noche/desarrollo)
# "releases" - Compruebe sólo para las versiones oficiales de GitHub (estable)
False - Controles de actualización deshabilitados (por defecto de línea)
CHECK FOR UPDATES ON STARTUP = "commits"

# --- El modelo de lenguaje Preloading ---
# Una lista de nombres de carpetas modelo Vosk para precargar al inicio si la memoria permite.

MODELOS PRELOAD = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD MODELS = ["vosk-model-de-0.21"]
#PRELOAD MODELS = ["vosk-model-de-tuda-0.6-900k"]

si el usuario actual == 'SL5.de':
    MODELOS PRELOAD = ["vosk-model-de-0.21"]


si os.environ.get('CI') == 'verdad':
    # In CI alwais use the smaller english model
    MODELOS PRELOAD = ["vosk-model-small-en-us-0.15"]


LOWERCASE WINDOW TITLES = True # Set to False to enable case-sen window matching


# config/settings.py

# ============================================================
Configuración de texto a texto (TTS)
# ============================================================
# Master toggle for TTS subsystem (0 = disabled, 1 = enabled)
PLUGIN HELPER TTS ENABLED = 1

# PRIMARY ENGINE SELECTION: 'Piper' o 'espeak'
USE AS PRIMARY SPEAK = 'Piper'

# --- Piper Server Connection (opcional: utilizado cuando USE AS PRIMARY SPEAK = 'Piper') ---
PIPER SERVER PATH = "~/proyectos/py/TTS"
PIPER SERVER HOST = "127.0.0.1"
PIPER SERVER PORT = 5002
PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# PIPER SERVER URL = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# Timeout Server-answer (en Sec):
PIPER SERVER TIMEOUT = 2.0

Retroceso del proveedor secundario de tuberías (Protocolo de lucha contra incendios)

WYOMING PIPER HOST = "127.0.0.1"
WYOMING PIPER PORT = 10200

General Fallback...
# Fallback to espeak if Piper cannot be reached (0 = disabled, 1 = enabled)
USE ESPEAK FALLBACK = 1
ESPEAK FALLBACK AMPLITUDE = 80


AUDIO GUIDANCE ENABLED=True

INPUT METHOD="dotool"

TRINO ENABLED = Falso

# Admin Gateway: ligero servicio FastAPI en ADMIN GATEWAY PORT.
# Cuando está habilitado, se mantiene siempre encendida y desperdicia la interfaz de usuario de Streamlit bajo demanda.
#Permite el acceso de arranque en frío a través de marcadores del navegador sin inicio manual.
ADMIN GATEWAY ENABLED = True
ADMIN GATEWAY PORT = 8830

# resultados de texto que se almacenan en su computadora pueden posiblemente leer por otros usuarios en su computadora.
¿Dónde quieres guardar caché sin encriptar? Por ejemplo, bajo Linux puede utilizar el directorio temporal, que se elimina automáticamente si el ordenador fue reiniciado (original: 'bajo Linux, por ejemplo, puede utilizar el directorio temporal que se elimina automáticamente cuando el ordenador reinicia').

# Es posible mantener los datos encriptados si pones un configuración de carpetas encriptada/maps/ yourdata en ella, que sólo se cifra en una cremallera encriptada y no en una copia abierta allí.
# Esta carpeta se desempaqueta automáticamente antes de usar (original: 'esta carpeta se desempaqueta automáticamente'). Si no los quieres por un tiempo, tienes que eliminarlos tú mismo.
ruta en efectivo sin cifrar = 'data'




LanguageTool Server...
# Set to True to use an existing LT server. ¡A su propio riesgo!
# La aplicación no iniciará su propio servidor y no parará el externo.
USE EXTERNAL LANGUAGETOOL = Falso # Default: Falso

URL para el servidor externo si la opción anterior es Verdadera.
URL EXTERNAL LANGUAGETOOL = "http://127.0.0.1:8081"

# config/settings.py
# Ajustes para nuestro servidor interno (si se utiliza)


# --- Ajustes de corrección de texto ---
# Este diccionario controla qué categorías de reglas de LanguageTool están habilitadas.
# La aplicación utilizará estos ajustes para habilitar/desactivar categorías de reglas
# Al revisar el texto. Establece una categoría a falso para ignorar sus sugerencias.

# if true call iteratively all rules
modo predeterminado es todo = True

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
Explicación del ratio Logic
ratio = longitud de texto original / hizo un cambio: Calcula cuántos caracteres (en promedio) corresponden a un cambio.

si la relación se realiza el umbral de la relación de salto: Si la relación es baja (menos que el umbral seguro), saltamos LanguageTool.
"""

Mostrar PLUGINS ENABLED = True

Mostrar PLUGINS DISABLED = True



PLUGINS ENABLED = {
    "actuaciones estándar/cuentan fuerte": falso,
    "acciones estándar/wikipedia local": Falso,
    "juego": Cierto,
    "todos vacíos": falsos,
    1 recoger entrenamiento sin igual: Verdadero,
}

# Exclusiones opcionales de regla global/plugin (wildcards, 're:...', '!' permiten anulaciones, '@timeout:Ns', '@event:...')
RULES EXCLUDE = []


# Contamos fuerte #



# Necesita reiniciar. implementado en la parte pitón:
ADD TO SENCTENCE = ". "
# set ADD TO SENCTENCE = "" cuando no lo quieres.

USO FILE4REPLACEMENT = Verdadero
FILE4REPLACEMENT ALLOW PATH TRAVERSAL = False
FILE4REPLACEMENT ALLOWED PREFIXES = ('-', '.') # lista vacía/None = permitir cualquier char líder no alfa. Default es ('-', '.')
FILE4REPLACEMENT DENY PREFIXES =
    "/etc",
    "/proc",
    "/dev",
    "/var/lib",
    "/root",
    "C: Windows"
    "C:\\ Archivos de programa",
)

REMOVE SPACES BETWEEN NUMBERS = 0
# or check the rules at the bottom: # config/maps/plugins/numbers to digits/en-DE/FUZZY MAP pre.py

# Grabación #
SUSPICIOUS TIEMPO WINDOW = 90
SUSPICIOUS THRESHOLD = 3


# Default is SYSTEM DEFAULT, can be set to an integer (device index)
# or a string

Seleccione la fuente de entrada de audio para el motor STT:
# ------------------------------------------------
# Ninguno:
# Modo estándar. Usa el dispositivo de entrada predeterminado del sistema (por ejemplo, el auricular).
#
"UNIFIED AUDIO INPUT"
# Advanced Linux-only mode. Captura tanto el micrófono como el escritorio
# audio (extern use of aura, system, radio, TV ... sonidos) simultáneamente.
# It creates a virtual "Unified Sink" and manages routing automatically
# via 'pactl' (PulseAudio/PipeWire).
En Linux, esto puenteará temporalmente sus fuentes de audio.

PRE RECORDING TIMEOUT = 12
# SPEECH PAUSE TIMEOUT = 0.6


# INITIAL WAIT TIMEOUT = silencio inicial timeout
# SPEECH PAUSE TIMEOUT = 2.0 # Default
SPEECH PAUSE TIMEOUT = 1
# SPEECH PAUSE TIMEOUT #
# Valor predeterminado: 2


AUDIO INPUT DEVICE = 'SYSTEM DEFAULT'
AUDIO INPUT DEVICE = 'MIC AND DESKTOP'
# PRE RECORDING TIMEOUT = 12
# SPEECH PAUSE TIMEOUT = 5

# may set if you want to have permanent recording
# límite de seguridad (segundos) para modo estándar (ignorado si ENABLE WAKE WORD=True).
MAX RECORDING TIMEOUT = 60.0

# Límite difícil (segundos) para el modo de palabra de vela/persistente (6h); 0 o Ninguno deshabilita.
WAKE WORD MAX RECORDING TIMEOUT = MAX RECORDING TIMEOUT * 60 * 6



# SPEECH PAUSE TIMEOUT
# Lever to noticeably speed up Aura:
# Tiempo de respuesta (promedio de tecla): Baja PAUSE SPEECH TIEMPOOUT en ajustes locales.py
# (por ejemplo, 0,5 o 0,8). Aura comienza a procesar antes después de una frase, sensación
# Inmediatamente "Snappy".



SAMPLE RATE = 16000

# system
CRITICAL THRESHOLD MB = 1024 * 2

LANGUAGETOOL PORT = 8082

# 8081 es para por ejemplo usado para LG por elocuente. antes de 8082

Configuración del servidor de LanguageTool
LANGUAGETOOL BASE URL = f"http://127.0.0.1:{LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f"{LANGUAGETOOL BASE URL}/v2/check
PATH RELATIVO DEL IDIOMATOOL = "IdiomaTool-6.6/Idiomatool-servidor.jar"

Modo de revisión Scratchpad (Búfer estilo elocuente con correcciones interactivas)
# experimental (s, 11.9.'26 21:34 Fri)


# Bypassed during AURA SELF TEST RUNNING or CLI/test output dir override (works with DEV MODE = 1)
# Reglas de captura completa en FUZZY MAP pre bypass Scratchpad e inject directly (e.g. comandos/forms).
# Normal dictation, FUZZY MAP rules, and non-fullmatch text route to Scratchpad.
# CLI/API solicita con salida de zancada siempre bypass Scratchpad.
EXAMEN DE SCRATCHPAD MODE ENABLED = True
# SCRATCHPAD REVIEW MODE ENABLED = False

# First LanguageTool mode for Scratchpad: "sync"
SCRATCHPAD INITIAL LT MODE = "async"


NOTICIAS ENVIAR PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER FILE PATH = "/tmp/sl5 record.trigger"

Auto-detected Java path
# JAVA EXECUTABLE PATH = r"/usr/bin/java"

No necesita reiniciar. implementado en la parte sh. TODO implementa para ventanas:
Usar. para todo Windows. Otros ejemplos:
AUTO ENTER AFTER DICTATION REGEX APPS = ".
AUTO ENTER AFTER DICTATION REGEX APPS = "(ExampleAplicationthatNotExist)"
# TODO implemento for windows


Auto-detected Java path
JAVA PATH EXECUTABLE = r"/usr/bin/java"

LOG eliminar en la startup = True
LOG en la autotesta = Falso

# Trigger variante mode: "aura and auri"
AURA VARIANT MODE = "aura y auri"

