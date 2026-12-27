> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# 窗口触发排除

两个模块级属性允许插件声明自己的规则文件
纯粹从窗口焦点启动的排除——无声音
命令必须先开火 这填补了规则触发的空白
`exclude_rules` 选项有: `exclude_rules` 仅在其
携带规则已实际匹配( 例如“ 启动游戏 ” 语音)
因此切换到已经运行的窗口(Alt-Tab,
鼠标点击)从不武装.

典型使用大小写: 读取私人数据的静态插件
(电话、邮政编码、地址)
特定窗口——一个有公开游戏聊天的游戏——有
焦点,无论该窗口是如何到达的。

□两个属性

QQ 属性 QQ 目标 QQ 语法 QQ
|---|---|---|
`ALWAYS_EXCLUDE_WHILE_WINDOW` 只声明插件本身 QQ 窗口标题 regexs列表 QQ
`WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` 任何插件,通过 glob/regex + `!`-negation → `exclude_rules`-语法字符串列表 →

两者均可在同一文件中宣布;两者都是独立的,而且都是
不互动。

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

最简单的形式。 声明插件仅排除自身,而
窗口标题与给定的正则ex相匹配 :

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

当插件本身的规则不应该在特定情况下开火时使用此功能
窗口上下文,不需要其他任何影响。

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

一般形式。 每个条目使用的字符串语法与
`exclude_rules`规则选项(参见`FuzzyMapRuleGuide.md`):一个可选选项
`!` 否定,一个可选的 `re:` 前缀,一个 glob 或 regex 目标
模式,以及 `@while_window:<regex>` 范围后缀。 只有条目
与范围 `while_window`在这里被授予荣誉——其他范围后缀
(`@once`,`@timeout:…`,.) 默默被忽略,因为没有.
规则执行以锁定它们。

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

这不包括**每个**插件,而一个名为"公元0"的窗口。
被聚焦,但`game/0ad`本身(已忽略例外)除外——即:
完全一个插件的允许列表,表示为 " 排除一切,
然后,重新打开一个。"

QQ 一个声明足够整个插件树

目标模式与每个规则文件的等级匹配
密钥(它的 `plugins/` 下的文件夹路径),所以一个通配符类似
`game/0ad*`已经覆盖了子树上的所有规则文件. 这个
声明只需要出现在插件的 ** 1 ** 文件(用于
例其 `start` 文件 ) — 无需在每页
规则文件。

□行为

- 检查了每通`process_text_in_background`电话(语音或
  终端输入相同),通过比较当前窗口标题
  对收集的所有申报。
- 立即激活: 由于窗口已被确认
  探测时间,没有发射间隔期(不同于
  规则触发的 `while_window` 排除, 获得短暂的优待
  涵盖发射命令与发射命令之间
  窗口。
- 窗口离开后,通过
  处理规则触发的 `while_window` 的平滑逻辑
  除外情形。

□ 验证它发射

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

如下一行确认激活:

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

□与`exclude_rules`的关系

`exclude_rules`(规则选项)和这两个属性共享
同一基本排除引擎(`ACTIVE_RULE_EXCLUSIONS`,
`while_window` 范围,在窗口更改上运行). 区别在于
只有 * 排除如何武装:通过规则射击,或窗口
专心 两者都可以为同一插件活动
时间没有冲突。
