> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# AURA の Bergfreunde 製品検索プラグイン

`difflib`ファジーフォールバックでSQLite FTS5(`bm25`ランキング)を使用したAURA用のオフライン対応製品カタログルックアッププラグイン。

## アーキテクチャ

- `de-DE/FUZZY_MAP_pre.py`:メニューの検出と`skip_list: ['LanguageTool']`用の`# EXAMPLE:`ヘッダーでAURAルールエントリ。
- `de-DE/product_search.py`:`execute(match_data)`のエントリーポイントは3段階のルックアップ(`FTS5 AND` -> `FTS5 OR` -> `difflib`のファジーフォールバック)を実行します。
- `import_catalog.py`: UTF-8 `.json`または`.csv`カタログフィードを`de-DE/catalog.sqlite`(`unicode61 remove_diacritics 2`)にインポートします。
- `fetch_sample_catalog.py`: Bounded `robots.txt`-compliant sitemap + JSON-LD/HTMLサンプラー (`--limit`, `--delay`, ライブフラッシュ stdout Progress `[N/LIMIT]`).

## カタログインポート(フルカタログ推奨)

JSON/CSV の分野: `sku`、`name`、`brand`、`category`、`price_eur`、`specs`、`description`、`url`。

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## 境界ライブサンプルフェッチ

小さな、率制限されたテキストサンプル(200項目、最小1.5秒遅延、保存された項目ごとにライブ進行を印刷する)をフェッチします。

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

以前に保存した URL/SKUs を再ダウンロードすることなく、追加のユニークな製品を取得するには、`--append` を渡します。

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

##ローカルCLIP検索テスト

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## ログ

ログは`PROJECT_ROOT/log/`に書かれています。
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

