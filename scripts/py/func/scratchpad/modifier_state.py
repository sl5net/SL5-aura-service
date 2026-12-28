
"""Cross-platform Tkinter modifier-key helpers."""

import sys

_CTRL_MASK = 0x0004
_MOD1_MASK = 0x0008
_MOD2_MASK = 0x0010
_WIN_ALT_MASK = 0x20000


def is_ctrl_pressed(event_state: int, platform: str = sys.platform) -> bool:
    """Return True when Control (or Command on macOS) is pressed."""
    if platform == "darwin":
        return bool(event_state & (_CTRL_MASK | _MOD1_MASK))
    return bool(event_state & _CTRL_MASK)


def is_alt_pressed(event_state: int, platform: str = sys.platform) -> bool:
    """Return True when Alt (or Option on macOS) is pressed."""
    if platform == "darwin":
        return bool(event_state & _MOD2_MASK)
    if platform == "win32":
        return bool(event_state & _WIN_ALT_MASK)
    return bool(event_state & _MOD1_MASK)
