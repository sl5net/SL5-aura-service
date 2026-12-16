> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


AURA ـﻟ Bergfreunde ﺕﺎﺠﺘﻨﻤﻟﺍ ﻦﻋ ﺚﺤﺒﻠﻟ ﺪﻋﺎﺴﻤﻟﺍ ﺞﻣﺎﻧﺮﺒﻟﺍ #

.`difflib` ﺾﻣﺎﻏ ﻲﻃﺎﻴﺘﺣﺍ ﻊﻣ (`bm25` ﻒﻴﻨﺼﺗ) SQLite FTS5

ﻥﺎﻴﻨﺑ ##

- `de-DE/FUZZY_MAP_pre.py`: ﺓﺪﻋﺎﻗ ﻝﺎﺧﺩﺇ AURA ﺱﺃﺭ ﻊﻣ `# EXAMPLE:` ﻭ ﺔﻤﺋﺎﻘﻟﺍ ﻑ
- `de-DE/product_search.py`: ﻝﻮﺧﺩ ﺔﻄﻘﻧ ﻡﻮﻘﺗ `execute(match_data)` ﻞﺣﺍﺮﻣ ﺙﻼ﻿ﺛ ﻰﻠﻋ ﺚﺤﺑ ءﺍ
- `import_catalog.py`: ﺝﻮﻟﺎﺘﻛ ﺰﺟﻮﻣ ﻱﺃ ﺩﺍﺮﻴﺘﺳﺍ UTF-8 `.json` ﻭﺃ XIN
- `fetch_sample_catalog.py`: ﻊﻣ ﺔﻘﻓﺍﻮﺘﻤﻟﺍ ﻊﻗﻮﻤﻟﺍ ﺔﻄﻳﺮﺧ `robots.txt` + ﺕﺎﻨﻴﻋ

(ﺔﻠﻣﺎﻜﻟﺍ ﺕﺎﺟﻮﻟﺎﺘﻜﻠﻟ ﻪﺑ ﻰﺻﻮﻣ) ﺝﻮﻟﺎﺘﻜﻟﺍ ﺩﺍﺮﻴﺘﺳﺍ ##

.JSON/CSV: `sku`، `name`، `brand`، XINLINEC

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

# Bounded Live Sample Fetch

(أ) عينة نصية صغيرة ومحدودة الأسعار (مجهزة بـ 200 بند، والحد الأدنى من التأخير البالغ 1.5 بندا، وطباعة التقدم المحرز في كل بند منقذ):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

لاستقبال منتجات فريدة إضافية دون إعادة تحميلها من قبل على وحدات خفض الانبعاثات/الوحدات المملوكة للوحدات، تمرير `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

ﻲﻠﺤﻤﻟﺍ CLI ﺚﺤﺑ ﺭﺎﺒﺘﺧﺍ ##

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

ﺕﻼ﻿ﺠﺴﻟﺍ ##

                             :`PROJECT_ROOT/log/` ﻰﻟﺇ ﺕﻼ﻿ﺠﺴﻟﺍ ﺔﺑﺎﺘﻛ ﻢﺘﺗ
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

