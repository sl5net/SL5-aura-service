> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../TROUBLESHOOTING.md).*

## समस्या: Aura रुक जाता है जवाब / Heartbeat Goes Stale

** Aura काम कर रहा था, फिर चुपचाप बंद कर दिया। कोई दुर्घटना संवाद नहीं, कोई स्पष्ट त्रुटि नहीं है।

** चेक हार्टबीट आयु:*
```bash
echo $(( $(date +%s) - $(cat /tmp/sl5_aura/aura_engine.heartbeat) ))
```
30 से अधिक मूल्य का मतलब है कि हार्टबीट कहानी है (आभासी भूख या मृत्यु हो गई)।

**
```bash
pgrep -af aura_engine.py
```

** स्वचालित घटना स्नैपशॉट:*

एक घड़ीदार क्रोन के माध्यम से हर मिनट दिल की धड़कन की जांच करता है। जब यह कहानी चला जाता है, तो एक स्नैपशॉट स्वचालित रूप से XINlineCODE0X (लॉग पूंछ, प्रक्रिया स्थिति, स्मृति, डिस्क, अपटाइम) को बचाया जाता है, पिछले 10 घटनाओं को बनाए रखता है।
```bash
ls -la incidents/
```

** अगर नहीं चल रहा है तो शुरू करें:*
```bash
scripts/restart_venv_and_run-server.sh
```

** वॉचडॉग स्रोत:* `scripts/monitoring/heartbeat/watchdog_check.sh`


# Troubleshooting SL5 Aura

## त्वरित निदान

हमेशा यहाँ शुरू:

```bash
# Check the main log:
tail -50 log/aura_engine.log

# Is Aura running?
pgrep -a -f aura_engine.py

# Is the file watcher running?
pgrep -a type_watcher
```

---

## समस्या: Aura शुरू नहीं होता

** कोई स्टार्टअप ध्वनि नहीं, `pgrep` में कोई प्रक्रिया दिखाई नहीं देती है।

** लॉग की जाँच करें:*
```bash
tail -30 log/aura_engine.log
```

** आम कारण:*

लॉग इन करें
|---|---|
`ModuleNotFoundError`.
`No module named 'objgraph'` (`.venv`) को फिर से बनाया गया था - फिर से स्थापित: `pip install -r scripts/infra/requirements/requirements.txt`
`Address already in use` (`Address already in use`)
`Model not found` (Re-run) सेटअप लापता मॉडल डाउनलोड करने के लिए
`pygame.mixer not available` (`pygame.mixer not available`)

---

# समस्या: स्टार्टअप पर कोई ध्वनि नहीं (pygame.mixer)

** `pygame.mixer` के बारे में चेतावनी या त्रुटि उपलब्ध नहीं है। Aura शुरू
लेकिन कोई ध्वनि नहीं है।

** आपके सिस्टम का pygame निर्माण ऑडियो समर्थन, या SDL2 शामिल नहीं है
ऑडियो पुस्तकालय गायब हैं।

** आर्क / Manjaro पर फिक्स:*
```bash
sudo pacman -S sdl2_mixer
pip install pygame-ce --upgrade
```

** उबंटू/डेबियन पर फिक्स:*
```bash
sudo apt install libsdl2-mixer-2.0-0
pip install pygame-ce --upgrade
```

Aura ध्वनि के बिना काम जारी रहेगा - यह एक घातक त्रुटि नहीं है।

---

## Problem: Aura Crashes after First Dictation

** एक बार काम करता है, फिर चुपचाप मर जाता है।

**
```bash
cat /tmp/aura_stderr.log | tail -30
```

यदि आप `Segmentation Fault` या `double free` देखें:*

यह glibc 2.43+ के साथ सिस्टम पर एक ज्ञात मुद्दा है (CachyOS, newer Arch).

```bash
sudo pacman -S mimalloc
```

यदि स्थापित किया गया है तो माइमललोक स्वचालित रूप से स्टार्ट स्क्रिप्ट द्वारा उपयोग किया जाता है। यह सुनिश्चित करें कि यह सक्रिय है - आपको इसे स्टार्टअप पर देखना चाहिए:
```
Info: Using mimalloc for improved memory management (/usr/lib/libmimalloc.so).
```

---

## समस्या: ट्रिगर कुंजी कुछ नहीं करता

** आप हॉटकी दबाते हैं लेकिन कुछ नहीं होता - कोई ध्वनि नहीं, कोई पाठ नहीं।

** चेक करें कि क्या फ़ाइल दर्शक चल रहा है:*
```bash
pgrep -a type_watcher
```

अगर कुछ दिखाई नहीं देता है, तो Aura को पुनरारंभ करें:
```bash
./scripts/restart_venv_and_run-server.sh
```

** चेक करें कि क्या ट्रिगर फ़ाइल बनाई जा रही है:*
```bash
ls -la /tmp/sl5_record.trigger
```

यदि फ़ाइल कभी नहीं बनाई जाती है, तो आपकी हॉटकी काम नहीं कर रही है - नीचे देखें।

---

## समस्या: हॉटकी वेलैंड पर काम नहीं कर रही है

** Symptom:* CopyQ स्थापित किया गया है और कॉन्फ़िगर किया गया है, लेकिन हॉटकी दबाना करता है
वेलैंड सत्र पर कुछ भी नहीं।

**Cause:* कॉपीक्यू वैश्विक हॉटकी शायद ही कभी वेलैंड पर बिना काम नहीं करते हैं
अतिरिक्त विन्यास। यह KDE प्लाज्मा, GNOME और अन्य को प्रभावित करता है
वेलैंड संगीतकार।

## Option 1: KDE सिस्टम सेटिंग्स (KDE प्लाज्मा के लिए सिफारिश की गई)

