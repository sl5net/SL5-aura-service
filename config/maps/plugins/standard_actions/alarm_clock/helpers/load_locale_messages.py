
import json
from pathlib import Path
from typing import Any


def load_locale_messages(locale_dir: Path) -> dict[str, Any]:
    """Load localized message strings and unit prefixes from messages.json."""
    msg_file = locale_dir / "messages.json"
    if not msg_file.is_file():
        return {}
    try:
        data = json.loads(msg_file.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}
