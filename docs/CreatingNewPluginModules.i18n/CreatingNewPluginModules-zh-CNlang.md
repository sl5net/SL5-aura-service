> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

## 创建新的插件模块 ( docs/CreatingNewPluginModules.md )

我们的框架使用一个强大的自动发现系统来加载规则模块。这使得添加新的命令集变得简单而整洁，无需手动注册每一个新组件。本指南解释了如何创建、组织和管理您自己的自定义模块。

### 核心概念：基于文件夹的模块

模块只是 `config/maps/` 目录中的一个文件夹。系统会自动扫描此目录，并将每个子文件夹视为可加载的模块。

模块创建步骤指南

> 快速提示( `Ctrl+N` 在交互式规则搜索中):** 在 Linux 上,您可以在 `run_rule.sh` / `search_rules.sh` 中按下 `Ctrl+N`,从 `config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py` (包括 `__init__.py` 文件, `_common_meta` 和 `# EXAMPLE:`) 下的当前提示中自动生成一个窗口范围蓝图规则,并在您的编辑器中直接打开. 见[Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-zh-CNlang.md).

遵循这些步骤来创建新的模块,例如为特定游戏持有宏.

**1. 导航到地图目录 *
   所有规则模块都位于项目的`config/maps/`文件夹中.

创建您的模块文件夹 * *
   创建新文件夹 。 名称应该是描述性的,使用下划线而不是空格(如`my_game_macros`,`custom_home_automation`).

添加语言子文件夹( 关键步骤) **
   在您的新模块文件夹中, 您必须为您想要支持的每种语言创建子文件夹 。

   *   ** 《南明公约》:** 这些子文件夹的名称 ** 必须是有效的语言- 本地代码 ** 。 系统使用这些名称来加载活动语言的正确规则.
   *   ** 更正实例:** `de-DE`, `en-US`, `en-GB`, `pt-BR`
   *   ** 警告:** 如果使用`german`或`english_rules`等非标准名称,系统要么忽略了文件夹,要么将其作为单独的非语言特定模块处理.

添加您的规则文件 * *
   将您的规则文件( 如 `FUZZY_MAP_pre.py`) 放在相应的语言子文件夹中 。 最容易开始的方法是复制现有语言模块文件夹的内容,作为模板使用.

### 示例目录结构

```
config/
└── maps/
    ├── standard_actions/      # An existing module
    │   ├── de-DE/
    │   └── en-US/
    │
    └── my_game_macros/        # <-- Your new custom module
        └── de-DE/             # <-- Language-specific rules
            └── FUZZY_MAP_pre.py

        ├── __init__.py        # <-- Important: This Empty File must be in every Folders!!
            
```

### 配置中的模块管理

该系统设计为需要最少的配置。

#### 启用模块（默认）

模块默认**已启用**。只要在 `config/maps/` 中存在模块文件夹，系统就会找到它并加载其规则。**您无需在设置文件中添加条目即可启用新模块。**

#### 禁用模块

要禁用一个模块，您必须在设置文件中的 `PLUGINS_ENABLED` 字典中为其添加一个条目，并将其值设置为 `False`。

(可选) 对于真/假，你也可以使用 1/0。然而，这不常见，并且可能降低可读性。

**示例 (`config/settings.py`):**
```python
# A dictionary to explicitly control the state of modules.
# The key is the path to the module relative to 'config/maps/'.
PLUGINS_ENABLED = {
    "empty_all": False,

    # This module is explicitly enabled.
    "git": True,

    # This module is also enabled. Second Parameter is per default True. Not False means True.
    # "wannweil": False,

    # This module is explicitly disabled.
    "game": False,

    # This module is disabled by other rule
    "game/game-dealers_choice": True,

    # This module is disabled by other rule
    "game/0ad": True,
}


```
重要设计说明

*   ** 过失行为: 无条目等同 XINLINECODE0* *
    如果`PLUGINS_ENABLED`字典中未列出一个模块,则默认被视为**活性**. 此设计保持配置文件的清洁, 因为您只需要列出例外 。

*   启用简表 * *
    您的配置系统也理解, 列出一个没有值的模块密钥意味着它被启用 。 例如,在词典中加入`"wannweil"`与加入`"wannweil": True`是相同的. 这为启用模块提供了方便的简称.
    
    (可选) True/False,也可以使用1/0. 然而,这种情况并不常见,而且会降低可读性。

*   ** 残疾父母单元:** 意图是使母模块失效          
    自动禁用其所有的儿童模块和语言子文件夹。 例如,设置`"standard_actions": False`应防止`de-DE`和`en-US`同时装入. (27.10.'25 Mon).
    
*   ** 目标 *
    目标是进一步加强这一系统。 例如,提供一种方法,使儿童模块设置得到尊重,即使父母残疾,或者引入更复杂的继承规则。 (27.10.'25 Mon) (日语).


    
    
    
t1-的确更方便用户,更方便在本文档部分直接通过语音指令突出控制[1].

t2,我们以对密钥或语音控制指令的清晰描述来扩展草案(如"Aura, 打开/关闭学习模式")并简要解释`toggle_learning.py`如何将关机和收入动物自动化[2].


启用学习模式(未匹配的培训)

为了允许您的自定义模块在“学习模式”活动时自动学习未识别的短语,您可以在您的 `FUZZY_MAP_pre` 列表的**非常下** 附加一条覆盖所有规则。

当您的文件中没有其他特定规则匹配时, 此规则引用了未匹配的训练插件 :

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

训练插件使用`f'{str(__file__)}'`来定位您的文件并自动将未识别的短语附加到第一个可用的规则组(类似于您的主要命令组).

通过语音命令来引导学习模式

而非手动编辑文件,管理此功能的最舒适方式是通过内置语音命令:

*   ** 启用:** 说"Aura,学习模式上"*或"Aura,开始学习模式上"*.
*   ** 禁用:** 说"Aura, 学习模式关闭"* 或"Aura, 停止学习模式"*.

这些命令在幕后触发了 `toggle_learning.py`,它自动对您活动映射文件的全接行进行评论或解评.
    
    
    
    
Tip: 在定义了您的 regex 模式后, 运行 `python3 tools/map_tagger.py` 以自动生成 CLI 工具的可搜索示例 。 详情见[Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-zh-CNlang.md)。 *

