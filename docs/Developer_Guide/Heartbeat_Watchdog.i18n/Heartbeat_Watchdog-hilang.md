> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Heartbeat_Watchdog.md).*

# हार्टबीट वॉचडॉग & घटना स्नैपशॉट

##

पता लगाता है कि जब आउरा की मुख्य प्रक्रिया जवाब देना बंद कर देती है और बाद में विश्लेषण के लिए नैदानिक जानकारी को स्वचालित रूप से बचाती है।

## कैसे हार्टबीट वर्क्स

- XINlineCODE0X वर्तमान यूनिक्स टाइमस्टैम्प को `/tmp/sl5_aura/aura_engine.heartbeat` को हर 5 सेकंड में लिखते हैं (`scripts/py/func/main.py` में मुख्य लूप)
- स्टार्टअप रैपर `scripts/activate-venv_and_run-server.sh` ने यह तय करने के लिए भी इस फाइल को पढ़ा कि क्या एक पुनरारंभ की आवश्यकता है?

## वॉचडॉग स्क्रिप्ट

- `scripts/monitoring/heartbeat/watchdog_check.sh`
- हर मिनट क्रोन के माध्यम से चला जाता है
- दिल की धड़कन टाइमस्टैम्प के लिए वर्तमान समय की तुलना
- कहानी सीमा: 30 सेकंड (6x सामान्य लेखन अंतराल)
- स्टेट को `scripts/monitoring/state/heartbeat_status` (`ok` या `stale`) में ट्रैक किया जाता है ताकि केवल कहानी संक्रमण के लिए ठीक पर एक स्नैपशॉट को ट्रिगर किया जा सके, न कि हर कहानी चेक पर

## स्नैपशॉट सामग्री

कहानी के संक्रमण पर, `scripts/monitoring/snapshot/collect_snapshot.sh` ने `incidents/` को एक बार टैम्पेड फाइल लिखी:

- प्रक्रिया स्थिति (XINlineCODE2X)
- `log/aura_engine.log` की अंतिम 200 लाइनें
- मेमोरी (XINlineCODE4X) और डिस्क (`df -h`)
- `dmesg` पूंछ (सिस्टम विन्यास के आधार पर अनुमति त्रुटि के साथ असफल)
- `uptime`

## रोटेशन

`scripts/monitoring/snapshot/rotate_snapshots.sh` 10 सबसे हाल के स्नैपशॉट रखता है, पुराने लोगों को हटा देता है।

## Threshold को समायोजित करना

`scripts/monitoring/heartbeat/watchdog_check.sh` में `STALE_THRESHOLD_SECONDS` संपादित करें।

## ज्ञात सीमा

`dmesg` को कुछ प्रणालियों पर उच्च अनुमति की आवश्यकता हो सकती है। यदि हां, तो स्नैपशॉट का डेमेज सेक्शन कर्नेल लॉग आउटपुट के बजाय अनुमति त्रुटि दिखाता है।

##

XINlineCODE0X के पास एक कहानी दिल की धड़कन के लिए उपयोगकर्ता-facing कदम हैं।
