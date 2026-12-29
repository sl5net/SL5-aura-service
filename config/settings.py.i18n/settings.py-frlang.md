> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py
# ===============================================================================
# LA CONFIGURATION DES DÉFAULTS — N'ÉDITE PAS DIRECTEMENT!
# ===============================================================================
# Les modifications de ce fichier seront écrasées sur git pull/update.
# De plus, si config/settings local.py existe, les modifications ici n'auront AUCUNE EFFET.
#
# COMMENT CONFIGURER :
Copier config/settings local.py Exemple.txt à config/settings local.py
Modifier vos valeurs dans config/settings local.py (ignoré par Git)
# ===============================================================================

Importations

de scripts.py.func.determine l'importation utilisateur actuelle déterminer l'utilisateur actuel


OPTION DE START DU SERVICE = 0
#Option 1: Démarrer le service uniquement quand il y a une connexion Internet.
# set false, pour "silence"
#Option 11: experimental: System redémarre dans 8 secondes lorsque son hors ligne.


MONTANT D'ENCORE = Vrai
# ENABLE WAKE WORD = Vrai : pendant une session d'enregistrement active,

# en disant "Telescope" balance le système entre état actif et état suspendu.
# Auto-démarrage mot de réveil écoute après la charge des modèles (pas de clé de déclenchement nécessaire).
Vrai
# Quand WAKE WORD AUTO START=True, commencez en état suspendu (icône de pause ambre).
C'est vrai.

utilisateur courant, = déterminer utilisateur courant()
print(f'hi, bonjour, bienvenue : {utilisateur actuel}')
utilisateur courant = nom d'utilisateur = nom de l'utilisateur = str(utilisateur courant) # replis

# Set to True pour désactiver certains contrôles de production pour le développement local
# Par exemple, l'exécution du script d'emballage.
# MODE DE DEV = 1 # # Nécessite un filtre LOG uniquement! Voir docs/dev mode setup.md
MODE DE VE = 0
DEV MODE tout traitement = 0
DEV MODE afficher le titre de la fenêtre stuff = 0
DEV MODE indique quand carte privée trouvée = 0
Mémoire DEV MODE = 0
Traitement par zip DEV MODE = 0

# --- Paramètres d'entrée ---
# Par défaut pour X11 est 'xdotool'. Par défaut pour Wayland est 'dotool'.
# Définissez ceci à "dotool" si vous avez des problèmes de mise en page sur X11.
# Commentez-le pour utiliser le système par défaut.
x11 méthode d'entrée OVERRIDE = "dotool" #intall exemples: 1: pamac build dotool , yay -S dotool 2: sudo gpasswd -a $USER entrée 3: echo 'KERNEL=="uinput", GROUP="input", MODE="0660", OPTIONS+="static node=uinput""" d/80-dotool.rules 4: sudo udevadm control --reload-rules && sudo udevadm gâcher 5: reloggin

# x11 méthode d'entrée OVERRIDE = ''# retour est xdotool. Par exemple lorsque vous ne définissez pas le dotool

# test :
# Dotoold &
# écho "type bonjour"

SoundMute = 1 # 1 est vraiment recommandé. Pour savoir quand votre enregistrement est terminé.
SonUnMute = 1
sonProgramLoaded = 1

DÉTECTION DE LANGUE AUTOABLE = Faux # Déprécié . Mieux vaut le mettre à faux

# --- Paramètres de notification ---
# Par défaut pour les nouveaux utilisateurs est le niveau le plus verbeux.
NIVEAU DE NOTIFICATION = 1 # 0=Silent, 1=Essential, 2=Verbose


Superposition d'enregistrement (OSD)
Vrai
TOPMOST D'ENREGISTREMENT GLOBAL = Vrai
POSITION D'ENREGISTREMENT = "tr" # "tr" ou "bl"
MODÈLE D'ENREGISTREMENT D'IDLE D'OUVERTURE = "caché" # "caché" ou "pentagone"

TAILLE D ' ENREGISTREMENT = 36
# ENREGISTREMENT OUVERLAY WAKE WORD HINT = "active" # "active", "toujours", ou "off"
L'ENREGISTREMENT D'OUVERTURE METTRE EN COURS = "toujours" # "active", "toujours", ou "off"
TEXTE DE L'ENREGISTREMENT DE L'ORDRE D'OUVERTURE = "Téléscope"


RECHERCHE SUR LE STARTUP = Vrai
CLIBRE DE RECHERCHE SUR OUVERT = Faux

COLLECTE DE SIGNATURE = 50 # 600

