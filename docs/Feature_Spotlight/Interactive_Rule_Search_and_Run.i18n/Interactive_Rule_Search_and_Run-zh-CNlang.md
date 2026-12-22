> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# 交互式规则搜索与运行

这个聚光灯突出了互动规则搜索和执行系统，连接语音命令、实时导航和即时执行。

## 核心特性
[1] **双窗格实时搜索（`fzf`）：** 左窗格过滤规则文件；右窗格通过 `preview_rule.py` 显示行上下文预览。
[2] **即时执行 (`Enter` / `Ctrl+R`)：** 通过 `run_palette_command.py` 在后台立即运行提取的目标命令。
[3] **直接编辑 (`Ctrl+E`)：** 直接在目标行启动编辑器（带有 `@line` 的 CudaText、带有 `--line` 的 Kate/VS Code）。
[4] **浮动窗口热键：** 绑定到 `Super+S`，以实现快速、桌面集成的工作区工作流程。
[5] **语音命令支持：** 许多语音命令在 `search_rules.sh` 中预先配置搜索模式，以实现快速、有针对性的查找。
[6] **蓝图规则创建 (`Ctrl+N`)：** 从 `config/maps/_privat/quick_rules/<app>/<lang>/` 下的当前提示创建或附加窗口范围的 `FUZZY_MAP_pre.py` 蓝图规则（使用 `__init__.py`、`_common_meta`、`only_in_windows` 和 `# EXAMPLE:`），并在编辑器中将其打开。
[7] **上下文固定规则 (`⭐[APP]`)：** 在 `run_rule.sh` 中，最多 3 个活动窗口 `only_in_windows` 规则（按最近执行历史记录优先）用 `⭐[APP]` 标记，并在查询为空时固定在顶部。

## 跨平台支持
- **Linux Bash (`run_rule.sh` / `search_rules.sh`)：** 完整功能的实现，支持历史记录跟踪和剪贴板操作 (`Ctrl+X` / `Ctrl+A`)。
- **Windows PowerShell (`search_rules.ps1`)：** 附带工具，提供轻量级终端搜索功能。

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




