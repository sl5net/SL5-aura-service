
import argparse
import gzip
import json
import html
import logging


import re
import sys
import tempfile

import time
import urllib.robotparser
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

USER_AGENT = "AURA-Demo-Catalog-Sampler/1.0 (+local-noncommercial-demo)"
MAX_SAFE_LIMIT = 200
MIN_SAFE_DELAY = 1.5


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
    """Configure structured logging to PROJECT_ROOT/log."""
    log_dir = resolve_project_root() / "log"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "fetch_sample_catalog.log"

    logger = logging.getLogger("bergfreunde_fetch_sample")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.FileHandler(log_file, encoding="utf-8")
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger



def clean_text(value: Any) -> str:
    """Unescape HTML entities, collapse whitespace, and strip (pure)."""
    if value is None:
        return ""
    unescaped = html.unescape(str(value))
    return re.sub(r"\s+", " ", unescaped).strip()


def parse_sitemap_urls(raw_bytes: bytes) -> tuple[list[str], list[str]]:
    """Parse sitemap XML (plain or gzip) into (sitemaps, page_urls)."""
    data = (
        gzip.decompress(raw_bytes)
        if raw_bytes[:2] == b"\x1f\x8b"
        else raw_bytes
    )
    root = ET.fromstring(data)
    sub_sitemaps: list[str] = []
    page_urls: list[str] = []
    for elem in root.iter():
        tag = elem.tag.lower()
        if tag.endswith("sitemap"):
            loc = next(
                (c.text.strip() for c in elem if c.tag.lower().endswith("loc") and c.text),
                "",
            )
            if loc:
                sub_sitemaps.append(loc)
        elif tag.endswith("url"):
            loc = next(
                (c.text.strip() for c in elem if c.tag.lower().endswith("loc") and c.text),
                "",
            )
            if loc:
                page_urls.append(loc)
    return sub_sitemaps, page_urls







def collect_json_ld_by_type(
    node: Any,
    target_types: set[str],
) -> list[dict[str, Any]]:
    """Recursively collect JSON-LD dicts matching any type (pure)."""
    found: list[dict[str, Any]] = []
    if isinstance(node, list):
        for item in node:
            found.extend(collect_json_ld_by_type(item, target_types))
    elif isinstance(node, dict):
        node_type = node.get("@type")
        types = node_type if isinstance(node_type, list) else [node_type]
        if any(str(t).lower() in target_types for t in types if t):
            found.append(node)
        if "@graph" in node:
            found.extend(
                collect_json_ld_by_type(node["@graph"], target_types)
            )
    return found


def extract_json_ld_nodes(soup: BeautifulSoup) -> list[Any]:
    """Parse all valid JSON-LD payloads from HTML script tags."""
    payloads: list[Any] = []
    for tag in soup.find_all("script", attrs={"type": "application/ld+json"}):
        raw = tag.string or tag.get_text() or ""
        if not raw.strip():
            continue
        try:
            payloads.append(json.loads(raw))
        except json.JSONDecodeError:
            continue
    return payloads


def extract_breadcrumb_category(payloads: list[Any]) -> str:
    """Extract category hierarchy from BreadcrumbList JSON-LD (pure)."""
    breadcrumbs = collect_json_ld_by_type(payloads, {"breadcrumblist"})
    for crumb in breadcrumbs:
        elements = crumb.get("itemListElement")
        if not isinstance(elements, list):
            continue
        ordered = sorted(
            (e for e in elements if isinstance(e, dict)),
            key=lambda e: int(e.get("position") or 0),
        )
        names = [clean_text(e.get("name")) for e in ordered if e.get("name")]
        if len(names) > 2:
            return " > ".join(names[1:-1])
    return ""


def extract_html_specs(soup: BeautifulSoup, sku: str) -> str:
    """Extract technical attribute pairs from dt.attr-title/dd.attr-value."""
    specs: list[str] = []
    for dt in soup.select("dt.attr-title"):
        dd = dt.find_next_sibling("dd")
        if dd is None or dd.find("button") is not None:
            continue
        key = clean_text(dt.get_text(" ", strip=True)).rstrip(":")
        val = clean_text(dd.get_text(" ", strip=True))
        if key and val and val != sku:
            specs.append(f"{key}: {val}")
    return "; ".join(specs[:10])


