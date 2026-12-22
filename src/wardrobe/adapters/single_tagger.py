"""Single-photo tagging adapter using rembg and the local MLX vision server."""

import base64
import io
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image
from rembg import new_session, remove

from .mlx import BASE, DEFAULT_MODEL, parse_json
from .paths import CUTOUT_DIR

MODEL = DEFAULT_MODEL
PROMPT = (
    "Describe this garment. Reply with JSON only, no other text, using keys: "
    '"type", "color", "pattern", "fabric", "formality" (integer 1-5), '
    '"season" (one of: summer, winter, spring, autumn, all).'
)

MAX_SIDE = 1024            # downscale big phone photos, faster and cheaper
BG_COLOR = (200, 200, 200) # neutral grey, so white garments stay visible

_session = None


def preprocess(image_path):
    """Returns (cutout_rgba, model_input_jpeg_bytes)."""
    global _session
    img = Image.open(image_path).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE))

    if _session is None:
        _session = new_session()  # loads the model once
    cutout = remove(img, session=_session)  # RGBA with transparent background

    # Flatten onto grey for the vision model
    flat = Image.new("RGB", cutout.size, BG_COLOR)
    flat.paste(cutout, mask=cutout.split()[3])

    buf = io.BytesIO()
    flat.save(buf, format="JPEG", quality=92)
    return cutout, buf.getvalue()


def post(path, payload):
    req = urllib.request.Request(
        BASE + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


def main(image_path, remove_bg=True):
    if remove_bg:
        cutout, jpeg = preprocess(image_path)
        CUTOUT_DIR.mkdir(parents=True, exist_ok=True)
        out = CUTOUT_DIR / (Path(image_path).stem + ".png")
        cutout.save(out)  # transparent PNG, use this for wardrobe tiles
        print(f"Saved cutout: {out}")
    else:
        img = Image.open(image_path).convert("RGB")
        img.thumbnail((MAX_SIDE, MAX_SIDE))
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=92)
        jpeg = buf.getvalue()

    b64 = base64.b64encode(jpeg).decode()
    payload = {
        "model": MODEL,
        "max_tokens": 300,
        "temperature": 0.0,
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
            ],
        }],
    }

    try:
        res = post("/v1/chat/completions", payload)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read().decode()[:300]}")
    except urllib.error.URLError as e:
        sys.exit(f"Can't reach server: {e}")

    text = res["choices"][0]["message"]["content"]
    print(text)
    try:
        print("\nParsed JSON:", parse_json(text))
    except json.JSONDecodeError:
        print("\n(!) Output was not valid JSON")


def cli(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit("Usage: python test_tag.py path/to/photo.jpg [--no-bg-removal]")
    main(args[0], remove_bg="--no-bg-removal" not in argv)


if __name__ == "__main__":
    cli()
