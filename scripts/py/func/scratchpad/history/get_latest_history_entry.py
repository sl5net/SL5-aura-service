
from typing import Optional, Dict, Any
from .init_history_db import init_history_db


def get_latest_history_entry() -> Optional[Dict[str, Any]]:
    """Return the most recently finalized Scratchpad entry for empty-pad suggestion."""
    conn = None
    try:
        conn, _ = init_history_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT id, text, use_count, updated_at FROM scratchpad_history "
            "ORDER BY updated_at DESC LIMIT 1"
        )
        row = cur.fetchone()
        if row:
            return {
                "id": row[0],
                "text": row[1],
                "use_count": row[2],
                "updated_at": row[3],
                "score": 100.0,
            }
    except Exception:
        pass
    finally:
        if conn is not None:
            conn.close()
    return None
