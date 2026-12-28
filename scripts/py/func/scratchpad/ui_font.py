
"""Cross-platform Tkinter UI font helpers."""

import sys
from typing import Tuple, Union

FontSpec = Union[Tuple[str, int], Tuple[str, int, str]]


def resolve_ui_font_family(platform: str = sys.platform) -> str:
    """Return a platform-appropriate sans-serif font family name."""
    if platform == "darwin":
        return "Helvetica"
    if platform == "win32":
        return "Segoe UI"
    return "Sans"


def get_ui_font(
    size: int,
    style: str = "",
    platform: str = sys.platform,
) -> FontSpec:
    """Build a Tkinter font tuple for size, optional style, and platform."""
    family = resolve_ui_font_family(platform)
    if style:
        return (family, size, style)
    return (family, size)
