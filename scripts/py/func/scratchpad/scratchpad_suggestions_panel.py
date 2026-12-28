# scripts/py/func/scratchpad/scratchpad_suggestions_panel.py# ---
from functools import partial

import tkinter as tk

from .ui_font import get_ui_font

from typing import Callable, List, Optional, Tuple

from .create_action_button import create_action_button

_MODE_BUTTON_STYLE = {
    "bg": "#1e1e1e",
    "fg": "#9cdcfe",
    "activebackground": "#252526",
    "activeforeground": "#ffffff",

    "font": get_ui_font(9, "bold"),
    "relief": "flat",
    "padx": 4,
    "pady": 2,
}

_ACTION_BUTTON_STYLE = {
    "bg": "#2d2d2d",
    "fg": "#4ec9b0",
    "activebackground": "#3e3e42",
    "activeforeground": "#ffffff",
    "font": get_ui_font(9),
    "relief": "flat",
    "padx": 5,
    "pady": 2,
}


def _resolve_panel_width(container: tk.Frame) -> int:
    width = container.winfo_width()
    if width <= 1:
        top_width = container.winfo_toplevel().winfo_width()
        width = (top_width if top_width > 1 else 700) - 24
    return max(width, 200)


def _pack_wrapping_buttons(
    container: tk.Frame,
    button_specs: List[Tuple[str, Callable[[], None], dict]],
) -> None:
    max_width = _resolve_panel_width(container)
    row_frame: Optional[tk.Frame] = None
    row_width = 0

    for text, cmd, style in button_specs:
        if row_frame is None:
            row_frame = tk.Frame(container, bg="#1e1e1e")
            row_frame.pack(side="top", anchor="w", fill="x")
            row_width = 0
        btn = create_action_button(row_frame, text=text, command=cmd, **style)
        btn_width = btn.winfo_reqwidth() + 4
        if row_width > 0 and row_width + btn_width > max_width:
            btn.destroy()
            row_frame = tk.Frame(container, bg="#1e1e1e")
            row_frame.pack(side="top", anchor="w", fill="x")
            btn = create_action_button(row_frame, text=text, command=cmd, **style)
            row_width = 0
        btn.pack(side="left", padx=2, pady=2)
        row_width += btn_width


def _format_button_prefix(shortcut_mode: str, count: int) -> str:
    if shortcut_mode == "alt":
        return f"Alt+{count}: "
    if shortcut_mode == "numpad":
        return f"Num{count}: "
    return f"{count}: "


def render_suggestions_panel(
    container: tk.Frame,
    matches: List[dict],
    on_replace: Callable[[int, int, str], None],
    on_replace_all: Callable[[], None],
    on_toggle_mode: Callable[[], None],
    shortcut_mode: str = "direct",
    max_badges: int = 8,
    on_replace_all_and_accept: Optional[Callable[[], None]] = None,
    actions_container: Optional[tk.Frame] = None,
) -> Tuple[List[Callable[[], None]], Optional[Callable[[], None]]]:
    for child in container.winfo_children():
        child.destroy()
    if actions_container is not None:
        for child in actions_container.winfo_children():
            child.destroy()    
    if not matches:
        if actions_container is not None and on_replace_all_and_accept is not None:
            inject_label = (
                _format_button_prefix(shortcut_mode, 0) + "Inject"
                if shortcut_mode == "alt"
                else "Inject & Close"
            )
            inject_btn = create_action_button(
                actions_container,
                text=inject_label,
                command=on_replace_all_and_accept,
                **_ACTION_BUTTON_STYLE,
            )
            inject_btn.pack(side="left", padx=2, pady=1)
        return [], None

    actions: List[Callable[[], None]] = []
    mode_labels = {"alt": "[Tab: Alt+0-9]", "numpad": "[Tab: NumPad]", "direct": "[Tab: 0-9]"}
    button_specs: List[Tuple[str, Callable[[], None], dict]] = [
        (mode_labels.get(shortcut_mode, "[Tab: 0-9]"), on_toggle_mode, _MODE_BUTTON_STYLE)
    ]

    count = 0
    for m in matches:
        word = m.get("word", "")
        offset = m.get("offset", 0)
        length = m.get("length", 0)
        for rep in m.get("replacements", []):
            if count >= max_badges:
                break
            count += 1
            prefix = _format_button_prefix(shortcut_mode, count)
            action = partial(on_replace, offset, length, rep)
            actions.append(action)
            button_specs.append((f"{prefix}{word} -> {rep}", action, _ACTION_BUTTON_STYLE))

    header_specs: List[Tuple[str, Callable[[], None], dict]] = []
    apply_all_action = None
    replaceable_matches = sum(1 for m in matches if m.get("replacements"))
    if replaceable_matches > 1:
        all_prefix = _format_button_prefix(shortcut_mode, 9) + "All"
        apply_all_action = on_replace_all
        header_specs.append((all_prefix, on_replace_all, _ACTION_BUTTON_STYLE))
    if on_replace_all_and_accept is not None and actions:
        all_accept_prefix = _format_button_prefix(shortcut_mode, 0) + "All & Inject"
        header_specs.append((all_accept_prefix, on_replace_all_and_accept, _ACTION_BUTTON_STYLE))

    if actions_container is not None:
        for text, cmd, style in header_specs:
            btn = create_action_button(actions_container, text=text, command=cmd, **style)
            btn.pack(side="left", padx=2, pady=1)
    else:
        button_specs.extend(header_specs)

    _pack_wrapping_buttons(container, button_specs)
    return actions, apply_all_action