1. ओपन ** सिस्टम सेटिंग → शॉर्टकट → कस्टम शॉर्टकट**
2. प्रकार का नया शॉर्टकट बनाएं **Command/URL***
3. आदेश को सेट करें:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
4. अपने पसंदीदा कुंजी संयोजन (जैसे `F9` या `Ctrl+Alt+Space`) को असाइन करें

## Option 2: dotool (किसी भी वेलैंड संगीतकार पर काम करता है)

```bash
# Install dotool:
sudo pacman -S dotool        # Arch/Manjaro
# or
sudo apt install dotool      # Ubuntu (if available)
```

फिर चलाने के लिए अपने डेस्कटॉप के शॉर्टकट मैनेजर का उपयोग करें:
```bash
touch /tmp/sl5_record.trigger
```

## विकल्प 3: ydotool

```bash
sudo pacman -S ydotool
sudo systemctl enable --now ydotool
```

फिर चलाने के लिए अपने शॉर्टकट को कॉन्फ़िगर करें:
```bash
touch /tmp/sl5_record.trigger
```

## Option 4: GNOME (Dconf / GNOME सेटिंग्स का उपयोग करके)

1. ओपन ** सेटिंग → कीबोर्ड → कस्टम शॉर्टकट**
2. कमांड के साथ एक नया शॉर्टकट जोड़ें:
   ```bash
   touch /tmp/sl5_record.trigger
   ```
3. एक प्रमुख संयोजन असाइन करें

## विकल्प 5: वेलैंड फिक्स के साथ कॉपीक्यू

कुछ वेलैंड संगीतकारों के साथ शुरू होने पर कॉपीक्यू को काम करने की अनुमति देते हैं:
```bash
QT_QPA_PLATFORM=xcb copyq
```

यह XWayland का उपयोग करने के लिए कॉपीQ को मजबूर करता है, जो वैश्विक हॉटकी का समर्थन करता है।

---

## समस्या: पाठ प्रकट होता है लेकिन बिना सुधार के

** लेकिन सब कुछ लोअरकेस रहता है, कोई व्याकरण फिक्स नहीं।

** अगर LanguageTool चल रहा है की जाँच करें:*
```bash
curl -s http://127.0.0.1:8082/v2/languages | head -5
```

यदि यह त्रुटि देता है, तो LanguageTool चल रहा नहीं है। इसे शुरू करना चाहिए
स्वचालित रूप से - LanguageTool से संबंधित त्रुटियों के लिए लॉग की जाँच करें:

```bash
grep -i "languagetool\|LT\|8082" log/aura_engine.log | tail -10
```

** LanguageTool log:*
```bash
cat log/languagetool_server.log | tail -20
```

---

## समस्या: Aura Hangs in DEV MODE

** XINlineCODE0X के साथ, आभा पहले ट्रिगर और स्टॉप के बाद लटकाती है
जवाब देना।

** एकाधिक धागे से उच्च लॉग वॉल्यूम लॉगिंग सिस्टम को ओवरलोड करता है।

**फिक्स:* `config/filters/settings_local_log_filter.py` में एक लॉग फ़िल्टर जोड़ें:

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

फ़ाइल को सेव करें - Aura स्वचालित रूप से फिल्टर को रीलोड करता है। आवश्यकता नहीं है।

---

## समस्या: Plugins.zip अंतहीन / उच्च CPU

** Symptom:* 100% सीपीयू, पूर्ण गति पर प्रशंसकों, XINlineCODE0X बिना रोके बढ़ता है।

** सुरक्षित पैकर एक अनंत लूप में फ़ाइलों को फिर से पैक कर रहा है।

**फिक्स:* सुनिश्चित करें कि XINlineCODE1X और `.zip` फ़ाइलों को टाइमस्टैम्प स्कैन से बाहर रखा गया है।
`scripts/py/func/secure_packer_lib.py` की जाँच करें:

```python
if file.startswith('.') or file.endswith('.pyc') or file.endswith('.blob') or file.endswith('.zip'):
    continue
```

यदि यह रेखा गायब है, तो इसे जोड़ें।

---

## समस्या: नियम फ़िरिंग नहीं

** आप एक ट्रिगर वाक्यांश निर्धारित करते हैं लेकिन नियम कुछ नहीं करता है।

** चेकलिस्ट:*

1. क्या नियम सही फ़ाइल में है? (`FUZZY_MAP_pre.py` = LanguageTool से पहले)
   `FUZZY_MAP.py` = बाद)
2. क्या मानचित्र फ़ाइल बचाया गया है? Aura reloads on सहेजें — के लिए लॉग चेक
   `Successfully reloaded`.
3. क्या पैटर्न वास्तव में ट्रांसक्रिप्ट्स क्या है? लॉग इन करें
   कच्चे प्रतिलेखन:
   ```bash
   grep "Yielding chunk" log/aura_engine.log | tail -5
   ```
4. क्या `only_in_windows` सेट है और गलत विंडो सक्रिय है?
5. क्या पहले सामान्य नियम से मेल खाता है? नियम शीर्ष से नीचे संसाधित होते हैं -
   सामान्य लोगों से पहले विशिष्ट नियम रखे।

---

##Bug Reports के लिए लॉग एकत्रित करना

जब किसी मुद्दे को रिपोर्ट करते हैं, तो कृपया शामिल करें:

```bash
# Last 100 lines of main log:
tail -100 log/aura_engine.log

# Crash output:
cat /tmp/aura_stderr.log

# System info:
uname -a
python3 --version
```

पोस्ट करने के लिए: [GitHub Issues](https://github.com/sl5net/SL5-aura-service/issues)
