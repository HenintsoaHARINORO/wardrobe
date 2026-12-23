"""Accessory selection, shoe variety, shortlist diversity and diverse outfit picking."""

import itertools
from collections import Counter

from .colours import belt_matches
from .models import hero_garment, kind, outfit_item_ids
from .occasion import accessory_policy, is_beach_event

DIVERSITY_PENALTY = 0.4
SHOE_REPEAT_PENALTY = 0.6
REPEAT_HERO_PENALTY = 1.0
REPEAT_CORE_PENALTY = 0.6
REPEAT_ACCESSORY_PENALTY = 0.35
REPEAT_OUTER_PENALTY = 0.25
USED_ITEM_PENALTY = 0.18
SHORTLIST_REPEAT_PENALTY = 0.12

ACCESSORY_KINDS = ("bag", "earring", "necklace", "bracelet", "belt",
                   "sunglass", "scarf", "cap", "hat", "watch")


def pick_accessories(shoes, ev, weather, hot, wardrobe, variant=0):
    policy = accessory_policy(ev)
    if policy == "none":
        return []
    beach = is_beach_event(ev)
    rain = (weather or {}).get("rain_probability_pct_max") or 0
    feels = (weather or {}).get("feels_like_c_max", 25)
    pool = [a for a in wardrobe if a["category"] == "accessory"
            and a["formality"] >= ev["min_formality"] - 1]
    available = []
    for kind_index, k in enumerate(ACCESSORY_KINDS):
        cands = [a for a in pool if kind(a) == k]
        if k == "belt":
            cands = [a for a in cands if belt_matches(a.get("color", ""), shoes.get("color", ""))]
        if k == "sunglass" and not (ev.get("start_hour", 12) < 17 and (rain < 50 or is_beach_event(ev))):
            continue
        if k == "scarf" and (hot or feels >= 24):
            continue
        if cands:
            available.append(cands[(variant + kind_index) % len(cands)])
    limit = 1 if policy == "minimal" else 3
    if beach:
        order = ("hat", "cap", "sunglass", "bag")
        wanted = sorted((a for a in available if kind(a) in order),
                        key=lambda a: order.index(kind(a)))
        return wanted[:limit]
    if not available:
        return []
    if limit == 1:
        return [available[variant % len(available)]]
    if len(available) <= limit:
        return available
    start = variant % len(available)
    return [available[(start + offset) % len(available)] for offset in range(limit)]


def _candidate_score(c):
    return float(c.get("score", c.get("rule", 0.0)))


def _used_penalty(c, used):
    if not used:
        return 0.0
    return USED_ITEM_PENALTY * sum(used.get(item_id, 0) for item_id in outfit_item_ids(c))


def _repeat_penalty(item_ids, weight):
    return weight * sum(n - 1 for n in Counter(item_ids).values() if n > 1)


def _group_penalty(chosen, key, weight):
    ids = [i["id"] for c in chosen for i in c.get(key, [])]
    return _repeat_penalty(ids, weight)


def shortlist_diverse(cands, limit=24, window=0.8, penalty=SHORTLIST_REPEAT_PENALTY):
    """Select a score-window shortlist while spreading representation across items.

    Candidates tied or close in score are chosen greedily with a penalty for
    reusing any item already represented in the shortlist, instead of keeping
    whichever tied combinations happened to come first.
    """
    if not cands:
        return []
    best = max(_candidate_score(c) for c in cands)
    eligible = [c for c in cands if _candidate_score(c) >= best - window]
    selected = []
    counts = Counter()
    remaining = list(eligible)
    while remaining and len(selected) < limit:
        best_idx, best_value = None, None
        for idx, c in enumerate(remaining):
            ids = outfit_item_ids(c)
            value = _candidate_score(c) - penalty * sum(counts[i] for i in ids)
            if best_value is None or value > best_value + 1e-9:
                best_idx, best_value = idx, value
        chosen = remaining.pop(best_idx)
        selected.append(chosen)
        counts.update(outfit_item_ids(chosen))
    return selected


def _pick_pass(ranked, n, mode, used=None):
    """mode: 'strict_core' (no repeated core pieces), 'strict_hero' (no repeated
    hero garment), or 'relaxed' (repeats allowed with penalties)."""
    chosen = []
    for _ in range(n):
        best, best_val = None, -1e9
        chosen_core_ids = {i["id"] for o in chosen for i in o["core"]}
        chosen_hero_ids = {hero_garment(o["core"])["id"] for o in chosen}
        chosen_shoe_ids = {o["core"][-1]["id"] for o in chosen}
        chosen_acc_ids = {i["id"] for o in chosen for i in o.get("acc", [])}
        chosen_outer_ids = {i["id"] for o in chosen for i in o.get("outer", [])}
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
            acc_ids = {i["id"] for i in c.get("acc", [])}
            outer_ids = {i["id"] for i in c.get("outer", [])}
            penalties += REPEAT_ACCESSORY_PENALTY * len(acc_ids & chosen_acc_ids)
            penalties += REPEAT_OUTER_PENALTY * len(outer_ids & chosen_outer_ids)
            val = _candidate_score(c) - _used_penalty(c, used) - penalties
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


def _combo_extra_penalty(combo_cands, ignore_shoes=False):
    penalty = _group_penalty(combo_cands, "acc", REPEAT_ACCESSORY_PENALTY)
    penalty += _group_penalty(combo_cands, "outer", REPEAT_OUTER_PENALTY)
    if ignore_shoes:
        shoe_ids = [c["core"][-1]["id"] for c in combo_cands]
        penalty += _repeat_penalty(shoe_ids, SHOE_REPEAT_PENALTY)
    return penalty


def _best_distinct_combo(ranked, n, ignore_shoes=False, used=None):
    """Exact best-scoring n-outfit combination with pairwise distinct cores."""
    candidates = ranked[:30]
    if len(candidates) < n:
        return []
    keys = [_conflict_ids(c["core"], ignore_shoes) for c in candidates]
    base_values = [_candidate_score(c) - _used_penalty(c, used) for c in candidates]
    best, best_total = None, None
    for combo in itertools.combinations(range(len(candidates)), n):
        used_ids = set()
        clash = False
        for idx in combo:
            if keys[idx] & used_ids:
                clash = True
                break
            used_ids |= keys[idx]
        if clash:
            continue
        combo_cands = [candidates[idx] for idx in combo]
        total = sum(base_values[idx] for idx in combo)
        total -= _combo_extra_penalty(combo_cands, ignore_shoes)
        if best_total is None or total > best_total:
            best, best_total = combo, total
    if best is None:
        return []
    return [candidates[idx] for idx in best]


def pick_outfits(ranked, n=3, used=None):
    """Pick up to n outfits with diverse core, accessory and outer-layer choices.

    `used` is an optional Counter of item IDs already shown elsewhere (for
    example earlier scenarios in a report); repeated items are softly penalised.
    Preference order: all core pieces distinct -> top/bottom/dress distinct
    (repeating shoes only if forced) -> repeatable fallback with penalties.
    """
    n = min(n, len(ranked))
    if n <= 0:
        return []
    chosen = _best_distinct_combo(ranked, n, ignore_shoes=False, used=used)
    if not chosen:
        chosen = _best_distinct_combo(ranked, n, ignore_shoes=True, used=used)
    if not chosen:
        chosen = _pick_pass(ranked, n, mode="strict_hero", used=used)
    if len(chosen) < n:
        chosen = _pick_pass(ranked, n, mode="relaxed", used=used)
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
