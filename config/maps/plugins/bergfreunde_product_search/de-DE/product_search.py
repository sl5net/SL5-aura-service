
import difflib
import logging
import re
import sqlite3
import tempfile
from pathlib import Path
from typing import Any

DB_PATH = Path(__file__).resolve().parent / "catalog.sqlite"
DEFAULT_LIMIT = 3
FUZZY_THRESHOLD = 0.52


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
    return Path(__file__).resolve().parents[5]


def configure_logger() -> logging.Logger:
    """Configure structured logging to PROJECT_ROOT/log/product_search.log."""
    log_dir = resolve_project_root() / "log"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "product_search.log"

    logger = logging.getLogger("bergfreunde_product_search")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(log_file, encoding="utf-8")
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger


def extract_query(match_data: dict[str, Any]) -> str:
    """Extract normalized product query from AURA match_data (pure)."""
    match_obj = match_data.get("regex_match_obj")
    if match_obj is not None:
        try:
            captured = match_obj.group(1)
            if isinstance(captured, str) and captured.strip():
                return captured.strip()
        except IndexError:
            pass
    original = match_data.get("original_text", "")
    return str(original).strip()


def tokenize_query(raw_query: str) -> list[str]:
    """Split raw query into clean alphanumeric tokens for FTS5 (pure)."""
    return re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ_-]+", raw_query.lower())


def build_fts_match_expression(
    tokens: list[str],
    require_all: bool = True,
) -> str:
    """Build safe FTS5 prefix-match expression from tokens (pure)."""
    cleaned = [t.replace('"', "") for t in tokens if t.replace('"', "")]
    if not cleaned:
        return ""
    operator = " AND " if require_all else " OR "
    return operator.join(f'"{token}"*' for token in cleaned)


def row_to_dict(row: sqlite3.Row) -> dict[str, str]:
    """Convert sqlite3.Row into a plain string dictionary (pure)."""
    return {key: str(row[key]) for key in row.keys()}


def query_fts(
    conn: sqlite3.Connection,
    fts_expr: str,
    limit: int = DEFAULT_LIMIT,
) -> list[dict[str, str]]:
    """Query FTS5 index ordered by BM25 relevance."""
    if not fts_expr:
        return []
    cursor = conn.execute(
        """
        SELECT p.sku, p.name, p.brand, p.category,
               p.price_eur, p.specs, p.description, p.url
        FROM products_fts
        JOIN products p ON p.id = products_fts.rowid
        WHERE products_fts MATCH ?
        ORDER BY bm25(products_fts)
        LIMIT ?
        """,
        (fts_expr, limit),
    )
    return [row_to_dict(row) for row in cursor.fetchall()]


def score_fuzzy_row(query: str, product: dict[str, str]) -> float:
    """Compute fuzzy similarity score between query and product (pure)."""
    q_norm = query.lower().strip()
    candidates = (
        product.get("name", "").lower(),
        f"{product.get('brand', '')} {product.get('name', '')}".lower(),
        product.get("category", "").lower(),
        product.get("specs", "").lower(),
    )
    return max(
        (
            difflib.SequenceMatcher(None, q_norm, candidate).ratio()
            for candidate in candidates
            if candidate
        ),
        default=0.0,
    )


def search_fuzzy_fallback(
    conn: sqlite3.Connection,
    query: str,
    limit: int = DEFAULT_LIMIT,
    threshold: float = FUZZY_THRESHOLD,
) -> list[dict[str, str]]:
    """Fallback similarity search when FTS5 yields zero matches."""
    cursor = conn.execute(
        """
        SELECT sku, name, brand, category,
               price_eur, specs, description, url
        FROM products
        """
    )
    all_rows = [row_to_dict(row) for row in cursor.fetchall()]
    scored = [(score_fuzzy_row(query, row), row) for row in all_rows]
    ranked = sorted(
        (pair for pair in scored if pair[0] >= threshold),
        key=lambda pair: pair[0],
        reverse=True,
    )
    return [row for _, row in ranked[:limit]]


def search_products(
    db_path: Path,
    query: str,
    limit: int = DEFAULT_LIMIT,
) -> list[dict[str, str]]:
    """Search catalog via FTS5 (AND -> OR) with fuzzy fallback."""
    tokens = tokenize_query(query)
    with sqlite3.connect(db_path) as conn:
        conn.row_factory = sqlite3.Row
        strict_expr = build_fts_match_expression(tokens, require_all=True)
        hits = query_fts(conn, strict_expr, limit=limit)
        if hits:
            return hits
        broad_expr = build_fts_match_expression(tokens, require_all=False)
        hits = query_fts(conn, broad_expr, limit=limit)
        if hits:
            return hits
        return search_fuzzy_fallback(conn, query, limit=limit)


def format_product_response(
    products: list[dict[str, str]],
    query: str,
) -> str:
    """Format matching product records into support-ready text (pure)."""
    if not products:
        return f"No matching product found for '{query}'."
    lines = []

    for item in products:
        brand = item["brand"]
        name = item["name"]
        title = (
            name
            if not brand or name.lower().startswith(brand.lower())
            else f"{brand} {name}"
        )
        price = item["price_eur"]
        price_text = (
            f"{price} EUR"
            if price and price[0].isdigit() and "out of stock" not in price
            else price or "N/A"
        )
        summary = (
            f"{title} ({item['category']}) - {price_text} | "
            f"Specs: {item['specs']} | {item['description']} | {item['url']}"
        )
        lines.append(summary)
    return "\n".join(lines)


def execute(match_data: dict[str, Any]) -> str:
    """Entry point invoked by AURA on_match_exec."""
    logger = configure_logger()
    query = extract_query(match_data)
    if not query:
        return "Please provide a product name or keyword."
    if not DB_PATH.exists():
        logger.warning("Catalog database missing at %s", DB_PATH)
        return (
            "Product catalog database not initialized. "
            "Run import_catalog.py."
        )
    try:
        hits = search_products(DB_PATH, query)
    except sqlite3.Error as exc:
        logger.error("Product search failed for '%s': %s", query, exc)
        return "Product search failed due to a database error."
    logger.info("Query '%s' returned %d match(es)", query, len(hits))
    return format_product_response(hits, query)
