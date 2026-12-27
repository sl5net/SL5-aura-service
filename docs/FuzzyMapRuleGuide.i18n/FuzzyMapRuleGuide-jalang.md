> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../FuzzyMapRuleGuide.md).*

# FUZZY_MAP ルールガイド

## ルールの形式

```python
('replacement', r'regex_pattern', threshold, {'command_flags': re.IGNORECASE})
```

|ポジション |名前 |説明 |
|---|---|---|
| 1 |交換 |ルールが | に一致した後の出力テキスト
| 2 |パターン |照合する正規表現またはあいまい文字列 |
| 3 |しきい値 |正規表現ルールの場合: 無視されます。ファジー ルールの場合: 最小一致スコア (0 ～ 100) |
| 4 |オプション |オプションの辞書 (下記の「オプションのリファレンス」を参照)。 `0` を使用するか、デフォルトでは省略します。


### ファイルベースの置換
`replacement` が `FILE4REPLACEMENT_ALLOWED_PREFIXES` で設定されたプレフィックスで始まる場合
(デフォルト: `-` または `.`)、Aura はそれをファイル名として扱い、その内容を
リテラル文字列を使用する代わりに、プラグインのディレクトリを使用します。これにより秘密 (パスワード、
API キー) がソース コードから外れています。
詳細については、「[File_Based_Replacement.md](../Feature_Spotlight/Secure_Private_Maps/File_Based_Replacement.i18n/File_Based_Replacement-jalang.md)」を参照してください。

### 未加工の置換
デフォルト (`False`) では、置換文字列は Python の `re.sub()` によって処理されます。`re.sub()` は、キャプチャされたグループ (`(r'\1', r'(\d)\s+(?=\d)', 95)` など) を挿入するための `\1` や `\2` などの正規表現後方参照の使用をサポートします。
置換が複数行の文字列であるか、エスケープされていないバックスラッシュ (コード テンプレートやパスなど) が含まれており、そのまま保持する必要がある場合は、オプション ディクショナリで `'raw_replacement': True` を有効にします。
```python
(System_Instructions, r'^(system instructions)$', 10, {'command_flags': re.IGNORECASE, 'raw_replacement': True})
```

### 利用可能なユーザー構成可能なオプション:

*   **`command_flags`** (整数): パターンのコンパイル中に使用される正規表現フラグ。
    *例:* `{'command_flags': re.IGNORECASE}`