# (les symboles et les icônes sont probablement découpés plus tard par)
# parfois p.ex. en twitch: supprimé: Nightbot: @seeh74 -> Désolé, vous ne pouvez pas poster des liens sans autorisation !
Aura SL5.de/Aura
signature=' #FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura

# signature=''SL5net = Aura'
Aura
#signatur=''SL5net Aura'
# signatur='
# signatur=' S=5="De="Aura' # ce l est invisible en gemini
#signatur='SL5="De="Aura'
# signatur=' SL5="de="Aura' # j'aime ce 11.11.'25 09:58 mar
Maintenant (original : "maintenant", ).
#signatur=',・SL5·de="Aura' # j'aime ce 11.11.'25 09:58 Tue
signature=''
signature='-SL5net
signatur1=f'{signatur}' # (Propulsé par

PRÉFIXES DE LANGUE = {
    "pt-br": "Tradução de Voz",
    "en": "Voice Translation",
    "ar": "Affirmation de l'identité de l'Union européenne"
    "Oui",
    "de": "traduction linguistique",
    "Défaut": # Retour
}




# Format: { "Regrex Patterns": ( "Texte de signature", Refroidissement en secondes ) }
SIGNATURE MAPPING = {
    r"0 a\.d\.": ("SL5net >> Aura", 14401), # 14401 = 4 h + 1 sec :D autocivp/moddata/autocivP IconNames README.txt
    "Matrix"Discord": ""SL5net" Aura", 3600, # 1 heure pour le chat
    r"Outlook"Mail": ("-- Envoyé via Aura --", 86400), # 1 jour pour les emails
    r"\=gmail": (", 86400), # 1 jour pour les courriels
    "\.py="console="kate="commander="Google AI Studio="google ai studio="google ai studio": (", 999999),
    r.*": ("[SL5net Aura], 1800) # 30 Min Fallback

}

ENGINE DE TRANSLATION = "trans" # "trans" (online) ou "argos" (offline)
OUTILS DE TRANSLATION NOTE = Vrai

# --- Mettre à jour la configuration (si DEV MODE = 0) ---
# Options :
# "commits" - Vérifiez chaque nouveau commit sur votre branche (mensuel/développement)
# "releases" - Vérifiez seulement les sorties officielles de GitHub (stable)
Faux - Désactiver les vérifications de mise à jour (par défaut)
CONTRÔLE DES MISES À JOUR SUR LE STARTUP = "commits"

# --- Modèle de langue Préchargement ---
# Une liste des noms de dossiers du modèle Vosk à précharger au démarrage si la mémoire le permet.

MODÈLES PRELOAD = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # p.ex. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
MODÈLES #PRELOAD = ["vosk-model-de-0.21"]
MODÈLES #PRELOAD = ["vosk-model-de-tuda-0,6-900k"]

si utilisateur courant == 'SL5.de':
    MODÈLES PRELOAD = ["vosk-model-de-0.21"]


si os.environ.get('CI') == 'true':
    # Dans CI alwais utiliser le modèle anglais plus petit
    MODÈLES PRELOAD = ["vosk-model-small-en-us-0,15"]


TITLES À FEUILLER = True # Set to False pour permettre l'appariement de la fenêtre sensible aux cas


# config/settings.py

# ============================================================
Configuration de texte à texte (TTS)
# ============================================================
# Master bascule pour le sous-système TTS (0 = désactivé, 1 = activé)
PLEIN HELPER TTS ENABLED = 1

# SÉLECTION D'ENGINE PRIMAIRE: 'Piper' ou 'speak'
UTILISATION EN TANT QUE PRÉSIDENCE PRIMAIRE = 'Piper'

# --- Connexion du serveur Piper (facultatif: utilisé lors de l'utilisation comme SPEAK PRIMARY = 'Piper') ---
PIPER SERVEUR PATH = "~/projets/py/TTS"
SERVICE DU PIPER HÔTE = "127.0.0.1"
PORT DE SERVICE DU PIPER = 5002
URL du serveur de PIPER = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# URL du serveur PIPER = f"https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
Réponse du serveur à l'expiration du délai (dans la section) :
TEMPS D'EXPLOITATION DU PIERRE = 2,0

Retour du fournisseur de Piper Secondaire (Protocole Wyoming)

HÔTE DU PIÈRE D'OEUVRE = "127.0.0.1"
PORT DU PIÈCE D'OEUVRE = 10200

# --- Retour général
# Retour à l'expression si Piper ne peut pas être atteint (0 = désactivé, 1 = activé)
UTILISATION DE FALLBACK ESPEAK = 1
ESPEAK FALLBACK AMPLITUDE = 80


AUDIO GUIDANCE ENABLED=True

MÉTHODE D'INPUT"

TRINO ENABLE = Faux

# Admin Gateway: service FastAPI léger sur ADMIN GATEWAY PORT.
# Lorsque activé, reste toujours en place et crée l'interface utilisateur d'administration Streamlit sur demande.
#Autorise l'accès au démarrage à froid via le signet du navigateur sans démarrage manuel.
Vrai
PORT ADMIN GATEWAY = 8830

# résultats texte qui sont stockés sur votre ordinateur peut éventuellement lire par d'autres utilisateurs sur votre ordinateur.
Où souhaitez-vous stocker le cache non chiffré ? Par exemple, sous Linux, vous pouvez utiliser le répertoire temporaire, qui est automatiquement supprimé si l'ordinateur a été redémarré (original: 'sous Linux, par exemple, vous pouvez utiliser le répertoire temporaire qui est automatiquement supprimé lorsque l'ordinateur redémarre').

