
import os
from typing import Dict, Any

_CACHED_PROFILE: Dict[str, Any] = {}


def get_hardware_profile() -> Dict[str, Any]:
    """Detect hardware capacity once to adapt debounce, candidate pool, and loop pauses."""
    if _CACHED_PROFILE:
        return _CACHED_PROFILE

    cpu_cores = os.cpu_count() or 2
    ram_gb = 4.0
    try:
        import psutil
        ram_gb = psutil.virtual_memory().total / (1024 ** 3)
    except Exception:
        pass

    is_low_end = cpu_cores <= 2 or ram_gb <= 4.0
    _CACHED_PROFILE.update({
        "cpu_cores": cpu_cores,
        "ram_gb": round(ram_gb, 2),
        "is_low_end": is_low_end,
        "debounce_ms": 750 if is_low_end else 250,
        "candidate_limit": 25 if is_low_end else 75,
        "loop_pause_s": 0.002 if is_low_end else 0.0,
    })
    return _CACHED_PROFILE
