import json, sys, urllib.request, urllib.parse, urllib.error

BASE = "http://127.0.0.1:8080"
MODEL = "mlx-community/Qwen3-VL-8B-Instruct-4bit"

# ---------- YOUR PROFILE (edit this) ----------
PROFILE = {
    "gender": "woman",
    "height_cm": 150,
    "body_shape": "rectangle (H)",
    "skin_tone": "brown",
    "measurements_note": "50 cm: <say what this measures, e.g. waist 50 cm>",
    "likes": [],
    "dislikes": [],
}

# ---------- WARDROBE (tagged from final/ by tag_catalog.py) ----------
from pathlib import Path
_WARDROBE_FILE = Path(__file__).with_name("wardrobe.json")
if not _WARDROBE_FILE.exists():
    sys.exit("wardrobe.json not found. Run: python tag_catalog.py")
WARDROBE = json.loads(_WARDROBE_FILE.read_text(encoding="utf-8"))

# ---------- EVENT (edit this) ----------
EVENT = {
    "type": "wedding (guest)",
    "dress_code": "smart casual",
    "min_formality": 3,                 # average formality of core pieces (top+bottom or dress, plus shoes) must reach this
    "indoor_outdoor": "outdoor ceremony, indoor reception",
    "city": "Port Louis",               # used to fetch the weather, edit this
    "date": "2026-12-26",               # YYYY-MM-DD, forecast only works ~16 days ahead
    "start_hour": 17,                   # 24h clock
    "duration_hours": 5,
}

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
    "choose closed shoes and a layer if rain is likely, and skip sunglasses at night. "
    "Tailor outfits to the PROFILE: consider proportions for height and body shape, "
    "and colors that suit the skin tone. Respect likes and dislikes over general style rules. "
    "If something would complete the look but is not in the wardrobe, put it in missing_pieces."
)

# ---------- WEATHER (Open-Meteo, free, no API key) ----------
def get_json(url):
    with urllib.request.urlopen(url, timeout=20) as r:
        return json.loads(r.read())

def get_weather(city, date, start_hour, hours):
    geo = get_json(
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urllib.parse.urlencode({"name": city, "count": 1})
    )
    if not geo.get("results"):
        raise ValueError(f"City not found: {city}")
    lat, lon = geo["results"][0]["latitude"], geo["results"][0]["longitude"]

    data = get_json(
        "https://api.open-meteo.com/v1/forecast?"
        + urllib.parse.urlencode({
            "latitude": lat, "longitude": lon,
            "hourly": "temperature_2m,apparent_temperature,precipitation_probability,relative_humidity_2m,wind_speed_10m",
            "start_date": date, "end_date": date, "timezone": "auto",
        })
    )
    h = data["hourly"]
    idx = [i for i, t in enumerate(h["time"])
           if start_hour <= int(t[11:13]) < start_hour + hours]
    if not idx:
        raise ValueError("No forecast hours in that window")

    def vals(key):
        return [h[key][i] for i in idx if h[key][i] is not None]

    temp, feels = vals("temperature_2m"), vals("apparent_temperature")
    rain, hum, wind = vals("precipitation_probability"), vals("relative_humidity_2m"), vals("wind_speed_10m")
    return {
        "temp_c_range": [round(min(temp)), round(max(temp))],
        "feels_like_c_max": round(max(feels)),
        "rain_probability_pct_max": max(rain) if rain else None,
        "humidity_pct_avg": round(sum(hum) / len(hum)) if hum else None,
        "wind_kmh_max": round(max(wind)) if wind else None,
    }

# ---------- LLM ----------
def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())

def parse_json(text):
    clean = text.strip().removeprefix("```json").removesuffix("```").strip()
    return json.loads(clean)

def ask(user_prompt, retries=1):
    payload = {
        "model": MODEL,
        "max_tokens": 1800,
        "temperature": 0.3,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": user_prompt},
        ],
    }
    for attempt in range(retries + 1):
        res = post("/v1/chat/completions", payload)
        text = res["choices"][0]["message"]["content"]
        try:
            return parse_json(text)
        except json.JSONDecodeError:
            print(f"(!) Invalid JSON on attempt {attempt + 1}")
    raise ValueError("Model never returned valid JSON")

# ---------- VALIDATION ----------
def check_outfit(outfit, by_id, event, weather):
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
    for it in WARDROBE:
        if it["id"] not in ids and it["type"].lower() in text:
            problems.append(f"reasoning mentions '{it['type']}' but it is not in item_ids")

    # weather
    if weather:
        rain = weather.get("rain_probability_pct_max") or 0
        if rain >= 50:
            for it in items:
                if it["category"] == "shoes" and it.get("closed") is False:
                    problems.append("open shoes with high rain chance")

    return problems

def main():
    try:
        weather = get_weather(EVENT["city"], EVENT["date"], EVENT["start_hour"], EVENT["duration_hours"])
        print("Weather:", weather)
    except Exception as e:
        weather = None
        print(f"(!) Weather unavailable ({e}), continuing without it")

    event_for_prompt = {k: v for k, v in EVENT.items() if k not in ("city",)}
    prompt = (
        f"WARDROBE:\n{json.dumps(WARDROBE)}\n\n"
        f"PROFILE:\n{json.dumps(PROFILE)}\n\n"
        f"EVENT:\n{json.dumps(event_for_prompt)}\n\n"
        f"WEATHER:\n{json.dumps(weather) if weather else 'unknown'}\n\n"
        "Give 3 different outfits."
    )

    try:
        data = ask(prompt)
    except urllib.error.URLError as e:
        sys.exit(f"Can't reach server: {e}")
    except ValueError as e:
        sys.exit(str(e))

    by_id = {i["id"]: i for i in WARDROBE}
    for o in data.get("outfits", []):
        print(f"\n== {o.get('name', 'Outfit')} ==")
        for i in o.get("item_ids", []):
            it = by_id.get(i)
            print(f"  [{i}] ({it['category']}) {it['color']} {it['type']}" if it else f"  [{i}] INVALID ID")
        print("  Why:", o.get("reasoning", ""))
        if o.get("missing_pieces"):
            print("  Missing:", ", ".join(o["missing_pieces"]))
        for p in check_outfit(o, by_id, EVENT, weather):
            print(f"  (!) {p}")

if __name__ == "__main__":
    main()