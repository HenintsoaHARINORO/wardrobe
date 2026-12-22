"""Accessory selection, shoe variety and diverse outfit picking."""

from .colours import belt_matches
from .models import hero_garment, kind

DIVERSITY_PENALTY = 0.4
SHOE_REPEAT_PENALTY = 0.6
REPEAT_HERO_PENALTY = 1.0


def pick_accessories(shoes, ev, weather, hot, wardrobe, variant=0):
    rain = (weather or {}).get("rain_probability_pct_max") or 0
    feels = (weather or {}).get("feels_like_c_max", 25)
    pool = [a for a in wardrobe if a["category"] == "accessory"
            and a["formality"] >= ev["min_formality"] - 1]
    chosen = []
    kinds = ("bag", "earring", "belt", "sunglass", "scarf")
    for kind_index, k in enumerate(kinds):
        cands = [a for a in pool if kind(a) == k]
        if k == "belt":
            cands = [a for a in cands if belt_matches(a.get("color", ""), shoes.get("color", ""))]
        if k == "sunglass" and not (ev["start_hour"] < 17 and rain < 50):
            continue
        if k == "scarf" and (hot or feels >= 24):
            continue
        if cands:
            chosen.append(cands[(variant + kind_index) % len(cands)])
    return chosen[:3]


def _pick_pass(ranked, n, allow_repeat_hero, hero_penalty):
    chosen = []
    for _ in range(n):
        best, best_val = None, -1e9
        for c in ranked:
            if c in chosen:
                continue
            ids = {i["id"] for i in c["core"]}
            overlap = sum(len(ids & {i["id"] for i in o["core"]}) for o in chosen)
            hero = hero_garment(c["core"])
            chosen_heroes = {hero_garment(o["core"])["id"] for o in chosen}
            if not allow_repeat_hero and hero["id"] in chosen_heroes:
                continue
            penalties = DIVERSITY_PENALTY * overlap
            if allow_repeat_hero and hero["id"] in chosen_heroes:
                penalties += hero_penalty
            chosen_shoes = {o["core"][-1]["id"] for o in chosen}
            if c["core"][-1]["id"] in chosen_shoes:
                penalties += SHOE_REPEAT_PENALTY
            val = c["score"] - penalties
            if val > best_val:
                best, best_val = c, val
        if best:
            chosen.append(best)
    return chosen


def pick_outfits(ranked, n=3):
    """Pick up to n outfits: strict hero uniqueness, then relaxed, then fallback."""
    n = min(n, len(ranked))
    if n <= 0:
        return []
    chosen = _pick_pass(ranked, n, allow_repeat_hero=False, hero_penalty=REPEAT_HERO_PENALTY)
    if len(chosen) < n:
        chosen = _pick_pass(ranked, n, allow_repeat_hero=True, hero_penalty=REPEAT_HERO_PENALTY)
    if len(chosen) < n:
        chosen = []
        for c in ranked:
            if c not in chosen:
                chosen.append(c)
            if len(chosen) == n:
                break
    return chosen


def pick_diverse(ranked, n=3):
    """Backwards-compatible wrapper."""
    chosen = []
    for _ in range(min(n, len(ranked))):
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
