"""Accessory selection, shoe variety and diverse outfit picking."""

import itertools

from .colours import belt_matches
from .models import hero_garment, kind
from .occasion import accessory_policy

DIVERSITY_PENALTY = 0.4
SHOE_REPEAT_PENALTY = 0.6
REPEAT_HERO_PENALTY = 1.0
REPEAT_CORE_PENALTY = 0.6


def pick_accessories(shoes, ev, weather, hot, wardrobe, variant=0):
    policy = accessory_policy(ev)
    if policy == "none":
        return []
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
    limit = 1 if policy == "minimal" else 3
    return chosen[:limit]


def _pick_pass(ranked, n, mode):
    """mode: 'strict_core' (no repeated core pieces), 'strict_hero' (no repeated
    hero garment), or 'relaxed' (repeats allowed with penalties)."""
    chosen = []
    for _ in range(n):
        best, best_val = None, -1e9
        chosen_core_ids = {i["id"] for o in chosen for i in o["core"]}
        chosen_hero_ids = {hero_garment(o["core"])["id"] for o in chosen}
        chosen_shoe_ids = {o["core"][-1]["id"] for o in chosen}
        for c in ranked:
            if c in chosen:
                continue
            core = c["core"]
            ids = {i["id"] for i in core}
            hero_id = hero_garment(core)["id"]
            shoe_id = core[-1]["id"]
            if mode == "strict_core" and ids & chosen_core_ids:
                continue
            if mode == "strict_hero" and hero_id in chosen_hero_ids:
                continue
            overlap = sum(len(ids & {i["id"] for i in o["core"]}) for o in chosen)
            penalties = DIVERSITY_PENALTY * overlap
            if hero_id in chosen_hero_ids:
                penalties += REPEAT_HERO_PENALTY
            non_hero_repeats = (ids & chosen_core_ids) - {hero_id}
            penalties += REPEAT_CORE_PENALTY * len(non_hero_repeats)
            if shoe_id in chosen_shoe_ids:
                penalties += SHOE_REPEAT_PENALTY
            val = c["score"] - penalties
            if val > best_val:
                best, best_val = c, val
        if best:
            chosen.append(best)
    return chosen


def _conflict_ids(core, ignore_shoes=False):
    return {
        i["id"] for i in core
        if not (ignore_shoes and i.get("category") == "shoes")
    }


def _best_distinct_combo(ranked, n, ignore_shoes=False):
    """Exact best-scoring n-outfit combination with pairwise distinct cores."""
    candidates = ranked[:30]
    if len(candidates) < n:
        return []
    keys = [_conflict_ids(c["core"], ignore_shoes) for c in candidates]
    best, best_total = None, None
    for combo in itertools.combinations(range(len(candidates)), n):
        used = set()
        clash = False
        for idx in combo:
            if keys[idx] & used:
                clash = True
                break
            used |= keys[idx]
        if clash:
            continue
        total = sum(candidates[idx]["score"] for idx in combo)
        if best_total is None or total > best_total:
            best, best_total = combo, total
    if best is None:
        return []
    return [candidates[idx] for idx in best]


def pick_outfits(ranked, n=3):
    """Pick up to n outfits with the strongest feasible diversity.

    Preference order: all core pieces distinct -> top/bottom/dress distinct
    (repeating shoes only if forced) -> repeatable fallback with penalties.
    """
    n = min(n, len(ranked))
    if n <= 0:
        return []
    chosen = _best_distinct_combo(ranked, n, ignore_shoes=False)
    if not chosen:
        chosen = _best_distinct_combo(ranked, n, ignore_shoes=True)
    if not chosen:
        chosen = _pick_pass(ranked, n, mode="strict_hero")
    if len(chosen) < n:
        chosen = _pick_pass(ranked, n, mode="relaxed")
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
