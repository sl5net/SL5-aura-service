
import re
from datetime import datetime, timedelta


def parse_alarm_time(text: str, now: datetime | None = None) -> tuple[float, str] | None:
    """Parse relative ('in N minutes') or clock ('HH:MM') alarm time."""
    ref = now or datetime.now()
    lowered = text.lower()

    rel_match = re.search(
        r"\bin\s+(\d+)\s*(seconds?|secs?|minutes?|mins?|hours?|hrs?)\b",
        lowered,
    )
    if rel_match:
        amount = int(rel_match.group(1))
        unit = rel_match.group(2)
        if unit.startswith("sec"):
            target = ref + timedelta(seconds=amount)
        elif unit.startswith("min"):
            target = ref + timedelta(minutes=amount)
        else:
            target = ref + timedelta(hours=amount)
        return target.timestamp(), target.strftime("%H:%M")

    abs_match = re.search(r"\b(\d{1,2})[:.](\d{2})\b", lowered)
    if abs_match:
        hour, minute = int(abs_match.group(1)), int(abs_match.group(2))
        if 0 <= hour <= 23 and 0 <= minute <= 59:
            target = ref.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if target <= ref:
                target += timedelta(days=1)
            return target.timestamp(), target.strftime("%H:%M")

    return None
