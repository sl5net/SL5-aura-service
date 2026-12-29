> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../settings.py.md).*

# config/settings.py
# ===============================================================================
#DEFAULT CONFIGURATION - प्रत्यक्ष रूप से संपादित नहीं करें!
# ===============================================================================
इस फाइल में बदलाव गिट पुल/अपडेट पर ओवरराइट किया जाएगा।
# इसके अलावा, अगर स्थानीय.py को कॉन्फ़िगर/सेट करना मौजूद है, तो यहां संपादन में कोई EFFECT नहीं होगा।
#
#How to conFIGure:
प्रतिलिपि config/settings local.py Example.txt to config/settings local.py
config/settings के अंदर अपने मूल्यों को संपादित करें स्थानीय.py (Git द्वारा सूचित)
# ===============================================================================

आयात

स्क्रिप्ट.py.func.determin वर्तमान उपयोगकर्ता आयात वर्तमान उपयोगकर्ता को निर्धारित करता है


सर्विस स्टार्ट विकल्प = 0
#Option 1: जब इंटरनेट कनेक्शन होता है तो केवल सेवा शुरू करें।
# "silent" के लिए झूठ बोला
#Option 11: प्रयोगात्मक: सिस्टम अपने ऑफ़लाइन होने पर 8 सेकंड में रिबूट करेगा।


ENABLE WAKE WORD = True
# ENABLE WAKE WORD = True: एक सक्रिय रिकॉर्डिंग सत्र के दौरान,

# "Telescope" ने सक्रिय और निलंबित राज्य के बीच प्रणाली को टॉगल किया।
# ऑटो-स्टार्ट वेक-वर्ड सुनने के बाद मॉडल लोड (कोई ट्रिगर कुंजी की जरूरत नहीं)।
WORD AUTO START = True
# जब Wake WORD AUTO START=True, निलंबित राज्य (अंबर रोकें आइकन) में शुरू होता है।
WORD START SUSPENDED = True

वर्तमान उपयोगकर्ता, = वर्तमान उपयोगकर्ता को निर्धारित करना
(f'hi, नमस्ते, स्वागत: {current user}')
वर्तमान उपयोगकर्ता = उपयोगकर्ता का नाम = USER NAME = str(current user) # Fallbacks

# स्थानीय विकास के लिए कुछ उत्पादन जांच को निष्क्रिय करने के लिए सही करने के लिए सेट करें
उदाहरण के लिए, रैपर स्क्रिप्ट प्रवर्तन।
# DEV MODE = 1 # TL️ को केवल लॉग इन करें! डॉक्स /देव मोड सेटअप देखें.md
DEV MODE = 0
DEV MODE सभी प्रसंस्करण = 0
DEV MODE show window title stuff = 0
DEV MODE शो जब निजी मानचित्र पाया = 0
DEV MODE मेमोरी = 0
DEV MODE ज़िप प्रोसेसिंग = 0

# --- इनपुट सेटिंग ---
X11 के लिए डिफ़ॉल्ट 'xdotool' है। वेलैंड के लिए डिफ़ॉल्ट 'डोटोल' है।
यदि आपके पास X11 पर लेआउट मुद्दे हैं तो इसे "dotool" में सेट करें।
# यह सिस्टम डिफ़ॉल्ट का उपयोग करने के लिए बाहर टिप्पणी करें।
x11 इनपुट विधि OVERRIDE = "Dotool" #intall उदाहरण: 1: pamac build dotool, yay -S dotool 2: sudo gpasswd -a $USER इनपुट 3: echo 'KERNEL = "uinput", ग्रुप="input", MODE="0660", OPTIONS + = "static node=uinput" | sudo t /etc/udev/rules. d/80-dotool.rules 4: sudo udevadm नियंत्रण --reload-rules और sudo udevadm ट्रिगर 5: reloggin

# x11 इनपुट विधि OVERRIDE = "# गिरावट xdotool है। उदाहरण के लिए जब आप डोटूल सेट नहीं करते हैं

# परीक्षण:
# dotoold
# Echo "type Hello" dotool

SoundMute = 1 # 1 वास्तव में अनुशंसित है। यह जानने के लिए कि आपकी रिकॉर्डिंग कब समाप्त हो जाती है।
ध्वनि = 1
SoundProgramLoad = 1

ENABLE AUTO LANGUAGE DETECTION = False # Deprecated. बेहतर ढंग से इसे झूठ करने के लिए सेट करें