*   **`raw_replacement`** (ブール値): `True` の場合、置換テキストは純粋な文字列リテラルとして扱われ、Python の `re.sub` バックスラッシュ解析によってバイパスされます。複数行のプロンプトまたはエスケープされていないバックスラッシュを含む文字列 (`\`) に重要です。
    *例:* `{'raw_replacement': True}`
*   **`cache`** (ブール値): AURA 結果キャッシュを切り替えます。動的出力 (現在の時刻、ランダムなジョークなど) を生成するルールの場合は、`False` に設定して、一致するたびに新しく評価されるようにします。
    *例:* `{'cache': False}`
*   **`skip_list`** (文字列のリスト): このルールが一致した場合にスキップする後処理パイプライン モジュールを指定します。
    *例:* `{'skip_list': ['LanguageTool']}` (文法チェックをスキップ)
*   **`only_in_windows`** (正規表現文字列のリスト): アクティブなウィンドウ タイトルが指定されたパターンのいずれかに一致する場合にのみルールをトリガーするように制限します。
    *例:* `{'only_in_windows': [r'^Mozilla Firefox$', r'Chrome']}`
*   **`exclude_windows`** (正規表現文字列のリスト): アクティブなウィンドウ タイトルが指定されたパターンのいずれかに一致する場合にルールがトリガーされないようにします。
    *例:* `{'exclude_windows': [r'Terminal', r'Claude']}`
*   **`window_ignore_case`** (ブール値): ウィンドウ マッチング (`only_in_windows` / `exclude_windows`) を大文字と小文字を区別せずに評価する (`True`) か、大文字と小文字を区別して評価する (`False`) かを制御します。省略した場合は、`config/settings.py` のグローバル設定 `LOWERCASE_WINDOW_TITLES` に戻ります。
    *例:* `{'window_ignore_case': False}`
*   **`on_match_exec`** (パス/文字列オブジェクトのリスト): このルールが一致した場合に実行されるスクリプト/プラグインへのパス (キャッチオール ルールとフォールバック ルールで頻繁に使用されます)。
    *例:* `{'on_match_exec': [SL5NET_AURA_PROJECT_ROOT / 'scripts' / 'custom_action.py']}`

*   **`greeting_placeholder`** (オプションの文字列、デフォルト `"{greeting}"`): プレースホルダーは `config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` に置き換えられます。挨拶が動的に更新されるように `'cache': False` を設定します。詳細については、「`docs/advanced-scripting.md`」を参照してください。
*   **`greeting_slots`** (`(start_hour, end_hour, candidates)` のオプションのタプル/リスト): 時間の範囲 (0 ～ 23、`(22, 5, ...)` などの深夜ラップアラウンドをサポート)。 `candidates` には、単一の文字列またはランダムに選択するシーケンスを指定できます。
*   **`exclude_rules`** (文字列/辞書のリスト): 条件 (セッション、タイムアウト、イベント、ウィンドウベース) によって範囲指定される他のルール (プラグイン フォルダー パスで識別される) を一時的に無効にします。以下の「除外ルール」を参照してください。
    *例:* `{'exclude_rules': [r'!game/0ad*@while_window:0\s+A\.?D']}`

## 除外ルール (`exclude_rules`)

他のルール グループ (プラグインによって識別される) を一時的に無効にします
フォルダー パス)、スコープ条件が成立している間。これは無効化についてです
*その他* ルール。このルール自体のウィンドウを制限するものではありません。「」を参照してください。
そのための `only_in_windows` / `exclude_windows`。

### パターン構文

|プレフィックス/フォーム |意味 |
|---|---|
| (なし) | `*`、`?`、または `[` が含まれる場合は Glob (`fnmatch`)。それ以外の場合は、完全一致またはパス接頭辞一致 |
| `!` |一致を無効にします。除外されたキーを再度許可する例外です。
| `re:` |残りを glob ではなく Python 正規表現 (`re.search`) として扱います。
| `plugins/` セグメント |オプション — `game/0ad*` と `plugins/game/0ad*` は同等です。先頭の `plugins/` フォルダーは常に内部的に削除されます。


### スコープサフィックス (`@...`)

|範囲 |辞書キー |意味 |
|---|---|---|
| `session` (デフォルト) | `scope: "session"` | Aura セッション全体でアクティブ |
| `once` | `scope: "once"` | 1 回適用され、その後破棄されます。
| `timeout:<seconds>` | `timeout: <seconds>` | N 秒後に期限切れになります |
| `event:<name>` | `event: "<name>"` |次の一致するイベントで期限切れになります |
| `until_window:<regex>` | `until_window: "<regex>"` |アクティブなウィンドウのタイトルが `<regex>` | と一致すると期限切れになります。
| `while_window:<regex>` | `while_window: "<regex>"` |ウィンドウのタイトルが `<regex>` | と一致する間のみアクティブになります。

`while_window` の除外には短い猶予期間が与えられます (現在 60 秒)
作成直後なので、オーラが確認する前に存続します。
ターゲットウィンドウは実際にフォーカスされています。確認次第削除させていただきます
そのウィンドウから離れたときのみ。

＃＃＃ 例

```python
{
    'exclude_rules': [
        r'!game/0ad*@while_window:0\s+A\.?D',
    ],
}
```

次のようなタイトルのウィンドウが表示されている間、`game/0ad` ルール グループを無効にします。
「西暦0年」がフォーカスされており、切り替えると再び有効になります。

⚠️ スコープの正規表現は **アクティブなウィンドウのタイトル** と一致します。の
除外パターン自体は **ルールのフォルダーベースのキー**と一致します -
この 2 つを混同しないでください。

## パイプライン ロジック
- ルールは**トップダウン**で処理されます

## パイプライン ロジック

- ルールは**トップダウン**で処理されます
- **すべて**の一致ルールが適用されます (累積)
- **完全一致** (`^...$`) はパイプラインを即時に停止します
- 前のルールが後のルールより優先されます

## 一般的なパターン

### 単一の単語 (単語境界) に一致します
```python
('Python', r'\bpython\b', 0, {'command_flags': re.IGNORECASE})
```

### 複数のバリアントを照合する
```python
('OpenAI', r'\bopen\s*ai\b', 0, {'command_flags': re.IGNORECASE})
```

### Fullmatch – パイプラインを停止します
```python
('hello koan', r'^.*$', 0, {'command_flags': re.IGNORECASE})
```
⚠️ これは **すべて** に一致します。パイプラインはここで止まります。以前のルールが引き続き優先されます。

### 入力の先頭と一致する
```python
('Note: ', r'^notiz\b', 0, {'command_flags': re.IGNORECASE})
```

### フレーズと完全に一致
```python
('New York', r'\bnew york\b', 0, {'command_flags': re.IGNORECASE})
```

## ファイルの場所

|ファイル |フェーズ |説明 |
|---|---|---|
| `FUZZY_MAP_pre.py` |事前言語ツール |スペルチェックの前に適用される |
| `FUZZY_MAP.py` |ポスト言語ツール |スペルチェック後に適用される |
| `PUNCTUATION_MAP.py` |事前言語ツール |句読点の規則 |


## ヒント

- **一般**ルールの前に**特定**ルールを置く
- `^...$` 完全一致は、以降のすべての処理を停止する場合にのみ使用してください。
- `FUZZY_MAP_pre.py` はスペルチェック前の修正に最適です
- Aura コンソールの `s your test input` を使用してルールをテストします。
- バックアップは `.peter_backup` として自動的に作成されます

## 例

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

## 最初のルール — ステップバイステップ

1. `config/maps/plugins/sandbox/de-DE/FUZZY_MAP_pre.py`を開く
2. `FUZZY_MAP_pre = [...]` 内にルールを追加します
3. 保存 — Aura は自動的にリロードされ、再起動は必要ありません
4. トリガーフレーズを口述し、それが発火するのを見てください


## 推奨されるファイル構造

ルールを長いコメント ブロックの前**に置きます。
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

**なぜですか?** Aura の自動修正は、ファイルの最初の ~1KB のみをスキャンします。
ルールが長いヘッダーの後に表示される場合、自動修正はルールを検出または修復できません。
1 行目のパス コメントも推奨されます。これは人間がファイルを素早く識別するのに役立ちます。

