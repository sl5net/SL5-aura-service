from typing import Tuple


def calculate_overlay_position(
    mon_x: int,
    mon_y: int,
    mon_w: int,
    mon_h: int,
    size: int,
    position_code: str = "tr",

    margin: int = 16,
    width: int = 0,
) -> Tuple[int, int]:
    w = width if width > 0 else size
    code = position_code.lower()
    if code == "bl":
        return mon_x + margin, mon_y + mon_h - size - margin
    return mon_x + mon_w - w - margin, mon_y + margin
