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
from ..domain.occasion import (
    effective_event,
    is_beach_event,
    is_errand_event,
    is_water_resistant,
)
from ..domain.rules import (
    BREATHE_NOTE,
    BREATHABLE,
    combo_reason,
    format_contributions,
    item_reason,
    outer_choice_key,
    score_outfit,
    weather_context,
)
from ..domain.selection import pick_accessories, shortlist_diverse
from ..domain.colours import family

TOP_K = 24              # max candidates kept in the pool (and sent to the LLM)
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
    def _outer_options(self, ev, weather, outer_pool):
        ctx = weather_context(weather, ev)
        if not ctx["cold"] or not outer_pool:
            return [[]]
        ordered = sorted(outer_pool, key=lambda o: outer_choice_key(o, ev), reverse=True)
        return [[o] for o in ordered]

    def valid_candidates(self, weather):
        """All valid outfit candidates (sorted by rule score, untruncated)."""
        ev = effective_event(self.event)
        ctx = weather_context(weather, ev)
        hot, cold, rainy = ctx["hot"], ctx["cold"], ctx["rainy"]
        dislikes = self.profile.get("dislikes", [])
        pools = {c: [i for i in self.wardrobe if i["category"] == c
                     and item_reason(i, hot, cold, dislikes, ev=ev, rainy=rainy) is None]
                 for c in ("top", "bottom", "shoes", "dress")}
        outer_pool = [i for i in self.wardrobe
                      if i["category"] == "outerwear"
                      and i.get("formality", 3) >= ev["min_formality"]
                      and item_reason(i, hot, cold, dislikes, ev=ev, rainy=rainy) is None]
        outer_options = self._outer_options(ev, weather, outer_pool)
        cands = []
        combos = itertools.chain(
            ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
            ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
        )
        for core in combos:
            if combo_reason(core, ev, rainy) is None:
                for outer in outer_options:
                    sc, breakdown = score_outfit(core, ev, weather, self.profile,
                                                 outer=outer[0] if outer else None)
                    shoes = core[-1]
                    variant = sum(i["id"] for i in core + outer)
                    cands.append({"core": core,
                                  "outer": outer,
                                  "acc": pick_accessories(shoes, ev, weather, hot, self.wardrobe, variant=variant),
                                  "rule": sc, "score": sc, "style": None, "style_reason": "",
                                  "contributions": breakdown})
        cands.sort(key=lambda c: c["rule"], reverse=True)
        return cands

    def build_pool(self, weather):
        cands = self.valid_candidates(weather)
        if is_beach_event(self.event):
            open_flat = [c for c in cands
                         if c["core"][-1].get("closed") is False
                         and c["core"][-1].get("heel_height") == "flat"]
            cands = open_flat or cands
        return shortlist_diverse(cands, limit=TOP_K, window=POOL_WINDOW)
    def diagnose_empty_pool(self, weather):
        """Explain which wardrobe categories/formality levels make an outfit impossible."""
        ev = effective_event(self.event)
        ctx = weather_context(weather, ev)
        hot, cold, rainy = ctx["hot"], ctx["cold"], ctx["rainy"]
        dislikes = self.profile.get("dislikes", [])
        need = ev["min_formality"]

        def eligible(cat):
            return [i for i in self.wardrobe if i["category"] == cat
                    and item_reason(i, hot, cold, dislikes, ev=ev, rainy=rainy) is None]

        def names(items):
            return ", ".join(f"{i.get('type')} (formality {i.get('formality', 3)})" for i in items)

        tops, bottoms, dresses, shoes = (eligible("top"), eligible("bottom"),
                                         eligible("dress"), eligible("shoes"))
        problems = []

        if not shoes:
            if rainy and not is_beach_event(ev):
                problems.append(
                    f"No shoes pass the formality + rain rules: effective rain risk "
                    f"{ctx['rain_risk']:.2f} on {ctx['exposure']} requires water-resistant shoes.")
            elif hot:
                problems.append("No shoes pass the weather rules in heat (heavy shoe fabrics are filtered).")
            else:
                problems.append("No shoes passing formality + weather rules.")
            shoes_ok = []
        else:
            shoes_ok = [s for s in shoes if s.get("formality", 3) >= need]
            if not shoes_ok:
                problems.append(
                    f"All weather-eligible shoes are too casual for {ev['dress_code']} "
                    f"(need formality {need}): {names(shoes)}.")

        garments = {"top": tops, "bottom": bottoms, "dress": dresses}
        plural = {"top": "tops", "bottom": "bottoms", "dress": "dresses"}
        formal = {}
        for cat, pool in garments.items():
            formal[cat] = [i for i in pool if i.get("formality", 3) >= need - 1]
            if pool and not formal[cat]:
                problems.append(
                    f"All {plural[cat]} passing weather are too casual for {ev['dress_code']} "
                    f"(need formality {need - 1}+): {names(pool)}.")

        if not tops and not bottoms and not dresses:
            problems.append("No suitable top, bottom or dress passes the weather, colour or dislike rules.")
        elif not formal["dress"] and not (formal["top"] and formal["bottom"]):
            if not problems:
                if dresses and not formal["dress"]:
                    problems.append(f"Dresses exist but none meet the formality requirement: {names(dresses)}.")
                if not (formal["top"] and formal["bottom"]):
                    missing = [c for c in ("top", "bottom") if not formal[c]]
                    problems.append(
                        f"No suitable top/bottom pairing for {ev['dress_code']}: missing formal {' and '.join(missing)}.")
        if not problems and not formal["dress"] and not (formal["top"] and formal["bottom"]):
            problems.append("No suitable dress or top/bottom combination.")

        # All categories can look eligible individually yet fail the combo average.
        if not problems and shoes_ok:
            combos = itertools.chain(
                ([t, b, s] for t, b, s in itertools.product(formal["top"], formal["bottom"], shoes_ok)),
                ([d, s] for d, s in itertools.product(formal["dress"], shoes_ok)),
            )
            if not any(combo_reason(core, ev, rainy) is None for core in combos):
                problems.append(
                    f"No combination reaches the {ev['dress_code']} formality average "
                    f"(need {need}; shoes, top/bottom or dress are too casual together).")
        if not problems:
            problems.append("No outfit satisfies the rules. Lower min_formality or add items.")
        return " ".join(problems)

    def trace_rules(self, weather):
        ev = effective_event(self.event)
        ctx = weather_context(weather, ev)
        hot, cold, rainy = ctx["hot"], ctx["cold"], ctx["rainy"]
        print("\n=== ITEM FILTER ===")
        pools = {"top": [], "bottom": [], "shoes": [], "dress": [], "outerwear": []}
        for it in self.wardrobe:
            if it["category"] in pools:
                r = item_reason(it, hot, cold, self.profile.get("dislikes", []), ev=ev, rainy=rainy)
                print(f"  [{it['id']:>2}] {it['category']:<9} {it['type']:<18} {'OK' if not r else 'REJECTED: ' + r}")
                if not r:
                    pools[it["category"]].append(it)
        outer_pool = [o for o in pools["outerwear"] if o.get("formality", 3) >= ev["min_formality"]]
        print("\n=== COMBO FILTER ===")
        combos = itertools.chain(
            ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
            ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
        )
        for core in combos:
            r = combo_reason(core, ev, rainy)
            if not r:
                outer_options = self._outer_options(ev, weather, outer_pool)
                outer = outer_options[0] if outer_options else []
                sc, breakdown = score_outfit(core, ev, weather, self.profile,
                                             outer=outer[0] if outer else None)
                outer_note = f" + outer {outer[0]['type']}" if outer else ""
                sc_text = (f"OK, rule score {sc:.2f} [{format_contributions(breakdown)}]"
                           f"{outer_note}")
            else:
                sc_text = f"REJECTED: {r}"
            names_text = " + ".join(i["type"] for i in core)
            print(f"  {names_text}: {sc_text}")

    # ------------------------------------------------------------ aesthetic score
    def style_score(self, c):
        """(score 1-5 or None, reason). One call per outfit at temperature 0, cached on disk."""
        items = [describe(x) for x in c["core"] + c.get("outer", []) + c["acc"]]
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
            style_delta = LLM_WEIGHT * ((s if s is not None else 3) - 3)
            d["score"] = c["rule"] + style_delta
            contributions = dict(c.get("contributions", {}))
            if s is not None:
                contributions["style"] = round(style_delta, 2)
            d["contributions"] = contributions
            out.append(d)
        return sorted(out, key=lambda c: c["score"], reverse=True)

    # ------------------------------------------------------------ explanations
    def facts(self, c, weather):
        ev = effective_event(self.event)
        ctx = weather_context(weather, ev)
        w = weather or {}
        hum = w.get("humidity_pct_avg")
        core = c["core"]
        outer = c.get("outer", [])
        dress_outfit = is_dress(core)
        if dress_outfit:
            dress, shoes = core
            top, bottom = dress, None
            garments = [dress]
        else:
            top, bottom, shoes = core
            garments = [top, bottom]
        f, tips, missing = [], [], []
        f.append(f"dress code met: {ev['dress_code']}, average formality {ev['min_formality']}+")
        f.append(f"event: {ev['type']}, {ev['indoor_outdoor']}, {ev['duration_hours']} hours")
        if not ctx["provided"]:
            f.append("weather not provided: assumed mild/dry defaults (25C feels-like, 0% rain); "
                     "heat, rain and layering were not scored")
        else:
            weather_line = f"weather: feels like {ctx['feels']:g}C"
            if hum:
                weather_line += f", humidity {hum}%"
            weather_line += (f"; rain {ctx['rain_pct']}% on {ctx['exposure']} exposure "
                             f"= effective risk {ctx['rain_risk']:.2f}")
            f.append(weather_line)
        for it in garments:
            fab = it.get("fabric", "").lower()
            if ctx["cold"]:
                f.append(f"{it['type']}: {fab}")
            elif ctx["heat_level"] in ("hot", "warm"):
                f.append(f"{it['type']}: {fab}, {BREATHE_NOTE.get(fab, 'breathability not tagged')}")
            else:
                f.append(f"{it['type']}: {fab}")
        for layer in outer:
            f.append(f"{layer['type']}: {layer.get('fabric', '')} outer layer for cold weather")
        if ctx["cold"] and not outer:
            f.append("no warm outer layer selected")
        f.append(f"{shoes['type']}: {shoes.get('fabric', '')}, " +
                 ("water-resistant shoes" if is_water_resistant(shoes) else "not water-resistant shoes"))
        main_garment = core[0] if dress_outfit else top
        if main_garment.get("sleeve_length") == "long" and ctx["hot"]:
            tips.append("long sleeves may feel warm outdoors" if dress_outfit else "roll the sleeves up outdoors")
        if ctx["cold"]:
            if outer:
                tips.append("keep the outer layer on outdoors")
            else:
                missing.append("warm outer layer")
        if ctx["rain_risk"] >= 0.35:
            tips.append(f"{ctx['rain_pct']}% rain chance with {ctx['exposure']} exposure "
                        f"(effective risk {ctx['rain_risk']:.0%}): bring an umbrella")
            missing.append("umbrella")
        elif ctx["rain_risk"] > 0.03 and not is_water_resistant(shoes):
            tips.append(f"{ctx['rain_pct']}% rain chance with {ctx['exposure']} exposure: "
                        "non-water-resistant shoes are penalized, not rejected")
        if is_errand_event(ev):
            f.append(f"errand context: walking {ev.get('duration_hours', '')}h; movement ease from garment fit, "
                     "walking footwear from shoe closure and heel height")
        bag = next((a for a in c["acc"] if kind(a) == "bag"), None)
        if bag and family(bag["color"]) != family(shoes["color"]):
            missing.append(f"{shoes['color']} bag to match the shoes")
        mm = w.get("precipitation_mm_total")
        if mm is not None:
            f.append(f"forecast rainfall in this window: {mm} mm")
        if is_beach_event(ev) and shoes.get("closed") is False:
            f.append("open shoes are easier on sand")
        if self.profile.get("height_cm", 170) < 160 and not is_beach_event(ev):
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
        ev = effective_event(self.event)
        ctx = weather_context(weather, ev)
        core = c["core"]
        outer = c.get("outer", [])
        parts = [_cap(f"{ev['dress_code']} for {ev['type']}")]
        if not ctx["provided"]:
            parts.append(_cap("Weather was not provided, so ranking uses assumed mild/dry defaults "
                              "(25C feels-like, 0% rain) and is not weather-informed"))
        else:
            feels = ctx["feels"]
            if ctx["cold"]:
                if outer:
                    parts.append(_cap(f"the outer layer adds warmth at {feels:g}C feels-like"))
                else:
                    parts.append(_cap(f"no warm outer layer at {feels:g}C feels-like"))
            elif ctx["heat_level"] in ("hot", "warm"):
                breathable = [i for i in core[:-1] if i.get("fabric", "").lower() in BREATHABLE]
                if breathable:
                    parts.append(_cap(f"breathable core layers suit {feels:g}C feels-like"))
                else:
                    parts.append(_cap(f"no breathable-tagged core fabric at {feels:g}C feels-like"))
            else:
                parts.append(_cap(f"mild conditions at {feels:g}C feels-like"))
            if ctx["rain_risk"] > 0.03 and not is_water_resistant(core[-1]):
                parts.append(_cap(
                    f"{ctx['rain_pct']}% rain with {ctx['exposure']} exposure gives "
                    f"{ctx['rain_risk']:.0%} effective risk, penalizing non-water-resistant shoes"))
            if is_errand_event(ev):
                parts.append(_cap("Errands score movement ease from garment fit and walking footwear "
                                  "from closure and heel height"))
        parts += [_cap(t) for t in fx["tips"]]
        parts += [_cap(f) for f in fx["facts"] if any(k in f for k in ("lengthens", "defines", "unbroken", "leg line", "sand"))]
        contributions = c.get("contributions") or {}
        if contributions:
            parts.append(_cap(f"score contributions: {format_contributions(contributions)}"))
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
                 "missing_pieces": fx["missing"], "flags": [],
                 "contributions": c.get("contributions", {})}
            if use_llm:
                items = c["core"] + c.get("outer", []) + c["acc"]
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
            ids = [i["id"] for i in c["core"] + c.get("outer", []) + c["acc"]]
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
