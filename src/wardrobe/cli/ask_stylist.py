"""Direct LLM stylist CLI (formerly the __main__ path of test_recommend.py)."""

import json
import sys
import urllib.error

from ..adapters.config import EVENT, PROFILE
from ..adapters.mlx import MLXClient
from ..adapters.paths import WARDROBE_FILE
from ..adapters.wardrobe_repository import JsonWardrobeRepository
from ..adapters.weather import OpenMeteoWeatherProvider
from ..application.validation import SYSTEM, check_outfit


def main():
    try:
        wardrobe = JsonWardrobeRepository(WARDROBE_FILE).load()
    except FileNotFoundError as e:
        sys.exit(str(e))
    provider = OpenMeteoWeatherProvider()
    llm = MLXClient()

    try:
        weather = provider.forecast(EVENT["city"], EVENT["date"], EVENT["start_hour"], EVENT["duration_hours"])
        print("Weather:", weather)
    except Exception as e:
        weather = None
        print(f"(!) Weather unavailable ({e}), continuing without it")

    event_for_prompt = {k: v for k, v in EVENT.items() if k not in ("city",)}
    prompt = (
        f"WARDROBE:\n{json.dumps(wardrobe)}\n\n"
        f"PROFILE:\n{json.dumps(PROFILE)}\n\n"
        f"EVENT:\n{json.dumps(event_for_prompt)}\n\n"
        f"WEATHER:\n{json.dumps(weather) if weather else 'unknown'}\n\n"
        "Give 3 different outfits."
    )

    try:
        data = llm.ask(SYSTEM, prompt, max_tokens=1800, temperature=0.3)
    except urllib.error.URLError as e:
        sys.exit(f"Can't reach server: {e}")
    except ValueError as e:
        sys.exit(str(e))

    by_id = {i["id"]: i for i in wardrobe}
    for o in data.get("outfits", []):
        print(f"\n== {o.get('name', 'Outfit')} ==")
        for i in o.get("item_ids", []):
            it = by_id.get(i)
            print(f"  [{i}] ({it['category']}) {it['color']} {it['type']}" if it else f"  [{i}] INVALID ID")
        print("  Why:", o.get("reasoning", ""))
        if o.get("missing_pieces"):
            print("  Missing:", ", ".join(o["missing_pieces"]))
        for p in check_outfit(o, by_id, EVENT, weather, wardrobe):
            print(f"  (!) {p}")


if __name__ == "__main__":
    main()
