
from .init_history_db import init_history_db


def delete_history_entry(entry_id: int) -> None:
    """Remove a single entry from Scratchpad history and its FTS index."""
    conn = None
    try:
        conn, fts_mode = init_history_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM scratchpad_history WHERE id = ?", (entry_id,))
        if fts_mode is not None:
            cur.execute("DELETE FROM scratchpad_history_fts WHERE rowid = ?", (entry_id,))
        conn.commit()
    except Exception:
        pass
    finally:
        if conn is not None:
            conn.close()