# --- अधिसूचना सेटिंग्स ---
नए उपयोगकर्ताओं के लिए डिफ़ॉल्ट सबसे अधिक मौखिक स्तर है।
अधिसूचना स्तर = 1 # 0=Silent, 1=Essential, 2=Verbose


रिकॉर्डिंग ओवरले (OSD)
रिकॉर्डिंग OVERLAY ENABLED = True
रिकॉर्डिंग OVERLAY TOPMOST = सच
रिकॉर्डिंग OVERLAY स्थिति = "tr" # "tr" या "bl"
रिकॉर्डिंग OVERLAY IDLE MODE = "hidden" # "hidden" या "pentagon"

रिकॉर्डिंग OVERLAY आकार = 36
# RECORDING OVERLAY WAKE WORD HINT = "active" # "active", "always", या "off"
रिकॉर्डिंग OVERLAY WAKE WORD HINT = "always" # "सक्रिय", "always", या "बंद"
रिकॉर्डिंग OVERLAY WAKE WORD TEXT = "Telescope"


SEARCH ON STARTUP = True
ओपन = झूठा

SIGNATURE COOLDOWN = 50 # 600

# BU ️(symbols और आइकन शायद बाद में कट जाते हैं)
कभी कभी eg.in twitch: नष्ट कर दिया: Nightbot: @seeh74 -> Sorry, आप अनुमति के बिना लिंक पोस्ट नहीं कर सकते!
Aura SL5.de/Aura
हस्ताक्षर='#FreedomLadder #FreeSoftware #FSF #SL5Aura SL5.de/Aura

Aura, aura.
#signatur='ha[] SL5net Aura
#signatur='Бsl5net Aura'
# signatur='s idance of aura'
# signatur='s sloven                                                                                                                                    
#signatur='Бsl5.
# signatur='Sl5 sl5de del Aura' # i like this 11.11.'25 09:58 Tue
#now (original: 'now')।
#signatur=',\SL5·detailAura' #i like this 11.11.'25 09:58 Tue
हस्ताक्षर = &#39;
Englishالعربية中文(简体)हिन्दी; हिंदीاردو
signatur1=f'{signatur}' # (द्वारा संचालित)

A prefixes = {
    "pt-br": "Tradução de Voz",
    "en": "Voice अनुवाद",
    "ar": "تحدثت الترجمة",
    "Yes": "Yes"
    "de": "भाषा अनुवाद",
    "DEFAULT": # Fallback
}




