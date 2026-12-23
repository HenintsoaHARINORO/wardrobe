"""Validation and system prompt for the direct LLM stylist path.

check_outfit() is a limited post-recommendation sanity check, not a style or
safety guarantee. VALIDATION_SCOPE is shown next to validation results.
"""

import re

from ..domain.models import is_dress
from ..domain.occasion import effective_event, is_beach_event, is_water_resistant

VALIDATION_SCOPE = ("outfit structure, dress-code formality, "
                    "rain-safe shoes, reasoning item references")

SYSTEM = (
    "You are a personal stylist. Use ONLY items from the wardrobe list, referenced by id. "
    "Reply with JSON only, no other text, in this shape: "
    '{"outfits": [{"name": str, "item_ids": [int], "reasoning": str, "missing_pieces": [str]}]}. '
    "Each outfit needs either exactly one top, one bottom, and one pair of shoes, "
    "OR one dress and one pair of shoes (do not add a top or bottom with a dress). "
    "Outerwear is optional. Add 1 to 3 accessories (belt, bag, jewelry, sunglasses, scarf) "
    "only if they suit the look and the weather. "
    "Every item you mention in the reasoning MUST also appear in item_ids. "
    "Never pick items below the event's min_formality for top, bottom, dress or shoes. "
    "Use the WEATHER: avoid heavy fabrics in heat, prefer breathable ones, "
    "choose water-resistant or closed shoes and a layer if rain is likely, and skip sunglasses at night. "
    "Tailor outfits to the PROFILE: consider proportions for height and body shape, "
    "and colors that suit the skin tone. Respect likes and dislikes over general style rules. "
    "If something would complete the look but is not in the wardrobe, put it in missing_pieces."
)


def check_outfit(outfit, by_id, event, weather, wardrobe):
    event = effective_event(event)
    problems = []
    ids = outfit.get("item_ids", [])

    bad = [i for i in ids if i not in by_id]
    if bad:
        problems.append(f"hallucinated ids: {bad}")
    items = [by_id[i] for i in ids if i in by_id]
    cats = [it["category"] for it in items]

    top_n, bottom_n = cats.count("top"), cats.count("bottom")
    dress_n, shoes_n = cats.count("dress"), cats.count("shoes")
    if dress_n > 1:
        problems.append(f"{dress_n} items of category 'dress' (expected at most 1)")
    elif dress_n == 1:
        if top_n or bottom_n:
            problems.append("dress outfit should not include a top or bottom")
    else:
        if top_n != 1:
            problems.append(f"{top_n} items of category 'top' (expected 1)")
        if bottom_n != 1:
            problems.append(f"{bottom_n} items of category 'bottom' (expected 1)")
    if shoes_n != 1:
        problems.append(f"{shoes_n} items of category 'shoes' (expected 1)")
    if cats.count("accessory") > 3:
        problems.append("more than 3 accessories")

    # dress code: average formality of the core pieces
    core = [it["formality"] for it in items if it["category"] in ("top", "bottom", "dress", "shoes")]
    if core and sum(core) / len(core) < event["min_formality"]:
        problems.append(
            f"too casual for the dress code (avg formality {sum(core)/len(core):.1f}, need {event['min_formality']})"
        )

    # items mentioned in the reasoning but not actually in the outfit
    text = outfit.get("reasoning", "").lower()
    present = {it["type"].lower() for it in items}
    for t in sorted({it["type"].lower() for it in wardrobe} - present):
        if re.search(rf"(?<![\w-]){re.escape(t)}(?![\w-])", text):
            problems.append(f"reasoning mentions '{t}' but it is not in item_ids")

    # weather
    if weather:
        rain = weather.get("rain_probability_pct_max") or 0
        if rain >= 50 and not is_beach_event(event):
            for it in items:
                if it["category"] == "shoes" and not is_water_resistant(it):
                    problems.append("non-water-resistant shoes with high rain chance")

    return problems
