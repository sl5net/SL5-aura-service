
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def _is_debounced(cooldown_sec: float = 0.8) -> bool:
    """Prevent duplicate launches from double on_match_exec calls."""
    lock = Path(tempfile.gettempdir()) / "sl5_aura" / "open_firefox.lock"
    now = time.time()
    try:
        if lock.exists():
            last_ts = float(lock.read_text(encoding="utf-8").strip())
            if now - last_ts < cooldown_sec:
                return True
        lock.parent.mkdir(parents=True, exist_ok=True)
        lock.write_text(str(now), encoding="utf-8")
    except (OSError, ValueError):
        return False
    return False


def _find_windows_firefox() -> str | None:
    exe = shutil.which("firefox")
    if exe:
        return exe
    for env_key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env_key)
        if base:
            cand = Path(base) / "Mozilla Firefox" / "firefox.exe"
            if cand.is_file():
                return str(cand)
    return None


def launch_firefox() -> None:
    """Launch Firefox detached on Linux, Windows, or macOS."""
    stdio = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}
    if sys.platform.startswith("linux"):

        env = os.environ.copy()
        # Drop preload/venv vars (e.g. libmimalloc) that crash Firefox.
        for key in ("LD_PRELOAD", "LD_LIBRARY_PATH", "VIRTUAL_ENV"):
            env.pop(key, None)
        env.setdefault("DISPLAY", ":0")
        exe = shutil.which("firefox") or shutil.which("firefox-esr")
        cmd = (
            [exe]
            if exe
            else (
                ["flatpak", "run", "org.mozilla.firefox"]
                if shutil.which("flatpak")
                else None
            )
        )
        if cmd:
            subprocess.Popen(cmd, start_new_session=True, env=env, **stdio)
    elif sys.platform == "win32":
        exe = _find_windows_firefox()
        if exe:
            flags = (
                getattr(subprocess, "DETACHED_PROCESS", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
            )
            subprocess.Popen([exe], creationflags=flags, **stdio)
        else:
            os.startfile("firefox")
    elif sys.platform == "darwin":
        subprocess.Popen(
            ["open", "-a", "Firefox"], start_new_session=True, **stdio
        )


def execute(match_data) -> str:
    if not _is_debounced():
        launch_firefox()
    return ""


if __name__ == "__main__":
    launch_firefox()
