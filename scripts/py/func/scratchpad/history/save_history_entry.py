
import hashlib
import time
from .init_history_db import init_history_db


def save_history_entry(text: str, max_entries: int = 500) -> None:
    """Persist finalized Scratchpad text into SQLite with deduplication and pruning."""
    clean_text = text.strip()
    if not clean_text:
        return

    text_hash = hashlib.sha256(clean_text.encode("utf-8")).hexdigest()
    now = time.time()
    conn = None
    try:
        conn, fts_mode = init_history_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT id FROM scratchpad_history WHERE text_hash = ?",
            (text_hash,),
        )
        row = cur.fetchone()
        if row:
            entry_id = row[0]
            cur.execute(
                "UPDATE scratchpad_history SET use_count = use_count + 1, updated_at = ? WHERE id = ?",
                (now, entry_id),
            )
        else:
            cur.execute(
                "INSERT INTO scratchpad_history (text_hash, text, text_len, use_count, updated_at) "
                "VALUES (?, ?, ?, 1, ?)",
                (text_hash, clean_text, len(clean_text), now),
            )
            entry_id = cur.lastrowid
            if fts_mode is not None:
                cur.execute(
                    "INSERT INTO scratchpad_history_fts (rowid, text) VALUES (?, ?)",
                    (entry_id, clean_text),
                )

        if max_entries > 0:
            cur.execute(
                "SELECT id FROM scratchpad_history ORDER BY updated_at DESC LIMIT -1 OFFSET ?",
                (max_entries,),
            )
            stale_ids = [r[0] for r in cur.fetchall()]
            if stale_ids:
                placeholders = ",".join("?" for _ in stale_ids)
                cur.execute(
                    f"DELETE FROM scratchpad_history WHERE id IN ({placeholders})",
                    stale_ids,
                )
                if fts_mode is not None:
                    cur.execute(
                        f"DELETE FROM scratchpad_history_fts WHERE rowid IN ({placeholders})",
                        stale_ids,
                    )
        conn.commit()
    except Exception:
        pass
    finally:
        if conn is not None:
            conn.close()
