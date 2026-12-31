# scripts/py/func/scratchpad/scratchpad_window.py
import threading
import time
import tkinter as tk

from functools import partial
from .apply_match_replacement import apply_match_replacement
from .get_languagetool_matches import get_languagetool_matches
from .highlight_matches import highlight_matches
from .inject_text_to_window import inject_text_to_window

from .modifier_state import is_alt_pressed, is_ctrl_pressed
from .resolve_keysym_char import resolve_keysym_char

from typing import Optional, Tuple
from .scratchpad_layout import create_scratchpad_layout
from .scratchpad_state_io import load_scratchpad_state, save_scratchpad_state

from .get_scratchpad_initial_lt_mode import (
    get_scratchpad_initial_lt_mode,
)
from .history import (
    delete_history_entry,
    find_similar_history,
    get_hardware_profile,
    get_latest_history_entry,
    render_history_panel,
    save_history_entry,
)
from .scratchpad_suggestions_panel import render_suggestions_panel
from ..config.dynamic_settings import settings
from ..gui.tk_root_manager import run_on_tk_thread

KP_CODE_MAP = {
    87: 1, 88: 2, 89: 3,
    83: 4, 84: 5, 85: 6,
    79: 7, 80: 8, 81: 9,
    97: 1, 98: 2, 99: 3,
    100: 4, 101: 5, 102: 6,
    103: 7, 104: 8, 105: 9,
    90: 0, 96: 0,
}

def _resolve_digit_key(event: tk.Event) -> Tuple[Optional[int], bool]:
    code = getattr(event, "keycode", 0)
    if code in KP_CODE_MAP:
        return KP_CODE_MAP[code], True
    if event.keysym.startswith("KP_") and event.keysym[3:] in set("0123456789"):
        return int(event.keysym[3:]), True
    if event.keysym in set("0123456789"):
        return int(event.keysym), False
    return None, False