# Il est possible de garder les données cryptées si vous y mettez un dossier crypté config/maps/ yourdata, qui n'est alors chiffré que dans un zip crypté et non dans une copie ouverte.
# Ce dossier est automatiquement déballé avant d'utiliser (original : 'ce dossier est automatiquement déballé'). Si vous ne les voulez pas pendant un moment, vous devez les supprimer vous-même.
chemin en espèces non chiffrées = 'données'




# --- Serveur d'outils linguistiques ----
# Set to True pour utiliser un serveur LT existant. A vos risques et périls !
# L'application ne démarrera pas son propre serveur et n'arrêtera pas celui externe.
UTILISATION DE LANGUES EXTÉRIEURES = Faux # Défaut : Faux

URL pour le serveur externe si l'option ci-dessus est True.
URL LANGUES EXTÉRIEURES = "http://127.0.0.1:8081"

# config/settings.py
# Paramètres pour notre serveur interne (si utilisé)


# --- Paramètres de correction de texte ---
# Ce dictionnaire contrôle quelles catégories de règles LanguageTool sont activées.
# L'application utilisera ces paramètres pour activer/désactiver les catégories de règles
# lors de la vérification du texte. Définissez une catégorie à faux pour ignorer ses suggestions.

Si vrai appelle itérativement toutes les règles
mode par défaut est tout = Vrai

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
Explication de la logique de rapport
ratio = longueur du texte original / fait un changement : Calcule le nombre de caractères (en moyenne) correspondant à un changement.

