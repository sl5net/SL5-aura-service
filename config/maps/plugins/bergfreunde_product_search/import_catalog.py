
import argparse
import csv
import json


import logging
import sqlite3
import sys

import tempfile
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = (
    "sku",
    "name",
    "brand",
    "category",
    "price_eur",
    "specs",
    "description",
    "url",
)


def resolve_project_root() -> Path:
    """Resolve AURA project root from marker file or directory layout."""
    marker = (
        Path(tempfile.gettempdir())
        / "sl5_aura"
        / "sl5net_aura_project_root"
    )
    if marker.exists():
        try:
            content = marker.read_text(encoding="utf-8").strip()
            if content:
                return Path(content)
        except OSError:
            pass
    return Path(__file__).resolve().parents[4]


def configure_logger() -> logging.Logger:
    """Configure structured logging to PROJECT_ROOT/log/import_catalog.log."""
    log_dir = resolve_project_root() / "log"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "import_catalog.log"

    logger = logging.getLogger("bergfreunde_import_catalog")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(log_file, encoding="utf-8")
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger


def normalize_record(raw: dict[str, Any]) -> dict[str, str]:
    """Return a clean string-valued product record (pure function)."""
    return {
        field: str(raw.get(field) or "").strip()
        for field in REQUIRED_FIELDS
    }


def load_records_from_json(source_path: Path) -> list[dict[str, str]]:
    """Load and normalize product records from a JSON file."""
    with source_path.open("r", encoding="utf-8") as handle:
        payload = json.load(handle)
    raw_items = (
        payload.get("products", [])
        if isinstance(payload, dict)
        else payload
    )
    if not isinstance(raw_items, list):
        raise ValueError("JSON catalog must be a list or contain 'products'.")
    return [
        normalize_record(item)
        for item in raw_items
        if isinstance(item, dict)
    ]


def load_records_from_csv(source_path: Path) -> list[dict[str, str]]:
    """Load and normalize product records from a UTF-8 CSV file."""
    with source_path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        return [normalize_record(row) for row in reader]


def load_catalog_records(source_path: Path) -> list[dict[str, str]]:
    """Dispatch catalog loading based on file extension."""
    suffix = source_path.suffix.lower()
    if suffix == ".json":
        return load_records_from_json(source_path)
    if suffix == ".csv":
        return load_records_from_csv(source_path)
    raise ValueError(f"Unsupported catalog extension: {suffix}")



def deduplicate_by_sku(
    records: list[dict[str, str]],
) -> list[dict[str, str]]:
    """Return records deduplicated by non-empty SKU preserving order (pure)."""
    seen: set[str] = set()
    unique: list[dict[str, str]] = []
    for record in records:
        sku = record.get("sku", "")
        if not sku or not record.get("name") or sku in seen:
            continue
        seen.add(sku)
        unique.append(record)
    return unique


def rebuild_sqlite_index(
    db_path: Path,
    records: list[dict[str, str]],
) -> int:
    """Create or replace SQLite tables and rebuild FTS5 search index."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    unique_records = deduplicate_by_sku(records)
    rows = [
        tuple(record[field] for field in REQUIRED_FIELDS)
        for record in unique_records
    ]    
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL UNIQUE,
                name TEXT NOT NULL,
                brand TEXT NOT NULL,
                category TEXT NOT NULL,
                price_eur TEXT NOT NULL,
                specs TEXT NOT NULL,
                description TEXT NOT NULL,
                url TEXT NOT NULL
            )
            """
        )
        conn.execute(
            """
            CREATE VIRTUAL TABLE IF NOT EXISTS products_fts USING fts5(
                name,
                brand,
                category,
                specs,
                description,
                content='products',
                content_rowid='id',
                tokenize='unicode61 remove_diacritics 2'
            )
            """
        )
        conn.execute("DELETE FROM products")
        conn.executemany(
            """
            INSERT INTO products (
                sku, name, brand, category, price_eur, specs, description, url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )
        conn.execute(
            "INSERT INTO products_fts(products_fts) VALUES('rebuild')"
        )
        conn.commit()
    return len(rows)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for catalog import."""
    base_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Import CSV/JSON product catalog into SQLite FTS5."
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=base_dir / "demo_products.json",
        help="Path to source JSON or CSV catalog file.",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=base_dir / "de-DE" / "catalog.sqlite",
        help="Target SQLite database path.",
    )
    return parser.parse_args()


def main() -> int:
    """Run catalog import and log summary."""
    logger = configure_logger()
    args = parse_args()
    try:
        records = load_catalog_records(args.source)
        count = rebuild_sqlite_index(args.db, records)
    except (OSError, ValueError, sqlite3.Error, json.JSONDecodeError) as exc:

        logger.error("Catalog import failed: %s", exc)
        print(f"Catalog import failed: {exc}", file=sys.stderr)
        return 1
    logger.info(
        "Imported %d products from %s into %s",
        count,
        args.source,
        args.db,
    )
    print(f"Imported {count} products into {args.db}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
