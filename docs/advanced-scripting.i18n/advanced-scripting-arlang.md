> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

ﻥﻮﺜﻳﺎﺑ ﺹﻮﺼﻧ ﺬﻴﻔﻨﺗ :ﺔﻣﺪﻘﺘﻤﻟﺍ ﺓﺪﻋﺎﻘﻟﺍ ﺕﺍءﺍﺮﺟﺇ #

.ﻡﻼ﻿ﻜﻟﺍ ﻰﻠﻋ ﻑﺮﻌﺘﻟﺍ ﻞﻤﻋ ﺮﻴﺳ ﻦﻤﺿ ﺓًﺮﺷﺎﺒﻣ ﺪﻘﻌﻣ ﻖﻄﻨﻣ ﺬﻴﻔﻨﺗﻭ ،ﺔﻴﺟﺭﺎﺨﻟﺍ

`on_match_exec` :ﻲﺳﺎﺳﻷ﻿ﺍ ﻡﻮﻬﻔﻤﻟﺍ ##

.ﺓﺪﻋﺎﻘﻟﺍ ﺕﺍﺭﺎﻴﺧ ﺱﻮﻣﺎﻗ ﻰﻟﺇ `on_match_exec` ﺡﺎﺘﻔﻣ ﺔﻓﺎﺿﺇ ﻖﻳﺮﻃ ﻦﻋ ﻚﻟﺫ 

             :ﺓﺍﺭﺎﺒﻤﻟﺍ ﻝﻮﺣ ﺕﺎﻣﻮﻠﻌﻣ ﻲﻘﻠﺗ ﻲﻫ ﺔﻣﺪﺨﻠﻟ ﺔﻴﺳﺎﺳﻷ﻿ﺍ ﺔﻤﻬﻤﻟﺍ

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

.ﺪﻳﺪﺟ ﺺﻨﻛ ﺎﻬﻣﺍﺪﺨﺘﺳﺍ ﻢﺘﻴﺳ ﻲﺘﻟﺍ ﺔﻴﺋﺎﻬﻨﻟﺍ ﺔﻠﺴﻠﺴﻟﺍ ﻉﺎﺟﺭﺈﺑ ﻢﻗﻭ ،ﺎﻣ ءﺍ


ﺓﺪﻋﺎﻘﻟﺍ ﻞﻜﻴﻫ ###

       :ﻲﻠﻳ ﺎﻤﻛ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ ءﺍﺮﺟﺇ ﻰﻠﻋ ﻱﻮﺘﺤﺗ ﻲﺘﻟﺍ ﺓﺪﻋﺎﻘﻟﺍ ﻭﺪﺒﺗ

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
                                          ** :ﺔﻴﺴﻴﺋﺮﻟﺍ ﻁﺎﻘﻨﻟﺍ **
-                        .**ﺔﻤﺋﺎﻗ** `on_match_exec` ﺔﻤﻴﻗ ﻥﻮﻜﺗ ﻥﺃ ﺐﺠﻳ
- .ﺭﺎﺴﻤﻟﺍ ﺪﻳﺪﺤﺘﻟ ﺎﻬﺑ ﻰﺻﻮﻤﻟﺍ ﺔﻘﻳﺮﻄﻟﺍ ﻲﻫ `CONFIG_DIR / 'script_name.py'` ﻥﺈﻓ ﺐﺒﺴﻟﺍ ﺍﺬﻬ

---

ﺬﻴﻔﻨﺘﻠﻟ ﻞﺑﺎﻗ ﻲﺼﻧ ﺞﻣﺎﻧﺮﺑ ءﺎﺸﻧﺇ ##