# प्रारूप: { "Regex पैटर्न": ("Signature Text", कूलडाउन इन सेकेंड्स)
SIGNATURE MAPPING = {
    R"0 a\.d\.": ("SL5net >> Aura", 14401), # 14401 = 4 h + 1 sec: D autocivp/moddata/autocivP IconNames README.txt
    R"Matrix"Discord": ("BeSL5net Aura", 3600), # 1 घंटे चैट के लिए
    R"Outlook"mail: ("- Sent via Aura -", 86400), # 1 day for ईमेल
    R"\'s मेट्रिक्स": (", 86400), # 1 दिन ईमेल के लिए
    r "\.py trumconsolekate romped rompeder romped Google AI Studio |google ai स्टूडियो | Google ai स्टूडियो": (", 999999),
    R*: ("Б[Sl5net Aura], 1800) # 30 Min Fallback

}

TRANSLATION ENGINE = "trans" # "trans" (online) या "argos" (offline)
ट्रैंसिलेशन शो टूल नोट = सच

# --- अद्यतन विन्यास (यदि DEV MODE = 0) ---
# विकल्प:
# "commits" - अपनी शाखा (रात / विकास) पर हर नए प्रतिबद्धता की जांच करें।
# "रिलीज़" - केवल आधिकारिक गिटहब रिलीज (स्थिर) के लिए चेक करें
झूठी - निष्क्रिय अद्यतन जांच (ऑफ़लाइन डिफ़ॉल्ट)
STARTUP पर अद्यतन के लिए चेक = "समित"

# --- भाषा मॉडल प्रीलोडिंग ---
# अगर स्मृति अनुमति देता है तो स्टार्टअप पर प्रीलोड करने के लिए वोस्क मॉडल फ़ोल्डर नामों की एक सूची।

PreLOAD मॉडल = ["vosk-model-de-0.21", "vosk-model-en-us-0.22"] # e.g. ["vosk-model-de-0.21", "vosk-model-en-us-0.22"]
#PRELOAD मॉडल = ["vosk-model-de-0.21"]
#PRELOAD मॉडल = ["vosk-model-de-tuda-0.6-900k"]

यदि वर्तमान उपयोगकर्ता == 'SL5.de' है:
    PreLOAD मॉडल = ["vosk-model-de-0.21"]


अगर os.environ.get('CI') == 'true' है:
    # CI alwais में छोटे अंग्रेजी मॉडल का उपयोग किया जाता है
    PreLOAD मॉडल = ["vosk-model-small-en-us-0.15"]


LOWERCASE WINDOW TITLES = True # केस-संवेदनशील विंडो मिलान को सक्षम करने के लिए False से सेट करें


# config/settings.py

# ============================================================
Text-to-Speech (TTS) विन्यास
# ============================================================
TTS उपप्रणाली के लिए मास्टर टॉगल (0 = अक्षम, 1 = सक्षम)
PLUGIN HELPER TTS ENABLED = 1

# PRIMARY ENGINE SELECTION: 'Piper' या 'speak'
USE AS PRIMARY SPEAK = 'Piper'

# --- पाइपर सर्वर कनेक्शन (वैकल्पिक: USE AS PRIMARY SPEAK = 'Piper') ---
PIPER SERVER PATH = "~/projects/py/TTS"
PIPER SERVER HOST = "127.0.0.1"
PIPER SERVER PORT = 5002
PIPER SERVER URL = f "https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# PIPER SERVER URL = f "https://{PIPER SERVER HOST}:{PIPER SERVER PORT}/speak"
# टाइमआउट सर्वर-answer (सेक में):
PIPER SERVER TIMEOUT = 2.0

माध्यमिक पाइपर प्रदाता गिरावट (Wyoming प्रोटोकॉल)

WYOMING PIPERHOST = "127.0.0.1"
WYOMING PIPER PORT = 10200

# --- जनरल Fallback ---
यदि पाइपर तक नहीं पहुंच सकता है तो # फॉलबैक (0 = अक्षम, 1 = सक्षम)
USE ESPEAK FALLBACK = 1
ESPEAK FALLBACK AMPLITUDE = 80


AUDIO GUIDANCE ENABLED=True

INPUT METHOD="dotool"

TRINO ENABLED = False

# Admin Gateway: aadmin GATEWAY PORT पर हल्के FastAPI सेवा।
# जब सक्षम हो जाता है, हमेशा पर रहता है और मांग पर स्ट्रीमलिट व्यवस्थापक यूआई को spawn करता है।
# मैनुअल स्टार्टअप के बिना ब्राउज़र बुकमार्क के माध्यम से कोल्ड-स्टार्ट एक्सेस प्रदान करता है।
Affected of the world.
ADMIN GATEWAY PORT = 8830

आपके कंप्यूटर पर संग्रहीत होने वाले टेक्स्ट परिणाम संभवतः आपके कंप्यूटर पर अन्य उपयोगकर्ताओं द्वारा पढ़ सकते हैं।
आप अनक्रिप्टेड कैश कहां स्टोर करना चाहते हैं? उदाहरण के लिए, लिनक्स के तहत आप अस्थायी निर्देशिका का उपयोग कर सकते हैं, जिसे स्वचालित रूप से हटा दिया जाता है यदि कंप्यूटर को रीबूट किया गया था (मूल: लिनक्स के तहत, उदाहरण के लिए, आप अस्थायी निर्देशिका का उपयोग कर सकते हैं जो कंप्यूटर पुनरारंभ होने पर स्वचालित रूप से हटा दिया जाता है)।

# यदि आप इसमें एक एन्क्रिप्टेड फ़ोल्डर config/maps/yourdata डाल सकते हैं तो डेटा एन्क्रिप्ट करना संभव है, जो तब केवल एक एन्क्रिप्टेड ज़िप में एन्क्रिप्टेड है और वहाँ एक खुली प्रतिलिपि में नहीं है।
# यह फ़ोल्डर स्वचालित रूप से उपयोग करने से पहले अनपैक हो जाता है (मूल: 'यह फ़ोल्डर स्वचालित रूप से अनपैक हो जाता है)। यदि आप उन्हें कुछ समय के लिए नहीं चाहते हैं, तो आपको उन्हें स्वयं हटाना होगा।
अनइंक्रिप्टेड कैश = 'डाटा'




# --- LanguageTool Server ----
# एक मौजूदा LT सर्वर का उपयोग करने के लिए सही करने के लिए सेट करें। अपने जोखिम पर!
# आवेदन अपने सर्वर को शुरू नहीं करेगा और बाहरी को रोक नहीं देगा।
USE EXTERNAL LANGUAGETOOL = False # डिफ़ॉल्ट: False

यदि ऊपर विकल्प सही है तो बाहरी सर्वर के लिए यूआरएल।
EXTERNAL LANGUAGETOOL URL = "http://127.0.0.1:8081"

# config/settings.py
# हमारे आंतरिक सर्वर के लिए सेटिंग्स (यदि उपयोग किया जाता है)


# --- पाठ सुधार सेटिंग्स ---
# ये शब्दकोश नियंत्रण जो भाषा टूल नियमों की श्रेणियां सक्षम हैं।
# एप्लिकेशन इन सेटिंग्स का उपयोग सक्षम / अक्षम नियम श्रेणियों के लिए करेगा
# जब टेक्स्ट की जाँच की जाती है। अपने सुझाव को अनदेखा करने के लिए किसी श्रेणी को झूठी करने के लिए सेट करें।

यदि सभी नियमों को सही ढंग से कहते हैं
डिफ़ॉल्ट मोड सभी = सच है

# LT SKIP RATIO THRESHOLD = 20
LT SKIP RATIO THRESHOLD = 4
"""
अनुपात तर्क की व्याख्या
अनुपात = मूल पाठ की लंबाई / एक परिवर्तन किया: गणना कितनी अक्षर (औसत) एक परिवर्तन के अनुरूप हैं।

यदि अनुपात < लीटर अनुपात सीमा: यदि अनुपात कम है (सुरक्षित सीमा से कम) तो हम भाषा उपकरण छोड़ देते हैं।
"""

शो PLUGINS ENABLED = True

शो PLUGINS DISABLED = True



PLUGINS ENABLED = {
    "मानक कार्रवाई/काउंट जोर": झूठ,
    "मानक कार्य/विकिपीडिया स्थानीय": झूठ,
    "game": सच,
    "सभी": झूठ,
    1 असंतुष्ट प्रशिक्षण एकत्र: सच,
}

# वैकल्पिक वैश्विक नियम/प्लगिन अपवाद (Wildcards, 're:...', '!') ओवरराइड्स की अनुमति देते हैं, '@timeout: Ns', '@event:...')
RUS EXCLUDE = []


# गिनती जोरदार



# को पुनः आरंभ करना चाहिए। अजगर भाग में लागू:
SENCTENCE = "."
ADD to SENCTENCE = "" जब आप इसे नहीं चाहते हैं।

FILE4REPLACE USE = True
FILE4REPLACEMENT ALLOW PATH TRVERSAL = False
FILE4REPLACEMENT ALLOWED PREFIXES = ('-', '।') # खाली सूची/कोई नहीं = किसी भी गैर-अल्फा अग्रणी char की अनुमति देता है। डिफ़ॉल्ट है ('-', '।')
FILE4REPLACEMENT DENY PREFIXES =
    "/etc",
    "/proc",
    "/ देव",
    "/var/lib",
    "/ जड़",
    "C: Windows"
    "C:\Program Files",
)

REMOVE SPACES BETWEEN NUMBERS = 0
# या नीचे नियमों की जांच: # config/maps/plugins/numbers to digits/en-DE/FUZZY MAP pre.py

# रिकॉर्डिंग और ट्रांसक्रिप्शन
SPOCIOUS TIME WINDOW = 90
SUSPIOUS THRESHOLD = 3


# डिफ़ॉल्ट सिस्टम DEFAULT है, इसे एक पूर्णांक (डिवाइस इंडेक्स) में सेट किया जा सकता है।
एक स्ट्रिंग

STT इंजन के लिए ऑडियो इनपुट स्रोत का चयन करें:
# ------------------------------------------------
# कोई नहीं:
# मानक मोड। सिस्टम के डिफ़ॉल्ट इनपुट डिवाइस (जैसे, आपका हेडसेट) का उपयोग करता है।
#
AUDIO INPUT:
# उन्नत लिनक्स केवल मोड। माइक्रोफोन और डेस्कटॉप दोनों पर कब्जा
# ऑडियो (Aura, सिस्टम, रेडियो, टीवी ... ध्वनियों का बाहरी उपयोग) एक साथ।
# यह एक आभासी "एकीकृत सिंक" बनाता है और स्वचालित रूप से रूटिंग का प्रबंधन करता है
'pactl' (पल्सऑडियो / पाइपवायर) के माध्यम से #।
लिनक्स पर यह अस्थायी रूप से आपके ऑडियो स्रोतों को पुल करेगा।

पूर्व रिकॉर्डिंग टाइमआउट = 12
#SpEECH PAUSE TIMEOUT = 0.6


#INITIAL WAIT TIMEOUT = प्रारंभिक चुप्पी टाइमआउट
#SpEECH PAUSE TIMEOUT = 2.0 # डिफ़ॉल्ट
SPEECH PAUSE TIMEOUT = 1
# SPEECH PAUSE TIMEOUT = 999999
# डिफ़ॉल्ट मान: 2


AUDIO INPUT DEVICE = 'SYSTEM DEFAULT'
AUDIO INPUT DEVICE = "MIC और DESKTOP"
#Resording Timeout = 12
#SpEECH PAUSE TIMEOUT = 5

यदि आप स्थायी रिकॉर्डिंग करना चाहते हैं तो # सेट कर सकते हैं
मानक मोड के लिए # सुरक्षा सीमा (सेकेंड) (यदि ENABLE WAKE WORD=True हो तो सूचित)।
मैक्स रिकॉर्डिंग टाइमआउट = 60.0

जाग-वर्ड / स्थायी मोड (6h); 0 या कोई अक्षमता के लिए # हार्ड लिमिट (सेकेंड)।
Wake WORD मैक्स रिकॉर्डिंग टाइमआउट = मैक्स रिकॉर्डिंग टाइमआउट * 60 * 6



#Spech PAUSE टाइमआउट
Aura:
# प्रतिक्रिया समय (कुंजी लीवर): स्थानीय सेटिंग्स में लोअर SPEECH PAUSE टाइमआउट।py
(e.g. 0.5 or 0.8). Aura एक वाक्य के बाद जल्द ही प्रसंस्करण शुरू होता है, भावना
# तुरंत "स्नैश"।



SAMPLE RATE = 16000

# सिस्टम
CRITICAL THRESHOLD MB = 1024 * 2

LANGUAGETOOL PORT = 8082

# 8081 उदाहरण के लिए है। इससे पहले 8082

भाषा टूल सर्वर विन्यास
LANGUAGETOOL BASE URL = f "http://127.0.0.1:{LANGUAGETOOL PORT}"
LANGUAGETOOL CHECK URL = f "{LANGUAGETOOL BASE URL}/v2/check
LANGUAGETOOL RELATIVE PATH = "LanguageTool-6.6/languagetool-server.jar"

Scratchpad समीक्षा मोड (इंटरएक्टिव सुधार के साथ शानदार शैली बफर)
# प्रयोगात्मक (s, 11.9.'26 21:34 Fri)


# AURA SELF टेस्ट RUNNING या CLI/टेस्ट आउटपुट dir ओवरराइड (DEV MODE = 1) के साथ काम करता है) के दौरान बायपास
# फुल-मैच नियम FUZZY MAP पूर्व बाईपास स्क्रैचपैड में और सीधे इंजेक्शन (जैसे कमांड / फॉर्म)।
# सामान्य तानाशाही, फ्यूज़ी एमएपी नियम और स्क्रैचपैड के लिए गैर-पूर्ण पाठ मार्ग।
# CLI/API आउटपुट dir ओवरराइड के साथ अनुरोध करता है हमेशा स्क्रैचपैड को बायपास करता है।
SCRATCHPAD REVIEW MODE ENABLED = True
SCRATCHPAD REVIEW MODE ENABLED = False

स्क्रैचपैड के लिए # प्रारंभिक भाषा टूल मोड: "sync" | "async"
SCRATCHPAD INITIAL LT MODE = "async"


नोटिफिकेशन भेजें PATH = "/usr/bin/notify-send"
XDOTOOL PATH = "/usr/bin/xdotool"

TRIGGER FILE PATH = "/tmp/sl5 रिकॉर्ड.trigger"

ऑटो डिटेक्टेड जावा पथ
# JAVA EXECUTABLE PATH = r/usr/bin/java

# की आवश्यकता नहीं है। sh भाग में लागू किया गया। TODO खिड़कियों के लिए लागू करता है:
सभी Windows के लिए अन्य उदाहरण:
# AUTOENTER AFTER DICTATION REGEX APPS = "."।
ऑटो प्रवेश के बाद डिक्शन REGEX APPS = "(ExampleAplicationThatNotExist)"
# TODO खिड़कियों के लिए लागू


ऑटो डिटेक्टेड जावा पथ
JAVA EXECUTABLE PATH = r/usr/bin/java

स्टार्टअप पर लॉग डिलीट = True
लॉग इन करें

# Trigger वेरिएंट मोड: "aura और auri"
AURA VARIANT MODE = "aura and auri"

