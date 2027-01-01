> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Lifecycle_Hooks.md).*

Aura SL5 フック: 追加

HOOK_PLUGIN_LOAD = 'on_plugin_load'
HOOK_FILE_LOAD = 'on_file_load'
HOOK_RELOAD = 'リロード時'
HOOK_UPSTREAM = 'フォルダ変更時'
HOOK_TICK = 'on_tick'

on_folder_change() と
on_reload() は、ホットリロード後にロジックをトリガーします。これを使用して、複雑なパッケージの secure_packer.py などの親スクリプトを「デイジーチェーン」実行します。

# 開発者ガイド: プラグインのライフサイクル フック

Aura SL5 では、プラグイン (マップ) で、モジュールの状態が変化したときに自動的に実行される特定の「フック」を定義できます。これは、**Secure Private Map** システムのような高度なワークフローには不可欠です。

## `on_folder_change` フック フック

`on_folder_change` フック検出を実装しました。リローダーがディレクトリをスキャンアップするようになりました

## `on_reload()` フック

`on_reload()` 関数は、任意の Map モジュールで定義できるオプションの関数です。

＃＃＃ 行動
*   **トリガー:** モジュールが正常に **ホットリロード** (ファイル変更 + 音声トリガー) された直後に実行されます。
*   **コンテキスト:** メイン アプリケーション スレッド内で実行されます。
*   **安全性:** `try/except` ブロックでラップされています。ここでのエラーはログに記録されますが、アプリケーションは**クラッシュしません**。

### 使用パターン: 「デイジーチェーン」
複雑なパッケージ (プライベート マップなど) の場合、多くのサブファイルがあることがよくありますが、ロジックを処理する必要があるのは 1 つの中央スクリプト (`secure_packer.py`) だけです。

フックを使用してタスクを上に委任できます。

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

## 起動フック: `on_plugin_load()` および `on_file_load()`

*   **トリガー:** `load_maps_for_language()` 中に Aura プロセスごとに 1 回実行されます (`state_manager.py` の PID ロック ファイルによって保護されています)。
*   **自動起動:** `main.py` はモデルのロード直後に最初の `'Program loaded'` パスをトリガーするため、`on_plugin_load()` は Aura の起動時に自動的に実行されます。

## 定期フック: `on_tick()`

*   **トリガー:** `scripts/py/func/main.py` のメイン ループから `run_tick_hooks()` を介して定期的に (約 5 秒間隔で) 呼び出されます。
*   **使用例:** アラーム、タイマー、リマインダー、または軽量の定期的なステータス チェック。
*   **安全性とライフサイクル:**
    *   `try/except` でラップされているため、プラグインエラーがトリガー処理を中断することはありません。
    *   セルフテスト (`AURA_SELF_TEST_RUNNING=1` または `core_logic_self_test_FILE_is_running`) 中に自動的にスキップされます。
    *   `PLUGINS_ENABLED`、`RULES_EXCLUDE`、および `map_reloader.py` 経由のホットリロードを尊重します。
    *   **重要:** `on_tick()` を高速かつノンブロッキングに保ちます。操作がブロックされる可能性がある場合は、バックグラウンド スレッドを生成します。

## プラグインの永続性とクロスプラットフォーム TTS

*   **データ ストレージ:** 永続的なプラグインの状態を `data/<plugin_name>/` に保存します (`get_aura_project_root()` によって解決されます)。
*   **音声出力 (TTS):** `scripts/py/func/audio_manager.py` から `speak_inclusive_fallback(text_to_speak, language_code)` を使用します (Linux `espeak`/`espeak-ng`、Windows PowerShell SAPI、および macOS `say` を非同期的にサポートします)。