:ﻦﻴﺘﻄﻴﺴﺑ ﻦﻴﺗﺪﻋﺎﻗ ﻊﺒﺘﻳ ﻥﺃ ﺐﺠﻳ ،ﻚﺑ ﺹﺎﺨﻟﺍ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ ﻡﺎﻈﻨﻟﺍ ﻡﺪﺨ
1.    .(`my_script.py` ،ﻝﺎﺜﻤﻟﺍ ﻞﻴﺒﺳ ﻰﻠﻋ) ﺎﺤًﻟﺎﺻ Python ﻒﻠﻣ ﻥﻮﻜﻳ ﻥﺃ ﺐﺠﻳ
2.                         .`execute(match_data)` ﻢﺳﺎﺑ ﺔﻟﺍﺩ ﻰﻠﻋ ﻱﻮﺘﺤﻳ ﻥﺃ ﺐﺠﻳ

`execute(match_data)` ﺔﻟﺍﺪﻟﺍ ###

.ﺓﺪﻋﺎﻘﻟﺍ ﻖﺑﺎﻄﺘﺗ ﺎﻣﺪﻨﻋ ﺔﻔﻴﻇﻮﻟﺍ ﻩﺬﻫ ءﺎﻋﺪﺘﺳﺎﺑ ﺎﻴًﺋﺎﻘﻠﺗ ﻡﺎﻈﻨﻟﺍ ﻡﻮﻘﻴﺳ 

- **`match_data` (dict):** ﺔﻘﺑﺎﻄﻤﻟﺎﺑ ﺔﻘﻠﻌﺘﻤﻟﺍ ﺕﺎﻗﺎﻴﺴﻟﺍ ﺔﻓﺎﻛ ﻰﻠﻋ ﻱ
- .ﺪﻳﺪﺠﻟﺍ ﺞﻟﺎﻌﻤﻟﺍ ﺺﻨﻟﺍ ﺔﻠﺴﻠﺴﻟﺍ ﻩﺬﻫ ﺢﺒﺼﺘﺳ .ﺔﻠﺴﻠﺳ ﻊﺟﺮﺗ ﻥﺃ **ﺐﺠﻳ** ﺔﻟ

`match_data` ﺱﻮﻣﺎﻗ ###

:ﺔﻴﻟﺎﺘﻟﺍ ﺢﻴﺗﺎﻔﻤﻟﺍ ﻰﻠﻋ ﻱﻮﺘﺤﻳﻭ .ﻚﺑ ﺹﺎﺨﻟﺍ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍﻭ ﻲﺴﻴﺋﺮﻟﺍ ﻖ

*   `'original_text'` (str): ﺔﻴﻟﺎﺤﻟﺍ ﺓﺪﻋﺎﻘﻟﺍ ﻦﻣ ﻝﺍﺪﺒﺘﺳﺍ ﻱﺃ ﻖﻴﺒﻄﺗ *ﻞﺒﻗ* ﺔ
*   `'text_after_replacement'` (str): ﻚﺑ ﺹﺎﺨﻟﺍ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ ءﺎﻋﺪﺘﺳﺍ ﻢﺗ *ﻞﺒﻗ* ﻦﻜ
*   `'regex_match_obj'` (re.Match): ﺔﻘﺑﺎﻄﻣ ﻦﺋﺎﻛ regex ـﻟ ﻲﻤﺳﺮﻟﺍ Python. ﻡﺍ
*   `'rule_options'` (dict): ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ ﻞﻴﻐﺸﺗ ﻰﻟﺇ ﺕﺩﺃ ﻲﺘﻟﺍ ﺓﺪﻋﺎﻘﻠﻟ

---

ﺔﻠﺜﻣﺃ ##

(ﺔﻴﻜﻴﻣﺎﻨﻳﺪﻟﺍ ﺔﺑﺎﺠﺘﺳﻻ﻿ﺍ) ﻲﻟﺎﺤﻟﺍ ﺖﻗﻮﻟﺍ ﻰﻠﻋ ﻝﻮﺼﺤﻟﺍ :1 ﻝﺎﺜﻣ ###

     .ﻡﻮﻴﻟﺍ ﻦﻣ ﺖﻗﻮﻟﺍ ﻰﻠﻋ ءًﺎﻨﺑ ﺔﺼﺼﺨﻣ ﺔﻴﺤﺗ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ ﺍﺬﻫ ﺽﺮﻌﻳ

                                **:(ﺔﻄﻳﺮﺨﻟﺍ ﻒﻠﻣ ﻲﻓ) ﺓﺪﻋﺎﻘﻟﺍ .1**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

                          **:(`get_current_time.py`) ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ .2**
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
                                                 ** :ﻡﺍﺪﺨﺘﺳﻻ﻿ﺍ **
