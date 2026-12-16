> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Complemento de búsqueda de productos Bergfreunde para AURA

Complemento de búsqueda de catálogo de productos sin conexión para AURA utilizando SQLite FTS5 (clasificación `bm25`) con un respaldo difuso `difflib`.

## Arquitectura

- `de-DE/FUZZY_MAP_pre.py`: entrada de regla AURA con encabezado `# EXAMPLE:` para descubrimiento de menú y `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: punto de entrada `execute(match_data)` que realiza una búsqueda de 3 etapas (`FTS5 AND` -> `FTS5 OR` -> `difflib` respaldo difuso).
- `import_catalog.py`: Importa cualquier fuente de catálogo UTF-8 `.json` o `.csv` a `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: mapa del sitio limitado compatible con `robots.txt` + muestra JSON-LD/HTML (`--limit`, `--delay`, progreso de salida estándar en vivo `[N/LIMIT]`).

## Importación de catálogos (recomendado para catálogos completos)

Campos esperados en JSON/CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Bounded Live Sample Fetch

Señala una pequeña muestra de texto limitada por tarifas (capped at 200 items, minimum 1.5s delay, printing live progress per save item):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

Para buscar productos únicos adicionales sin recargar URLs/SKUs previamente guardadas, pase `--append`:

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

Los registros están escritos a `PROJECT_ROOT/log/`:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

