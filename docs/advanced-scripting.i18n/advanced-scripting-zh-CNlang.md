> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# 高级规则操作：执行 Python 脚本

本文档介绍如何通过执行自定义 Python 脚本来扩展简单文本替换规则的功能。这一强大的功能允许您创建动态响应、与文件交互、调用外部 API 以及直接在语音识别工作流程中实现复杂的逻辑。

## 核心概念：`on_match_exec`

您现在可以告诉规则在其模式匹配时执行一个或多个 Python 脚本，而不仅仅是替换文本。这是通过将 `on_match_exec` 键添加到规则的选项字典中来完成的。

该服务的主要工作是接收有关比赛的信息：

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

然后，执行一个操作，并返回将用作新文本的最终字符串。


### 规则结构

带有脚本操作的规则如下所示：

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
**要点：**
- `on_match_exec` 值必须是 **列表**。
- 脚本与映射文件位于同一目录中，这就是为什么建议使用 `CONFIG_DIR / 'script_name.py'` 来定义路径。

---

## 创建可执行脚本

为了让系统使用您的脚本，它必须遵循两个简单的规则：
1.  它必须是有效的 Python 文件（例如 `my_script.py`）。
2.  它必须包含名为 `execute(match_data)` 的函数。

### `execute(match_data)` 函数

这是所有可执行脚本的标准入口点。当规则匹配时系统会自动调用该函数。

- **`match_data` (dict):** 包含有关匹配的所有上下文的字典。
- **返回值（str）：**函数**必须**返回一个字符串。该字符串将成为新的处理后的文本。

### `match_data` 字典

该字典是主应用程序和脚本之间的桥梁。它包含以下键：

*   `'original_text'` (str)：应用当前规则*之前*的全文字符串。
*   `'text_after_replacement'` (str)：应用规则的基本替换字符串“之后”、但调用脚本“之前”的文本。 （如果替换为“`, this will be the same as `original_text”）。
*   `'regex_match_obj'` (re.Match)：官方 Python 正则表达式匹配对象。这对于访问**捕获组**来说非常强大。您可以使用`match_obj.group(1)`、`match_obj.group(2)`等。
*   `'rule_options'` (dict)：触发脚本的规则的完整选项字典。

---

□ 实例

例1:获得当前时间(动态响应)

这部剧本根据时分返回个性化的问候.

**1. 规则(您的地图文件中):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. 文稿(`get_current_time.py`):**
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
** 用户:**
> **输入:**"几点了"
> **产出:** "下午好! 现为"2.30".

示例2:简单的计算器(使用捕获组)

此脚本使用 regex 的抓取组来进行计算.

**1. 规则(您的地图文件中):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. 文稿(`calculator.py`):**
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
** 用户:**
> ** 输入:** “计算55+10”
> **输出:**"结果为65".

例3:长期购物清单(文件一/O)

这个例子说明了一个脚本如何通过检查用户的原始文本来处理多个命令(添加,显示),以及它如何通过写入文件来持续数据.

**1. 规则(在您的地图文件中):**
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

**2. 文稿(`shopping_list.py`):**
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
** 用户:**
> **输入1:**"将牛奶加入购物名单".
> 买单上加了"牛奶"
>
> **输入2:**"展示购物名单".
> **输出2:**"在名单上你有:牛奶".

---

□ 最佳做法

-   ** 每个脚本一份工作:** 将脚本集中在单一的任务上(例如:`calculator.py`只计算).
-   ** 错误处理:** 总是将您的脚本逻辑包在一个 `try...except` 块来防止它崩溃整个应用程序. 从 `except` 块返回一个方便用户的错误消息.
-   ** 外部图书馆:** 您可以使用外部库(如`requests`或`wikipedia-api`),但您必须确保它们安装在您的Python环境(`pip install <library-name>`)中.
-   ** 警卫:** 注意此特性可以执行任何 Python 代码. 只使用来自可信来源的脚本 。
-   **Module生命周期和状态持久性:**在`on_match_exec`中注册的脚本通过`spec.loader.exec_module`(`load_module_from_path`)加载,因此模块级变量无法可靠地在触发器之间持续. 如`shopping_list.py`实例和`random_reminder_loop`插件所示,磁盘上的持久性状态(例如通过`Path(__file__).resolve().parent / "state.json"`中的JSON).

## 可重用示例：基于时间的问候语 (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` 是一个与语言无关的 `on_match_exec` 插件，它使用当前小时 (`0–23`) 解析 `match_data['text_after_replacement']` 中的问候语占位符。如果占位符不存在，则直接返回选定的问候语。

-   **`cache`：** 设置 `'cache': False`，以便在每场比赛中重新评估动态问候语（请参阅 `docs/Feature_Spotlight/Result_Caching.md`）。
-   **`greeting_placeholder`:** 可选字符串，默认为 `"{greeting}"`。使用 `str.replace`，因此模板中其他地方的文字大括号是安全的。在 Python `f`-strings 中，将其转义为 `{{greeting}}`。
-   **`greeting_slots`：** `(start_hour, end_hour, candidates)` 条目的可选元组/列表。支持午夜环绕（例如 `(22, 5, ...)`）。 `candidates` 可以是单个字符串或变体序列（随机选择）。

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



