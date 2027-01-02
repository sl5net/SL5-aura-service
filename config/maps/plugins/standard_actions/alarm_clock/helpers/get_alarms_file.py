
from pathlib import Path

from scripts.py.func.get_project_root import get_aura_project_root


def get_alarms_file() -> Path:
    """Return persistent alarm storage path inside data/."""
    root = get_aura_project_root()
    storage_dir = Path(root) / "data" / "_alarm_clock"
    storage_dir.mkdir(parents=True, exist_ok=True)
    return storage_dir / "alarms.json"
