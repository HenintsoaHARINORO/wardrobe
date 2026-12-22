"""
Wardrobe recommender: rules decide, the LLM (optionally) judges looks.

  python3 recommend.py                    # A: rules only (baseline, no server needed)
  python3 recommend.py --mode aesthetic   # C: rules + LLM aesthetic scoring
  python3 recommend.py --llm-text         # LLM writes the explanation instead of the template
  python3 recommend.py --compare          # blind A/B: rules vs aesthetic, logs your vote
  python3 recommend.py --stats            # win counts from your votes
  python3 recommend.py --debug            # rule trace + every prompt and raw response
  python3 recommend.py --feels 35 --rain 65   # set the weather by hand (also: --no-weather)

Needs test_recommend.py next to it (PROFILE, WARDROBE, EVENT, MODEL, get_weather, post, parse_json).
"""
import hashlib, itertools, json, os, random, re, sys, time, urllib.error
from pathlib import Path
from test_recommend import PROFILE, WARDROBE, EVENT, MODEL, get_weather, post as _post, parse_json

ARGS = sys.argv[1:]
DEBUG = "--debug" in ARGS
COMPARE = "--compare" in ARGS
LLM_TEXT = "--llm-text" in ARGS
MODE = "rules"
if "--mode" in ARGS:
    try:
        MODE = ARGS[ARGS.index("--mode") + 1]
    except IndexError:
        pass
if MODE not in ("rules", "aesthetic"):
    sys.exit("--mode must be 'rules' or 'aesthetic'")

TOP_K = 8               # max candidates kept in the pool (and sent to the LLM)
POOL_WINDOW = 0.8       # keep candidates within this rule score of the best one
LLM_WEIGHT = 0.6        # final = rule + LLM_WEIGHT * (style - 3), so the LLM moves a score by at most +-1.2
DIVERSITY_PENALTY = 0.4
RUN_LOG = Path("runs.jsonl")
CACHE_FILE = Path("aesthetic_cache.json")
WEATHER_CACHE = Path("weather_cache.json")

HEAVY = {"wool", "wool blend", "fleece", "velvet", "tweed"}
BREATHABLE = {"cotton", "linen", "silk", "viscose", "rayon", "canvas"}
BREATHE_NOTE = {"cotton": "breathable", "linen": "very breathable", "silk": "light",
                "canvas": "breathable", "denim": "warm", "leather": "not breathable"}
NEUTRALS = {"white", "black", "grey", "charcoal", "beige", "navy", "tan", "brown",
            "khaki", "cream", "light blue", "dark blue", "denim", "gold"}


# ---------------------------------------------------------------- LLM plumbing
def post(path, payload):
    if DEBUG:
        print("\n" + "=" * 20 + " REQUEST " + "=" * 20)
        print(f"model={payload['model']} temperature={payload['temperature']} max_tokens={payload['max_tokens']}")
        for m in payload["messages"]:
            print(f"\n--- {m['role'].upper()} ---\n{m['content']}")
    res = _post(path, payload)
    if DEBUG:
        print("\n" + "=" * 20 + " RAW RESPONSE " + "=" * 20)
        print(res["choices"][0]["message"]["content"])
        print("\nfinish_reason:", res["choices"][0].get("finish_reason"), "| usage:", res.get("usage"))
        print("=" * 50)
    return res


