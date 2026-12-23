"""Occasion profiles: dress codes, colour restrictions and weather helpers."""

import re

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
DEFAULT_ACCESSORY_POLICY = "any"

ERRAND_OCCASIONS = {"errand", "errands", "shopping", "grocery", "groceries"}
ERRAND_KEYWORDS = ("grocery", "grocer", "shopping", "errand", "market")


def effective_event(ev):
    """Return a copy of the event with resolved min_formality and defaults."""
    ev = dict(ev or {})
    code = str(ev.get("dress_code", "")).strip().lower()
    if ev.get("min_formality") is None:
        ev["min_formality"] = DRESS_CODE_MIN.get(code, 3)
    ev.setdefault("start_hour", 12)
    ev.setdefault("avoid_colors", list(DEFAULT_AVOID_COLORS))
    ev.setdefault("avoid_colors_mode", DEFAULT_AVOID_MODE)
    ev.setdefault("avoid_colors_categories", list(DEFAULT_AVOID_CATEGORIES))
    ev.setdefault("prefer_categories", [])
    ev.setdefault("accessories", DEFAULT_ACCESSORY_POLICY)
    return ev


def is_errand_event(ev):
    """Groceries/errands imply walking, practical footwear and light layers."""
    ev = ev or {}
    occasion = str(ev.get("occasion", "")).lower().strip()
    event_type = str(ev.get("type", "")).lower()
    return occasion in ERRAND_OCCASIONS or any(k in event_type for k in ERRAND_KEYWORDS)


def is_beach_event(ev):
    ev = ev or {}
    return any("beach" in str(ev.get(k, "")).lower()
               for k in ("type", "occasion", "indoor_outdoor"))


def outdoor_exposure(ev):
    """Return (factor 0..1, short label) for how much the event is outdoors.

    Duration is used as a proxy for time outside when no explicit short walk
    is mentioned. Indoor-only events keep a small factor for travel to/from.
    """
    ev = ev or {}
    text = str(ev.get("indoor_outdoor", "")).lower()
    duration = ev.get("duration_hours") or 0
    if "short" in text and ("outdoor" in text or "walk" in text):
        return 0.5, "short outdoor walk"
    if "outdoor" in text or "walk" in text:
        return (1.0 if duration >= 3 else 0.75), "outdoor"
    if "indoor" in text:
        return 0.1, "indoor"
    return 0.5, "unspecified"


def rain_risk(weather, ev):
    """Effective rain exposure: probability times time/outdoor exposure factor."""
    rain_pct = (weather or {}).get("rain_probability_pct_max") or 0
    factor, label = outdoor_exposure(ev)
    return (rain_pct / 100.0) * factor, label


def accessory_policy(ev):
    """Return 'any', 'minimal' or 'none' from event['accessories']."""
    raw = str((ev or {}).get("accessories", DEFAULT_ACCESSORY_POLICY)).lower().strip()
    if raw in ("none", "no", "off", "0", "false"):
        return "none"
    if raw in ("minimal", "minimalist", "1", "one"):
        return "minimal"
    return "any"


def _type_head(item):
    words = re.findall(r"[a-z]+", str(item.get("type", "")).lower())
    return words[-1] if words else ""


def prefers_item(item, wanted):
    """Whether a preference word names this item's category or head garment noun.

    This prevents 'dress' from matching 'dress trousers' while still matching
    'slip dress' and a separate 'skirt'.
    """
    wanted = str(wanted or "").lower().strip()
    if not wanted:
        return False
    category = str(item.get("category", "")).lower()
    item_type = str(item.get("type", "")).lower()
    if wanted == category or wanted == _type_head(item):
        return True
    return " " in wanted and item_type.endswith(wanted)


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
        if any(prefers_item(it, w) for w in wanted):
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
