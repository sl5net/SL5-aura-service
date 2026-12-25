> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# Advanced Rule Actions: Executing Python Scripts

यह दस्तावेज़ बताता है कि कस्टम पाइथन स्क्रिप्ट को निष्पादित करके सरल टेक्स्ट प्रतिस्थापन नियमों की कार्यक्षमता को कैसे बढ़ाया जाए। यह शक्तिशाली विशेषता आपको गतिशील प्रतिक्रियाओं को बनाने की अनुमति देती है, फ़ाइलों के साथ बातचीत करती है, बाह्य एपीआई को बुलाती है, और सीधे अपने भाषण मान्यता कार्यप्रवाह के भीतर जटिल तर्क को लागू करती है।

`on_match_exec`

केवल पाठ को बदलने के बजाय, अब आप एक या अधिक पायथन स्क्रिप्ट को निष्पादित करने के लिए एक नियम बता सकते हैं जब इसका पैटर्न मैच होता है। यह नियम के विकल्प शब्दकोश में `on_match_exec` कुंजी जोड़कर किया जाता है।

सेवा का प्राथमिक काम मैच के बारे में जानकारी प्राप्त करना है:

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

और फिर, एक कार्रवाई करते हैं, और एक अंतिम स्ट्रिंग वापस लौटते हैं जिसका उपयोग नए पाठ के रूप में किया जाएगा।


##                                                                                        

एक स्क्रिप्ट कार्रवाई के साथ एक नियम इस तरह दिखता है:

```python
# In your map file (e.g., config/maps/.../de-DE/my_rules.py)
from pathlib import Path

# It's best practice to define the directory path once at the top
CONFIG_DIR = Path(__file__).parent

FUZZY_MAP_pre = [
    (
        '',  # The replacement string is often , as the script generates the final text.
        r'what time is it', # The regex pattern to match.
        95, # The confidence threshold.
        {
            'command_flags': re.IGNORECASE,
            # The new key: a list of script files to execute.
            'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
        }
    ),
]
```
**
- `on_match_exec` मान एक ** सूची* होना चाहिए।
- स्क्रिप्ट मैप फ़ाइल के समान निर्देशिका में स्थित हैं, यही कारण है कि `CONFIG_DIR / 'script_name.py'` पथ को परिभाषित करने का अनुशंसित तरीका है।

---

## एक Executable स्क्रिप्ट बनाना

सिस्टम के लिए अपनी स्क्रिप्ट का उपयोग करने के लिए, इसे दो सरल नियमों का पालन करना चाहिए:
1.  यह एक वैध पायथन फ़ाइल (जैसे `my_script.py`) होना चाहिए।
2.  इसमें `execute(match_data)` नामक एक फंक्शन होना चाहिए।

## `execute(match_data)` फंक्शन

यह सभी निष्पादन योग्य लिपियों के लिए मानक प्रविष्टि बिंदु है। जब नियम मैच होता है तो सिस्टम स्वचालित रूप से इस फ़ंक्शन को कॉल करेगा।

- ** `match_data` (dict):* एक शब्दकोश जिसमें मैच के बारे में सभी संदर्भ शामिल हैं।
- ** रिटर्न वैल्यू (str):*** फंक्शन **मर्ट*** एक स्ट्रिंग को वापस कर देता है। यह स्ट्रिंग नए संसाधित पाठ बन जाएगा।

`match_data` शब्दकोश

यह शब्दकोश मुख्य अनुप्रयोग और आपकी स्क्रिप्ट के बीच पुल है। इसमें निम्नलिखित कुंजी शामिल हैं:

*   XINlineCODE1X (str): पूर्ण पाठ स्ट्रिंग * पहले * वर्तमान नियम से कोई प्रतिस्थापन लागू किया गया था।
*   XINlineCODE2X (str): पाठ * के बाद* नियम की मूल प्रतिस्थापन स्ट्रिंग लागू की गई थी, लेकिन * पहले* आपकी स्क्रिप्ट को बुलाया गया था। (यदि प्रतिस्थापन `, this will be the same as `original text` है)।
*   `'regex_match_obj'` (re.Match): आधिकारिक पायथन regex मैच ऑब्जेक्ट। यह ** कैप्चर समूह* तक पहुंचने के लिए बेहद शक्तिशाली है। आप `match_obj.group(1)`, `match_obj.group(2)`, आदि का उपयोग कर सकते हैं।
*   XINlineCODE7X (dict): इस नियम के लिए पूर्ण विकल्प शब्दकोश जिसने स्क्रिप्ट को ट्रिगर किया।

---

## उदाहरण

## उदाहरण 1: वर्तमान समय (Dynamic उत्तर) प्राप्त करना

यह स्क्रिप्ट दिन के समय के आधार पर व्यक्तिगत बधाई देता है।

* 1। नियम (आपकी मानचित्र फ़ाइल में):*
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. स्क्रिप्ट (`get_current_time.py`):*
```python
from datetime import datetime
import random

def execute(match_data):
    """Returns a friendly, time-aware response."""
    now = datetime.now()
    hour = now.hour
    time_str = now.strftime('%H:%M')

    if hour < 12:
        greeting = "Good morning!"
    elif hour < 18:
        greeting = "Good afternoon!"
    else:
        greeting = "Good evening!"
    
    responses = [
        f"{greeting} It's currently {time_str}.",
        f"Right now, the time is {time_str}. Hope you're having a great day!",
    ]
    return random.choice(responses)
```
** उपयोग:*
> **इनपुट:*
> **आउटपुट:* यह वर्तमान में 14:30 है।

## उदाहरण 2: सरल कैलकुलेटर (Using capture Group)

यह स्क्रिप्ट एक गणना करने के लिए रेगेक्स से कैप्चर समूहों का उपयोग करती है।

* 1। नियम (आपकी मानचित्र फ़ाइल में):*
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. स्क्रिप्ट (`calculator.py`):*
```python
def execute(match_data):
    """Performs a simple calculation based on regex capture groups."""
    try:
        match_obj = match_data['regex_match_obj']
        
        num1 = int(match_obj.group(1))
        operator = match_obj.group(2).lower()
        num2 = int(match_obj.group(3))

        if operator == "plus":
            result = num1 + num2
        elif operator == "minus":
            result = num1 - num2
        else:
            return "I didn't understand that operator."
            
        return f"The result is {result}."
    except (ValueError, IndexError):
        return "I couldn't understand the numbers in your request."
```
** उपयोग:*
> **इनपुट:*
> ** आउटपुट:*

## Example 3: Persistent Shopping List (File I/O)

इस उदाहरण से पता चलता है कि कैसे एक स्क्रिप्ट उपयोगकर्ता के मूल पाठ का निरीक्षण करके एकाधिक कमांड (एडिंग, दिखा) को संभाल सकती है, और यह कैसे एक फ़ाइल पर लिखने के द्वारा डेटा जारी रख सकता है।

* 1। नियम (आपकी मानचित्र फ़ाइल में):*
```python
# Rule for adding items
('', r'add (.*) to the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),

# Rule for showing the list
('', r'show the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),
```

**2. स्क्रिप्ट (`shopping_list.py`):*
```python
from pathlib import Path

LIST_FILE = Path(__file__).parent / "shopping_list.txt"

def execute(match_data):
    """Manages a shopping list stored in a text file."""
    original_text = match_data['original_text'].lower()
    
    # --- Add Item Command ---
    if "add" in original_text:
        item = match_data['regex_match_obj'].group(1).strip()
        with open(LIST_FILE, "a", encoding="utf-8") as f:
            f.write(f"{item}\n")
        return f"Okay, I've added '{item}' to the shopping list."
    
    # --- Show List Command ---
    elif "show" in original_text:
        if not LIST_FILE.exists() or LIST_FILE.stat().st_size == 0:
            return "The shopping list is empty."
        with open(LIST_FILE, "r", encoding="utf-8") as f:
            items = f.read().strip().splitlines()
        
        item_str = ", ".join(items)
        return f"On the list you have: {item_str}."
        
    return "I'm not sure what to do with the shopping list."
```
** उपयोग:*
> **इनपुट 1:** "दूध को खरीदारी सूची में जोड़ें"
> **Output 1:* "Okay, मैंने 'milk' को खरीदारी सूची में जोड़ा है।
>
> **इनपुट 2:* "शॉपिंग सूची दिखाओ"
> ** आउटपुट 2: ** "आपके पास सूची में: दूध"।

---

## बेस्ट प्रैक्टिस

-   ** एक नौकरी प्रति स्क्रिप्ट:* स्क्रिप्ट को एक ही कार्य पर ध्यान केंद्रित रखें (जैसे `calculator.py` केवल गणना करता है)।
-   ** त्रुटि हैंडलिंग:* हमेशा एक `try...except` ब्लॉक में अपनी स्क्रिप्ट के तर्क को लपेटकर इसे पूरे एप्लिकेशन को दुर्घटनाग्रस्त करने से रोकने के लिए। XINlineCODE2X ब्लॉक से उपयोगकर्ता के अनुकूल त्रुटि संदेश वापस लौटें।
-   ** बाहरी पुस्तकालय आप बाहरी पुस्तकालयों (जैसे `requests` या `wikipedia-api`) का उपयोग कर सकते हैं, लेकिन आपको यह सुनिश्चित करना होगा कि वे आपके पायथन पर्यावरण (`pip install <library-name>`) में स्थापित हों।
-   **सुरक्षा:* ध्यान रखें कि यह सुविधा किसी भी पायथन कोड को निष्पादित कर सकती है। केवल विश्वसनीय स्रोतों से स्क्रिप्ट का उपयोग करें।
-   ** मॉड्यूल लाइफसाइकिल और स्टेट पर्सिस्टेंस:* `on_match_exec` में पंजीकृत स्क्रिप्ट्स को `spec.loader.exec_module` (`load_module_from_path`) के माध्यम से लोड किया जाता है, इसलिए मॉड्यूल-स्तरीय वेरिएबल तेजी से चालू नहीं होते हैं। डिस्क पर विशेषज्ञ राज्य (उदाहरण के लिए `Path(__file__).resolve().parent / "state.json"` में JSON के माध्यम से), जैसा कि `shopping_list.py` उदाहरण और `random_reminder_loop` प्लगइन में दिखाया गया है।

## पुन: प्रयोज्य उदाहरण: समय-आधारित अभिवादन (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` एक भाषा-अज्ञेयवादी `on_match_exec` प्लगइन है जो वर्तमान घंटे (`0–23`) का उपयोग करके `match_data['text_after_replacement']` में ग्रीटिंग प्लेसहोल्डर को हल करता है। यदि प्लेसहोल्डर अनुपस्थित है, तो यह सीधे चयनित अभिवादन लौटाता है।

-   **`cache`:** `'cache': False` सेट करें ताकि प्रत्येक मैच पर गतिशील शुभकामनाओं का पुनर्मूल्यांकन किया जा सके (`docs/Feature_Spotlight/Result_Caching.md` देखें)।
-   **`greeting_placeholder`:** वैकल्पिक स्ट्रिंग, डिफ़ॉल्ट `"{greeting}"` है। `str.replace` का उपयोग करता है, इसलिए टेम्पलेट में अन्यत्र शाब्दिक ब्रेसिज़ सुरक्षित हैं। पायथन `f`-स्ट्रिंग्स के अंदर, इसे `{{greeting}}` के रूप में छोड़ें।
-   **`greeting_slots`:** `(start_hour, end_hour, candidates)` प्रविष्टियों की वैकल्पिक टपल/सूची। मिडनाइट रैप-अराउंड (उदाहरण के लिए, `(22, 5, ...)`) समर्थित है। `candidates` एक एकल स्ट्रिंग या वेरिएंट का अनुक्रम हो सकता है (यादृच्छिक रूप से चुना गया)।

```python
# ---
(r"""
{greeting},
Best regards
""",
r'^(dynamic greeting|email greeting)$',
85, {
    'command_flags': re.IGNORECASE,
    'cache': False,
    'on_match_exec': [
        SL5NET_AURA_PROJECT_ROOT
        / 'config' / 'maps' / 'plugins' / 'standard_actions'
        / 'time_and_greetings' / 'time_greeting.py',
    ],
    'greeting_slots': (
        (5, 11, ('Good morning',)),
        (11, 18, ('Hello',)),
        (18, 22, ('Good evening',)),
        (22, 5, ('Good night',)),
    ),
}),
```



