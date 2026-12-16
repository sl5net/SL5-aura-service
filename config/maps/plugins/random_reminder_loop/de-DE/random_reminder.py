
import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
STATE_PATH = BASE_DIR / "state.json"

REMINDERS: tuple[str, ...] = (
    "Placeholder reminder 1.",
    "Placeholder reminder 2.",
    "Placeholder reminder 3.",
    "Placeholder reminder 4.",
    "Placeholder reminder 5.",
)


def build_next_cycle(
    items: tuple[str, ...],
    last_item: str | None,
) -> list[str]:
    """Return a shuffled cycle whose first item differs from last_item."""
    pool = list(items)
    random.shuffle(pool)
    if len(pool) > 1 and last_item is not None and pool[0] == last_item:
        swap_idx = next(
            (i for i, item in enumerate(pool) if item != last_item),
            0,
        )
        pool[0], pool[swap_idx] = pool[swap_idx], pool[0]
    return pool


def select_next_reminder(
    items: tuple[str, ...],
    remaining: list[str],
    last_item: str | None,
) -> tuple[str, list[str]]:
    """Pure state transition returning (chosen_reminder, next_remaining)."""
    valid_remaining = [item for item in remaining if item in items]
    pool = valid_remaining if valid_remaining else build_next_cycle(
        items,
        last_item,
    )
    return pool[0], pool[1:]


def load_state(state_path: Path) -> tuple[list[str], str | None]:
    """Load persisted shuffle-bag state; fall back cleanly if missing."""
    if not state_path.exists():
        return [], None
    try:
        with state_path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        remaining = data.get("remaining", [])
        last_item = data.get("last_item")
        if not isinstance(remaining, list):
            remaining = []
        if last_item is not None and not isinstance(last_item, str):
            last_item = None
        return remaining, last_item
    except (OSError, json.JSONDecodeError, AttributeError):
        return [], None


def save_state(
    state_path: Path,
    remaining: list[str],
    last_item: str,
) -> None:
    """Persist remaining cycle items and last emitted item as JSON."""
    payload = {"remaining": remaining, "last_item": last_item}
    with state_path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)


def execute(match_data: dict) -> str:
    """Entry point invoked by AURA on_match_exec."""
    _ = match_data
    remaining, last_item = load_state(STATE_PATH)
    chosen, next_remaining = select_next_reminder(
        REMINDERS,
        remaining,
        last_item,
    )
    save_state(STATE_PATH, next_remaining, chosen)
    return chosen
