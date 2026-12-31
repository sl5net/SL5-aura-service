import json
import os
import sys
import time

for p in ['/opt/cudatext/cudatext/py', '/opt/cudatext/py', '/usr/share/cudatext/py']:
    if os.path.isdir(p) and p not in sys.path:
        sys.path.insert(0, p)

from cudatext import *

readme = """
setup/helpers/linux_mac/cudatext/cuda_disk_wins/__init__.py:6
TEST-COMMANDS:

pkill cudatext 2>/dev/null || true; rm -f /tmp/cuda_disk_wins.log; sleep 1 ; cudatext /tmp/test_disk_wins.txt & sleep 2; 
echo "DISK WINS TEST 123" > /tmp/test_disk_wins.txt; sleep 1; 
clear; cat /tmp/cuda_disk_wins.log

find /opt/cudatext ~/.config/cudatext -name "*.json" 2>/dev/null || true

to see inter errors of CudaText in Terminal:
clear; pkill cudatext 2>/dev/null || true
cudatext -verbose /tmp/test_disk_wins.txt

"""

LOG_FILE = '/tmp/cuda_disk_wins.log'

def _log(msg):
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(f"[{time.strftime('%H:%M:%S')}] {msg}\n")
    except Exception:
        pass

_log("Module loaded")
_log(readme)

# How often (ms) to poll open files for external changes.
TIMER_INTERVAL = 1000

ENC_MAP = {
    'UTF-8': 'utf-8',
    'UTF-8-BOM': 'utf-8-sig',
    'CP1251': 'cp1251',
    'CP1252': 'cp1252',
    'ANSI': 'cp1252',
    'CP866': 'cp866',
    'KOI8-R': 'koi8-r',
    'ISO-8859-1': 'iso-8859-1',
    'UTF-16LE': 'utf-16-le',
    'UTF-16BE': 'utf-16-be',
}


def _safe_get_filename(e):
    try:
        if 'PROP_FN' in globals():
            fn = e.get_prop(PROP_FN, '')
            if fn:
                return fn
    except Exception:
        pass
    try:
        fn = getattr(e, 'path', None)
        if fn:
            return fn
    except Exception:
        pass
    try:
        return e.get_filename()
    except AttributeError:
        return None


class Command:
    def __init__(self):
        self.mtimes = {}   # filename -> last known mtime (float)
        self.timer_started = False
        cfg_path = os.path.join(app_path(APP_DIR_SETTINGS), 'cuda_disk_wins.json')
        try:
            with open(cfg_path, 'r', encoding='utf-8') as f:
                self.enabled = bool(json.load(f).get('enabled', True))
        except Exception:
            self.enabled = True
        _log("[Disk Wins] Plugin Command instance initialized.")

    def _ensure_timer(self):
        if not self.timer_started:
            timer_proc(TIMER_START, self.on_timer, TIMER_INTERVAL)
            self.timer_started = True
            _log(f"Timer started with interval {TIMER_INTERVAL}ms")

    # ---- events -------------------------------------------------
    def on_start(self, ed_self=None):
        _log("on_start event")
        self._ensure_timer()
        self._scan_all(initial=True)

    def on_start2(self, ed_self=None):
        _log("on_start2 event")
        timer_proc(TIMER_START, 'module=cuda_disk_wins;cmd=on_timer;', TIMER_INTERVAL)
        self._scan_all(initial=True)

    def on_open(self, ed_self):
        fn = _safe_get_filename(ed_self)
        _log(f"on_open event: {fn}")
        self._ensure_timer()
        fn = _safe_get_filename(ed_self)
        if fn and fn != '?':
            self._remember(fn)
            
            
    def on_save(self, ed_self):
        fn = _safe_get_filename(ed_self)
        if fn and fn != '?':
            self._remember(fn)

    def on_timer(self, tag='', info=''):
        if not getattr(self, '_timer_logged', False):
            _log("on_timer first tick")
            self._timer_logged = True
        if self.enabled:
            self._scan_all()

    # ---- commands (Plugins menu) ---------------------------------

    def cmd_toggle(self):
        _log("cmd_toggle called")
        self.enabled = not self.enabled
        cfg_path = os.path.join(app_path(APP_DIR_SETTINGS), 'cuda_disk_wins.json')
        try:
            with open(cfg_path, 'w', encoding='utf-8') as f:
                json.dump({'enabled': self.enabled}, f, indent=2)
            _log(f"Config written to {cfg_path}")
        except Exception as ex:
            _log(f"Config write failed: {ex}")
        state_label = 'ON' if self.enabled else 'OFF'
        msg_status(f"Disk Wins auto-reload: {state_label}")
        msg_box(f"Disk Wins auto-reload is now {state_label}", MB_OK | MB_ICONINFO)
        _log(f"msg_box executed for state {state_label}")    
    def cmd_check_now(self):
        self._scan_all()
        msg_status('Disk Wins: checked all open files against disk')

    # ---- internals -------------------------------------------------

    def _remember(self, fn):
        try:
            self.mtimes[fn] = os.path.getmtime(fn)
        except OSError:
            pass

    def _scan_all(self, initial=False):
        handles = list(ed_handles())
        tag = "initial" if initial else "timer"
        logged = getattr(self, "_scan_logged", set())
        if tag not in logged:
            logged.add(tag)
            self._scan_logged = logged
            names = [_safe_get_filename(Editor(h)) for h in handles]
            _log(f"_scan_all ({tag}) handles={handles} names={names!r}")
        for h in handles:
            e = Editor(h)
            fn = _safe_get_filename(e)
            if not fn or fn == '?':
                continue



            try:
                disk_mtime = os.path.getmtime(fn)
            except OSError as ex:
                _log(f"getmtime OSError for {fn!r}: {ex}")
                continue

            known = self.mtimes.get(fn)
            if known is None:
                self.mtimes[fn] = disk_mtime
                _log(f"Tracking file: {fn} (mtime={disk_mtime})")
                continue

            if disk_mtime > known + 0.001:
                if initial:
                    # don't fight the session restore on startup
                    self.mtimes[fn] = disk_mtime
                    continue
                self._reload_from_disk(e, fn, disk_mtime)

    def _reload_from_disk(self, e, fn, disk_mtime):
        py_enc = ENC_MAP.get(e.get_prop(PROP_ENC) or 'UTF-8', 'utf-8')
        try:
            with open(fn, 'r', encoding=py_enc, errors='replace') as f:
                text = f.read()
        except OSError:
            return

        carets = e.get_carets()
        try:
            top_line = e.get_prop(PROP_LINE_TOP)
        except Exception:
            top_line = None

        e.set_text_all(text)
        # Disk always wins: drop the "modified" flag, don't ask anything.
        e.set_prop(PROP_MODIFIED, False)

        if carets:
            x0, y0, x1, y1 = carets[0]
            max_line = max(0, e.get_line_count() - 1)
            y0 = min(y0, max_line)
            if y1 >= 0:
                y1 = min(y1, max_line)
            try:
                e.set_caret(x0, y0, x1, y1, CARET_SET_ONE, CARET_OPTION_NO_SCROLL)
            except Exception:
                pass

        if top_line is not None:
            try:
                e.set_prop(PROP_LINE_TOP, top_line)
            except Exception:
                pass

        self.mtimes[fn] = disk_mtime
        _log(f"File reloaded from disk: {fn}")
        msg_status('Disk Wins: "%s" changed on disk -> reloaded (unsaved editor changes discarded)'
                   % os.path.basename(fn))
# updated 31.12.'26 14:45 Thu