>                                        "ﺖﻗﻮﻟﺍ ﻮﻫ ﺎﻣ" **:ﻝﺎﺧﺩﻹ﻿ﺍ**
>                     ".14:30 ﻥﻵ﻿ﺍ ﺔﻋﺎﺴﻟﺍ !ﺮﻴﺨﻟﺍ ءﺎﺴﻣ" **:ﺔﺠﻴﺘﻨﻟﺍ**

(ﻁﺎﻘﺘﻟﻻ﻿ﺍ ﺕﺎﻋﻮﻤﺠﻣ ﻡﺍﺪﺨﺘﺳﺎﺑ) ﺔﻄﻴﺴﺑ ﺔﺒﺳﺎﺣ :2 ﻝﺎﺜﻤﻟﺍ ###

.ﺔﻴﺑﺎﺴﺣ ﺔﻴﻠﻤﻋ ءﺍﺮﺟﻹ﻿ ﻱﺩﺎﻌﻟﺍ ﺮﻴﺒﻌﺘﻟﺍ ﻦﻣ ﻁﺎﻘﺘﻟﻻ﻿ﺍ ﺕﺎﻋﻮﻤﺠﻣ ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧ

                                **:(ﺔﻄﻳﺮﺨﻟﺍ ﻒﻠﻣ ﻲﻓ) ﺓﺪﻋﺎﻘﻟﺍ .1**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

                          **:(`calculator.py`) ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ .2**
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
                                                 ** :ﻡﺍﺪﺨﺘﺳﻻ﻿ﺍ **
>                                    "10 ﺪﺋﺍﺯ 55 ﺐﺴﺣﺍ" **:ﻝﺎﺧﺩﻹ﻿ﺍ**
>                                     ".65 ﻲﻫ ﺔﺠﻴﺘﻨﻟﺍ" **:ﺝﺍﺮﺧﻹ﻿ﺍ**

(ﻒﻠﻤﻟﺍ ﺝﺍﺮﺧﺇ/ﻝﺎﺧﺩﺇ) ﺓﺮﻤﺘﺴﻤﻟﺍ ﻕﻮﺴﺘﻟﺍ ﺔﻤﺋﺎﻗ :3 ﻝﺎﺜﻤﻟﺍ ###

.ﻒﻠﻣ ﻰﻟﺇ ﺔﺑﺎﺘﻜﻟﺍ ﻖﻳﺮﻃ ﻦﻋ ﺕﺎﻧﺎﻴﺒﻟﺎﺑ ﻅﺎﻔﺘﺣﻻ﻿ﺍ ﻪﻨﻜﻤﻳ ﻒﻴﻛﻭ ،ﻡﺪﺨﺘﺴﻤﻠﻟ 

                                **:(ﺔﻄﻳﺮﺨﻟﺍ ﻒﻠﻣ ﻲﻓ) ﺪﻋﺍﻮﻘﻟﺍ .1**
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

                          **:(`shopping_list.py`) ﻲﺼﻨﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ .2**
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
                                                 ** :ﻡﺍﺪﺨﺘﺳﻻ﻿ﺍ **
