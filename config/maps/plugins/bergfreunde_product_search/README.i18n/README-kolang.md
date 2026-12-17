> ℹ️ *This is a machine-translated document. In case of discrepancies, refer to the [original document](../README.md).*


# Bergfreunde 제품 검색 플러그인 AURA

SQLite FTS5 (`bm25` 순위)를 사용하여 AURA 용 오프라인 캡블 제품 카탈로그가 플러그인을 `difflib` fuzzy fallback.

## 건축

- `de-DE/FUZZY_MAP_pre.py` : 메뉴 발견 및 `skip_list: ['LanguageTool']`에 대한 `# EXAMPLE:` 헤더가있는 AURA 규칙 항목.
- `de-DE/product_search.py`: `execute(match_data)` 엔트리포인트 3단 뷰업(`FTS5 AND` -> `FTS5 OR` -> `difflib` 퓨지 폴백).
- `import_catalog.py` : `.json` 또는 `.csv` 카탈로그 피드를 `de-DE/catalog.sqlite` (`unicode61 remove_diacritics 2`)로 가져 오기.
- `fetch_sample_catalog.py` : Bounded `robots.txt`-compliant 사이트 맵 + JSON-LD / HTML 샘플러 (`--limit`, `--delay`, 라이브 플러시 stdout 진행 `[N/LIMIT]`).

## 카탈로그 가져 오기 (전체 카탈로그에 대한 권장)

JSON/CSV에 있는 예상된 분야: `sku`, `name`, `brand`, `category`, `price_eur`, `specs`, `description`, `url`.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source path/to/catalog.json
```

## Bounded 라이브 샘플 Fetch

작은, 속도 제한 텍스트 샘플 (200 항목, 최소 1.5s 지연, 저장 된 항목 당 라이브 진행을 캡처) :

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 100
```

이전에 저장된 URL/SKUs를 다시 다운로드하지 않고 추가 고유 제품을 넣으려면 `--append`를 통과하십시오.

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/fetch_sample_catalog.py --limit 200 --append
```

```bash
PYTHONUTF8=1 python3 config/maps/plugins/bergfreunde_product_search/import_catalog.py --source config/maps/plugins/bergfreunde_product_search/sampled_products.json
```

## Local CLI 검색 테스트

```bash
PYTHONUTF8=1 PYTHONPATH=config/maps/plugins/bergfreunde_product_search/de-DE python3 -c "import product_search as p; print(p.execute({'original_text':'Skihose 22000'}))"
```

## 로그인

로그는 `PROJECT_ROOT/log/`로 작성됩니다.
- `fetch_sample_catalog.log`
- `import_catalog.log`
- `product_search.log`
__CODE_BLOCK_0__

