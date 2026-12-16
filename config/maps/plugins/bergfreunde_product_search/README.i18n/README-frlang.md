> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Bergfreunde Plugin de recherche de produit pour AURA

Module de recherche de catalogue de produits hors ligne pour AURA utilisant SQLite FTS5 (classement `bm25`) avec un retour flou `difflib`.

Architecture

- `de-DE/FUZZY_MAP_pre.py`: entrée de la règle AURA avec l'en-tête `# EXAMPLE:` pour la découverte de menus et `skip_list: ['LanguageTool']`.
- `de-DE/product_search.py`: Point d'entrée `execute(match_data)` effectuant une recherche en trois étapes (`FTS5 AND` -> `FTS5 OR` -> `difflib` fuzzy fallback).
- `import_catalog.py`: Importe tout flux de catalogue UTF-8 `.json` ou `.csv` dans `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`).
- `fetch_sample_catalog.py` : plan du site conforme à `robots.txt` et échantillonneur JSON-LD/HTML (`--limit`, `--delay`, progression en continu de Sddout `[N/LIMIT]`).

## Importation de catalogue (Recommandé pour les catalogues complets)

Champs attendus dans JSON/CSV: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Collecte d'échantillons vivants

Fetches un petit échantillon de texte à taux limité (composé de 200 éléments, délai minimum de 1,5s, impression en direct par élément sauvegardé) :

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

Pour récupérer d'autres produits uniques sans re-télécharger les URLs/SKU précédemment enregistrées, passez `--append`:

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

## Test local de recherche de l'ICL

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## Registres

Les journaux sont écrits sur `PROJECT_ROOT/log/` :
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

