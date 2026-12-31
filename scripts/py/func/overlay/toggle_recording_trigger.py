
import os
import platform
from pathlib import Path

TMP_DIR = Path("C:/tmp") if platform.system() == "Windows" else Path("/tmp")
TRIGGER_FILE = TMP_DIR / "sl5_record.trigger"


def toggle_recording_trigger() -> None:
    """Touch the recording trigger file, same as the CopyQ hotkey does."""
    TRIGGER_FILE.touch()
