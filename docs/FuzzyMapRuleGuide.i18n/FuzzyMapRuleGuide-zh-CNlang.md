> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../FuzzyMapRuleGuide.md).*

# FUZZY MAP 规则指南

□ 规则格式

```python
('replacement', r'regex_pattern', threshold, {'command_flags': re.IGNORECASE})
```

位置 名称 描述
|---|---|---|
                                                       规则后输出文本符合QQ
+++2 模式 ++ Regex 或模糊的字符串与 ++ 匹配
QQ 3 QQ 阈值 对于 regex 规则:忽略. 模糊规则:最低比分(0-100) QQ
QQ4 选项QQ可选词典(见下文"可选参考"). 使用 `0` 或省略默认的 QQ


基于文件的替换
如果 `replacement` 以 `FILE4REPLACEMENT_ALLOWED_PREFIXES` 配置的前缀开始
(默认: `-` 或 `.`),Aura将其作为文件名处理并查看其内容
插件的目录而不是使用字串 。 这有秘密。
API密钥)出自源代码.
详见[File_Based_Replacement.md](../Feature_Spotlight/Secure_Private_Maps/File_Based_Replacement.i18n/File_Based_Replacement-zh-CNlang.md).

初始替换
默认情况下(`False`),替换字符串由Python的`re.sub()`处理,后者支持使用`\1`或`\2`等regex回引用来插入被俘组(例如:`(r'\1', r'(\d)\s+(?=\d)', 95)`).
如果您的替换是一个多行字符串或包含未脱逃回击(如代码模板或路径),并且应当完全保存在原地,则启用选项词典中的 `'raw_replacement': True` :
```python
(System_Instructions, r'^(system instructions)$', 10, {'command_flags': re.IGNORECASE, 'raw_replacement': True})
```

### 可用的用户可配置选项：

*   **`command_flags`**（整数）：模式编译期间使用的正则表达式标志。
    *示例：* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`**（布尔值）：当 `True` 时，替换文本被视为纯字符串文字，并被 Python 的 `re.sub` 反斜杠解析绕过。对于多行提示或带有未转义反斜杠的字符串 (`\`) 至关重要。
    *示例：* `{'raw_replacement': True}`
*   **`cache`**（布尔值）：切换 AURA 结果缓存。对于生成动态输出（例如，当前时间、随机笑话）的规则，设置为 `False`，以确保在每场比赛中对它们进行最新评估。
    *示例：* `{'cache': False}`
*   **`skip_list`**（字符串列表）：指定此规则匹配时要跳过的后处理管道模块。
    *示例：* `{'skip_list': ['LanguageTool']}`（跳过语法检查）
*   **`only_in_windows`**（正则表达式字符串列表）：将规则限制为仅在活动窗口标题与指定模式之一匹配时触发。
    *示例：* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`**（正则表达式字符串列表）：如果活动窗口标题与指定模式之一匹配，则防止触发规则。
    *示例：* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`**（布尔值）：控制是否以不区分大小写 (`True`) 或区分大小写 (`False`) 的方式评估窗口匹配 (`only_in_windows` / `exclude_windows`)。如果省略，则回退到 `config/settings.py` 中的全局设置 `LOWERCASE_WINDOW_TITLES`。
    *示例：* `{'window_ignore_case': False}`
*   **`on_match_exec`**（路径/字符串对象列表）：此规则匹配时应执行的脚本/插件的路径（由捕获所有和后备规则大量使用）。
    *示例：* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`**（可选字符串，默认 `"{greeting}"`）：由 `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` 替换的占位符。设置 `'cache': False` 以便问候语动态更新。详细信息请参见`docs/advanced-scripting.md`。
*   **`greeting_slots`**（`(start_hour, end_hour, candidates)` 的可选元组/列表）：小时范围（0–23，支持午夜环绕，例如 `(22, 5, ...)`）。 `candidates` 可以是单个字符串，也可以是随机选择的序列。
*   **`exclude_rules`**（字符串/字典列表）：暂时禁用其他规则（由其插件文件夹路径标识），范围由条件（会话、超时、事件、基于窗口）决定。请参阅下面的“排除规则”。
    *示例：* `{'exclude_rules': [r'!game/0ad*@while_window:0\s+A\.?D']}`

## 排除规则（`exclude_rules`）

暂时禁用其他规则组（由其插件标识
文件夹路径），同时范围条件成立。这是关于禁用
*其他*规则，不限制该规则自己的窗口 - 请参阅
`only_in_windows` / `exclude_windows` 为此。

### 模式语法

|前缀/形式 |意义|
|---|---|
| （无）| Glob (`fnmatch`) 如果包含 `*`、`?` 或 `[`；否则完全匹配或路径前缀匹配 |
|新联Code4X |否定匹配：重新允许否则排除的键的异常 |
|新联Code5X |将其余部分视为 Python 正则表达式 (`re.search`)，而不是 glob |
| `plugins/` 段 |可选 — `game/0ad*` 和 `plugins/game/0ad*` 是等效的；领先的 `plugins/` 文件夹始终在内部被剥离 |


