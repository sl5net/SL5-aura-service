
from functools import partial
import tkinter as tk
from typing import Any, Callable, Dict, List
from ..create_action_button import create_action_button
from ..ui_font import get_ui_font


def render_history_panel(
    container: tk.Frame,
    suggestions: List[Dict[str, Any]],
    on_apply: Callable[[str], None],
    on_delete: Callable[[int], None],
    is_empty_pad: bool = False,
) -> None:
    """Render compact clickable history suggestions in the lower Scratchpad panel."""
    for child in container.winfo_children():
        child.destroy()

    if not suggestions:
        return

    header_text = "Last entry (click to restore):" if is_empty_pad else "Similar history:"
    lbl = tk.Label(
        container,
        text=header_text,
        bg="#1e1e1e",
        fg="#888888",
        font=get_ui_font(8, "bold"),
        anchor="w",
    )
    lbl.pack(side="top", fill="x", padx=2, pady=(0, 2))

    for item in suggestions:
        row = tk.Frame(container, bg="#252526")
        row.pack(side="top", fill="x", pady=1)

        preview = " ".join(item["text"].split())
        if len(preview) > 85:
            preview = preview[:82] + "…"
        score_prefix = "" if is_empty_pad else f"[{int(item['score'])}%] "

        apply_btn = create_action_button(
            row,
            text=f"{score_prefix}{preview}",
            command=partial(on_apply, item["text"]),
            bg="#2d2d2d",
            fg="#ce9178" if is_empty_pad else "#9cdcfe",
            activebackground="#3e3e42",
            activeforeground="#ffffff",
            font=get_ui_font(9),
            relief="flat",
            anchor="w",
            cursor="hand2",
            padx=6,
            pady=2,
        )
        apply_btn.pack(side="left", fill="x", expand=True)

        del_btn = create_action_button(
            row,
            text="x",
            command=partial(on_delete, item["id"]),
            bg="#2d2d2d",
            fg="#888888",
            activebackground="#5a1d1d",
            activeforeground="#ffffff",
            font=get_ui_font(8, "bold"),
            relief="flat",
            cursor="hand2",
            padx=6,
            pady=2,
        )
        del_btn.pack(side="right", padx=(2, 0))
