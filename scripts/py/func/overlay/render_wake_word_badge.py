
import tkinter as tk
import tkinter.font as tkfont


def render_wake_word_badge(
    canvas: tk.Canvas,
    size: int,
    text: str,
    font_obj: tkfont.Font,
) -> None:
    """Draw the toggle wake-word label next to the status icon."""
    pad_x = max(8, size // 3)
    sep_pad = max(6, size // 6)
    canvas.create_line(
        size, sep_pad, size, size - sep_pad, fill="#3A3A3A", width=1
    )
    canvas.create_text(
        size + pad_x // 2,
        size // 2,
        text=text,
        fill="#E8E8E8",
        font=font_obj,
        anchor="w",
    )
