> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Aura SL5 挂钩：已添加

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'on_reload'
HOOK_UPSTREAM = 'on_folder_change'
HOOK_TICK = 'on_tick'

on_folder_change() 和
on_reload() 在热重载后触发逻辑。使用它来“菊花链”执行父脚本，例如复杂包的 secure_packer.py。

# 开发人员指南：插件生命周期挂钩

Aura SL5 允许插件（地图）定义特定的“钩子”，当模块状态发生变化时自动执行。这对于**安全私人地图**系统等高级工作流程至关重要。

## `on_folder_change` 钩子 钩子

实现了 `on_folder_change` 钩子检测。重新加载器现在扫描目录

## `on_reload()` 钩子

`on_reload()` 函数是一个可选函数，您可以在任何 Map 模块中定义。

＃＃＃ 行为
*   **触发：**模块成功**热重载**后立即执行（文件修改+语音触发）。
*   **上下文：** 在主应用程序线程内运行。
*   **安全：** 包装在 `try/except` 块中。此处的错误将被记录，但不会导致应用程序崩溃。

### 使用模式：“菊花链”
对于复杂的包（如私有地图），您通常有许多子文件，但只有一个中央脚本 (`secure_packer.py`) 应该处理逻辑。

您可以使用钩子向上委托任务：

```python
# Example: Delegating logic to a parent script
import importlib.util
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def on_reload():
    """
    Searches for 'secure_packer.py' in parent directories and executes it.
    """
    logger.info("🔄 Map modified. Triggering packer...")
    
    current_path = Path(__file__).resolve()
    search_dir = current_path.parent
    packer_script = None

    # Search upwards (max 4 levels)
    for _ in range(4):
        candidate = search_dir / "secure_packer.py"
        if candidate.exists():
            packer_script = candidate
            break
        if search_dir.name in ["maps", "config"]: break
        search_dir = search_dir.parent

    if packer_script:
        try:
            # Dynamic Import & Execution
            spec = importlib.util.spec_from_file_location("packer_dyn", packer_script)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            if hasattr(module, 'on_reload'):
                module.on_reload()
        except Exception as e:
            logger.error(f"❌ Failed to run packer: {e}")
```

## 启动挂钩：`on_plugin_load()` 和 `on_file_load()`

*   **触发器：** `load_maps_for_language()` 期间每个 Aura 进程执行一次（由 `state_manager.py` 中的 PID 锁定文件保护）。
*   **自动启动：** 由于 `main.py` 在模型加载后立即触发初始 `'Program loaded'` 传递，因此 `on_plugin_load()` 在 Aura 启动时自动运行。

## 定期挂钩：`on_tick()`

*   **触发器：** 通过 `run_tick_hooks()` 从 `scripts/py/func/main.py` 中的主循环定期调用（约 5 秒间隔）。
*   **用例：** 警报、计时器、提醒或轻量级定期状态检查。
*   **安全和生命周期：**
    *   封装在 `try/except` 中，因此插件错误永远不会中断触发处理。
    *   自检期间自动跳过（`AURA_SELF_TEST_RUNNING=1` 或 `core_logic_self_test_FILE_is_running`）。
    *   尊重 `PLUGINS_ENABLED`、`RULES_EXCLUDE`，并通过 `map_reloader.py` 进行热重载。
    *   **重要：** 保持 `on_tick()` 快速且无阻塞；如果操作可能阻塞，则生成后台线程。

## 插件持久化和跨平台 TTS

*   **数据存储：** 将持久插件状态存储在 `data/<plugin_name>/` 下（通过 `get_aura_project_root()` 解析）。
*   **语音输出 (TTS)：** 使用 `scripts/py/func/audio_manager.py` 中的 `speak_inclusive_fallback(text_to_speak, language_code)`（异步支持 Linux `espeak`/`espeak-ng`、Windows PowerShell SAPI 和 macOS `say`）。
