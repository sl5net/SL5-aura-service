> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../advanced-scripting.md).*

# 高度なルールアクション: Pythonスクリプトを実行

このドキュメントでは、カスタムPythonスクリプトを実行することで、単純なテキスト置換ルールの機能性を拡張する方法について説明します。 この強力な機能は、動的応答を作成したり、ファイルとやり取りしたり、外部APIを呼び出したり、スピーチ認識ワークフロー内で複雑なロジックを直接実行したりすることができます。

## コアコンセプト:`on_match_exec`

テキストを置き換えるのではなく、パターンが一致するときに複数の Python スクリプトを実行するルールを伝えることができます。 これは、ルールのオプション辞書に`on_match_exec`キーを追加することによって行われます。

サービスの主任の仕事は、マッチに関する情報を受け取ることです。

```
match_data = {
    'original_text': original_text_for_script,
    'text_after_replacement': new_current_text,
    'regex_match_obj': match_obj,  # Wir haben es bereits von re.fullmatch
    'rule_options': options_dict
}
```

そして、アクションを実行し、新しいテキストとして使用される最終的な文字列を返します。


## ルール構造

スクリプトアクションのルールはこのように見えます:

```python
# In your map file (e.g., config/maps/.../de-DE/my_rules.py)
from pathlib import Path

# It's best practice to define the directory path once at the top
CONFIG_DIR = Path(__file__).parent

FUZZY_MAP_pre = [
    (
        '',  # The replacement string is often , as the script generates the final text.
        r'what time is it', # The regex pattern to match.
        95, # The confidence threshold.
        {
            'command_flags': re.IGNORECASE,
            # The new key: a list of script files to execute.
            'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
        }
    ),
]
```
**キーポイント:**
- `on_match_exec` の値は **list** でなければなりません。
- スクリプトはマップファイルと同じディレクトリにあります。そのため、`CONFIG_DIR / 'script_name.py'`はパスを定義するための推奨方法です。

---

## 実行可能なスクリプトの作成

スクリプトを使用するシステムでは、2つの簡単なルールに従う必要があります。
1.  有効なPythonファイル(`my_script.py`など)でなければなりません。
2.  `execute(match_data)` という関数が含まれている必要があります。

### `execute(match_data)` 関数

これは、すべての実行可能なスクリプトの標準的なエントリ ポイントです。 ルールマッチ時に自動的にこの関数を呼び出します。

- **`match_data` (dict):** マッチに関するすべてのコンテキストを含む辞書。
- **Return Value(str):** 関数**must** は文字列を返します。 この文字列は新しい処理されたテキストになります。

###`match_data`辞書

この辞書は、メインアプリケーションとスクリプト間のブリッジです。 以下のキーが含まれています。

*   `'original_text'` (str): テキスト文字列 *before* 現在のルールからの任意の置換が適用される。
*   `'text_after_replacement'` (str): テキスト *after* はルールの基本的な置換文字列が適用されましたが、*before* はスクリプトが呼び出されました。 (置換が ``, this will be the same as `original text` の場合)
*   `'regex_match_obj'` (re.Match): 公式のPython regexマッチオブジェクト。 これは、**キャプチャグループにアクセスするための非常に強力です**。 `match_obj.group(1)`、`match_obj.group(2)` 等を使うことができます。
*   `'rule_options'` (dict): スクリプトをトリガーしたルールの完全なオプション辞書。

---

## 例

##例1:現在の時刻の取得(動的応答)

このスクリプトは、日の時刻に基づいてパーソナライズされた挨拶を返します。

**1. ルール(マップファイル内):**
```python
('', r'\b(what time is it|uhrzeit)\b', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'get_current_time.py']
}),
```

**2. スクリプト(`get_current_time.py`):**
```python
from datetime import datetime
import random

def execute(match_data):
    """Returns a friendly, time-aware response."""
    now = datetime.now()
    hour = now.hour
    time_str = now.strftime('%H:%M')

    if hour < 12:
        greeting = "Good morning!"
    elif hour < 18:
        greeting = "Good afternoon!"
    else:
        greeting = "Good evening!"
    
    responses = [
        f"{greeting} It's currently {time_str}.",
        f"Right now, the time is {time_str}. Hope you're having a great day!",
    ]
    return random.choice(responses)
```
**使用法:**
> **入力:** 「何時ですか」
> *アウトプット:**「おはよう」 現在 14:30 です。

##例2:単純な計算機(キャプチャグループの使用)

このスクリプトは、regex からキャプチャグループを使用して計算を行います。

**1. ルール(マップファイル内):**
```python
('', r'calculate (\d+) (plus|minus) (\d+)', 98, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'calculator.py']
}),
```

**2. スクリプト(`calculator.py`):**
```python
def execute(match_data):
    """Performs a simple calculation based on regex capture groups."""
    try:
        match_obj = match_data['regex_match_obj']
        
        num1 = int(match_obj.group(1))
        operator = match_obj.group(2).lower()
        num2 = int(match_obj.group(3))

        if operator == "plus":
            result = num1 + num2
        elif operator == "minus":
            result = num1 - num2
        else:
            return "I didn't understand that operator."
            
        return f"The result is {result}."
    except (ValueError, IndexError):
        return "I couldn't understand the numbers in your request."
```
**使用法:**
> **入力:**「55 + 10を計算する」
> **出力:** "結果は65です。"

