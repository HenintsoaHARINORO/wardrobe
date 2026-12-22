"""Accessory selection and diverse outfit picking."""

from .colours import family
from .models import kind

DIVERSITY_PENALTY = 0.4


def pick_accessories(shoes, ev, weather, hot, wardrobe):
    rain = (weather or {}).get("rain_probability_pct_max") or 0
    feels = (weather or {}).get("feels_like_c_max", 25)
    pool = [a for a in wardrobe if a["category"] == "accessory"
            and a["formality"] >= ev["min_formality"] - 1]
    chosen = []
    for k in ("bag", "earring", "belt", "sunglass", "scarf"):
        cands = [a for a in pool if kind(a) == k]
        if k == "belt":
            cands = [a for a in cands if family(a["color"]) == family(shoes["color"])]
        if k == "sunglass" and not (ev["start_hour"] < 17 and rain < 50):
            continue
        if k == "scarf" and (hot or feels >= 24):
            continue
        if cands:
            chosen.append(cands[0])
    return chosen[:3]


def pick_diverse(ranked, n=3):
    chosen = []
    for _ in range(n):
        best, best_val = None, -1e9
        for c in ranked:
            if c in chosen:
                continue
            ids = {i["id"] for i in c["core"]}
            overlap = sum(len(ids & {i["id"] for i in o["core"]}) for o in chosen)
            val = c["score"] - DIVERSITY_PENALTY * overlap
            if val > best_val:
                best, best_val = c, val
        if best:
            chosen.append(best)
    return chosen
