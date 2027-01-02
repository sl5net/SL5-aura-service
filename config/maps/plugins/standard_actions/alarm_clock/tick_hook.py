
from config.maps.plugins.standard_actions.alarm_clock.helpers.check_due_alarms import (
    check_due_alarms,
)

def on_tick() -> None:
    """Periodic hook executed by main loop every ~5 seconds."""
    check_due_alarms()
