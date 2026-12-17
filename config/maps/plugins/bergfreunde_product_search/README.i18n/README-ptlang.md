> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Bergfreunde Product Search Plugin para AURA

Plug-in de pesquisa de catálogo de produtos off-line para AURA usando SQLite FTS5 (`bm25` ranking) com um retorno fuzzy `difflib`.

# # Arquitetura

- `de-DE/FUZZY_MAP_pre.py`: Entrada de regra AURA com cabeçalho `# EXAMPLE:` para descoberta de menu e `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: `execute(match_data)` ponto de entrada realizando a pesquisa de 3 estágios (`FTS5 AND` -> `FTS5 OR` -> `difflib` fuzzy fallback).
- `import_catalog.py`: Importa qualquer fonte de catálogo UTF-8 `.json` ou `.csv` para `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py`: Mapa do site compatível com `robots.txt` + Amostrador JSON-LD/HTML (`--limit`, `--delay`, progresso do stdout com rubor vivo `[N/LIMIT]`).

# # Importação de Catálogo (Recomendado para Catálogos Completos)

Campos esperados em JSON/CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

# # Busca de amostras ao vivo limitada

Fetches uma amostra de texto pequena, limitada por taxa (capped em 200 itens, atraso mínimo de 1,5s, impressão de progresso ao vivo por item salvo):

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

Para obter produtos exclusivos adicionais sem voltar a baixar URLs/SKUs previamente salvos, passe `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

# # Teste de busca CLI local

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

# # Diários

Os logs são escritos em `PROJECT_ROOT/log/`:
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

