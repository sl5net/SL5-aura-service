
import tkinter as tk


def render_suspended_pause(canvas: tk.Canvas, size: int) -> None:
    pad = max(4, size // 5)
    bar_w, gap = max(3, size // 6), max(3, size // 8)
    x1 = (size - (2 * bar_w + gap)) / 2.0
    for x in (x1, x1 + bar_w + gap):
        canvas.create_rectangle(
            x, pad, x + bar_w, size - pad,
            fill="#f59e0b", outline="#fde68a", width=max(1, size // 24),
        )