class ScratchpadWindow:
    def __init__(
        self,
        root: tk.Tk,
        target_window_id: Optional[str],
        server_url: str,
        language: str,
        initial_text: str = "",
    ):
        self.root = root
        self.target_window_id = target_window_id
        self.server_url = server_url
        self.language = language

        self.text_area, self.panel, self.hint = create_scratchpad_layout(
            root,
            on_accept=self._on_accept,
            on_discard=partial(self._on_escape, None),
            on_toggle_enter=self._toggle_enter_mode,
        )
        
        self._debounce_id: Optional[str] = None
        self._history_debounce_id: Optional[str] = None
        self._analysis_generation = 0
        self._history_generation = 0
        self._history_enabled = bool(getattr(settings, "SCRATCHPAD_HISTORY_ENABLED", False))
        self._history_profile = get_hardware_profile()
        self._shortcut_mode, self._enter_submits = load_scratchpad_state()
        self._suggestion_actions: list = []
        self._current_matches: list = []
        self.history_panel = tk.Frame(root, bg="#1e1e1e")

        self.hint.config(
            text="Enter: Inject & Close | Esc: Discard" if self._enter_submits else "Ctrl+Enter: Inject & Close | Esc: Discard",
        )

        self.header_actions = tk.Frame(self.hint.master, bg="#1e1e1e")
        self.header_actions.pack(side="left", padx=(8, 0))
        self._render_current_panel()
        
        if initial_text:

            with open("/tmp/aura_overlay_debug.log", "a") as f:
                f.write(f"before insert, initial_text: {initial_text.encode('unicode_escape')!r}\n")
                f.flush()
            self.text_area.insert("end", initial_text)
            with open("/tmp/aura_overlay_debug.log", "a") as f:
                inserted = self.text_area.get("1.0", "end-1c")
                f.write(f"after insert, text_area content: {inserted.encode('unicode_escape')!r}\n")
                f.flush()
            if get_scratchpad_initial_lt_mode(settings) != "skip":
                self.refresh_analysis()
            
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"tcl encoding system={self.root.tk.call('encoding', 'system')}\n")
            f.flush()

        self.text_area.edit_modified(False)
        if self._history_enabled:
            self.refresh_history_suggestions()

            # Event-Bindings
        self.text_area.bind("<<Modified>>", self._on_text_modified)
        self.text_area.bind("<KeyPress>", self._on_key_press)
        self.text_area.bind("<Control-BackSpace>", self._delete_word)

        self.text_area.bind("<Control-Key-a>", self._select_all)
        self.text_area.bind("<Control-Key-A>", self._select_all)

        self.root.bind("<Control-Return>",   self._on_control_return)
        self.root.bind("<Escape>", self._on_escape)
        self.root.bind("<Destroy>", self._on_window_destroy)
        self.text_area.focus_set()

    def _delete_word(self, event: tk.Event) -> None:
        current_pos = self.text_area.index(tk.INSERT)
        text_before_cursor = self.text_area.get("1.0", current_pos)

        word_start_pos = text_before_cursor.rfind(" ", 0, len(text_before_cursor))
        if word_start_pos == -1:
            word_start_pos = 0  
        else:
            word_start_pos += 1 

        text_word = text_before_cursor[word_start_pos:]
        trailing_spaces_in_word = 0

        for char in reversed(text_word):
            if char.isspace():
                trailing_spaces_in_word += 1
            else:
                break

        if trailing_spaces_in_word > 0:
            self.text_area.delete(
                f"1.0 + {word_start_pos} chars",
                f"1.0 + {len(text_before_cursor) - trailing_spaces_in_word} chars"
            )
        else:
            self.text_area.delete(f"1.0 + {word_start_pos} chars", current_pos)

    def _select_all(self, event: tk.Event) -> str:
        self.text_area.tag_add("sel", "1.0", "end")
        # Setze Einfügemarke an den Anfang (optional)
        self.text_area.mark_set(tk.INSERT, "1.0")
        self.text_area.see(tk.INSERT)
        # Verhindere weitere Verarbeitung des Events
        return "break"


    def _on_key_press(self, event: tk.Event) -> Optional[str]:
        if event.keysym in ("Return", "KP_Enter"):
            ctrl_pressed = is_ctrl_pressed(event.state)
            if self._enter_submits:
                if not ctrl_pressed:
                    self._on_accept()
                    return "break"
                self.text_area.insert("insert", "\n")
                self.text_area.see("insert")
                return "break"
            if ctrl_pressed:
                self._on_accept()
                return "break"
        if event.keysym == "Tab" and self._current_matches:
            self._toggle_shortcut_mode()
            return "break"
        num, is_kp = _resolve_digit_key(event)
        
        # if self._current_matches and num is not None:
        if num is not None:
        
            alt_pressed = is_alt_pressed(event.state)
            ctrl_pressed = is_ctrl_pressed(event.state)
            if self._shortcut_mode == "alt":
                should_trigger = alt_pressed
            elif self._shortcut_mode == "numpad":
                should_trigger = is_kp and not alt_pressed and not ctrl_pressed
            else:
                should_trigger = not alt_pressed and not ctrl_pressed


            if should_trigger:
                if num == 0 and (self._current_matches or self._shortcut_mode == "alt"):
                    self._on_replace_all_and_accept()
                    return "break"

                if self._current_matches:
                    replaceable_matches = sum(1 for m in self._current_matches if m.get("replacements"))
                    if num == 9 and replaceable_matches > 1:
                        self._on_replace_all()
                        return "break"
                    if 1 <= num <= len(self._suggestion_actions):
                        self._suggestion_actions[num - 1]()
                        return "break"
        keysym_num = getattr(event, "keysym_num", None)
        char = resolve_keysym_char(event.keysym, event.char, keysym_num)
        
        if char is not None:
            try:
                self.text_area.delete("sel.first", "sel.last")
            except tk.TclError:
                pass
            self.text_area.insert("insert", char)
            self.text_area.see("insert")
            return "break"
        return None

    def append_text(self, text: str) -> None:
        prev_char = self.text_area.get("insert - 1 chars", "insert")
        prefix = " " if prev_char and not prev_char.isspace() else ""
        self.text_area.insert("insert", prefix + text)
        self.text_area.see("insert")

        # Explicit pause to stabilize GUI event queue on incoming speech chunks
        time.sleep(0.05)
        if get_scratchpad_initial_lt_mode(settings) != "skip":
            self.refresh_analysis()
        else:
            self.text_area.edit_modified(False)
        if self._history_enabled:
            self.refresh_history_suggestions()

    def get_text(self) -> str:
        return self.text_area.get("1.0", "end-1c")

    def _on_text_modified(self, event=None) -> None:
        if not self.text_area.edit_modified():
            return
        self.text_area.edit_modified(False)

        if self._debounce_id is not None:
            self.root.after_cancel(self._debounce_id)
        self._debounce_id = self.root.after(1000, self._trigger_debounced_refresh)

        if self._history_enabled:
            if self._history_debounce_id is not None:
                self.root.after_cancel(self._history_debounce_id)
            delay_ms = 50 if not self.get_text().strip() else int(self._history_profile["debounce_ms"])
            self._history_debounce_id = self.root.after(delay_ms, self._trigger_debounced_history)

    def _trigger_debounced_refresh(self) -> None:
        self._debounce_id = None
        self.refresh_analysis()

    def _trigger_debounced_history(self) -> None:
        self._history_debounce_id = None
        self.refresh_history_suggestions()

    def _compute_history_slot_limit(self, text: str) -> int:
        if not text.strip():
            return 1
        win_h = self.root.winfo_height()
        if win_h <= 1:
            win_h = 480
        try:
            res = self.text_area.count("1.0", "end-1c", "displaylines")
            display_lines = int(res[0]) if res else max(1, len(text.splitlines()))
        except Exception:
            display_lines = max(1, len(text.splitlines()))
        used_ratio = (display_lines * 20) / max(1, win_h - 90)
        if used_ratio > 0.55:
            return 0
        if used_ratio > 0.35:
            return 1
        return 3

    def refresh_history_suggestions(self) -> None:
        if not self._history_enabled:
            return
        self._history_generation += 1
        gen = self._history_generation
        text = self.get_text()
        slot_limit = self._compute_history_slot_limit(text)
        min_score = float(getattr(settings, "SCRATCHPAD_HISTORY_MIN_SIMILARITY", 55))
        threading.Thread(
            target=self._run_history_async,
            args=(text, slot_limit, min_score, gen),
            daemon=True,
        ).start()

    def _run_history_async(self, text: str, slot_limit: int, min_score: float, gen: int) -> None:
        is_empty = not text.strip()
        if slot_limit <= 0:
            suggestions = []
        elif is_empty:
            latest = get_latest_history_entry()
            suggestions = [latest] if latest else []
        else:
            suggestions = find_similar_history(
                text,
                limit=slot_limit,
                min_score=min_score,
                profile=self._history_profile,
            )

        if gen != self._history_generation:
            return

        def _apply_history_updates() -> None:
            try:
                if not self.root.winfo_exists():
                    return
                render_history_panel(
                    self.history_panel,
                    suggestions,
                    self._on_apply_history_suggestion,
                    self._on_delete_history_entry,
                    is_empty_pad=is_empty,
                )
                if suggestions:
                    self.history_panel.pack(
                        side="bottom", fill="x", padx=8, pady=(0, 8), before=self.text_area
                    )
                else:
                    self.history_panel.pack_forget()
            except tk.TclError:
                pass

        run_on_tk_thread(_apply_history_updates)

    def _on_apply_history_suggestion(self, text: str) -> None:
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", text)
        self.text_area.mark_set(tk.INSERT, "end")
        self.text_area.see("end")
        self.text_area.edit_modified(False)
        if get_scratchpad_initial_lt_mode(settings) != "skip":
            self.refresh_analysis()
        self.refresh_history_suggestions()

    def _on_delete_history_entry(self, entry_id: int) -> None:
        delete_history_entry(entry_id)
        self.refresh_history_suggestions()

    def refresh_analysis(self) -> None:
        self._analysis_generation += 1
        gen = self._analysis_generation
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"refresh_analysis called, gen={gen}, text={self.get_text()!r}\n")
            f.flush()
        threading.Thread(
            target=self._run_async, args=(self.get_text(), gen), daemon=True
        ).start()

    def _run_async(self, text: str, gen: int) -> None:
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"_run_async: gen={gen} calling get_languagetool_matches\n")
            f.flush()
        matches = get_languagetool_matches(
            self.server_url, self.language, text
        )
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(
                f"_run_async: gen={gen} got {len(matches)} matches, "
                f"current_generation={self._analysis_generation}, "
                f"scheduling render={gen == self._analysis_generation}\n"
            )
            f.flush()
        if gen != self._analysis_generation:
            return

        def _apply_updates() -> None:
            self._current_matches = matches
            highlight_matches(self.text_area, matches)
            self._render_current_panel()            
            if matches:
                self.panel.pack(side="top", fill="x", padx=8, pady=2, before=self.text_area)
            else:
                self.panel.pack_forget()
                
            with open("/tmp/aura_overlay_debug.log", "a") as f:
                f.write(
                    f"panel visibility updated: matches={len(matches)}, mapped={self.panel.winfo_ismapped()}\n"
                )
                f.flush()
        run_on_tk_thread(_apply_updates)

        
    def _toggle_enter_mode(self) -> None:
        self._enter_submits = not self._enter_submits
        text = "Enter: Inject & Close | Esc: Discard" if self._enter_submits else "Ctrl+Enter: Inject & Close | Esc: Discard"
        self.hint.config(text=text)
        save_scratchpad_state(self._shortcut_mode, self._enter_submits)
    def _toggle_shortcut_mode(self) -> None:
        cycle = {"direct": "alt", "alt": "numpad", "numpad": "direct"}
        self._shortcut_mode = cycle.get(self._shortcut_mode, "direct")
        self._render_current_panel()
        save_scratchpad_state(self._shortcut_mode, self._enter_submits)

    def _render_current_panel(self) -> None:
        self._suggestion_actions, _ = render_suggestions_panel(
            self.panel,
            self._current_matches,
            self._on_replace,
            self._on_replace_all,
            self._toggle_shortcut_mode,
            self._shortcut_mode,
            on_replace_all_and_accept=self._on_replace_all_and_accept,
            actions_container=self.header_actions,
        )



    def _on_replace_all(self, refresh: bool = True) -> None:
        text = self.get_text()
        sorted_matches = sorted(self._current_matches, key=lambda m: m.get("offset", 0), reverse=True)
        for m in sorted_matches:
            reps = m.get("replacements", [])
            if reps:
                text = apply_match_replacement(text, m.get("offset", 0), m.get("length", 0), reps[0])
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", text)

        if refresh:
            self.refresh_analysis()

    def _on_replace_all_and_accept(self) -> None:
        if self._current_matches:
            self._on_replace_all(refresh=False)
        self._on_accept()
        
    def _on_replace(self, offset: int, length: int, rep: str) -> None:
        new_text = apply_match_replacement(
            self.get_text(), offset, length, rep
        )
        self.text_area.delete("1.0", "end")
        self.text_area.insert("1.0", new_text)

        # Non-blocking delay to prevent event race conditions during rapid button replacements
        self.root.after(50, self.refresh_analysis)

    def _on_escape(self, event=None) -> None:
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"Escape key pressed at {event}, destroying scratchpad\n")
            f.flush()
        self.root.destroy()

    def _on_control_return(self, event=None) -> None:
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"Control-Return pressed at {event}, triggering _on_accept\n")
            f.flush()
        self._on_accept()

    def _on_window_destroy(self, event=None) -> None:
        if event and event.widget == self.root:
            with open("/tmp/aura_overlay_debug.log", "a") as f:
                f.write(f"Scratchpad root window destroyed via {event}\n")
                f.flush()

    def _on_accept(self) -> None:
        final_text = self.get_text()
        with open("/tmp/aura_overlay_debug.log", "a") as f:
            f.write(f"_on_accept called, target_window_id={self.target_window_id}\n")
            f.flush()
        if self._history_enabled and final_text.strip():
            max_entries = int(getattr(settings, "SCRATCHPAD_HISTORY_MAX_ENTRIES", 500))
            save_history_entry(final_text, max_entries=max_entries)

        target_window_id = self.target_window_id
        self.root.withdraw()
        self.root.update_idletasks()
        self.root.destroy()
        inject_text_to_window(final_text, target_window_id)
        
        
