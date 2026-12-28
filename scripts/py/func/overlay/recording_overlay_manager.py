import queue
import threading
import tkinter as tk
from .overlay_window import OverlayWindow
from .read_overlay_config import read_overlay_config
from ..config.dynamic_settings import settings
from ..gui.tk_root_manager import ensure_tk_root_running, run_on_tk_thread
_cmd_queue: queue.Queue = queue.Queue()
_overlay_ref = None
_is_open = False
_lock = threading.Lock()
def _create_overlay() -> None:
    global _overlay_ref
    root = ensure_tk_root_running()
    top = tk.Toplevel(root)
    size = getattr(settings, "RECORDING_OVERLAY_SIZE", 36)
    position = getattr(settings, "RECORDING_OVERLAY_POSITION", "tr")
    cfg = read_overlay_config(settings)
    _overlay_ref = OverlayWindow(
        top,
        _cmd_queue,
        size,
        position,
        cfg["idle_mode"],
        cfg["topmost"],
        wake_word_text=cfg["wake_word_text"],
        wake_word_hint=cfg["wake_word_hint"],
    )

    def _on_destroy(event: tk.Event) -> None:
        global _overlay_ref, _is_open
        if event.widget is top:
            _overlay_ref = None
            _is_open = False
    top.bind("<Destroy>", _on_destroy)
def start_recording_overlay() -> None:
    global _is_open
    if not getattr(settings, "RECORDING_OVERLAY_ENABLED", False):
        return
    with _lock:
        if _is_open:
            return
        _is_open = True
    run_on_tk_thread(_create_overlay)
def set_overlay_state(state: str) -> None:
    cfg = read_overlay_config(settings)
    if cfg["enabled"]:
        start_recording_overlay()
        _cmd_queue.put(("state", state, cfg))
    else:
        stop_recording_overlay()


def stop_recording_overlay() -> None:
    if _is_open:
        _cmd_queue.put("stop")