⚠️ **常见错误：** 写出完整的相对路径，包括
`plugins/` 与前导通配符一起使用，例如新线代码1X。
在 2026 年 12 月修复之前，这会默默地匹配零规则 — 没有错误，
没有警告 - 因为比较的关键光环从不包含
`plugins` 段。截至修复，两种形式是等效的：

```python
r'!game/0ad*@while_window:0\s+A\.?D'
r'!*plugins/game/0ad*@while_window:0\s+A\.?D'
```


### 范围后缀 (`@...`)

|范围 |字典键 |意义|
|---|---|---|
| `session`（默认）|新联Code1X |整个 Aura 会话期间均处于活跃状态 |
|新联Code2X |新联Code3X |应用一次，然后丢弃 |
|新联Code4X |新联Code5X | N 秒后过期 |
|新联Code6X |新联Code7X |到下一个匹配事件时过期 |
|新联Code8X |新联Code9X |一旦活动窗口标题与 `<regex>` 匹配即过期 |
|新联Code11X |新联Code12X |仅当窗口标题与 `<regex>` 匹配时才有效 |

`while_window` 排除获得较短的宽限期（当前为 60 秒）
在创造之后，所以它在 Aura 确认之前就存在
目标窗口实际上已获得焦点。确认后即删除
仅当您离开该窗口时。

＃＃＃ 例子

```python
{
    'exclude_rules': [
        r'!game/0ad*@while_window:0\s+A\.?D',
    ],
}
```

禁用 `game/0ad` 规则组，同时窗口标题为
“公元 0 年”处于专注状态，并在您离开时重新启用它。

⚠️ 范围正则表达式与**活动窗口标题**匹配；这
排除模式本身与**规则的基于文件夹的键**匹配 -
不要混淆两者。

□ 管道逻辑
- 处理规则**自上而下**

□ 管道逻辑

- 处理规则**自上而下**
- ** 所有** 匹配规则都适用(累计)
- (`^...$`)立即停止输油管
- 早先的规则优先于后来的规则

□ 常见模式

QQ 匹配单个单词( 字边界)
```python
('Python', r'\bpython\b', 0, {'command_flags': re.IGNORECASE})
```

匹配多个变体
```python
('OpenAI', r'\bopen\s*ai\b', 0, {'command_flags': re.IGNORECASE})
```

– Fullmatch-停止输油管
```python
('hello koan', r'^.*$', 0, {'command_flags': re.IGNORECASE})
```
这跟一切吻合 管道在这里停止。 早期的规则仍然优先。

匹配输入的开始
```python
('Note: ', r'^notiz\b', 0, {'command_flags': re.IGNORECASE})
```

匹配精确的短语
```python
('New York', r'\bnew york\b', 0, {'command_flags': re.IGNORECASE})
```

□ 文件位置

文件 阶段 描述
|---|---|---|
`FUZZY_MAP_pre.py` 语言前工具 拼写检查前应用
`FUZZY_MAP.py` 语言工具后 拼写检查后应用
`PUNCTUATION_MAP.py` 语言学前工具


□小费

- 将** 具体** 规则置于** 一般性** 规则之前
- 仅在您想要停止所有进一步处理时使用 `^...$` 完全匹配
- `FUZZY_MAP_pre.py` 拼写检查前的校正理想
- Aura 控制台上的`s your test input`试验规则
- 备份自动创建为 `.peter_backup`

□ 实例

```python
FUZZY_MAP_pre = [
    # Correct a common STT mistake
    ('Raspberry Pi', r'\braspberry\s*pie?\b', 0, {'command_flags': re.IGNORECASE}),

    # Expand abbreviation
    ('zum Beispiel', r'\bzb\b', 0, {'command_flags': re.IGNORECASE}),

    # Stop pipeline for testing
    # ('test koan', r'^.*$', 0, {'command_flags': re.IGNORECASE}),
]
```

□你的第一条规则——步入

1. 打开 `config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py`
2. 在 `FUZZY_MAP_pre = [...]` 中添加您的规则
3. 保存 — Aura 自动重新装入, 不需要重新启动
4. 写出你的触发语,看着它燃烧


□ 建议的文件结构

在** 长评论块之前,
```python
# config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py
import re  # noqa: F401
# too<-from
FUZZY_MAP_pre = [
    ('My Rule', r'my rule', 0, {'command_flags': re.IGNORECASE}),
]
# ============================================================
# Longer explanations, task descriptions, notes...
# can be as long as needed — they go AFTER the rules.
# ============================================================
```

为什么? Aura的Auto-Fix只扫描文件的第一个~1KB.
如果规则出现在长标题后, Auto-Fix 无法找到或修复它们 。
1号线的路径注释也被推荐——帮助人类快速识别文件.

