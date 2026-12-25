
from datetime import datetime
import random

DEFAULT_PLACEHOLDER = "{greeting}"
DEFAULT_SLOTS = (
    (5, 11, ("Good morning",)),
    (11, 18, ("Hello",)),
    (18, 22, ("Good evening",)),
    (22, 5, ("Good night",)),
)


def resolve_greeting_candidates(hour, slots):
    """Return greeting candidates matching the given hour (0-23)."""
    for start_hour, end_hour, candidates in slots:
        if start_hour <= end_hour:
            if start_hour <= hour < end_hour:
                return candidates
        elif hour >= start_hour or hour < end_hour:
            return candidates
    return ()


def pick_greeting(candidates, chooser=random.choice):
    """Select a greeting string from a sequence or single string."""
    if isinstance(candidates, str):
        return candidates
    return chooser(candidates) if candidates else ""


def apply_greeting(template, placeholder, greeting):
    """Replace placeholder in template or return greeting directly."""
    if template and placeholder in template:
        return template.replace(placeholder, greeting)
    return greeting


def execute(match_data):
    """Return text with the time-based greeting placeholder resolved."""
    data = match_data or {}
    rule_options = data.get("rule_options") or {}
    template = data.get("text_after_replacement") or ""
    placeholder = rule_options.get(
        "greeting_placeholder",
        DEFAULT_PLACEHOLDER,
    )
    slots = rule_options.get("greeting_slots", DEFAULT_SLOTS)
    candidates = resolve_greeting_candidates(datetime.now().hour, slots)
    greeting = pick_greeting(candidates)
    return apply_greeting(template, placeholder, greeting)
