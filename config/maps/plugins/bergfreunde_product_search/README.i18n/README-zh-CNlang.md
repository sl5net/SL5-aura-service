> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Bergfreunde AURA 产品搜索插件

AURA使用SQLite FTS5(`bm25`排名)的脱机产品目录查询插件,并有`difflib`模糊回放.

□ 建筑

- `de-DE/FUZZY_MAP_pre.py`:AURA规则条目,带有`# EXAMPLE:`标题用于菜单发现和`skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`:`execute(match_data)`入场点进行三级取景(`FTS5 AND` - > XINLINLINECODE6X - > XINLINLINECODE7X模糊回落).
- `import_catalog.py`:将任何UTF-8 `.json`或`.csv`目录输入`de-DE/catalog.sqlite`(`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: Brounded `robots.txt`-兼容站点地图 + JSON-LD/HTML采样器(`--limit`,`--delay`,活取冲出出进取 `[N/LIMIT]`).

□ Catalog 导入( 推荐为全目录)

JSON/CSV中的预期字段:`sku`,`name`,`brand`,`category`,`price_eur`,`specs`,`description`,`url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

□ Bondered活取样本

获取一个小的、限速的文本样本( 封顶为200项, 最少为1.5s延后, 打印每个已保存项的活的进度 ):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

□ 本地 CLI 搜索测试

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

□ 日志

日志被写入到 `PROJECT_ROOT/log/` :
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

