
import tkinter as tk
from typing import Callable, Optional, Tuple, Union


def attach_overlay_tooltip(
    widget: tk.Widget,
    text: Union[str, Callable[[], str]],
    bounds_provider: Callable[[], Tuple[int, int, int, int]],
    delay_ms: int = 350,
) -> Callable[[], None]:
    """Attach a cross-platform hover tooltip and return a hide callback."""
    state: dict = {"win": None, "after_id": None}

    def hide(_event: Optional[tk.Event] = None) -> None:
        if state["after_id"] is not None:
            try:
                widget.after_cancel(state["after_id"])
            except tk.TclError:
                pass
            state["after_id"] = None
        if state["win"] is not None:
            try:
                state["win"].destroy()
            except tk.TclError:
                pass
            state["win"] = None

    def show() -> None:
        state["after_id"] = None
        resolved_text = text() if callable(text) else text
        if not resolved_text or state["win"] is not None or not widget.winfo_ismapped():
            return
        tip = tk.Toplevel(widget)
        tip.overrideredirect(True)
        try:
            tip.wm_attributes("-topmost", True)
        except tk.TclError:
            pass
        label = tk.Label(
            tip,
            text=resolved_text,
            bg="#262626",
            fg="#F0F0F0",
            padx=8,
            pady=4,
            relief="solid",
            bd=1,
            font=("TkDefaultFont", 9),
        )
        label.pack()
        tip.update_idletasks()
        tip_w = tip.winfo_reqwidth()
        tip_h = tip.winfo_reqheight()
        mon_x, mon_y, mon_w, mon_h = bounds_provider()
        wx = widget.winfo_rootx()
        wy = widget.winfo_rooty()
        wh = widget.winfo_height()
        x = min(max(wx, mon_x + 4), mon_x + mon_w - tip_w - 4)
        y = wy + wh + 6 if wy + wh + tip_h + 10 <= mon_y + mon_h else wy - tip_h - 6
        tip.geometry(f"+{x}+{y}")
        state["win"] = tip

    def on_enter(_event: tk.Event) -> None:
        hide()
        state["after_id"] = widget.after(delay_ms, show)

    widget.bind("<Enter>", on_enter, add="+")
    widget.bind("<Leave>", hide, add="+")
    return hide
