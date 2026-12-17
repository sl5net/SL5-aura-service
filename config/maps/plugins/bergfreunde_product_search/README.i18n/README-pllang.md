> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Wtyczka do wyszukiwania produktów Bergfreunde dla AURA

Wtyczka do przeszukiwania katalogu produktów offline- cable dla AURA przy użyciu SQLite FTS5 (ranking `bm25`) z zadymą `difflib`.

Architektura

- `de-DE/FUZZY_MAP_pre.py`: Wpis reguły AURA z nagłówkiem `# EXAMPLE:` do wyszukiwania menu i `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: punkt końcowy `execute(match_data)` wykonujący 3-stopniową kontrolę (`FTS5 AND` - > `FTS5 OR` - > `difflib` niekontrolowany upadek).
- `import_catalog.py`: Import jakiegokolwiek katalogu UTF- 8 `.json` lub `.csv` do `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: Sitemap zgodny z `robots.txt`+ JSON- LD / HTML sampler (`--limit`, `--delay`, na żywo spłukiwany progres wyczynu `[N/LIMIT]`).

# # Katalog importu (Zalecany dla Full Catalogs)

Oczekiwane pola w JSON / CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

* * Borded Live Sample Fetch *

Wypełnia małą, ograniczoną rate- próbkę tekstu (ograniczoną do 200 pozycji, co najmniej 1,5 s opóźnienia, drukowanie postępu na żywo na zapisany element):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

Aby pobrać dodatkowe unikalne produkty bez ponownego pobierania wcześniej zapisane adresy URL / SKU, przejść `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

Lokalny test CLI

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

# # Logs

Logi są zapisywane na `PROJECT_ROOT/log/`:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

