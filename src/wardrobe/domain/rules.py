"""Pure hard rules and explainable rule scoring."""

from .colours import is_neutral
from .models import is_dress
from .occasion import (
    avoided_color_penalty,
    color_reason,
    effective_event,
    is_beach_event,
    is_errand_event,
    is_water_resistant,
    prefer_bonus,
    rain_risk,
    shoe_weather_reason,
)

HEAVY = {"wool", "wool blend", "fleece", "velvet", "tweed"}
BREATHABLE = {"cotton", "linen", "silk", "viscose", "rayon", "canvas"}
BREATHE_NOTE = {"cotton": "breathable", "linen": "very breathable", "silk": "light",
                "canvas": "breathable", "denim": "warm", "leather": "not breathable"}
WARM_FABRICS = HEAVY | {"denim"}


def item_reason(it, hot, cold, dislikes, ev=None, rainy=False):
    if hot and it.get("fabric", "").lower() in HEAVY:
        return f"heavy fabric ({it['fabric']}) in heat"
    if hot and it.get("season") == "winter":
        return "winter item in heat"
    if cold and it.get("season") == "summer":
        return "summer item in cold"
    if ev is not None:
        ev = effective_event(ev)
        if it.get("id") in ev.get("exclude_ids", []):
            return "excluded for this event"
        reason = color_reason(it, ev)
        if reason:
            return reason
        garment = it.get("type", "").lower()
        if ev["min_formality"] < 3 and ("trouser" in garment or "pants" in garment):
            return "trousers are kept for dressier events"
    if it.get("category") == "shoes" and (hot or rainy):
        reason = shoe_weather_reason(it, hot, rainy and not is_beach_event(ev))
        if reason:
            return reason
    blob = " ".join(str(v).lower() for v in it.values())
    for d in dislikes:
        if d.lower() in blob:
            return f"matches dislike '{d}'"
    return None


def combo_reason(core, ev, rainy):
    ev = effective_event(ev)
    need = ev["min_formality"]
    shoes = core[-1]
    avg = sum(i["formality"] for i in core) / len(core)
    if avg < need:
        return f"avg formality {avg:.1f} < {need}"
    if shoes["formality"] < need:
        return f"shoes too casual ({shoes['type']}, formality {shoes['formality']})"
    if any(i["formality"] < need - 1 for i in core[:-1]):
        return "dress too casual" if is_dress(core) else "top or bottom too casual"
    if rainy and not is_beach_event(ev) and not is_water_resistant(shoes):
        if shoes.get("closed") is False:
            return "open shoes (not water-resistant) with rain likely"
        return f"shoes not water-resistant ({shoes.get('type')}) with rain likely"
    return None


def weather_context(weather, ev=None):
    """Normalise weather and event exposure into explicit scoring inputs.

    Missing weather is tagged as an assumption (25C feels-like, 0% rain) so
    callers can disclose that ranking is not weather-informed.
    """
    provided = weather is not None
    w = weather or {}
    feels = w.get("feels_like_c_max")
    feels_assumed = feels is None
    feels = 25.0 if feels is None else float(feels)
    temp_range = w.get("temp_c_range") or [feels, feels]
    tmax = temp_range[-1] if temp_range else feels
    rain_pct = w.get("rain_probability_pct_max") or 0
    risk, exposure_label = rain_risk(w, ev or {})
    cold = tmax < 18 or feels < 18
    level = "cold" if cold else "hot" if feels >= 28 else "warm" if feels >= 26 else "mild"
    hot = level == "hot"
    warm = level in ("hot", "warm")
    return {
        "provided": provided,
        "assumed": not provided or feels_assumed,
        "feels": feels,
        "temp_range": temp_range,
        "rain_pct": rain_pct,
        "rain_risk": risk,
        "exposure": exposure_label,
        "hot": hot,
        "warm": warm,
        "cold": cold,
        "rainy": risk >= 0.5,
        "heat_level": level,
    }


