"""Occasion profiles: dress codes, colour restrictions and weather helpers."""

from .colours import color_matches

DRESS_CODE_MIN = {
    "casual wedding": 2,
    "casual": 2,
    "semi-formal": 3,
    "smart casual": 3,
    "formal": 4,
    "black tie": 5,
}

DEFAULT_AVOID_COLORS = ()
DEFAULT_AVOID_MODE = "soft"
DEFAULT_AVOID_CATEGORIES = ("top", "bottom", "dress")


def effective_event(ev):
    """Return a copy of the event with resolved min_formality and defaults."""
    ev = dict(ev or {})
    code = str(ev.get("dress_code", "")).strip().lower()
    if ev.get("min_formality") is None:
        ev["min_formality"] = DRESS_CODE_MIN.get(code, 3)
    ev.setdefault("avoid_colors", list(DEFAULT_AVOID_COLORS))
    ev.setdefault("avoid_colors_mode", DEFAULT_AVOID_MODE)
    ev.setdefault("avoid_colors_categories", list(DEFAULT_AVOID_CATEGORIES))
    ev.setdefault("prefer_categories", [])
    return ev


def is_avoided_color(item, ev):
    cats = ev.get("avoid_colors_categories", DEFAULT_AVOID_CATEGORIES)
    if item.get("category") not in cats:
        return False
    return any(color_matches(item.get("color", ""), c) for c in ev.get("avoid_colors", []))


def color_reason(item, ev):
    """Hard restriction: return reason if the item's colour is forbidden."""
    if ev.get("avoid_colors_mode", DEFAULT_AVOID_MODE) != "hard":
        return None
    if is_avoided_color(item, ev):
        return f"avoided colour ({item.get('color')}) for {ev.get('type', 'event')}"
    return None


def avoided_color_penalty(core, ev):
    if ev.get("avoid_colors_mode", DEFAULT_AVOID_MODE) != "soft":
        return 0.0
    return 0.8 * sum(1 for it in core if is_avoided_color(it, ev))


def prefer_bonus(core, ev):
    wanted = {str(c).lower() for c in ev.get("prefer_categories", [])}
    if not wanted:
        return 0.0
    bonus = 0.0
    for it in core[:-1]:  # core garments only, not shoes
        cat = str(it.get("category", "")).lower()
        typ = str(it.get("type", "")).lower()
        if cat in wanted or any(w in typ for w in wanted):
            bonus += 0.3
    return bonus


def is_water_resistant(shoe):
    """Use the explicit tag, falling back to the legacy closed flag."""
    if "water_resistant" in shoe:
        return bool(shoe["water_resistant"])
    return bool(shoe.get("closed", True))


def shoe_weather_reason(shoe, hot, rainy):
    from .rules import HEAVY
    if rainy and not is_water_resistant(shoe):
        return f"not water-resistant ({shoe.get('type')}) with rain likely"
    if hot and shoe.get("fabric", "").lower() in HEAVY:
        return f"heavy shoe fabric ({shoe.get('fabric')}) in heat"
    return None
