
import tkinter as tk


def render_processing_badge(canvas: tk.Canvas, size: int) -> None:
    pad, c = max(2, size // 7), size / 2.0
    r = max(3.0, c - max(6, size // 4))
    canvas.create_oval(
        pad, pad, size - pad, size - pad,
        fill="#2563eb", outline="#93c5fd", width=max(1, size // 18),
    )
    canvas.create_polygon(
        c, c - r, c + r, c, c, c + r, c - r, c, fill="#eff6ff", outline=""
    )
