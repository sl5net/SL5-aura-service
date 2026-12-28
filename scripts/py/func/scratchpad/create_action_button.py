
"""Cross-platform button helper preserving custom colors on macOS Aqua Tk."""

import sys
import tkinter as tk
from typing import Any, Callable, Optional, Union

ActionButton = Union[tk.Button, tk.Label]


def create_action_button(
    parent: tk.Misc,
    text: str,
    command: Optional[Callable[[], None]] = None,
    platform: str = sys.platform,
    **style: Any,
) -> ActionButton:
    """Create a tk.Button on Linux/Windows or a clickable tk.Label on macOS."""
    if platform != "darwin":
        if command is not None:
            return tk.Button(parent, text=text, command=command, **style)
        return tk.Button(parent, text=text, **style)

    label_style = dict(style)
    active_bg = label_style.pop("activebackground", label_style.get("bg"))
    active_fg = label_style.pop("activeforeground", label_style.get("fg"))
    base_bg = label_style.get("bg")
    base_fg = label_style.get("fg")
    label_style.setdefault("cursor", "hand2")

    widget = tk.Label(parent, text=text, **label_style)
    if command is not None:
        def _on_click(_event: tk.Event) -> None:
            command()

        widget.bind("<Button-1>", _on_click)
        hover_cfg = {
            key: val
            for key, val in (("bg", active_bg), ("fg", active_fg))
            if val is not None
        }
        base_cfg = {
            key: val
            for key, val in (("bg", base_bg), ("fg", base_fg))
            if val is not None
        }

        def _on_enter(_event: tk.Event) -> None:
            widget.config(**hover_cfg)

        def _on_leave(_event: tk.Event) -> None:
            widget.config(**base_cfg)

        if hover_cfg:
            widget.bind("<Enter>", _on_enter)
            widget.bind("<Leave>", _on_leave)
    return widget