## 例3:永続ショッピングリスト(ファイルI/O)

この例では、ユーザの元のテキストを調べて複数のコマンド(追加、表示)を処理できるスクリプトと、ファイルへの書き込みでデータを永続させる方法を示します。

**1. 規則(マップファイル内):**
```python
# Rule for adding items
('', r'add (.*) to the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),

# Rule for showing the list
('', r'show the shopping list', 95, {
    'command_flags': re.IGNORECASE,
    'on_match_exec': [CONFIG_DIR / 'shopping_list.py']
}),
```

**2. スクリプト(`shopping_list.py`):**
```python
from pathlib import Path

LIST_FILE = Path(__file__).parent / "shopping_list.txt"

def execute(match_data):
    """Manages a shopping list stored in a text file."""
    original_text = match_data['original_text'].lower()
    
    # --- Add Item Command ---
    if "add" in original_text:
        item = match_data['regex_match_obj'].group(1).strip()
        with open(LIST_FILE, "a", encoding="utf-8") as f:
            f.write(f"{item}\n")
        return f"Okay, I've added '{item}' to the shopping list."
    
    # --- Show List Command ---
    elif "show" in original_text:
        if not LIST_FILE.exists() or LIST_FILE.stat().st_size == 0:
            return "The shopping list is empty."
        with open(LIST_FILE, "r", encoding="utf-8") as f:
            items = f.read().strip().splitlines()
        
        item_str = ", ".join(items)
        return f"On the list you have: {item_str}."
        
    return "I'm not sure what to do with the shopping list."
```
**使用法:**
> **入力1:** 「買い物リストに牛乳を追加」
> **出力1:** 「オケイ、買い物リストに「ミルク」を追加しました。」
>
> **入力 2:** 「ショッピングリストを表示する」
> **出力2:** "あなたが持っているリストで:牛乳"

---

## ベストプラクティス

-   **スクリプトごとの1つの仕事:** スクリプトは単一のタスク(例えば、`calculator.py` のみ計算)に焦点を合わせておく。
-   **エラー処理:** スクリプトのロジックを`try...except`ブロックに常にラップし、アプリケーション全体がクラッシュしないようにします。 `except`ブロックからユーザーフレンドリーなエラーメッセージを返します。
-   **外部ライブラリ:** 外部ライブラリ(`requests` や `wikipedia-api` など)を使うことができますが、Python環境(`pip install <library-name>`)にインストールされていることを確認してください。
-   **セキュリティ:** この機能は、任意の Python コードを実行できることに注意してください。 信頼できるソースからスクリプトを使用するだけです。
-   **モジュールのライフサイクルと状態の永続性:** `on_match_exec` に登録されたスクリプトは、`spec.loader.exec_module` (`load_module_from_path`) 経由で読み込まれています。そのため、モジュールレベルの変数はトリガー全体で確実に永続的ではありません。 ディスク上の永続状態(`Path(__file__).resolve().parent / "state.json"`のJSON経由など)、`shopping_list.py`例と`random_reminder_loop`プラグインに示すように。

## 再利用可能な例: 時間ベースの挨拶 (`time_greeting.py`)

`config/maps/plugins/standard_actions/time_and_greetings/time_greeting.py` は、現在の時間 (`0–23`) を使用して `match_data['text_after_replacement']` の挨拶プレースホルダーを解決する、言語に依存しない `on_match_exec` プラグインです。プレースホルダーが存在しない場合は、選択された挨拶が直接返されます。

-   **`cache`:** 動的グリーティングが一致するたびに再評価されるように `'cache': False` を設定します (`docs/Feature_Spotlight/Result_Caching.md` を参照)。
-   **`greeting_placeholder`:** オプションの文字列。デフォルトは `"{greeting}"` です。 `str.replace` を使用するため、テンプレート内の他の場所にあるリテラル中括弧は安全です。 Python `f` 文字列内では、`{{greeting}}` としてエスケープします。
-   **`greeting_slots`:** `(start_hour, end_hour, candidates)` エントリのオプションのタプル/リスト。深夜のラップアラウンド (`(22, 5, ...)` など) がサポートされています。 `candidates` は、単一の文字列または一連のバリアント (ランダムに選択) の場合があります。

```python
# ---
(r"""
{greeting},
Best regards
""",
r'^(dynamic greeting|email greeting)$',
85, {
    'command_flags': re.IGNORECASE,
    'cache': False,
    'on_match_exec': [
        SL5NET_AURA_PROJECT_ROOT
        / 'config' / 'maps' / 'plugins' / 'standard_actions'
        / 'time_and_greetings' / 'time_greeting.py',
    ],
    'greeting_slots': (
        (5, 11, ('Good morning',)),
        (11, 18, ('Hello',)),
        (18, 22, ('Good evening',)),
        (22, 5, ('Good night',)),
    ),
}),
```



