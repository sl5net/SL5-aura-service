
import sqlite3
from pathlib import Path
from typing import Optional, Tuple

HISTORY_DB_FILE = (
    Path(__file__).resolve().parents[5] / "data" / "_scratchpad" / "history.sqlite"
)


def init_history_db() -> Tuple[sqlite3.Connection, Optional[str]]:
    """Open Scratchpad history SQLite DB (WAL) and initialize schema + FTS5 index."""
    HISTORY_DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(HISTORY_DB_FILE, timeout=2.0)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS scratchpad_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text_hash TEXT UNIQUE NOT NULL,
            text TEXT NOT NULL,
            text_len INTEGER NOT NULL,
            use_count INTEGER NOT NULL DEFAULT 1,
            updated_at REAL NOT NULL
        )
        """
    )
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_sh_updated ON scratchpad_history(updated_at DESC)"
    )
    conn.execute(
        "CREATE INDEX IF NOT EXISTS idx_sh_len ON scratchpad_history(text_len)"
    )

    fts_mode: Optional[str] = None
    for tokenizer in ("trigram", "unicode61"):
        try:
            conn.execute(
                f"CREATE VIRTUAL TABLE IF NOT EXISTS scratchpad_history_fts "
                f"USING fts5(text, tokenize='{tokenizer}')"
            )
            fts_mode = tokenizer
            break
        except sqlite3.OperationalError:
            continue

    conn.commit()
    return conn, fts_mode
