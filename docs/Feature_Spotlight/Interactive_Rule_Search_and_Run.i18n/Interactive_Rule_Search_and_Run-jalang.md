> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Interactive_Rule_Search_and_Run.md).*

# インタラクティブルール検索と実行

このスポットライトは、音声コマンド、ライブナビゲーション、即時実行をつなぐ、インタラクティブなルール検索および実行システムを強調しています。

## コア機能
[1]**Dual-Pane ライブ検索 (`fzf`):** 左ペインフィルタルールファイル。右ペインは`preview_rule.py`を介してラインコンテキストプレビューを表示します。
[2]**[`Enter`/`Ctrl+R`] を実行します。** 抽出されたターゲットコマンドを`run_palette_command.py`で即座に実行します。
[3]**直接編集(`Ctrl+E`):** 対象となる行で直接エディタ(`@line`、Kate/VSコード、`--line`)を起動します。
[4] **浮上窓ホットキー:** `Super+S` にバウンドして、デスクトップに統合したワークスペースワークフローを実現します。
[5]**Voice-Command 機能:** `search_rules.sh` の検索パターンをあらかじめ設定した複数のボイスコマンドで、高速でターゲットを絞った検索ができます。
[6]**ブループリントルール作成(`Ctrl+N`):** `FUZZY_MAP_pre.py` ブループリントルール(`__init__.py`、`_common_meta`、`only_in_windows`、`# EXAMPLE:`)を`config/maps/_privat/quick_rules/<app>/<lang>/`の現在のプロンプトから作成または追加し、エディタで開きます。

## クロスプラットフォームサポート
- **Linux Bash (`run_rule.sh` / `search_rules.sh`):** 履歴追跡とクリップボード操作を備えた完全な実装 (`Ctrl+X` / `Ctrl+A`)。
- **Windows PowerShell (`search_rules.ps1`):** 軽量なターミナル検索機能を提供する補助ツール。

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260727_155546.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_wie_wetter_heute20260727.png)

![Interactive Rule Search Console](.././assets/interactive_rule_search_20260814.png)

[Video: How to Close Search Console](https://youtu.be/to_CgOv_WWY)




