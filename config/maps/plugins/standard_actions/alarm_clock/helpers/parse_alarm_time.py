
import re
from datetime import datetime, timedelta


def parse_alarm_time(
    text: str,
    now: datetime | None = None,
    unit_prefixes: dict[str, str] | None = None,
    number_words: dict[str, int] | None = None,
    hour_words: list[str] | None = None,
) -> tuple[float, str] | None:
    """Parse relative ('in N <unit>') or clock ('HH:MM') alarm time."""
    ref = now or datetime.now()
    lowered = text.lower()
    prefixes = unit_prefixes or {"sec": "seconds", "min": "minutes", "hr": "hours", "h": "hours"}
    words = number_words or {"a": 1, "an": 1, "one": 1, "two": 2, "three": 3, "five": 5, "ten": 10}

    rel_match = re.search(r"\bin\s+(\d+|[^\W\d_]+)\s*([a-z]+)\b", lowered)
    if rel_match:
        token, unit = rel_match.group(1), rel_match.group(2)
        amount = int(token) if token.isdigit() else words.get(token)
        if amount is not None:
            for prefix, kind in prefixes.items():
                if unit.startswith(prefix):
                    target = ref + timedelta(**{kind: amount})
                    return target.timestamp(), target.strftime("%H:%M")

    abs_match = re.search(r"\b(\d{1,2})[:.](\d{2})\b", lowered)
    if abs_match:
        hour, minute = int(abs_match.group(1)), int(abs_match.group(2))
        if 0 <= hour <= 23 and 0 <= minute <= 59:
            target = ref.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if target <= ref:
                target += timedelta(days=1)
            return target.timestamp(), target.strftime("%H:%M")

    if hour_words:
        h_pat = "|".join(re.escape(w) for w in hour_words)
        hr_match = re.search(rf"\b(\d{{1,2}})\s*(?:{h_pat})\s*(\d{{1,2}})?\b", lowered)
        if hr_match:
            hour = int(hr_match.group(1))
            minute = int(hr_match.group(2) or 0)
            if 0 <= hour <= 23 and 0 <= minute <= 59:
                target = ref.replace(hour=hour, minute=minute, second=0, microsecond=0)
                if target <= ref:
                    target += timedelta(days=1)
                return target.timestamp(), target.strftime("%H:%M")

    return None
