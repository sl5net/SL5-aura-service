> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../CreatingNewPluginModules.md).*

新しいプラグインモジュールの作成 ( docs/CreatingNewPluginModules.md)

当社のフレームワークは、強力な自動検出システムを使用して、ルールモジュールをロードします。 これにより、新しいコンポーネントを手動で登録することなく、シンプルでクリーンなコマンドを追加できます。 このガイドでは、独自のカスタムモジュールの作成、構造、および管理方法を説明します。

コアコンセプト:フォルダベースのモジュール

モジュールは、`config/maps/` ディレクトリ内のフォルダです。 システムは自動的にこのディレクトリをスキャンし、各サブフォルダをロード可能なモジュールとして扱います。

モジュールを作成するステップバイステップガイド

> **クイックヒント(`Ctrl+N`のインタラクティブルール検索):** Linuxでは、`run_rule.sh` / `search_rules.sh`で`Ctrl+N`を押して、`config/maps/_privat/quick_rules/<app>/<lang>/FUZZY_MAP_pre.py`(`__init__.py`ファイル、`_common_meta`、`# EXAMPLE:`を含む)で現在のプロンプトからウィンドウスコープの青写真ルールを自動生成し、エディタで直接開くことができます。 [Interactive Rule Search & Run](.././Feature_Spotlight/Interactive_Rule_Search_and_Run.i18n/Interactive_Rule_Search_and_Run-jalang.md) を参照してください。

これらの手順に従って、特定のゲーム用のマクロを保持するなど、新しいモジュールを作成します。

**1. 地図のディレクトリに移動 *
   プロジェクトの`config/maps/`フォルダにあるすべてのルールモジュール。

モジュールフォルダを作成する * *
   新しいフォルダーを作成します。 名前は、スペースの代わりにアンダースコアを記述して使用する必要があります(例えば、`my_game_macros`、`custom_home_automation`)。

言語のサブフォルダを追加する(Critical Step)**
   新しいモジュールフォルダ内に、サポートする言語ごとにサブフォルダを作成する必要があります。

   *   **Namingの大会:** これらのサブフォルダ名**は、有効な言語-ローカルコード**です。 このシステムは、これらの名前を使用して、アクティブな言語の正しい規則をロードします。
   *   *Correctの例:** `de-DE`、`en-US`、`en-GB`、`pt-BR`
   *   **警告:** `german` や `english_rules` などの非標準の名前を使用する場合は、そのフォルダを無視するか、別の非言語固有のモジュールとして処理します。

ルールファイルを追加する * *
   適切な言語サブフォルダ内の規則ファイル(`FUZZY_MAP_pre.py`など)を配置します。 開始する最も簡単な方法は、既存の言語モジュールフォルダの内容をテンプレートとして使用することです。

##例 ディレクトリ構造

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

### 設定でのモジュール管理

このシステムは最小限の設定で済むように設計されています。

#### モジュールの有効化（デフォルト）

モジュールは**デフォルトで有効**になっています。`config/maps/` にモジュールフォルダが存在する限り、システムはそれを見つけてルールをロードします。**新しいモジュールを有効にするために設定ファイルにエントリを追加する必要はありません。**

#### モジュールの無効化

モジュールを無効にするには、設定ファイル内の`PLUGINS_ENABLED`辞書にそのエントリを追加し、その値を`False`に設定する必要があります。

(オプション) 真/偽の場合、1/0 を使用することもできます。ただし、これは一般的ではなく、可読性を低下させる可能性があります。

**例 (`config/settings.py`):**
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
重要なデザインノート

*   **既定の行動: エントリーのイコール無し `True`* *
    `PLUGINS_ENABLED`辞書にモジュールがリストされていない場合、デフォルトでは**active**と見なされます。 このデザインは、例外をリストするだけで、設定ファイルをクリーンに保ちます。

*   有効期間 *
    コンフィギュレーションシステムは、値なしでモジュールキーをリストすることも理解しています。 たとえば、`"wannweil"` を辞書に追加すると、`"wannweil": True` と同じです。 モジュールを有効にするための便利なショートカットを提供します。
    
    (オプション) True/False の場合、1/0 も使用できます。 しかし、これは珍しく、可読性を減らすことができます。

*   **親モジュールの無効化:** 意図した振る舞いは、親モジュールを無効化するということです          
    子モジュールと言語のサブフォルダをすべて自動的に無効にします。 例えば、`"standard_actions": False` の設定は、`de-DE` と `en-US` の両方をロードから防いでください。(27.10.'25 月)
    
*   郵便番号 *
    目標は、このシステムをさらに高めることです。 たとえば、親が無効になっている場合でも、子モジュールの設定を尊重する方法や、より複雑な継承規則を導入する方法を提供します。 (27.10.'25 月)


    
    
    
t1- これは、このドキュメンテーションセクションで直接音声コマンドを介して制御を強調するために、ユーザーフレンドリーで便利です [1].

t2- 私たちは、キーまたは音声制御コマンド(「Aura、オン/オフ学習モード」など)の明確な説明でドラフトを拡張し、`toggle_learning.py`がオフと所得動物を自動化する方法を簡潔に説明します [2].


学習モードの有効化(比類のないトレーニング)

カスタムモジュールが「学習モード」がアクティブになっているときに認識されないフレーズを自動的に学習できるようにするには、`FUZZY_MAP_pre`リストの**very bottom**でキャッチオールルールを追加できます。

このルールは、ファイルマッチの他の特定のルールがない場合、比類のないトレーニングプラグインを呼び出します。

```python
    # --- Training-Plugin (dynamically toggled by the learning mode) ---
    (f'{str(__file__)}', r'^(.*)$', 10, {
        'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'config' / 'maps' / 'plugins' / '1_collect_unmatched_training' / 'collect_unmatched.py']
    }),
```

トレーニングプラグインは、`f'{str(__file__)}'`を使用して、ファイルを見つけ、最初の利用可能なルールグループ(メインコマンドグループのような)に、認識されていないフレーズを自動的に追加します。

音声コマンドで学習モードを切り替える

手動でファイルを編集する代わりに、この機能を管理するための最も快適な方法は、組み込みのボイスコマンドを介して行われます。

*   **有効にするには:** と言う *"Aura, 学習モード"* または *"Aura, 学習モードを開始します"*.
*   **障がい者の場合:**「あーら、学習モードオフ」*または*「あーら、学習モードの停止」*。

これらのコマンドは、シーンの背後にある`toggle_learning.py`をトリガーします。これは、アクティブなマップファイル全体で自動的にコメントやキャッチオールラインをコメントしたり、コメントを解除したりします。
    
    
    
    
ヒント: 正規表現パターンを定義した後、`python3 tools/map_tagger.py` を実行して、CLI ツールの検索可能な例を自動的に生成します。 詳細は [Map Maintenance Tools](../Developer_Guide/Map_Maintenance_Tools.i18n/Map_Maintenance_Tools-jalang.md) をご覧ください。