def _add(breakdown, name, value):
    value = round(float(value), 2)
    if abs(value) >= 0.005:
        breakdown[name] = round(breakdown.get(name, 0.0) + value, 2)


def outer_layer_score(outer, ev):
    """How much cold-weather comfort an outerwear layer contributes."""
    if not outer:
        return 0.0
    ev = effective_event(ev)
    score = 0.8
    fabric = outer.get("fabric", "").lower()
    if fabric in HEAVY:
        score += 0.3  # heavier outer layers are warmer in cold weather
    # Prefer outerwear close to the event's formality target, not the most casual.
    formality = outer.get("formality", 3)
    score -= 0.2 * abs(formality - (ev["min_formality"] + 0.7))
    return score


def outer_choice_key(outer, ev):
    """Deterministic preference order for choosing one outer layer."""
    ev = effective_event(ev)
    target = ev["min_formality"] + 0.7
    formality_gap = abs(outer.get("formality", 3) - target)
    return (-round(formality_gap, 4), round(outer_layer_score(outer, ev), 4), -outer.get("id", 0))


def score_outfit(core, ev, weather, profile, outer=None):
    """Return (rule score, component breakdown) for one outfit.

    The total is only comparable between outfits in the same event/weather
    context; the breakdown shows which contributions produced it.
    """
    ev = effective_event(ev)
    ctx = weather_context(weather, ev)
    profile = profile or {}
    breakdown = {}

    # Formality near the event's dress code (not over- or under-dressed).
    avg = sum(i["formality"] for i in core) / len(core)
    target = ev["min_formality"] + (0.2 if is_beach_event(ev) else 0.7)
    _add(breakdown, "formality", -abs(avg - target))

    # Simple colour harmony: neutrals are effortless; a second or third
    # non-neutral piece is tolerated with a graded penalty instead of a cliff.
    non_neutrals = sum(not is_neutral(i.get("color", "")) for i in core)
    harmony = max(0.0, 1.0 - 0.4 * max(0, non_neutrals - 1))
    _add(breakdown, "colour harmony", harmony)

    likes = [like.lower() for like in profile.get("likes", [])]
    blob = " ".join(" ".join(str(v).lower() for v in i.values()) for i in core)
    _add(breakdown, "likes", 0.7 * sum(like in blob for like in likes))

    main_bottom = core[0] if is_dress(core) else core[1]
    if ev["min_formality"] >= 3 and main_bottom.get("fabric", "").lower() == "denim":
        _add(breakdown, "fabric formality", -0.8)

    if profile.get("height_cm", 170) < 160 and not is_beach_event(ev):
        if is_dress(core):
            if core[0].get("length") in ("ankle", "midi"):
                _add(breakdown, "height line", 0.4)
        else:
            bottom = core[1]
            if bottom.get("rise") == "high":
                _add(breakdown, "height line", 0.4)
            if bottom.get("length") in ("ankle", "midi"):
                _add(breakdown, "height line", 0.2)

    _add(breakdown, "avoided colours", -avoided_color_penalty(core, ev))
    _add(breakdown, "preferred categories", prefer_bonus(core, ev))

    garments = list(core[:-1])

    # Heat comfort: breathable layers help; heavy items are already hard-filtered.
    if ctx["heat_level"] in ("hot", "warm"):
        breathable = sum(i.get("fabric", "").lower() in BREATHABLE for i in garments)
        if is_dress(core) and core[0].get("fabric", "").lower() in BREATHABLE:
            breathable += 1
        if ctx["heat_level"] == "hot":
            _add(breakdown, "heat comfort", 0.5 * breathable)
            if any(i.get("sleeve_length") == "long" for i in garments):
                _add(breakdown, "heat comfort", -0.3)
        else:
            _add(breakdown, "heat comfort", 0.25 * breathable)
            if any(i.get("sleeve_length") == "long" for i in garments):
                _add(breakdown, "heat comfort", -0.15)

    # Cold comfort: warm fabrics/sleeves, coverage, and an outer layer.
    if ctx["cold"]:
        cold_score = 0.0
        for it in garments:
            fabric = it.get("fabric", "").lower()
            if fabric in HEAVY:
                cold_score += 0.4
            elif fabric in WARM_FABRICS:
                cold_score += 0.2
            sleeve = it.get("sleeve_length")
            if sleeve == "long":
                cold_score += 0.2
            elif sleeve in ("short", "sleeveless"):
                cold_score -= 0.2
            if it.get("length") in ("short", "mini"):
                cold_score -= 0.3
        if outer:
            cold_score += outer_layer_score(outer, ev)
        else:
            cold_score -= 0.5
        _add(breakdown, "cold comfort", cold_score)

    # Graded rain exposure: probability x time/outdoor exposure.
    risk = ctx["rain_risk"]
    if risk > 0.03 and not is_water_resistant(core[-1]):
        weight = 0.3 if is_beach_event(ev) else 2.0
        _add(breakdown, "rain exposure", -min(1.2, weight * risk))

    # Errand context: movement ease and footwear derived from item data,
    # never from a blanket "skirt is impractical" or "sneakers are comfortable".
    if is_errand_event(ev):
        movement = 0.0
        for it in garments:
            fit = it.get("fit", "").lower()
            if fit == "relaxed":
                movement += 0.25
            elif fit == "regular":
                movement += 0.1
            elif fit in ("slim", "fitted", "skinny"):
                movement -= 0.15
        _add(breakdown, "movement", movement)

        shoe = core[-1]
        footwear = 0.0
        closed = shoe.get("closed")
        if closed is True:
            footwear += 0.15
        elif closed is False:
            footwear -= 0.2
        heel = str(shoe.get("heel_height", "")).lower()
        if heel in ("flat", "low"):
            footwear += 0.2
        elif heel in ("high", "stiletto", "platform"):
            footwear -= 0.5
        _add(breakdown, "walking footwear", footwear)

    if is_beach_event(ev):
        shoe = core[-1]
        footwear = 0.5 if shoe.get("closed") is False else 0.0
        heel = str(shoe.get("heel_height", "")).lower()
        if heel == "flat":
            footwear += 0.2
        elif heel == "low":
            footwear -= 0.1
        elif heel in ("high", "stiletto", "platform"):
            footwear -= 0.4
        _add(breakdown, "beach footwear", footwear)

        # Long skirts and dresses are fine; long trousers and jeans lose a little.
        length = main_bottom.get("length")
        skirt_or_dress = is_dress(core) or "skirt" in main_bottom.get("type", "").lower()
        if length in ("short", "mini"):
            _add(breakdown, "beach length", 0.2)
        elif length == "knee":
            _add(breakdown, "beach length", 0.1)
        elif length in ("ankle", "midi", "maxi", "full") and not skirt_or_dress:
            _add(breakdown, "beach length", -0.2)

        if any(i.get("sleeve_length") == "sleeveless" for i in core[:-1]):
            _add(breakdown, "beach sleeveless", 0.2)
        if "white" in main_bottom.get("color", "").lower():
            _add(breakdown, "beach sand", -0.15)

    total = round(sum(breakdown.values()), 2)
    return total, breakdown


def format_contributions(contributions):
    """Human-readable score breakdown such as 'heat comfort +1.00, formality +0.30'."""
    return ", ".join(f"{name} {value:+.2f}" for name, value in contributions.items())


def rule_score(core, ev, hot, profile, outer=None):
    """Backwards-compatible score wrapper used by tests/tools."""
    weather = ({"feels_like_c_max": 30, "temp_c_range": [25, 25],
                "rain_probability_pct_max": 0} if hot else None)
    total, _ = score_outfit(core, ev, weather, profile, outer=outer)
    return total
