> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Bergfreunde Produktsuch-Plugin für AURA

Offline-fähiges Produktkatalog-Such-Plugin für AURA mit SQLite FTS5 (`bm25`-Ranking) mit einem `difflib`-Fuzzy-Fallback.

## Architektur

- `de-DE/FUZZY_MAP_pre.py`: AURA-Regeleintrag mit `# EXAMPLE:`-Header für die Menüerkennung und `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: `execute(match_data)`-Einstiegspunkt, der eine dreistufige Suche durchführt (`FTS5 AND` -> `FTS5 OR` -> `difflib` Fuzzy-Fallback).
- `import_catalog.py`: Importiert jeden UTF-8 `.json`- oder `.csv`-Katalog-Feed in `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: Begrenzte `robots.txt`-kompatible Sitemap + JSON-LD/HTML-Sampler (`--limit`, `--delay`, Live-Flush-Standard-Fortschritt `[N/LIMIT]`).

## Katalogimport (empfohlen für vollständige Kataloge)

Erwartete Felder in JSON/CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Bounded Live Sample Fetch

Holt ein kleines, ratenbegrenztes Textbeispiel (begrenzt auf 200 Elemente, minimale 1,5s Verzögerung, Drucken von Live-Fortschritt pro gespeichertem Element):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

Um zusätzliche einzigartige Produkte abzurufen, ohne zuvor gespeicherte URLs/SKUs erneut herunterzuladen, übergeben Sie `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

## Lokaler CLI-Suchtest

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## Protokolle

Protokolle werden in `PROJECT_ROOT/log/` geschrieben:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

