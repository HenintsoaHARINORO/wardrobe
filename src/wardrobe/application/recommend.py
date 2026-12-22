"""Recommendation use case: candidate generation, aesthetic scoring and notes."""

import hashlib
import itertools
import json
import re
import time

from ..domain.models import (
    describe,
    hero_garment,
    is_dress,
    kind,
    make_name,
    outfit_key,
)
from ..domain.occasion import effective_event, is_water_resistant, shoe_weather_reason
from ..domain.rules import (
    BREATHE_NOTE,
    combo_reason,
    item_reason,
    rule_score,
)
from ..domain.selection import DIVERSITY_PENALTY, pick_accessories, pick_diverse
from ..domain.colours import family

TOP_K = 8               # max candidates kept in the pool (and sent to the LLM)
POOL_WINDOW = 0.8       # keep candidates within this rule score of the best one
LLM_WEIGHT = 0.6        # final = rule + LLM_WEIGHT * (style - 3)

STYLE_SYSTEM = (
    "You are a fashion stylist rating how well the pieces of ONE outfit look together. "
    "Judge only colour harmony, proportion and style consistency of the listed items. "
    "Ignore weather, dress code and price. Use only the properties given, and do not invent any. "
    "Scale: 1 = clashing or incoherent, 2 = weak, 3 = acceptable, 4 = good, 5 = excellent. "
    "Most outfits should get 3 or 4. "
    'Reply with JSON only: {"score": int, "reason": "one short sentence"}'
)

TEXT_SYSTEM = (
    "You write the note for ONE outfit that was already selected and approved by an algorithm. "
    "Rules: mention only items in the OUTFIT list. Never compare with other clothes. "
    "Use ONLY the FACTS and the item properties given. Do not invent fabrics, colours, fits or "
    "body effects. Never call an item waterproof. Never say a colour universally suits a skin tone. "
    "No generic compliments. "
    "Write exactly 3 short sentences: (1) why it suits this event and dress code, "
    "(2) comfort in this weather, using the FACTS, (3) one practical tip from the TIPS. "
    'Reply with JSON only: {"reasoning": str}'
)


