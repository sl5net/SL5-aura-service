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

可用的用户配置选项 :

*   QQINLINECODE0 (整数):图案编译时使用的Regex旗.
    *例: * `{'command_flags': re.IGNORECASE}`  .
*   QQINLINECODE2X** (boole):当`True`时,替换文本被作为纯字符串文字处理并被Python的`re.sub`反斜分解所绕过. 多行提示或有未脱逃回击的字符串(`\`)的关键.
    *例:* `{'raw_replacement': True}`  .
*   QQINLINECODE7 (boole): 切换 AURA 结果缓存 。 设定为 `False`,用于生成动态输出(例如当前时间,随机笑话)的规则,以确保在每个匹配上都得到新鲜评价.
    *例: * `{'cache': False}`  .
*   **`skip_list`**(字符串列表): 指定此规则匹配时跳过处理后管道模块。
    *例: * `{'skip_list': ['LanguageTool']}` (skips语法检查)
*   — INLINECODE12 — —( 正则字符串列表): 限制规则仅在活动窗口标题与指定模式之一相匹配时触发。
    *例: * `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`  .
*   (原始内容存档于2017-09-29) (英语). INLINECODE 14 X** (regex strings): 防止规则在活动窗口标题符合指定模式之一时触发。
    *例: * `{'exclude_windows': [r'Terminal', r'Claude']}`  .
*   `window_ignore_case`**(布尔语:`only_in_windows` / `exclude_windows`) :控制窗口匹配是评价不敏感案例(`True`),还是评价不敏感案例(`False`). 如果省略,倒回`config/settings.py`中的全球设置`LOWERCASE_WINDOW_TITLES`.
    *实例:* `{'window_ignore_case': False}`
*   QQINLINECODE24X** (路径/字符串对象列表):当此规则相匹配时应当执行的脚本/插件路径(被call-all和倒置规则大量使用).
    *例: * `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`  .

*   XQINLINECODE26X(可选字符串,默认为`"{greeting}"`):被`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py`所取代的占位符. 设定为 `'cache': False` ,所以欢迎会动态更新. 详见`docs/advanced-scripting.md`.
*   `greeting_slots`(可选的tuple/列表 `(start_hour, end_hour, candidates)`):小时范围(0–23,支持午夜环绕,如`(22, 5, ...)`). `candidates`可以是单字符串或随机选择的序列.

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