def first_offer_dict(item: dict[str, Any]) -> dict[str, Any]:
    """Return primary offer dictionary from JSON-LD product node (pure)."""
    offers = item.get("offers")
    if isinstance(offers, list):
        return next((o for o in offers if isinstance(o, dict)), {})
    return offers if isinstance(offers, dict) else {}


def build_product_record(
    html_text: str,
    page_url: str,
) -> dict[str, str] | None:
    """Extract normalized product record from ProductGroup/Product/HTML."""
    soup = BeautifulSoup(html_text, "html.parser")
    payloads = extract_json_ld_nodes(soup)
    groups = collect_json_ld_by_type(payloads, {"productgroup"})
    products = collect_json_ld_by_type(payloads, {"product"})
    if not groups and not products:
        return None

    group = groups[0] if groups else {}
    variants = group.get("hasVariant")
    variant = (
        variants[0]
        if (
            isinstance(variants, list)
            and variants
            and isinstance(variants[0], dict)
        )
        else {}
    )
    product = products[0] if products else {}

    brand_raw = group.get("brand") or product.get("brand")
    brand = (
        clean_text(brand_raw.get("name"))
        if isinstance(brand_raw, dict)
        else clean_text(brand_raw)
    )
    offer = (
        first_offer_dict(variant)
        or first_offer_dict(product)
        or first_offer_dict(group)
    )
    raw_price = offer.get("price")
    if raw_price is None or raw_price == "":
        raw_price = offer.get("lowPrice")
    availability = clean_text(offer.get("availability")).lower()
    price_eur = (
        "0 (out of stock)"
        if "outofstock" in availability and str(raw_price) in ("0", "0.0", "")
        else clean_text(raw_price)
    )
    sku = clean_text(
        variant.get("sku")
        or group.get("productGroupID")
        or product.get("sku")
        or page_url
    )
    name = clean_text(
        group.get("name") or product.get("name") or variant.get("name")
    )
    if not name:
        return None

    description = clean_text(
        group.get("description") or product.get("description")
    )[:320]
    category = extract_breadcrumb_category(payloads) or clean_text(
        product.get("category")
    )
    specs = extract_html_specs(soup, sku)
    return {
        "sku": sku,
        "name": name,
        "brand": brand,
        "category": category,
        "price_eur": price_eur,
        "specs": specs,
        "description": description,
        "url": clean_text(group.get("url") or product.get("url") or page_url),
    }