class RecommendationService:
    def __init__(self, wardrobe, profile, event, llm, aesthetic_cache,
                 run_log=None, debug=False):
        self.wardrobe = wardrobe
        self.profile = profile
        self.event = event
        self.llm = llm
        self.aesthetic_cache = aesthetic_cache
        self.run_log = run_log
        self.debug = debug

    # ------------------------------------------------------------ LLM plumbing
    def _post(self, path, payload):
        if self.debug:
            print("\n" + "=" * 20 + " REQUEST " + "=" * 20)
            print(f"model={payload['model']} temperature={payload['temperature']} max_tokens={payload['max_tokens']}")
            for m in payload["messages"]:
                print(f"\n--- {m['role'].upper()} ---\n{m['content']}")
        res = self.llm.post(path, payload)
        if self.debug:
            print("\n" + "=" * 20 + " RAW RESPONSE " + "=" * 20)
            print(res["choices"][0]["message"]["content"])
            print("\nfinish_reason:", res["choices"][0].get("finish_reason"), "| usage:", res.get("usage"))
            print("=" * 50)
        return res

    def chat_json(self, system, user, max_tokens=400, temperature=0.0, retries=1):
        body = {"model": self.llm.model, "max_tokens": max_tokens, "temperature": temperature,
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
        for attempt in range(retries + 1):
            res = self._post("/v1/chat/completions", body)
            try:
                return self.llm.parse_json(res["choices"][0]["message"]["content"])
            except (json.JSONDecodeError, KeyError, TypeError):
                print(f"(!) Invalid JSON from the model (attempt {attempt + 1})")
        return None

    # ------------------------------------------------------------ candidate pool
    def build_pool(self, weather):
        ev = effective_event(self.event)
        w = weather or {}
        feels = w.get("feels_like_c_max", 25)
        tmax = (w.get("temp_c_range") or [20, 25])[1]
        rain = w.get("rain_probability_pct_max") or 0
        hot, cold, rainy = feels >= 28, tmax < 18, rain >= 50
        dislikes = self.profile.get("dislikes", [])
        pools = {c: [i for i in self.wardrobe if i["category"] == c
                     and item_reason(i, hot, cold, dislikes, ev=ev, rainy=rainy) is None]
                 for c in ("top", "bottom", "shoes", "dress")}
        cands = []
        combos = itertools.chain(
            ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
            ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
        )
        for core in combos:
            if combo_reason(core, ev, rainy) is None:
                sc = rule_score(core, ev, hot, self.profile)
                shoes = core[-1]
                variant = sum(i["id"] for i in core)
                cands.append({"core": core,
                              "acc": pick_accessories(shoes, ev, weather, hot, self.wardrobe, variant=variant),
                              "rule": sc, "score": sc, "style": None, "style_reason": ""})
        cands.sort(key=lambda c: c["rule"], reverse=True)
        if cands:
            best = cands[0]["rule"]
            cands = [c for c in cands if c["rule"] >= best - POOL_WINDOW][:TOP_K]
        return cands

    def diagnose_empty_pool(self, weather):
        """Explain which wardrobe categories make an outfit impossible."""
        ev = effective_event(self.event)
        w = weather or {}
        feels = w.get("feels_like_c_max", 25)
        tmax = (w.get("temp_c_range") or [20, 25])[1]
        rain = w.get("rain_probability_pct_max") or 0
        hot, cold, rainy = feels >= 28, tmax < 18, rain >= 50
        dislikes = self.profile.get("dislikes", [])

        def eligible(cat):
            return [i for i in self.wardrobe if i["category"] == cat
                    and item_reason(i, hot, cold, dislikes, ev=ev, rainy=rainy) is None]

        tops, bottoms, dresses, shoes = eligible("top"), eligible("bottom"), eligible("dress"), eligible("shoes")
        problems = []
        shoes_after_combo = [s for s in shoes if combo_reason([s], ev, rainy) is None]
        if not shoes:
            if rainy:
                problems.append("No shoes passing formality + rain (water-resistant) rules.")
            else:
                problems.append("No shoes passing formality + weather rules.")
        elif not shoes_after_combo:
            problems.append("All shoes fail the dress-code or rain rules.")
        if not tops and not bottoms and not dresses:
            problems.append("No suitable dress or top/bottom for this dress code and weather.")
        elif not dresses and not (tops and bottoms):
            if dresses:
                problems.append("No suitable top/bottom pairing; only dresses are available.")
            else:
                problems.append("No suitable dress or top/bottom combination.")
        if dresses and shoes and not shoes_after_combo:
            problems.append("You own dresses but no shoes suitable for this weather and dress code.")
        if not problems:
            problems.append("No outfit satisfies the rules. Lower min_formality or add items.")
        return " ".join(problems)

    def trace_rules(self, weather):
        ev = effective_event(self.event)
        w = weather or {}
        feels = w.get("feels_like_c_max", 25)
        tmax = (w.get("temp_c_range") or [20, 25])[1]
        rainy = (w.get("rain_probability_pct_max") or 0) >= 50
        hot, cold = feels >= 28, tmax < 18
        print("\n=== ITEM FILTER ===")
        pools = {"top": [], "bottom": [], "shoes": [], "dress": []}
        for it in self.wardrobe:
            if it["category"] in pools:
                r = item_reason(it, hot, cold, self.profile.get("dislikes", []), ev=ev, rainy=rainy)
                print(f"  [{it['id']:>2}] {it['category']:<7} {it['type']:<18} {'OK' if not r else 'REJECTED: ' + r}")
                if not r:
                    pools[it["category"]].append(it)
        print("\n=== COMBO FILTER ===")
        combos = itertools.chain(
            ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
            ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
        )
        for core in combos:
            r = combo_reason(core, ev, rainy)
            sc = f"OK, rule score {rule_score(core, ev, hot, self.profile):.1f}" if not r else f"REJECTED: {r}"
            names = " + ".join(i["type"] for i in core)
            print(f"  {names}: {sc}")

    # ------------------------------------------------------------ aesthetic score
    def style_score(self, c):
        """(score 1-5 or None, reason). One call per outfit at temperature 0, cached on disk."""
        items = [describe(x) for x in c["core"] + c["acc"]]
        key = hashlib.md5((self.llm.model + json.dumps(items, sort_keys=True)).encode()).hexdigest()
        hit = self.aesthetic_cache.get(key)
        if hit is not None:
            return hit["score"], hit["reason"]
        data = self.chat_json(STYLE_SYSTEM, f"OUTFIT:\n{json.dumps(items)}", max_tokens=150)
        try:
            s = int(data["score"])
            if not 1 <= s <= 5:
                raise ValueError
        except (TypeError, KeyError, ValueError):
            print(f"(!) No usable style score for {outfit_key(c)}, treated as neutral (3)")
            return None, ""
        reason = str(data.get("reason", ""))
        self.aesthetic_cache.set(key, {"score": s, "reason": reason})
        return s, reason

    def apply_aesthetic(self, pool):
        out = []
        for c in pool:
            s, why = self.style_score(c)
            d = dict(c)
            d["style"], d["style_reason"] = s, why
            d["score"] = c["rule"] + LLM_WEIGHT * ((s if s is not None else 3) - 3)
            out.append(d)
        return sorted(out, key=lambda c: c["score"], reverse=True)

    # ------------------------------------------------------------ explanations
    def facts(self, c, weather):
        ev = effective_event(self.event)
        w = weather or {}
        feels = w.get("feels_like_c_max", 25)
        rain = w.get("rain_probability_pct_max") or 0
        hum = w.get("humidity_pct_avg")
        core = c["core"]
        dress_outfit = is_dress(core)
        if dress_outfit:
            dress, shoes = core
            top, bottom = dress, None
            garments = [dress]
        else:
            top, bottom, shoes = core
            garments = [top, bottom]
        f, tips, missing = [], [], []
        f.append(f"dress code met: {ev['dress_code']}, formality {ev['min_formality']}+ on every core piece")
        f.append(f"event: {ev['type']}, {ev['indoor_outdoor']}, {ev['duration_hours']} hours")
        f.append(f"weather: feels like {feels}C" + (f", humidity {hum}%" if hum else ""))
        for it in garments:
            fab = it.get("fabric", "").lower()
            f.append(f"{it['type']}: {fab}, {BREATHE_NOTE.get(fab, 'unknown breathability')}")
        f.append(f"{shoes['type']}: {shoes.get('fabric', '')}, " +
                 ("water-resistant shoes" if is_water_resistant(shoes) else "not water-resistant shoes"))
        main_garment = core[0] if dress_outfit else top
        if main_garment.get("sleeve_length") == "long" and feels >= 28:
            tips.append("long sleeves may feel warm outdoors" if dress_outfit else "roll the sleeves up outdoors")
        if rain >= 50:
            tips.append(f"{rain}% rain chance: bring an umbrella")
            missing.append("umbrella")
        bag = next((a for a in c["acc"] if kind(a) == "bag"), None)
        if bag and family(bag["color"]) != family(shoes["color"]):
            missing.append(f"{shoes['color']} bag to match the shoes")
        if self.profile.get("height_cm", 170) < 160:
            if dress_outfit:
                if core[0].get("length") in ("ankle", "midi"):
                    f.append(f"{core[0]['length']}-length dress keeps the leg line long (height {self.profile['height_cm']} cm)")
            else:
                if bottom.get("rise") == "high":
                    f.append(f"high-rise bottom lengthens the legs (height {self.profile['height_cm']} cm)")
                if bottom.get("length") == "ankle":
                    f.append("ankle-length bottom keeps the leg line unbroken")
        if "rectangle" in self.profile.get("body_shape", "") and any(kind(a) == "belt" for a in c["acc"]):
            f.append("belt defines the waist, which suits a rectangle shape")
        return {"facts": f, "tips": tips, "missing": missing}

    def template_text(self, c, weather):
        fx = self.facts(c, weather)
        core = c["core"]
        garments = core[:-1]
        feels = (weather or {}).get("feels_like_c_max")
        parts = [_cap(f"{self.event['dress_code']} for a {self.event['type']}")]
        if feels is not None:
            warm = [i for i in garments if BREATHE_NOTE.get(i.get("fabric", "").lower()) == "warm"]
            if warm:
                t = warm[0]["type"]
                parts.append(_cap(f"the {t} {'are' if t.endswith('s') else 'is'} the warmest piece at {feels}C feels-like"))
            elif is_dress(core):
                fd = core[0].get("fabric", "fabric")
                parts.append(_cap(f"{fd} {core[0]['type']} stays breathable at {feels}C feels-like"))
            else:
                top, bottom, _ = core
                ft, fb = top.get("fabric", "fabric"), bottom.get("fabric", "fabric")
                mix = f"{ft} top and bottom" if ft == fb else f"{ft} top and {fb} bottom"
                parts.append(_cap(f"{mix} stay breathable at {feels}C feels-like"))
        parts += [_cap(t) for t in fx["tips"]]
        parts += [_cap(f) for f in fx["facts"] if any(k in f for k in ("lengthens", "defines", "unbroken", "leg line"))]
        return " ".join(parts)

    def stray_items(self, text, outfit_items):
        present = {i["type"].lower() for i in outfit_items}
        text = text.lower()
        bad = []
        for it in self.wardrobe:
            t = it["type"].lower()
            if t in present:
                continue
            for m in re.finditer(re.escape(t), text):
                before = text[max(0, m.start() - 20):m.start()]
                if not re.search(r"\b(no|not|without|skip|skipping|avoid)\b", before):
                    bad.append(it["type"])
                    break
        return bad

    def get_notes(self, chosen, weather, use_llm):
        notes = {}
        for i, c in enumerate(chosen):
            fx = self.facts(c, weather)
            n = {"name": make_name(c), "reasoning": self.template_text(c, weather),
                 "missing_pieces": fx["missing"], "flags": []}
            if use_llm:
                items = c["core"] + c["acc"]
                user = (f"OUTFIT:\n{json.dumps([describe(x) for x in items])}\n\n"
                        f"FACTS:\n{json.dumps(fx['facts'])}\n\nTIPS:\n{json.dumps(fx['tips'])}")
                data = self.chat_json(TEXT_SYSTEM, user, max_tokens=400, temperature=0.2)
                if data and data.get("reasoning"):
                    n["reasoning"] = data["reasoning"]
                    bad = self.stray_items(n["reasoning"], items)
                    if bad:
                        n["flags"].append(f"text mentions items not in this outfit: {bad}")
            notes[i] = n
        return notes

    # ------------------------------------------------------------ validation
    def validate_chosen(self, chosen, notes, weather):
        """Validate recommended outfits after selection; attach problems to note flags."""
        from .validation import check_outfit
        by_id = {i["id"]: i for i in self.wardrobe}
        problems_by_index = {}
        for idx, c in enumerate(chosen):
            ids = [i["id"] for i in c["core"] + c["acc"]]
            reasoning = (notes.get(idx) or {}).get("reasoning", "")
            problems = check_outfit(
                {"item_ids": ids, "reasoning": reasoning},
                by_id, effective_event(self.event), weather, self.wardrobe,
            )
            if problems:
                problems_by_index[idx] = problems
                note = notes.setdefault(idx, {})
                flags = note.setdefault("flags", [])
                for problem in problems:
                    flag = f"validation: {problem}"
                    if flag not in flags:
                        flags.append(flag)
        return problems_by_index

    # ------------------------------------------------------------ logging
    def log(self, entry):
        entry["ts"] = time.strftime("%Y-%m-%d %H:%M:%S")
        if self.run_log is not None:
            self.run_log.append(entry)


def _cap(s):
    return s[0].upper() + s[1:] + "."
