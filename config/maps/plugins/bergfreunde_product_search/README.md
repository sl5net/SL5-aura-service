
# Bergfreunde Product Search Plugin for AURA

Offline-capable product catalog lookup plugin for AURA using SQLite FTS5 (`bm25` ranking) with a `difflib` fuzzy fallback.

## Architecture

- `de-DE/FUZZY_MAP_pre.py`: AURA rule entry with `# EXAMPLE:` header for menu discovery and `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: `execute(match_data)` entrypoint performing 3-stage lookup (`FTS5 AND` -> `FTS5 OR` -> `difflib` fuzzy fallback).
- `import_catalog.py`: Imports any UTF-8 `.json` or `.csv` catalog feed into `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: Bounded `robots.txt`-compliant sitemap + JSON-LD/HTML sampler (`--limit`, `--delay`, live flushed stdout progress `[N/LIMIT]`).

## Catalog Import (Recommended for Full Catalogs)

Expected fields in JSON/CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Bounded Live Sample Fetch

Fetches a small, rate-limited text sample (capped at 200 items, minimum 1.5s delay, printing live progress per saved item):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

To fetch additional unique products without re-downloading previously saved URLs/SKUs, pass `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

## Local CLI Search Test

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## Logs

Logs are written to `PROJECT_ROOT/log/`:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
```