def load_robots_parser(
    session: requests.Session,
    base_url: str,
) -> urllib.robotparser.RobotFileParser | None:
    """Fetch and parse robots.txt; return None if blocked or unreachable."""
    parsed = urlparse(base_url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    resp = session.get(robots_url, timeout=10)
    if resp.status_code in (403, 429):
        return None
    rp = urllib.robotparser.RobotFileParser()
    if resp.status_code == 200:
        rp.parse(resp.text.splitlines())
    else:
        rp.allow_all = True
    return rp



def collect_candidate_urls(
    session: requests.Session,
    rp: urllib.robotparser.RobotFileParser,
    sitemap_url: str,
    max_urls: int,
    delay: float,
    url_filter: str,
    skip_urls: set[str] | None = None,
) -> list[str]:
    """Collect bounded candidate URLs from sitemap index or urlset."""
    if not rp.can_fetch(USER_AGENT, sitemap_url):
        return []
    known = skip_urls or set()
    resp = session.get(sitemap_url, timeout=15)
    resp.raise_for_status()
    sub_sitemaps, direct_urls = parse_sitemap_urls(resp.content)

    pattern = re.compile(url_filter, re.IGNORECASE) if url_filter else None
    candidates = [
        u
        for u in direct_urls
        if u not in known
        and (not pattern or pattern.search(u))
        and rp.can_fetch(USER_AGENT, u)
    ]
    if len(candidates) >= max_urls:
        return candidates[:max_urls]

    for child_url in sub_sitemaps:
        if len(candidates) >= max_urls:
            break
        if not rp.can_fetch(USER_AGENT, child_url):
            continue
        time.sleep(delay)
        child_resp = session.get(child_url, timeout=15)
        if child_resp.status_code != 200:
            continue
        _, child_pages = parse_sitemap_urls(child_resp.content)
        for page_url in child_pages:
            if len(candidates) >= max_urls:
                break
            if (
                page_url not in known
                and (not pattern or pattern.search(page_url))
                and rp.can_fetch(USER_AGENT, page_url)
            ):
                candidates.append(page_url)
    return candidates[:max_urls]


def load_existing_records(output_path: Path) -> list[dict[str, str]]:
    """Load existing sampled product records for incremental append mode."""
    if not output_path.exists():
        return []
    try:
        with output_path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        return (
            [item for item in data if isinstance(item, dict)]
            if isinstance(data, list)
            else []
        )
    except (OSError, json.JSONDecodeError):
        return []


def fetch_products(
    sitemap_url: str,
    limit: int,
    delay: float,
    url_filter: str,
    logger: logging.Logger,
    existing_records: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """Fetch bounded JSON-LD product records respecting robots.txt."""
    safe_limit = max(1, min(limit, MAX_SAFE_LIMIT))
    safe_delay = max(delay, MIN_SAFE_DELAY)
    prior = existing_records or []
    seen_urls = {r.get("url", "") for r in prior if r.get("url")}
    seen_skus = {r.get("sku", "") for r in prior if r.get("sku")}

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    rp = load_robots_parser(session, sitemap_url)
    if rp is None:
        logger.warning("Blocked when reading robots.txt for %s", sitemap_url)
        return []

    urls = collect_candidate_urls(
        session=session,
        rp=rp,
        sitemap_url=sitemap_url,
        max_urls=safe_limit * 2,
        delay=safe_delay,
        url_filter=url_filter,
        skip_urls=seen_urls,
    )
    records: list[dict[str, str]] = []
    total_urls = len(urls)
    for idx, page_url in enumerate(urls, start=1):
        if len(records) >= safe_limit:
            break
        time.sleep(safe_delay)
        resp = session.get(page_url, timeout=15)
        if resp.status_code in (403, 429):
            logger.warning("Stopping early due to HTTP %d", resp.status_code)
            break
        if resp.status_code != 200:
            continue
        record = build_product_record(resp.text, page_url)
        if record is None or record["sku"] in seen_skus:
            continue
        seen_skus.add(record["sku"])
        records.append(record)
        print(
            f"[{len(records)}/{safe_limit}] "
            f"(checked {idx}/{total_urls}) {record['name']}",
            flush=True,
        )
    return records

def parse_args() -> argparse.Namespace:
    """Parse CLI arguments for bounded sample catalog fetching."""
    base_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Fetch a bounded JSON-LD product sample."
    )

    parser.add_argument(
        "--sitemap",
        default="https://www.bergfreunde.de/sitemap/sitemap.xml.gz",
        help="Root sitemap XML URL.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help="Maximum product count (capped at 200).",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=2.0,
        help="Delay in seconds between requests (min 1.5s).",
    )
    parser.add_argument(
        "--url-filter",
        default="",
        help="Optional regex to filter product URLs.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=base_dir / "sampled_products.json",
        help="Output JSON file compatible with import_catalog.py.",
    )
    parser.add_argument(
        "--append",
        action="store_true",
        help="Skip previously sampled URLs/SKUs and append new items.",
    )
    return parser.parse_args()


def main() -> int:
    """Fetch bounded product sample and save JSON output."""
    logger = configure_logger()
    args = parse_args()
    existing = load_existing_records(args.output) if args.append else []
    try:
        new_records = fetch_products(
            sitemap_url=args.sitemap,
            limit=args.limit,
            delay=args.delay,
            url_filter=args.url_filter,
            logger=logger,
            existing_records=existing,
        )
        records = existing + new_records
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle:
            json.dump(records, handle, ensure_ascii=False, indent=2)
            
            
            
    except (requests.RequestException, ET.ParseError, OSError, ValueError) as exc:

        logger.error("Sample fetch failed: %s", exc)
        print(f"Sample fetch failed: {exc}", file=sys.stderr)
        return 1
    

    logger.info("Saved %d sampled products to %s", len(records), args.output)
    print(f"Saved {len(records)} products to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
