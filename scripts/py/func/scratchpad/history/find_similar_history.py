
import difflib
import re
import time
from typing import Any, Dict, List, Optional
from .init_history_db import init_history_db

try:
    from rapidfuzz import fuzz as _rf_fuzz
except Exception:
    _rf_fuzz = None


def find_similar_history(
    query_text: str,
    limit: int = 3,
    min_score: float = 55.0,
    profile: Optional[Dict[str, Any]] = None,
) -> List[Dict[str, Any]]:
    """Two-stage similarity search: SQLite FTS5/length prefilter + RapidFuzz bit-parallel scoring."""
    query = query_text.strip()
    if not query or limit <= 0:
        return []

    cfg = profile or {}
    candidate_limit = int(cfg.get("candidate_limit", 50))
    loop_pause_s = float(cfg.get("loop_pause_s", 0.0))
    q_len = len(query)
    min_len = max(1, int(q_len * 0.35))
    max_len = max(q_len * 3, q_len + 120)

    rows = []
    conn = None
    try:
        conn, fts_mode = init_history_db()
        cur = conn.cursor()
        tokens = [t for t in re.findall(r"\w+", query.lower()) if len(t) >= 3]
        if fts_mode is not None and tokens:
            fts_query = " OR ".join('"' + t.replace('"', '""') + '"' for t in tokens[:8])
            try:
                cur.execute(
                    "SELECT h.id, h.text, h.use_count, h.updated_at "
                    "FROM scratchpad_history_fts f "
                    "JOIN scratchpad_history h ON h.id = f.rowid "
                    "WHERE scratchpad_history_fts MATCH ? AND h.text_len BETWEEN ? AND ? "
                    "LIMIT ?",
                    (fts_query, min_len, max_len, candidate_limit),
                )
                rows = cur.fetchall()
            except Exception:
                rows = []

        if not rows:
            cur.execute(
                "SELECT id, text, use_count, updated_at FROM scratchpad_history "
                "WHERE text_len BETWEEN ? AND ? "
                "ORDER BY updated_at DESC LIMIT ?",
                (min_len, max_len, candidate_limit),
            )
            rows = cur.fetchall()
    except Exception:
        return []
    finally:
        if conn is not None:
            conn.close()

    q_lower = query.lower()
    scored: List[Dict[str, Any]] = []
    for entry_id, text, use_count, updated_at in rows:
        t_clean = text.strip()
        if t_clean.lower() == q_lower:
            continue
        if _rf_fuzz is not None:
            score = float(_rf_fuzz.WRatio(q_lower, t_clean.lower(), score_cutoff=min_score))
        else:
            score = difflib.SequenceMatcher(None, q_lower, t_clean.lower()).ratio() * 100.0
        if score >= min_score:
            scored.append({
                "id": entry_id,
                "text": text,
                "use_count": use_count,
                "updated_at": updated_at,
                "score": round(score, 1),
            })
        if loop_pause_s > 0.0:
            time.sleep(loop_pause_s)

    scored.sort(key=lambda item: (item["score"], item["updated_at"]), reverse=True)
    return scored[:limit]
