# ---
import sys
sys.path.insert(0, '.')
from scripts.py.func.config.dynamic_settings import settings
print("SCRATCHPAD_REVIEW_MODE_ENABLED =", getattr(settings, "SCRATCHPAD_REVIEW_MODE_ENABLED", False))
