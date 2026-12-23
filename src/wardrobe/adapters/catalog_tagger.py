"""CSV/JSON catalog tagging adapter using the local MLX vision server."""

import base64
import csv
import io
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image

from .mlx import BASE, DEFAULT_MODEL, parse_json
from .paths import FINAL_DIR, WARDROBE_FILE

MODEL = DEFAULT_MODEL
FINAL = FINAL_DIR
CATALOG = FINAL_DIR / "catalog.csv"
RAW = FINAL_DIR / "tags.json"
OVERRIDES = FINAL_DIR / "tag_overrides.json"
WARDROBE = WARDROBE_FILE
MAX_SIDE = 768
COLUMNS = ["file", "original", "sharpness", "notes", "id", "category", "type",
           "color", "pattern", "fabric", "formality", "season", "fit", "length",
           "rise", "sleeve_length", "neckline", "heel_height", "closed",
           "water_resistant"]

PROMPT = """You are cataloguing ONE clothing item or pair of shoes for a wardrobe recommender.
Look carefully at the isolated item on a white background.
Reply with JSON only, no markdown, using exactly this schema:
{
 "category": one of "top", "bottom", "dress", "shoes", "accessory", "outerwear",
 "type": short lowercase noun, e.g. "t-shirt", "blouse", "dress shirt", "trousers", "jeans", "shorts", "skirt", "slip dress", "wrap dress", "romper", "jumpsuit", "sneakers", "flat sandals", "slingback flats", "mary jane flats",
 "color": one lowercase color phrase, e.g. "white", "black", "beige", "brown", "navy", "light blue", "red", "green", "pink", "grey",
 "pattern": one of "solid", "striped", "printed", "floral", "plaid", "other",
 "fabric": one of "cotton", "linen", "silk", "viscose", "rayon", "canvas", "denim", "leather", "wool", "wool blend", "fleece", "velvet", "tweed", "polyester", "synthetic",
 "formality": integer 1-5 (1 = loungewear/sporty, 2 = casual, 3 = smart casual, 4 = formal/business, 5 = black tie),
 "season": one of "summer", "winter", "spring", "autumn", "all",
 "fit": "slim", "regular", "relaxed", "oversized" (tops and bottoms only),
 "length": for tops one of "crop", "hip", "tunic", "long"; for bottoms and dresses one of "short", "knee", "midi", "ankle", "full",
 "rise": "low", "mid", "high" (bottoms only),
 "sleeve_length": "sleeveless", "short", "long" (tops and dresses only),
 "neckline": "crew", "collar", "v-neck", "scoop", "hood", "square", "turtle", "other" (tops and dresses only),
 "heel_height": "flat", "low", "high" (shoes only),
 "closed": true or false (shoes only: false for sandals, open-toe or open-back shoes),
 "water_resistant": true or false (shoes only: true for rain-safe shoes/sneakers/leather boots, false for fabric or open shoes)
}
A one-piece garment is category "dress" (including dresses, rompers, jumpsuits and combi trousers); a separate skirt is category "bottom" with type "skirt".
Include only the optional fields that apply to the item's category. Do not add any extra text.
"""


def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def encode(path):
    img = Image.open(path).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=92)
    return base64.b64encode(buf.getvalue()).decode()


def tag(path):
    b64 = encode(path)
    payload = {
        "model": MODEL,
        "max_tokens": 350,
        "temperature": 0.0,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
            ],
        }],
    }
    for attempt in range(3):
        res = post("/v1/chat/completions", payload)
        text = res["choices"][0]["message"]["content"]
        try:
            return parse_json(text)
        except json.JSONDecodeError:
            print(f"  (!) invalid JSON attempt {attempt + 1}: {text[:120]!r}")
    return None


