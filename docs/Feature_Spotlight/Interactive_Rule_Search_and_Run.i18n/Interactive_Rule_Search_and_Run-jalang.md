> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# インタラクティブルール検索と実行

このスポットライトは、音声コマンド、ライブナビゲーション、即時実行をつなぐ、インタラクティブなルール検索および実行システムを強調しています。

## コア機能
[1] **デュアルペイン ライブ検索 (`fzf`):** 左側のペインはルール ファイルをフィルタリングします。右側のペインには、`preview_rule.py` を介してラインコンテキストのプレビューが表示されます。
[2] **インスタント実行 (`Enter` / `Ctrl+R`):** バックグラウンドで `run_palette_command.py` を介して、抽出されたターゲット コマンドを即座に実行します。
[3] **直接編集 (`Ctrl+E`):** 対象の行でエディタ (`@line` では CudaText、`--line` では Kate/VS Code) を直接起動します。
[4] **フローティング ウィンドウ ホットキー:** 高速なデスクトップ統合ワークスペース ワークフローのために `Super+S` にバインドされています。
[5] **音声コマンドを利用:** 多数の音声コマンドにより、`search_rules.sh` の検索パターンが事前に設定され、高速で対象を絞った検索が可能になります。
[6] **ブループリント ルールの作成 (`Ctrl+N`):** `config/maps/_privat/quick_rules/<app>/<lang>/` の下の現在のプロンプトからウィンドウ スコープの `FUZZY_MAP_pre.py` ブループリント ルール (`__init__.py`、`_common_meta`、`only_in_windows`、および `# EXAMPLE:` を含む) を作成または追加し、エディターで開きます。
[7] **コンテキスト固定ルール (`⭐[APP]`):** `run_rule.sh` では、最大 3 つのアクティブ ウィンドウ `only_in_windows` ルール (最近の実行履歴によって優先順位付け) が `⭐[APP]` でマークされ、クエリが空のときに先頭に固定されます。

## クロスプラットフォームサポート
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** 履歴追跡とクリップボード操作を備えた完全な実装 (`Ctrl+X` / `Ctrl+A`)。
- **Windows PowerShell (`search_rules.ps1`):** 軽量なターミナル検索機能を提供する補助ツール。

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




