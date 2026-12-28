# scripts/py/func/overlay/overlay_window.py
import queue

import tkinter as tk
import tkinter.font as tkfont
from .attach_overlay_tooltip import attach_overlay_tooltip
from .render_wake_word_badge import render_wake_word_badge
from .calculate_overlay_position import calculate_overlay_position
from .detect_monitor_bounds import detect_monitor_bounds
from .render_idle_pentagon import render_idle_pentagon

from .render_processing_badge import render_processing_badge
from .render_recording_dot import render_recording_dot
from .render_suspended_pause import render_suspended_pause


class OverlayWindow:
    def __init__(
        self,
        root: tk.Tk,
        cmd_queue: queue.Queue,
        size: int = 36,
        position: str = "tr",
        idle_mode: str = "hidden",
        topmost: bool = True,
        wake_word_text: str = "",
        wake_word_hint: str = "active",
    ):
        self.root = root
        self.cmd_queue = cmd_queue
        self.size = size

        self.idle_mode = idle_mode
        self.position = position
        self.wake_word_text = wake_word_text.strip()
        self.wake_word_hint = wake_word_hint
        self._badge_font = tkfont.Font(
            family="TkDefaultFont", size=max(9, size // 3), weight="bold"
        )
        pad_x = max(8, size // 3)
        text_w = (
            self._badge_font.measure(self.wake_word_text)
            if self.wake_word_text
            else 0
        )
        self._badge_width = size + pad_x + text_w if self.wake_word_text else size
        self._current_width = 0
        self.root.overrideredirect(True)
        self.root.wm_attributes("-topmost", topmost)

        self.bounds = detect_monitor_bounds(root)
        self.margin = max(8, size // 2)
        self._apply_geometry(size)

        self.canvas = tk.Canvas(
            root, width=size, height=size, bg="#181818", highlightthickness=0
        )
        self.canvas.pack()

        tooltip_text = (
            f'Say "{self.wake_word_text}" to toggle' if self.wake_word_text else ""
        )
        self._hide_tooltip = (
            attach_overlay_tooltip(self.canvas, tooltip_text, lambda: self.bounds)
            if tooltip_text
            else (lambda: None)
        )
        self._update(self.idle_mode)
        self._poll()

    def _poll(self):
        try:
            while True:
                cmd = self.cmd_queue.get_nowait()
                if cmd == "stop":
                    self.root.destroy()
                    return
                self._update(cmd)
        except queue.Empty:
            pass
        self.root.after(40, self._poll)

    def _should_show_badge(self, actual: str) -> bool:
        if not self.wake_word_text or self.wake_word_hint == "off":
            return False
        if self.wake_word_hint == "always":
            return True
        if self.wake_word_hint == "active":
            return actual in ("recording", "suspended")
        return False

    def _apply_geometry(self, width: int) -> None:
        if width == self._current_width:
            return
        x, y = calculate_overlay_position(
            self.bounds[0],
            self.bounds[1],
            self.bounds[2],
            self.bounds[3],
            self.size,
            self.position,
            self.margin,
            width=width,
        )
        self.root.geometry(f"{width}x{self.size}+{x}+{y}")
        if hasattr(self, "canvas"):
            self.canvas.config(width=width, height=self.size)
        self._current_width = width

    def _update(self, state: str):
        
        actual = self.idle_mode if state == "idle" else state

        if actual == "hidden":
            self._hide_tooltip()
            self.root.withdraw()
            return
        show_badge = self._should_show_badge(actual)
        self._apply_geometry(self._badge_width if show_badge else self.size)
        self.root.deiconify()
        
        self.canvas.delete("all")
        if actual == "recording":
            render_recording_dot(self.canvas, self.size)
        elif actual == "pentagon":
            render_idle_pentagon(self.canvas, self.size)
        elif actual == "suspended":
            render_suspended_pause(self.canvas, self.size)
        elif actual == "processing":
            render_processing_badge(self.canvas, self.size)
        if show_badge:
            render_wake_word_badge(
                self.canvas, self.size, self.wake_word_text, self._badge_font
            )
            