def normalize(raw, item_id):
    """Keep only recommender keys, coerce types, drop empty optionals."""
    if not raw:
        return None
    out = {"id": item_id}
    for key in ("category", "type", "color", "pattern", "fabric", "season",
                "fit", "length", "rise", "sleeve_length", "neckline",
                "heel_height"):
        v = raw.get(key)
        if isinstance(v, str) and v.strip():
            out[key] = v.strip().lower()
    try:
        out["formality"] = max(1, min(5, int(raw.get("formality", 3))))
    except (TypeError, ValueError):
        out["formality"] = 3
    # One-piece garments are always dresses in this vocabulary, even if a
    # tagger labels them as trouser-like (e.g. "combi trousers", "jumpsuit").
    otype = out.get("type", "")
    if any(word in otype for word in ("jumpsuit", "romper", "combi")):
        out["category"] = "dress"
    if out.get("category") == "shoes":
        if "closed" in raw:
            v = raw["closed"]
            if isinstance(v, str):
                v = v.strip().lower() in ("true", "yes", "closed", "1")
            out["closed"] = bool(v)
        if "water_resistant" in raw:
            v = raw["water_resistant"]
            if isinstance(v, str):
                v = v.strip().lower() in ("true", "yes", "water-resistant", "water resistant", "1")
            out["water_resistant"] = bool(v)
    else:
        out.pop("closed", None)
        out.pop("water_resistant", None)
    # drop optionals that don't belong to this category
    cat = out.get("category")
    if cat != "bottom":
        out.pop("rise", None)
    if cat not in ("top", "dress"):
        for k in ("sleeve_length", "neckline"):
            out.pop(k, None)
    if cat != "shoes":
        out.pop("heel_height", None)
    return out


def write_outputs():
    rows = list(csv.DictReader(CATALOG.open(encoding="utf-8")))
    cache = json.loads(RAW.read_text(encoding="utf-8")) if RAW.exists() else {}
    overrides = json.loads(OVERRIDES.read_text(encoding="utf-8")) if OVERRIDES.exists() else {}

    out_rows, wardrobe = [], []
    for row in rows:
        name = row["file"]
        if not (FINAL / name).exists():
            continue
        raw = {**cache.get(name, {}), **overrides.get(name, {})}
        item_id = int("".join(ch for ch in Path(name).stem if ch.isdigit()))
        item = normalize(raw, item_id)
        if item is None:
            print(f"(!) no tags for {name}, skipped")
            continue
        wardrobe.append(item)
        full = {c: row.get(c, "") for c in COLUMNS[:4]}
        full["id"] = item_id
        for key in COLUMNS[5:]:
            v = item.get(key, "")
            full[key] = "" if v == "" else str(v)
        out_rows.append(full)

    with CATALOG.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(out_rows)
    WARDROBE.write_text(json.dumps(wardrobe, indent=1), encoding="utf-8")
    print(f"Wrote {len(out_rows)} rows to {CATALOG} and {len(wardrobe)} items to {WARDROBE}")


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    force = "--force" in argv
    only = set()
    if "--only" in argv:
        i = argv.index("--only")
        only = set(argv[i + 1:])

    rows = list(csv.DictReader(CATALOG.open(encoding="utf-8")))
    cache = {}
    if RAW.exists():
        try:
            cache = json.loads(RAW.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}

    for row in rows:
        name = row["file"]
        path = FINAL / name
        if not path.exists():
            continue
        if only and name not in only:
            continue
        if name in cache and not force:
            print(f"{name}: cached")
            continue
        print(f"{name}: tagging...", flush=True)
        try:
            raw = tag(path)
        except urllib.error.URLError as e:
            sys.exit(f"Can't reach model server: {e}")
        if raw is None:
            print(f"{name}: FAILED")
            continue
        cache[name] = raw
        RAW.write_text(json.dumps(cache, indent=1), encoding="utf-8")
        print(f"  {json.dumps(raw)}", flush=True)

    print(f"Cached tags for {len(cache)} items -> {RAW}")
    if not only:
        write_outputs()


if __name__ == "__main__":
    main()
