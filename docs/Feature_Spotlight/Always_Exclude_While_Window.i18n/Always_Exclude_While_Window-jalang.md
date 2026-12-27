> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../Always_Exclude_While_Window.md).*

# ウィンドウトリガー除外

2つのモジュールレベルの属性で、プラグイン独自のルールファイルが宣言されるようになります。
*windowフォーカスから純粋に活性化する除外** — 音声なし
コマンドは最初に消火しなければなりません。 これは、ルールをトリガーしたギャップを閉じます
`exclude_rules` のオプションには、`exclude_rules` は、一度だけアームだけ
ルールを運ぶことは実際に一致しています(例えば、「スタートゲーム」の声)
コマンド)は既に実行中のウィンドウ(Alt-Tab)に切り替えます。
マウスクリック) 決してそれを武装しません。

典型的なユースケース: サイレンスプラグインは、プライベートデータを読み出します
(電話番号、郵便番号、住所) 文字数字として
特定のウィンドウ — パブリック・ゲーム・チャットによるゲームなど
どのウィンドウが到達したかに関係なく、フォーカス。

##2つの属性

| アトリビュート | ターゲット | シンタックス |
|---|---|---|
| `ALWAYS_EXCLUDE_WHILE_WINDOW` | 宣言プラグインのみ | ウィンドウタイトル正規の一覧 |
| `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES` | どのプラグインでも、 glob/regex + `!`-negation 経由 | `exclude_rules`-syntax 文字列のリスト |

両方とも同じファイルで宣言することができます。それらは独立しており、
対話しない。

## `ALWAYS_EXCLUDE_WHILE_WINDOW`

簡単なフォーム。 宣言プラグインは、その中にのみ除外されます
window title は指定された regexe の 1 つにマッチします。

```python
ALWAYS_EXCLUDE_WHILE_WINDOW = [r'0\s+A\.?D']
```

プラグインのルールが特定のルールで火を取らないときにこれを使用してください
ウィンドウコンテクスト、影響を受ける必要はありません。

## `WHILE_WINDOW_ALWAYS_EXCLUDE_RULES`

一般的なフォーム。 各エントリは、まったく同じ文字列の構文を同じ文字列として使用します。
`exclude_rules` ルールオプション (`FuzzyMapRuleGuide.md` 参照): オプション
`!`のネグエーション、オプションの`re:`プレフィックス、グローブまたはレグックスターゲット
パターンと`@while_window:<regex>`スコープサフィックス。 エントリーのみ
スコープ `while_window` がここに付与されます — 他のスコープの接尾辞
(`@once`、`@timeout:…`、...) は無声で無視されます。
それらを固定するためのルール実行。

```python
WHILE_WINDOW_ALWAYS_EXCLUDE_RULES = [
    r'*@while_window:0\s+A\.?D',
    r'!game/0ad*@while_window:0\s+A\.?D',
]
```

これは "0 A.D" のようにタイトルされたウィンドウ中に**every**プラグインを除外します。
`game/0ad`自体(無視例外)を除いて、焦点を当てます。
"すべてを除外する"と表現された正確に1つのプラグインの allowlist
それから1つを取除いて下さい。

##1つの宣言はプラグインツリー全体で十分です

対象パターンは各規則ファイルの階層に対して一致します
キー(`plugins/`下にあるフォルダパス)なので、ワイルドカードのように
`game/0ad*`は、そのサブツリー内のすべてのルールファイルを既にカバーしています。 ザ・オブ・ザ・
宣言はプラグインの**one**ファイル(for)にのみ表示する必要があります
たとえば`start`ファイル) — 毎回繰り返す必要はありません
ルールファイル。

## 行動

- すべての`process_text_in_background`コール(ボイス)にチェック
  ターミナル入力は、現在のウィンドウのタイトルを比較することで
  収集したすべての宣言に対して。
- すぐに活性化: ウィンドウが既に確認されているので
  検出時間、起動時間がない(とは異なります)
  ルールトリガー`while_window`の除外, 短い恵みを得る
  起動コマンドと起動コマンドの発行の間のギャップをカバーする期間
  実際に表示されるウィンドウ。
- ウィンドウが残ったら自動的に無効化します。
  規則トリガー`while_window`を扱う同じ剪定ロジック
  免責事項

##火事の確認

```bash
grep -n "ALWAYS_EXCLUDE_WHILE_WINDOW\|WHILE_WINDOW_ALWAYS_EXCLUDE_RULES" log/aura_engine.log
```

次のような行で、アクティベーションが確認されます。

```
🪟🚫 WHILE_WINDOW_ALWAYS_EXCLUDE_RULES activated for window: '0 A.D.'
```

#`exclude_rules`の関連性

`exclude_rules` (ルールオプション) とこれらの2つの属性は、
排ガスエンジン(`ACTIVE_RULE_EXCLUSIONS`)
`while_window` スコープ、ウィンドウ変更の実行) 違いは
*how*のみ 除外は武装します: 規則の発砲によって、または窓によって
一人で集中する。 両方とも同じプラグインで同じプラグインで有効にすることができます
紛争のない時間。
