
import importlib
import tempfile
from pathlib import Path
db_mod = importlib.import_module("scripts.py.func.scratchpad.history.init_history_db")
from scripts.py.func.scratchpad.history import (
    find_similar_history,
    get_hardware_profile,
    get_latest_history_entry,
    save_history_entry,
)

with tempfile.TemporaryDirectory() as tmp_dir:
    db_mod.HISTORY_DB_FILE = Path(tmp_dir) / "test_history.sqlite"
    profile = get_hardware_profile()
    conn, fts_mode = db_mod.init_history_db()
    conn.close()
    save_history_entry("Guten Tag, bitte schicken Sie mir die Unterlagen.", max_entries=50)
    save_history_entry("Hallo Team, wir treffen uns morgen um zehn Uhr.", max_entries=50)
    latest = get_latest_history_entry()
    matches = find_similar_history("Guten Tag bitte schicken Sie die Unterlagen", limit=3, min_score=50.0, profile=profile)
    print("profile:", profile)
    print("fts_mode:", fts_mode)
    print("latest:", latest["text"] if latest else None)
    print("matches:", [(m["score"], m["text"]) for m in matches])
