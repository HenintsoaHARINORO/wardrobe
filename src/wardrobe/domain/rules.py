"""Pure hard rules and rule scoring."""

from .colours import NEUTRALS
from .models import is_dress
from .occasion import (
    avoided_color_penalty,
    color_reason,
    effective_event,
    prefer_bonus,
    shoe_weather_reason,
)

HEAVY = {"wool", "wool blend", "fleece", "velvet", "tweed"}
BREATHABLE = {"cotton", "linen", "silk", "viscose", "rayon", "canvas"}
BREATHE_NOTE = {"cotton": "breathable", "linen": "very breathable", "silk": "light",
                "canvas": "breathable", "denim": "warm", "leather": "not breathable"}


def item_reason(it, hot, cold, dislikes, ev=None, rainy=False):
    if hot and it.get("fabric", "").lower() in HEAVY:
        return f"heavy fabric ({it['fabric']}) in heat"
    if hot and it.get("season") == "winter":
        return "winter item in heat"
    if cold and it.get("season") == "summer":
        return "summer item in cold"
    if ev is not None:
        reason = color_reason(it, effective_event(ev))
        if reason:
            return reason
    if it.get("category") == "shoes" and (hot or rainy):
        reason = shoe_weather_reason(it, hot, rainy)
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
    if rainy:
        from .occasion import is_water_resistant
        if not is_water_resistant(shoes):
            if shoes.get("closed") is False:
                return "open shoes (not water-resistant) with rain likely"
            return f"shoes not water-resistant ({shoes.get('type')}) with rain likely"
    return None


def rule_score(core, ev, hot, profile):
    ev = effective_event(ev)
    avg = sum(i["formality"] for i in core) / len(core)
    s = -abs(avg - (ev["min_formality"] + 0.7))           # near the dress code, not overdressed
    if hot:
        breathable = sum(i.get("fabric", "").lower() in BREATHABLE for i in core)
        # A breathable dress covers the body like a top + bottom together
        if is_dress(core) and core[0].get("fabric", "").lower() in BREATHABLE:
            breathable += 1
        s += 0.5 * breathable
        if any(i.get("sleeve_length") == "long" for i in core[:-1]):
            s -= 0.3
    if sum(i["color"].lower() not in NEUTRALS for i in core) <= 1:
        s += 1.0                                            # simple colour harmony
    likes = [l.lower() for l in profile.get("likes", [])]
    blob = " ".join(" ".join(str(v).lower() for v in i.values()) for i in core)
    s += 0.7 * sum(l in blob for l in likes)
    main_bottom = core[0] if is_dress(core) else core[1]
    if ev["min_formality"] >= 3 and main_bottom.get("fabric", "").lower() == "denim":
        s -= 0.8
    if profile.get("height_cm", 170) < 160:
        if is_dress(core):
            if core[0].get("length") in ("ankle", "midi"):
                s += 0.4
        else:
            bottom = core[1]
            if bottom.get("rise") == "high":
                s += 0.4
            if bottom.get("length") in ("ankle", "midi"):
                s += 0.2
    s -= avoided_color_penalty(core, ev)
    s += prefer_bonus(core, ev)
    return s
