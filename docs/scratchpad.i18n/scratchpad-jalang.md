> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# AURAレビュースクラッチパッド

指示されたテキストを対象ウィンドウに注入する前に、言語ツールの提案を検査および適用するためのバッファを見直します。

## 制御とショートカット

##ショートカットモード(`Tab`サイクル)
`Tab` (提案が見える場合) を押すか、`[Tab: ...]` ボタンを押して、モードをサイクルします。
- **Direct** (`[Tab: 0-9]`): 直接`0`-`9`を押して下さい。
- **Alt**(`[Tab: Alt+0-9]`):`Alt+0`-`Alt+9`(`Option`)を押します。
- **NumPad** (`[Tab: NumPad]`): NumPad の数字 `0`-`9` を押して下さい。

選択した`shortcut_mode`と`enter_submits`の好みは`data/_scratchpad/state.json`で主張されます。

##提案&アクションキー
- **`1`-`8`**: 対応する LanguageTool 提案ボタン(マウスでクリック可能、複数の行に自動的にラップするボタン)を適用します。
- **`9` (`All`)**: 各試合の最初の交換を行います。 置換可能なマッチが複数ある場合にのみ、ヒントボタンの横にあるトップヘッダー行に表示されます。
- **`0` (`All & Inject`)**: 各試合の最初の置換を適用し、テキストを注入し、閉じます。 マッチが存在しない場合、ヘッダーは`alt`モードまたは`Inject & Close`で`Alt+0: Inject`を表示します。
- **`Enter` / `Ctrl+Enter`(`Cmd+Enter` on macOS)**:インジェクションとクローズ(左上のヒントボタンをクリックすると、`Enter`が新規ラインを投稿またはインサートするかどうかを切り替えることができます)。
- **`Esc`/`Discard`**: 注入なしでスクラッチパッドを閉めて下さい。

## ルーティング&ルール行動
- **設定**:`SCRATCHPAD_REVIEW_MODE_ENABLED`(`True`/`False`)、`DEV_MODE = 1`(`AURA_SELF_TEST_RUNNING`)、`SCRATCHPAD_INITIAL_LT_MODE`(`"sync"`)、`"async"`(`"async"`)

- **`FUZZY_MAP_pre` フルマッチ**:スクラッチパッドをバイパスし、直接注入します(コマンドとフォームフィールドに便利です)。
- **正常なスピーチ及び`FUZZY_MAP`**: レビューモードを有効にすると、Scratchpadに開くか、または追加します。
- **CLI/API (`output_dir_override`)**: `/process_cli` リクエストは Scratchpad をバイパスし、出力ファイルを直接書きます。

## クロスプラットフォームノート
- **修飾キー** (`scripts/py/func/scratchpad/modifier_state.py`): 純粋な`is_ctrl_pressed`と`is_alt_pressed`ヘルパーは、プラットフォームごとに`Control`と`Alt`をマップします(Linux `Mod1` Alt、Windows `0x20000` NumLock `0x0008`, macOS `0x0008` コマンドを Ctrl と `0x0010` Option を Alt に無視しながら Alt します。
- **ボタンカラー**(`scripts/py/func/scratchpad/create_action_button.py`):`tk.Button`はLinux / Windowsで変更されず、macOSでクリック可能な`tk.Label`を使用するので、カスタムダークテーマカラーはAqua Tkの下で読みやすくなります。
- **UIフォント**(`scripts/py/func/scratchpad/ui_font.py`): 純粋な`resolve_ui_font_family`と`get_ui_font`ヘルパーは、Linux、Windowsの`"Segoe UI"`、macOSの`"Helvetica"`でXINLINECODEXを返します。
- macOS と Windows のコードパスは、ユニットテスト用の explicit `platform` パラメータで分離され、それらのオペレーティングシステムでまだランタイムテストされていない。

## 既知の制限
- **Linux/X11**で色絵文字レンダリング: X11 の Tcl/Tk `8.6.16` には、フォント構成フォールバックに応じて、`tkinter.Text` 内でレンダリングする限定色の emoji があります。 非BMP UTF-8文字(`U+1F5E3`など)は内部で保存され、ターゲットウィンドウに正しく注入されます。