si le rapport < lt saute le seuil de rapport: Si le ratio est faible (moins que le seuil de sécurité), nous sautons LanguageTool.
"""

montrer PLUGINS ENABLED = Vrai

Afficher les PLUGINS DISABLED = Vrai



PLUINS ENABLED = {
    "actions standard/compte fort": faux,
    "actions standard/wikipedia local": Faux,
    "jeu": Vrai,
    "tout vide" : faux,
    1 recueillir une formation inégalée: Vrai,
}

# Occasions optionnelles de règle globale/plugin (cartes grises, 're:...', '!' permettent les surpassements, '@timeout:Ns', '@event:...')
RÈGLES EXCLUES = []


# compte fort



Il faut redémarrer. mis en œuvre dans la partie python:
AJOUTER À LA SENCE = ". "
# définissez AJOUTER À LA SENCE = "" quand vous ne voulez pas.

UTILISATION DU DOSSIER = Vrai
INDEMNITÉ DE DÉPLACEMENT DU FILE4
PRÉFIXES DÉLIVRÉES POUR FILE4REPLACEMENT = ('-', '.') # liste vide/Aucune = n'autorise tout char de tête non alpha. Le défaut est ('-', '.')
PRÉFIXES DE DÉNYSE DU DOSSIER =
    "/etc",
    "/proc",
    "/dev",
    "/var/lib",
    "/racine",
    "C: Windows"
    "C:\\Program Files",
)

ÉLIMINER LES ESPACES ENTRE NUMÉROS = 0
# ou vérifiez les règles en bas : # config/maps/plugins/numéros aux chiffres/en-DE/FUZZY MAP pre.py

# Enregistrement et transcription
TEMPS SUPÉRIEUR = 90
TROISIÈME SUSPICIEUX = 3


# Par défaut est SYSTEM DEFAULT, peut être réglé sur un entier (index des appareils)
# ou une corde

Sélectionnez la source d'entrée audio pour le moteur STT :
# ------------------------------------------------
Aucun.
# Mode standard. Utilise le périphérique d'entrée par défaut du système (par exemple, votre casque).
#
# 'L'AUDIO UNIFIÉ INPUT':
# Mode Linux avancé seulement. Capture le microphone et le bureau
# audio (utilisation externe d'aura, système, radio, TV ... sons) simultanément.
# Il crée un "Sink unifié" virtuel et gère le routage automatiquement
# via 'pactl' (PulseAudio/PipeWire).
Sur Linux, cela permettra de rapprocher temporairement vos sources audio.

TEMPS DE PRÉ-ENREGISTREMENT = 12
# TEMPS DE PAUSE SPÉCIFIQUE = 0,6


# TEMPS INITIAL D'OUVERTURE = temps de silence initial
# TEMPS DE PAUSE SPEECH = 2.0 # Défaut
TEMPS DE PAUSE SPÉCIFIQUE = 1
# TEMPS DE PAUSE SPÉCIFIQUE = 999999
# Valeur par défaut : 2


AUDIO INPUT DEVICE = 'Défaut de système'
# AUDIO INPUT DEVICE = 'MIC ET DESKTOP'
# TEMPS DE PRÉ-ENREGISTREMENT = 12
# TEMPS DE PAUSE SPÉCIFIQUE = 5

# peut être défini si vous voulez avoir un enregistrement permanent
# Limite de sécurité (secondes) pour le mode standard (ignoré si ENABLE WAKE WORD=True).
TEMPS D'ENREGISTREMENT MAX = 60,0

# Limite dure (secondes) pour les mots de réveil/mode persistant (6h); 0 ou Aucun désactive.
TEMPS D'ENREGISTREMENT MAX = TEMPS D'ENREGISTREMENT MAX * 60 * 6



# TEMPS DE PAUSE SPÉCIFIQUE
Servez-vous d'accélérer Aura :
# temps de réponse (levier clé) : Temps d'arrêt de la PAUSE DISCOURS inférieur dans les paramètres local.py
# (par exemple 0,5 ou 0,8). Aura commence à traiter plus tôt après une phrase, se sentant
Immédiatement.



TAUX D'ÉCHANTILLON = 16000

# système
THRESHOLD CRITIQUE MB = 1024 * 2

PORT LANGUETOOL = 8082

# 8081 est pour par exemple utilisé pour LG par Eloquent. avant 8082

Configuration du serveur LanguageTool
LANGUAGETOOL BASE URL = f"http://127.0.0.1:{LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f"{LANGUAGETOOL BASE URL}/v2/check
LANGUETOOL RELATIVE PATH = "LangageTool-6.6/languagetool-server.jar"

Mode d'examen Scratchpad (Support de style éloquent avec corrections interactives)
# expérimental (s, 11.9.'26 21:34 ven)


# Dépassé pendant AURA SELF TEST RUNNING ou CLI/test sortie dir redéfinition (travaille avec DEV MODE = 1)
# Règles de match complet dans FUZZY MAP pré contourner Scratchpad et injecter directement (p. ex. commandes/formes).
# Dictée normale, règles FUZZY MAP, et route texte non-complète vers Scratchpad.
# Requêtes CLI/API avec sortie dir surpasse toujours Scratchpad.
MODÈLE D'EXAMEN DU SCRATCHPAD ENABLE = Vrai
# MODÈLE D'EXAMEN DE LA SCRATCHPAD ENABLE = Faux

# Initial LanguageTool mode pour Scratchpad: "sync" , "async" , "skip"
MODÈLE INITIAL LT SCRATCHPAD = "async"


Notify Envoyer PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

FICHIER DE TRIGGER = "/tmp/sl5 record.trigger"

Chemin Java détecté automatiquement
# PATH EXÉCUTABLE JAVA = r"/usr/bin/java"

# N'a pas besoin de redémarrer. mise en œuvre dans la partie sh. Outils TODO pour fenêtres :
# utiliser. pour tous les Windows. Autres exemples:
# AUTO ENTRER APRÈS LA DICTION RÉGEXE APPRES = "."
AUTO ENTRER APRÈS LA DICTION REGEX APPRES = "(Exemple d'application qui n'existe pas)"
# Outil TODO pour fenêtres


Chemin Java détecté automatiquement
PATH EXÉCUTABLE JAVA = r"/usr/bin/java"

LOG supprimer au démarrage = Vrai
LOG dans l'autotest = Faux

# Mode de variante de déclenchement: "aura et auri"
AURA VARIANT MODE = "aura et auri"

