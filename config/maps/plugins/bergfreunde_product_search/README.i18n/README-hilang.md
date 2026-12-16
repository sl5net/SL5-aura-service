> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


AURA के लिए # Bergfreunde उत्पाद खोज प्लगइन

एक `difflib` फजी गिरावट के साथ SQLite FTS5 (XINlineCODE0X रैंकिंग) का उपयोग करके AURA के लिए ऑफलाइन-केबल उत्पाद सूची लुकअप प्लगइन।

## आर्किटेक्चर

- `de-DE/FUZZY_MAP_pre.py`: मेनू खोज और `skip_list: ['LanguageTool']` के लिए `# EXAMPLE:` हेडर के साथ AURA नियम प्रविष्टि।
- `de-DE/product_search.py`: `execute(match_data)` प्रवेश बिंदु 3-चरण लुकअप (`FTS5 AND` -> `FTS5 OR` -> `difflib` फजी पतनबैक) प्रदर्शन।
- `import_catalog.py`: किसी भी UTF-8 `.json` या `.csv` कैटलॉग को `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`) में आयात करता है।
- `fetch_sample_catalog.py`: बाउंड `robots.txt`-compliant sitemap + JSON-LD/HTML नमूनाr (`--limit`, `--delay`, लाइव फ्लश्ड स्टडआउट प्रगति `[N/LIMIT]`)।

## कैटलॉग आयात (पूर्ण कैटलॉग के लिए सिफारिश)

JSON / CSV में अपेक्षित फ़ील्ड: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `description`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`, `url`

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Bounded Live Sample Fetch

एक छोटा, दर-सीमित पाठ नमूना (200 आइटम पर कैप्ड, न्यूनतम 1.5s देरी, प्रति बचाया आइटम मुद्रण लाइव प्रगति):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

पहले सेव किए गए URL/SKUs को पुनः डाउनलोड किए बिना अतिरिक्त अद्वितीय उत्पाद प्राप्त करने के लिए, `--append` पास करें:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

## Local CLI खोज Test

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## लॉग

लॉग `PROJECT_ROOT/log/` को लिखा गया है:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