def chat_json(system, user, max_tokens=400, temperature=0.0, retries=1):
    body = {"model": MODEL, "max_tokens": max_tokens, "temperature": temperature,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    for attempt in range(retries + 1):
        res = post("/v1/chat/completions", body)
        try:
            return parse_json(res["choices"][0]["message"]["content"])
        except (json.JSONDecodeError, KeyError, TypeError):
            print(f"(!) Invalid JSON from the model (attempt {attempt + 1})")
    return None


# ---------------------------------------------------------------- helpers
def family(color):
    c = color.lower()
    return "brown" if c in ("brown", "tan", "cognac", "camel") else c


def kind(item):
    t = item["type"].lower()
    for k in ("belt", "bag", "earring", "sunglass", "scarf"):
        if k in t:
            return k
    return "other"


def describe(it):
    keys = ("type", "color", "pattern", "fabric", "fit", "length", "rise", "sleeve_length", "heel_height")
    return {k: it[k] for k in keys if k in it}


def label(it):
    return it["type"] if it["color"].lower() in it["type"].lower() else f"{it['color']} {it['type']}"


def is_dress(core):
    return len(core) == 2 and core[0]["category"] == "dress"


def make_name(c):
    core = c["core"]
    if is_dress(core):
        d = core[0]
        return f"{d['color'].title()} {d['type']}"
    t, b, _ = core
    return f"{t['color'].title()} {t['type']} + {b['color']} {b['type']}"


def outfit_key(c):
    return tuple(i["id"] for i in c["core"])


# ---------------------------------------------------------------- HARD RULES
def item_reason(it, hot, cold, dislikes):
    if hot and it.get("fabric", "").lower() in HEAVY:
        return f"heavy fabric ({it['fabric']}) in heat"
    if hot and it.get("season") == "winter":
        return "winter item in heat"
    if cold and it.get("season") == "summer":
        return "summer item in cold"
    blob = " ".join(str(v).lower() for v in it.values())
    for d in dislikes:
        if d.lower() in blob:
            return f"matches dislike '{d}'"
    return None


def combo_reason(core, ev, rainy):
    need = ev["min_formality"]
    shoes = core[-1]
    avg = sum(i["formality"] for i in core) / len(core)
    if avg < need:
        return f"avg formality {avg:.1f} < {need}"
    if shoes["formality"] < need:
        return f"shoes too casual ({shoes['type']}, formality {shoes['formality']})"
    if any(i["formality"] < need - 1 for i in core[:-1]):
        return "dress too casual" if is_dress(core) else "top or bottom too casual"
    if rainy and shoes.get("closed") is False:
        return "open shoes with rain likely"
    return None


# ---------------------------------------------------------------- RULE SCORE
def rule_score(core, ev, hot, profile):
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
    return s


def pick_accessories(shoes, ev, weather, hot):
    rain = (weather or {}).get("rain_probability_pct_max") or 0
    feels = (weather or {}).get("feels_like_c_max", 25)
    pool = [a for a in WARDROBE if a["category"] == "accessory"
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


def build_pool(weather):
    w = weather or {}
    feels = w.get("feels_like_c_max", 25)
    tmax = (w.get("temp_c_range") or [20, 25])[1]
    rain = w.get("rain_probability_pct_max") or 0
    hot, cold, rainy = feels >= 28, tmax < 18, rain >= 50
    dislikes = PROFILE.get("dislikes", [])
    pools = {c: [i for i in WARDROBE if i["category"] == c and item_reason(i, hot, cold, dislikes) is None]
             for c in ("top", "bottom", "shoes", "dress")}
    cands = []
    combos = itertools.chain(
        ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
        ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
    )
    for core in combos:
        if combo_reason(core, EVENT, rainy) is None:
            sc = rule_score(core, EVENT, hot, PROFILE)
            shoes = core[-1]
            cands.append({"core": core, "acc": pick_accessories(shoes, EVENT, weather, hot),
                          "rule": sc, "score": sc, "style": None, "style_reason": ""})
    cands.sort(key=lambda c: c["rule"], reverse=True)
    if cands:
        best = cands[0]["rule"]
        cands = [c for c in cands if c["rule"] >= best - POOL_WINDOW][:TOP_K]
    return cands


def trace_rules(weather):
    w = weather or {}
    feels = w.get("feels_like_c_max", 25)
    tmax = (w.get("temp_c_range") or [20, 25])[1]
    rainy = (w.get("rain_probability_pct_max") or 0) >= 50
    hot, cold = feels >= 28, tmax < 18
    print("\n=== ITEM FILTER ===")
    pools = {"top": [], "bottom": [], "shoes": [], "dress": []}
    for it in WARDROBE:
        if it["category"] in pools:
            r = item_reason(it, hot, cold, PROFILE.get("dislikes", []))
            print(f"  [{it['id']:>2}] {it['category']:<7} {it['type']:<18} {'OK' if not r else 'REJECTED: ' + r}")
            if not r:
                pools[it["category"]].append(it)
    print("\n=== COMBO FILTER ===")
    combos = itertools.chain(
        ([t, b, s] for t, b, s in itertools.product(pools["top"], pools["bottom"], pools["shoes"])),
        ([d, s] for d, s in itertools.product(pools["dress"], pools["shoes"])),
    )
    for core in combos:
        r = combo_reason(core, EVENT, rainy)
        sc = f"OK, rule score {rule_score(core, EVENT, hot, PROFILE):.1f}" if not r else f"REJECTED: {r}"
        names = " + ".join(i["type"] for i in core)
        print(f"  {names}: {sc}")


# ---------------------------------------------------------------- LLM AESTHETIC SCORE
STYLE_SYSTEM = (
    "You are a fashion stylist rating how well the pieces of ONE outfit look together. "
    "Judge only colour harmony, proportion and style consistency of the listed items. "
    "Ignore weather, dress code and price. Use only the properties given, and do not invent any. "
    "Scale: 1 = clashing or incoherent, 2 = weak, 3 = acceptable, 4 = good, 5 = excellent. "
    "Most outfits should get 3 or 4. "
    'Reply with JSON only: {"score": int, "reason": "one short sentence"}'
)


def _load_cache():
    try:
        return json.loads(CACHE_FILE.read_text())
    except (OSError, json.JSONDecodeError):
        return {}


def style_score(c):
    """(score 1-5 or None, reason). One call per outfit at temperature 0, cached on disk."""
    items = [describe(x) for x in c["core"] + c["acc"]]
    key = hashlib.md5((MODEL + json.dumps(items, sort_keys=True)).encode()).hexdigest()
    cache = _load_cache()
    if key in cache:
        return cache[key]["score"], cache[key]["reason"]
    data = chat_json(STYLE_SYSTEM, f"OUTFIT:\n{json.dumps(items)}", max_tokens=150)
    try:
        s = int(data["score"])
        if not 1 <= s <= 5:
            raise ValueError
    except (TypeError, KeyError, ValueError):
        print(f"(!) No usable style score for {outfit_key(c)}, treated as neutral (3)")
        return None, ""
    reason = str(data.get("reason", ""))
    cache[key] = {"score": s, "reason": reason}
    CACHE_FILE.write_text(json.dumps(cache, indent=1))
    return s, reason


def apply_aesthetic(pool):
    out = []
    for c in pool:
        s, why = style_score(c)
        d = dict(c)
        d["style"], d["style_reason"] = s, why
        d["score"] = c["rule"] + LLM_WEIGHT * ((s if s is not None else 3) - 3)
        out.append(d)
    return sorted(out, key=lambda c: c["score"], reverse=True)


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


# ---------------------------------------------------------------- EXPLANATIONS
def facts(c, weather):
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
    f.append(f"dress code met: {EVENT['dress_code']}, formality {EVENT['min_formality']}+ on every core piece")
    f.append(f"event: {EVENT['type']}, {EVENT['indoor_outdoor']}, {EVENT['duration_hours']} hours")
    f.append(f"weather: feels like {feels}C" + (f", humidity {hum}%" if hum else ""))
    for it in garments:
        fab = it.get("fabric", "").lower()
        f.append(f"{it['type']}: {fab}, {BREATHE_NOTE.get(fab, 'unknown breathability')}")
    f.append(f"{shoes['type']}: {shoes.get('fabric', '')}, " + ("closed shoes" if shoes.get("closed", True) else "open shoes"))
    main_garment = core[0] if dress_outfit else top
    if main_garment.get("sleeve_length") == "long" and feels >= 28:
        tips.append("long sleeves may feel warm outdoors" if dress_outfit else "roll the sleeves up outdoors")
    if rain >= 50:
        tips.append(f"{rain}% rain chance: bring an umbrella")
        missing.append("umbrella")
    bag = next((a for a in c["acc"] if kind(a) == "bag"), None)
    if bag and family(bag["color"]) != family(shoes["color"]):
        missing.append(f"{shoes['color']} bag to match the shoes")
    if PROFILE.get("height_cm", 170) < 160:
        if dress_outfit:
            if core[0].get("length") in ("ankle", "midi"):
                f.append(f"{core[0]['length']}-length dress keeps the leg line long (height {PROFILE['height_cm']} cm)")
        else:
            if bottom.get("rise") == "high":
                f.append(f"high-rise bottom lengthens the legs (height {PROFILE['height_cm']} cm)")
            if bottom.get("length") == "ankle":
                f.append("ankle-length bottom keeps the leg line unbroken")
    if "rectangle" in PROFILE.get("body_shape", "") and any(kind(a) == "belt" for a in c["acc"]):
        f.append("belt defines the waist, which suits a rectangle shape")
    return {"facts": f, "tips": tips, "missing": missing}


def _cap(s):
    return s[0].upper() + s[1:] + "."


def template_text(c, weather):
    fx = facts(c, weather)
    core = c["core"]
    garments = core[:-1]
    feels = (weather or {}).get("feels_like_c_max")
    parts = [_cap(f"{EVENT['dress_code']} for a {EVENT['type']}")]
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


def stray_items(text, outfit_items):
    present = {i["type"].lower() for i in outfit_items}
    text = text.lower()
    bad = []
    for it in WARDROBE:
        t = it["type"].lower()
        if t in present:
            continue
        for m in re.finditer(re.escape(t), text):
            before = text[max(0, m.start() - 20):m.start()]
            if not re.search(r"\b(no|not|without|skip|skipping|avoid)\b", before):
                bad.append(it["type"])
                break
    return bad


def get_notes(chosen, weather, use_llm):
    notes = {}
    for i, c in enumerate(chosen):
        fx = facts(c, weather)
        n = {"name": make_name(c), "reasoning": template_text(c, weather), "missing_pieces": fx["missing"], "flags": []}
        if use_llm:
            items = c["core"] + c["acc"]
            user = (f"OUTFIT:\n{json.dumps([describe(x) for x in items])}\n\n"
                    f"FACTS:\n{json.dumps(fx['facts'])}\n\nTIPS:\n{json.dumps(fx['tips'])}")
            data = chat_json(TEXT_SYSTEM, user, max_tokens=400, temperature=0.2)
            if data and data.get("reasoning"):
                n["reasoning"] = data["reasoning"]
                bad = stray_items(n["reasoning"], items)
                if bad:
                    n["flags"].append(f"text mentions items not in this outfit: {bad}")
        notes[i] = n
    return notes


# ---------------------------------------------------------------- OUTPUT / LOGGING
def print_outfits(chosen, notes, blind=False):
    for i, c in enumerate(chosen):
        n = notes.get(i, {})
        extra = ""
        if not blind:
            extra = f"  (rules {c['rule']:.1f}"
            if c.get("style"):
                extra += f" + style {c['style']}/5"
            extra += f" = {c['score']:.1f})"
        print(f"\n== {n.get('name', make_name(c))}{extra} ==")
        for it in c["core"] + c["acc"]:
            print(f"  [{it['id']}] ({it['category']}) {label(it)}")
        print("  Why:", n.get("reasoning", ""))
        if n.get("missing_pieces"):
            print("  Missing:", ", ".join(n["missing_pieces"]))
        if not blind and c.get("style_reason"):
            print("  Style note:", c["style_reason"])
        for fl in n.get("flags", []):
            print(f"  (!) {fl}")


def log(entry):
    entry["ts"] = time.strftime("%Y-%m-%d %H:%M:%S")
    with RUN_LOG.open("a") as f:
        f.write(json.dumps(entry) + "\n")


def compare(pool, weather):
    rules_pick = pick_diverse(pool)
    aes_pick = pick_diverse(apply_aesthetic(pool))
    sig = lambda picks: sorted(outfit_key(c) for c in picks)
    if sig(rules_pick) == sig(aes_pick):
        print("\nBoth architectures chose the same outfits, so there is nothing to compare for this event.")
        print_outfits(rules_pick, get_notes(rules_pick, weather, False))
        return
    labels = ["X", "Y"]
    random.shuffle(labels)
    sets = {labels[0]: ("rules", rules_pick), labels[1]: ("aesthetic", aes_pick)}
    for lab in ("X", "Y"):
        print(f"\n######## SET {lab} ########")
        print_outfits(sets[lab][1], get_notes(sets[lab][1], weather, False), blind=True)
    vote = input("\nWhich set would you rather wear? [X / Y / = for a tie] ").strip().upper()
    winner = sets[vote][0] if vote in sets else "tie"
    print(f"\nRevealed: X = {sets['X'][0]}, Y = {sets['Y'][0]}  ->  winner: {winner}")
    log({"type": "compare", "event": EVENT, "winner": winner,
         "rules": sig(rules_pick), "aesthetic": sig(aes_pick)})


def stats():
    if not RUN_LOG.exists():
        sys.exit("No runs.jsonl yet. Run --compare a few times first.")
    wins = {"rules": 0, "aesthetic": 0, "tie": 0}
    for line in RUN_LOG.read_text().splitlines():
        e = json.loads(line)
        if e.get("type") == "compare":
            wins[e["winner"]] = wins.get(e["winner"], 0) + 1
    print("Votes:", wins)


# ---------------------------------------------------------------- WEATHER (never fail silently)
def _arg(name, cast, default=None):
    if name in ARGS:
        try:
            return cast(ARGS[ARGS.index(name) + 1])
        except (IndexError, ValueError):
            sys.exit(f"{name} needs a number")
    return default


def load_weather():
    """Manual override > live forecast (3 tries) > cached forecast > stop. Never silently assume mild weather."""
    feels = _arg("--feels", float)
    if feels is not None:                                     # e.g. --feels 35 --rain 65
        rain = _arg("--rain", int, 0)
        print(f"Weather set by hand: feels like {feels:g}C, rain chance {rain}%")
        return {"temp_c_range": [round(feels), round(feels)], "feels_like_c_max": round(feels),
                "rain_probability_pct_max": rain, "humidity_pct_avg": None, "wind_kmh_max": None}
    if "--no-weather" in ARGS:
        print("(!) Running WITHOUT weather: assuming mild and dry. Heat and rain rules are off.")
        return None
    key = f"{EVENT['city']}|{EVENT['date']}|{EVENT['start_hour']}|{EVENT['duration_hours']}"
    err = None
    for attempt in range(3):
        try:
            w = get_weather(EVENT["city"], EVENT["date"], EVENT["start_hour"], EVENT["duration_hours"])
            try:
                cache = json.loads(WEATHER_CACHE.read_text())
            except (OSError, json.JSONDecodeError):
                cache = {}
            cache[key] = {"saved": time.strftime("%Y-%m-%d %H:%M"), "weather": w}
            WEATHER_CACHE.write_text(json.dumps(cache, indent=1))
            return w
        except Exception as e:
            err = e
            time.sleep(0 if os.environ.get("FAST_TEST") else 2 * (attempt + 1))
    try:
        hit = json.loads(WEATHER_CACHE.read_text()).get(key)
    except (OSError, json.JSONDecodeError):
        hit = None
    if hit:
        print(f"(!) Forecast service failed ({err}). Using the forecast saved on {hit['saved']}.")
        return hit["weather"]
    sys.exit(f"Weather unavailable ({err}) and nothing cached.\n"
             "Try again in a minute, or set it by hand: --feels 35 --rain 65\n"
             "Or add --no-weather to continue assuming mild, dry weather (heat and rain rules off).")


# ---------------------------------------------------------------- MAIN
def main():
    if "--stats" in ARGS:
        return stats()
    weather = load_weather()
    print("Weather:", weather)

    if DEBUG:
        trace_rules(weather)
    pool = build_pool(weather)
    print(f"{len(pool)} candidates in the pool (mode: {'compare' if COMPARE else MODE})")
    if not pool:
        sys.exit("No outfit satisfies the rules. Lower min_formality or add items.")

    if COMPARE:
        return compare(pool, weather)

    ranked = apply_aesthetic(pool) if MODE == "aesthetic" else pool
    chosen = pick_diverse(ranked)
    notes = get_notes(chosen, weather, LLM_TEXT)
    print_outfits(chosen, notes)
    log({"type": "run", "mode": MODE, "llm_text": LLM_TEXT, "event": EVENT, "weather": weather,
         "outfits": [{"ids": outfit_key(c), "rule": round(c["rule"], 2), "style": c["style"],
                      "score": round(c["score"], 2)} for c in chosen]})


if __name__ == "__main__":
    try:
        main()
    except urllib.error.URLError as e:
        sys.exit(f"Can't reach the model server: {e}")