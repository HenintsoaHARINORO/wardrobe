"""CLI composition root for the recommender."""

import os
import random
import sys
import time
import urllib.error

from ..adapters.config import EVENT, PROFILE
from ..adapters.mlx import MLXClient
from ..adapters.paths import (
    AESTHETIC_CACHE_FILE,
    RUN_LOG_FILE,
    WARDROBE_FILE,
    WEATHER_CACHE_FILE,
)
from ..adapters.storage import JsonAestheticCache, JsonlRunLog, JsonWeatherCache
from ..adapters.wardrobe_repository import JsonWardrobeRepository
from ..adapters.weather import OpenMeteoWeatherProvider
from ..application.recommend import RecommendationService
from ..domain.models import label, make_name, outfit_key
from ..domain.rules import format_contributions
from ..domain.selection import pick_outfits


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
        for it in c["core"] + c.get("outer", []) + c["acc"]:
            print(f"  [{it['id']}] ({it['category']}) {label(it)}")
        if c.get("contributions"):
            print("  Scores:", format_contributions(c["contributions"]))
        print("  Why:", n.get("reasoning", ""))
        if n.get("missing_pieces"):
            print("  Missing:", ", ".join(n["missing_pieces"]))
        if not blind and c.get("style_reason"):
            print("  Style note:", c["style_reason"])
        for fl in n.get("flags", []):
            print(f"  (!) {fl}")


def stats(service):
    if not service.run_log.path.exists():
        sys.exit("No runs.jsonl yet. Run --compare a few times first.")
    wins = {"rules": 0, "aesthetic": 0, "tie": 0}
    for e in service.run_log.read_entries():
        if e.get("type") == "compare":
            wins[e["winner"]] = wins.get(e["winner"], 0) + 1
    print("Votes:", wins)


def _notes_with_validation(service, picks, weather, use_llm=False):
    notes = service.get_notes(picks, weather, use_llm)
    service.validate_chosen(picks, notes, weather)
    return notes


def compare(service, pool, weather):
    rules_pick = pick_outfits(pool)
    aes_pick = pick_outfits(service.apply_aesthetic(pool))
    sig = lambda picks: sorted(outfit_key(c) for c in picks)
    if sig(rules_pick) == sig(aes_pick):
        print("\nBoth architectures chose the same outfits, so there is nothing to compare for this event.")
        print_outfits(rules_pick, _notes_with_validation(service, rules_pick, weather))
        return
    labels = ["X", "Y"]
    random.shuffle(labels)
    sets = {labels[0]: ("rules", rules_pick), labels[1]: ("aesthetic", aes_pick)}
    for lab in ("X", "Y"):
        print(f"\n######## SET {lab} ########")
        print_outfits(sets[lab][1], _notes_with_validation(service, sets[lab][1], weather), blind=True)
    vote = input("\nWhich set would you rather wear? [X / Y / = for a tie] ").strip().upper()
    winner = sets[vote][0] if vote in sets else "tie"
    print(f"\nRevealed: X = {sets['X'][0]}, Y = {sets['Y'][0]}  ->  winner: {winner}")
    service.log({"type": "compare", "event": service.event, "winner": winner,
                 "rules": sig(rules_pick), "aesthetic": sig(aes_pick)})


def _arg(args, name, cast, default=None):
    if name in args:
        try:
            return cast(args[args.index(name) + 1])
        except (IndexError, ValueError):
            sys.exit(f"{name} needs a number")
    return default


def load_weather(args, event, provider, weather_cache):
    """Manual override > live forecast (3 tries) > cached forecast > stop."""
    feels = _arg(args, "--feels", float)
    if feels is not None:
        rain = _arg(args, "--rain", int, 0)
        print(f"Weather set by hand: feels like {feels:g}C, rain chance {rain}%")
        return {"temp_c_range": [round(feels), round(feels)], "feels_like_c_max": round(feels),
                "rain_probability_pct_max": rain, "humidity_pct_avg": None, "wind_kmh_max": None}
    if "--no-weather" in args:
        print("(!) Running WITHOUT weather: assuming mild and dry. Heat and rain rules are off.")
        return None
    key = f"{event['city']}|{event['date']}|{event['start_hour']}|{event['duration_hours']}"
    err = None
    for attempt in range(3):
        try:
            w = provider.forecast(event["city"], event["date"], event["start_hour"], event["duration_hours"])
            weather_cache.save_forecast(key, w)
            return w
        except Exception as e:
            err = e
            time.sleep(0 if os.environ.get("FAST_TEST") else 2 * (attempt + 1))
    hit = weather_cache.load().get(key)
    if hit:
        print(f"(!) Forecast service failed ({err}). Using the forecast saved on {hit['saved']}.")
        return hit["weather"]
    sys.exit(f"Weather unavailable ({err}) and nothing cached.\n"
             "Try again in a minute, or set it by hand: --feels 35 --rain 65\n"
             "Or add --no-weather to continue assuming mild, dry weather (heat and rain rules off).")


def _main(argv):
    debug = "--debug" in argv
    compare_flag = "--compare" in argv
    llm_text = "--llm-text" in argv
    mode = "rules"
    if "--mode" in argv:
        try:
            mode = argv[argv.index("--mode") + 1]
        except IndexError:
            pass
    if mode not in ("rules", "aesthetic"):
        sys.exit("--mode must be 'rules' or 'aesthetic'")

    try:
        wardrobe = JsonWardrobeRepository(WARDROBE_FILE).load()
    except FileNotFoundError as e:
        sys.exit(str(e))
    service = RecommendationService(
        wardrobe, PROFILE, EVENT, MLXClient(),
        JsonAestheticCache(AESTHETIC_CACHE_FILE),
        JsonlRunLog(RUN_LOG_FILE),
        debug=debug,
    )
    if "--stats" in argv:
        return stats(service)

    weather = load_weather(argv, EVENT, OpenMeteoWeatherProvider(), JsonWeatherCache(WEATHER_CACHE_FILE))
    print("Weather:", weather)
    if debug:
        service.trace_rules(weather)
    pool = service.build_pool(weather)
    print(f"{len(pool)} candidates in the pool (mode: {'compare' if compare_flag else mode})")
    if not pool:
        sys.exit(service.diagnose_empty_pool(weather))
    if compare_flag:
        return compare(service, pool, weather)

    ranked = service.apply_aesthetic(pool) if mode == "aesthetic" else pool
    chosen = pick_outfits(ranked)
    notes = service.get_notes(chosen, weather, llm_text)
    service.validate_chosen(chosen, notes, weather)
    print_outfits(chosen, notes)
    service.log({"type": "run", "mode": mode, "llm_text": llm_text, "event": EVENT,
                 "weather": weather,
                 "outfits": [{"ids": outfit_key(c), "rule": round(c["rule"], 2), "style": c["style"],
                              "score": round(c["score"], 2)} for c in chosen]})


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        _main(argv)
    except urllib.error.URLError as e:
        sys.exit(f"Can't reach the model server: {e}")


if __name__ == "__main__":
    main()
