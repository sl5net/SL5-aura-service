import os
import shutil
import subprocess
import sys

from scripts.py.func.get_current_language import get_current_language
from scripts.py.func.get_project_root import get_aura_project_root

HELP_BASE_URL = "https://sl5net.github.io/SL5-aura-service/search_online.html"


def _find_windows_firefox() -> str | None:
    exe = shutil.which("firefox")
    if exe:
        return exe
    for env_key in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env_key)
        if base:
            cand = os.path.join(base, "Mozilla Firefox", "firefox.exe")
            if os.path.isfile(cand):
                return cand
    return None


def open_help_link(query: str = "Teleskop", logger=None) -> None:
    """Open the online help search page in Firefox, cross-platform."""
    project_root = get_aura_project_root()
    lang_code = get_current_language(logger, project_root)
    lang_short = lang_code.split("-")[0]
    url = f"{HELP_BASE_URL}?lang={lang_short}&q={query}"

    stdio = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL}

    if sys.platform.startswith("linux"):
        env = os.environ.copy()
        # Drop preload/venv vars (e.g. libmimalloc) that crash Firefox.
        for key in ("LD_PRELOAD", "LD_LIBRARY_PATH", "VIRTUAL_ENV"):
            env.pop(key, None)
        env.setdefault("DISPLAY", ":0")
        exe = shutil.which("firefox") or shutil.which("firefox-esr")
        if exe:
            subprocess.Popen([exe, url], start_new_session=True, env=env, **stdio)
        elif shutil.which("flatpak"):
            subprocess.Popen(
                ["flatpak", "run", "org.mozilla.firefox", url],
                start_new_session=True,
                env=env,
                **stdio,
            )
    elif sys.platform == "win32":
        exe = _find_windows_firefox()
        if exe:
            flags = (
                getattr(subprocess, "DETACHED_PROCESS", 0)
                | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
            )
            subprocess.Popen([exe, url], creationflags=flags, **stdio)
        else:
            os.startfile(url)
    elif sys.platform == "darwin":
        subprocess.Popen(
            ["open", "-a", "Firefox", url], start_new_session=True, **stdio
        )
