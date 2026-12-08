> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# 交互式规则搜索与运行

这个聚光灯突出了互动规则搜索和执行系统，连接语音命令、实时导航和即时执行。

□ 核心特征
[1] **双板活搜索 (`fzf`):** 左窗格过滤规则文件;右窗格通过`preview_rule.py`显示行-折叠预览.
[2] ** 即时处决(`Enter`/`Ctrl+R`):** 在背景中立即通过 `run_palette_command.py` 运行所提取的目标命令.
[3] ** 直接编辑(`Ctrl+E`):** 将编辑器(CudaText与`@line`,Kate/VS代码与`--line`)直接对准目标行.
[4] **浮动窗口热键:** 被接通到`Super+S`,用于快速,桌面整合的工作空间工作流程.
[5] **声音命令:** 众多语音指令在`search_rules.sh`中预配置搜索模式,用于快速,定向的搜索.
[6] ** 蓝图规则创建(`Ctrl+N`):** 从 `config/maps/_privat/quick_rules/<app>/<lang>/` 下的当前提示创建或附加一个窗口范围`FUZZY_MAP_pre.py` 蓝图规则(与 `__init__.py`, `_common_meta`, `only_in_windows`, `# EXAMPLE:`),并在您的编辑器中打开.

## 跨平台支持
- **Linux Bash (`run_rule.sh` / `search_rules.sh`)：** 完整功能的实现，支持历史记录跟踪和剪贴板操作 (`Ctrl+X` / `Ctrl+A`)。
- **Windows PowerShell (`search_rules.ps1`)：** 附带工具，提供轻量级终端搜索功能。

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




