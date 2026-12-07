> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../scratchpad.md).*

# タブ切り替え:

# 代替: 1-9
## Alt+9 がすべてのボタンを起動します

# タブ: 1-9
## 9 はすべてのボタンを起動します

# テンキー: 1-9
## NumPad+9 がすべてのボタンを起動します

## ルーティング&ルール行動
- **設定**:`SCRATCHPAD_REVIEW_MODE_ENABLED`(`True`/`False`)、`DEV_MODE = 1`(`AURA_SELF_TEST_RUNNING`)、`SCRATCHPAD_INITIAL_LT_MODE`(`"sync"`)、`"async"`(`"async"`)

- **`FUZZY_MAP_pre` フルマッチ**:スクラッチパッドをバイパスし、直接注入します(コマンドとフォームフィールドに便利です)。
- **正常なスピーチ及び`FUZZY_MAP`**: レビューモードを有効にすると、Scratchpadに開くか、または追加します。
- **CLI/API (`output_dir_override`)**: `/process_cli` リクエストは Scratchpad をバイパスし、出力ファイルを直接書きます。