>                      "ﻕﻮﺴﺘﻟﺍ ﺔﻤﺋﺎﻗ ﻰﻟﺇ ﺐﻴﻠﺤﻟﺍ ﻒﺿﺃ" **:1 ﻝﺎﺧﺩﻹ﻿ﺍ**
>        ".ﻕﻮﺴﺘﻟﺍ ﺔﻤﺋﺎﻗ ﻰﻟﺇ "ﺐﻴﻠﺤﻟﺍ" ﺖﻔﺿﺃ ﺪﻘﻟ ،ﺎﻨًﺴﺣ" **:1 ﺝﺍﺮﺧﻹ﻿ﺍ**
>
>                               "ﻕﻮﺴﺘﻟﺍ ﺔﻤﺋﺎﻗ ﺭﺎﻬﻇﺇ" **:2 ﻝﺎﺧﺩﻹ﻿ﺍ**
>                        ".ﺐﻴﻠﺤﻟﺍ :ﻚﻳﺪﻟ ﺔﻤﺋﺎﻘﻟﺍ ﻲﻓ" **:2 ﺔﺠﻴﺘﻨﻟﺍ**

---

ﺕﺎﺳﺭﺎﻤﻤﻟﺍ ﻞﻀﻓﺃ ##

-   .(ﻂﻘﻓ ﺕﺎﺑﺎﺴﺤﻟﺎﺑ `calculator.py` ﻡﻮﻘﻳ ،ﻝﺎﺜﻤﻟﺍ ﻞﻴﺒﺳ ﻰﻠﻋ) ﺓﺪﺣﺍﻭ ﺔﻤﻬﻣ 
-   .`except` ﺔﻠﺘﻛ ﻦﻣ ﻡﺍﺪﺨﺘﺳﻻ﻿ﺍ ﺔﻠﻬﺳ ﺄﻄﺧ ﺔﻟﺎﺳﺭ ﻉﺎﺟﺭﺈﺑ ﻢﻗ .ﻪﻠﻤﻛﺄﺑ
-   .(`pip install <library-name>`) ﻚﺑ ﺔﺻﺎﺨﻟﺍ Python ﺔﺌﻴﺑ ﻲﻓ ﺎﻬﺘﻴﺒﺜﺗ ﻦﻣ ﺪﻛﺄﺘﻟﺍ ﻚﻴﻠﻋ
-   .ﺔﻗﻮﺛﻮﻣ ﺭﺩﺎﺼﻣ ﻦﻣ ﺔﻴﺼﻨﻟﺍ ﺞﻣﺍﺮﺒﻟﺍ ﻂﻘﻓ ﻡﺪﺨﺘﺳﺍ .Python ـﻟ ﺔﻴﺠﻣﺮﺑ ﺕﺎﻤ
-   .`random_reminder_loop` ﻲﻓﺎﺿﻹ﻿ﺍ ﻥﻮﻜﻤﻟﺍﻭ `shopping_list.py` ﻝﺎﺜﻣ ﻲﻓ ﺢﺿﻮﻣ ﻮﻫ ﺎﻤ

## مثال قابل لإعادة الاستخدام: الترحيبات المستندة إلى الوقت (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` هو مكون إضافي لـ `on_match_exec` لا يتحدث اللغة، ويعمل على حل العنصر النائب للترحيب في `match_data['text_after_replacement']` باستخدام الساعة الحالية (`0–23`). إذا كان العنصر النائب غائبًا، فإنه يُرجع الترحيب المحدد مباشرةً.

-   **`cache`:** قم بتعيين `'cache': False` بحيث تتم إعادة تقييم التحيات الديناميكية في كل مباراة (راجع `docs/Feature_Spotlight/Result_Caching.md`).
-   **`greeting_placeholder`:** سلسلة اختيارية، القيمة الافتراضية هي `"{greeting}"`. يستخدم `str.replace`، لذا فإن الأقواس الحرفية في أي مكان آخر في القالب تكون آمنة. داخل سلاسل Python `f`، يمكنك الهروب منها كـ `{{greeting}}`.
-   **`greeting_slots`:** مجموعة/قائمة اختيارية لإدخالات `(start_hour, end_hour, candidates)`. يتم دعم التفاف منتصف الليل (على سبيل المثال، `(22, 5, ...)`). قد يكون `candidates` عبارة عن سلسلة واحدة أو سلسلة من المتغيرات (يتم اختيارها عشوائيًا).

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



