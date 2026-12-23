#!/usr/bin/env python3
"""Generate a Markdown report of recommendations across events, times and weather.

Run from the repo root:
    ./wardrobe-mlx/bin/python scripts/scenario_report.py
    ./wardrobe-mlx/bin/python scripts/scenario_report.py docs/scenario-report.md

Uses the local wardrobe data in data/wardrobe.json and rules mode only (no LLM needed).
"""
import copy
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wardrobe.adapters.config import EVENT, PROFILE
from wardrobe.adapters.paths import FINAL_DIR, WARDROBE_FILE
from wardrobe.adapters.wardrobe_repository import JsonWardrobeRepository
from wardrobe.application.recommend import TOP_K, RecommendationService
from wardrobe.application.validation import VALIDATION_SCOPE
from wardrobe.domain.models import hero_garment, label, make_name, outfit_item_ids, outfit_key
from wardrobe.domain.rules import format_contributions
from wardrobe.domain.selection import pick_outfits

BASE_EVENT = {
    "type": "errand",
    "occasion": "errands",
    "dress_code": "casual",
    "indoor_outdoor": "indoor market, short outdoor walk",
    "city": "Port Louis",
    "date": "2026-12-23",
    "start_hour": 9,
    "duration_hours": 2,
    "avoid_colors": [],
    "avoid_colors_mode": "soft",
    "avoid_colors_categories": ["top", "bottom", "dress"],
    "prefer_categories": [],
    "accessories": "any",
}


def weather(feels, rain, low=None, high=None, humidity=None, wind=None):
    low = feels if low is None else low
    high = feels if high is None else high
    return {
        "temp_c_range": [low, high],
        "feels_like_c_max": feels,
        "rain_probability_pct_max": rain,
        "humidity_pct_avg": humidity,
        "wind_kmh_max": wind,
    }


SCENARIOS = [
    {
        "slug": "grocery-hot-humid",
        "title": "Groceries · errands · hot & humid (short outdoor walk)",
        "event": {
            "type": "grocery shopping", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "indoor market, short outdoor walk",
            "start_hour": 8, "duration_hours": 2, "accessories": "none",
        },
        "weather": weather(35, 27, 31, 32, 64, 15),
    },
    {
        "slug": "grocery-rainy-commute",
        "title": "Groceries · errands · rainy commute",
        "event": {
            "type": "grocery shopping", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "outdoor walk to market", "start_hour": 17,
            "duration_hours": 2, "accessories": "none",
        },
        "weather": weather(26, 70, 24, 28, 85, 18),
    },
    {
        "slug": "office-mild-dry",
        "title": "Office · smart casual · mild & dry",
        "event": {
            "type": "office day", "occasion": "work", "dress_code": "smart casual",
            "indoor_outdoor": "indoor office", "start_hour": 9, "duration_hours": 8,
        },
        "weather": weather(24, 0, 21, 26, 60, 8),
    },
    {
        "slug": "office-rainy-commute",
        "title": "Office · smart casual · rainy commute",
        "event": {
            "type": "office day", "occasion": "work", "dress_code": "smart casual",
            "indoor_outdoor": "indoor office, outdoor commute", "start_hour": 9,
            "duration_hours": 8,
        },
        "weather": weather(22, 65, 20, 24, 80, 18),
    },
    {
        "slug": "brunch-hot-midday",
        "title": "Brunch · casual · hot midday",
        "event": {
            "type": "brunch", "occasion": "casual", "dress_code": "casual",
            "indoor_outdoor": "outdoor cafe", "start_hour": 11, "duration_hours": 2,
        },
        "weather": weather(31, 10, 27, 33, 65, 10),
    },
    {
        "slug": "dinner-date-evening",
        "title": "Dinner date · smart casual · evening",
        "event": {
            "type": "dinner date", "occasion": "date", "dress_code": "smart casual",
            "indoor_outdoor": "indoor restaurant", "start_hour": 20, "duration_hours": 3,
            "prefer_categories": ["dress", "skirt"],
        },
        "weather": weather(26, 10, 23, 28, 65, 5),
    },
    {
        "slug": "beach-picnic-hot",
        "title": "Beach picnic · casual · hot & sunny",
        "event": {
            "type": "beach picnic", "occasion": "leisure", "dress_code": "casual",
            "indoor_outdoor": "outdoor beach", "start_hour": 14, "duration_hours": 4,
            "accessories": "minimal",
        },
        "weather": weather(34, 10, 29, 35, 70, 14),
    },
    {
        "slug": "beach-rainy-hot",
        "title": "Beach outing · casual · hot with rain",
        "event": {
            "type": "beach outing", "occasion": "leisure", "dress_code": "casual",
            "indoor_outdoor": "outdoor beach", "start_hour": 10, "duration_hours": 4,
            "accessories": "minimal",
        },
        "weather": weather(39, 63, 32, 34, 56, 20),
    },
    {
        "slug": "beach-evening-breeze",
        "title": "Beach dinner · smart casual · evening breeze",
        "event": {
            "type": "beach dinner", "occasion": "leisure", "dress_code": "smart casual",
            "indoor_outdoor": "outdoor beach", "start_hour": 19, "duration_hours": 3,
            "accessories": "minimal",
        },
        "weather": weather(26, 15, 23, 28, 70, 22),
    },
    {
        "slug": "picnic-rainy-outdoor",
        "title": "Park picnic · casual · rainy outdoors",
        "event": {
            "type": "park picnic", "occasion": "leisure", "dress_code": "casual",
            "indoor_outdoor": "outdoor park", "start_hour": 12, "duration_hours": 3,
            "accessories": "any",
        },
        "weather": weather(27, 70, 24, 29, 85, 18),
    },
    {
        "slug": "office-cold-commute",
        "title": "Office · smart casual · cold morning commute",
        "event": {
            "type": "office day", "occasion": "work", "dress_code": "smart casual",
            "indoor_outdoor": "indoor office, outdoor commute", "start_hour": 7,
            "duration_hours": 9,
        },
        "weather": weather(12, 20, 9, 14, 60, 16),
    },
    {
        "slug": "errands-cold-dry",
        "title": "Errands · casual · cold & dry",
        "event": {
            "type": "morning errands", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "outdoor walk", "start_hour": 7, "duration_hours": 2,
            "accessories": "none",
        },
        "weather": weather(8, 10, 6, 10, 55, 15),
    },
    {
        "slug": "errands-cold-rainy",
        "title": "Errands · casual · cold & rainy",
        "event": {
            "type": "morning errands", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "outdoor walk", "start_hour": 7, "duration_hours": 2,
            "accessories": "none",
        },
        "weather": weather(11, 70, 8, 13, 90, 24),
    },
    {
        "slug": "job-interview-formal",
        "title": "Job interview · formal · indoor",
        "event": {
            "type": "job interview", "occasion": "work", "dress_code": "formal",
            "indoor_outdoor": "indoor office", "start_hour": 10, "duration_hours": 2,
            "accessories": "minimal",
        },
        "weather": weather(25, 0, 22, 27, 55, 6),
    },
    {
        "slug": "gala-formal-evening",
        "title": "Gala dinner · formal · evening",
        "event": {
            "type": "gala dinner", "occasion": "celebration", "dress_code": "formal",
            "indoor_outdoor": "indoor venue, short outdoor walk", "start_hour": 19,
            "duration_hours": 4, "accessories": "minimal",
        },
        "weather": weather(24, 5, 21, 26, 60, 6),
    },
    {
        "slug": "errands-unknown-weather",
        "title": "Errands · casual · weather unknown",
        "event": {
            "type": "grocery shopping", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "indoor market, short outdoor walk",
            "start_hour": 9, "duration_hours": 2, "accessories": "none",
        },
        "weather": None,
    },
    {
        "slug": "church-mass-sunday",
        "title": "Church mass · semi-formal · Sunday morning",
        "event": {
            "type": "church mass", "occasion": "worship", "dress_code": "semi-formal",
            "indoor_outdoor": "indoor church, short outdoor walk",
            "start_hour": 9, "duration_hours": 2, "accessories": "minimal",
        },
        "weather": weather(31, 25, 27, 32, 70, 12),
    },
    {
        "slug": "night-out-evening",
        "title": "Night out · smart casual · evening",
        "event": {
            "type": "night out", "occasion": "night out", "dress_code": "smart casual",
            "indoor_outdoor": "indoor bar, short outdoor walk",
            "start_hour": 21, "duration_hours": 4,
        },
        "weather": weather(26, 15, 23, 28, 65, 8),
    },
    {
        "slug": "birthday-party-indoor",
        "title": "Birthday party · smart casual · indoor evening",
        "event": {
            "type": "birthday party", "occasion": "celebration", "dress_code": "smart casual",
            "indoor_outdoor": "indoor venue", "start_hour": 18, "duration_hours": 4,
            "accessories": "any",
        },
        "weather": weather(27, 10, 24, 29, 68, 5),
    },
    {
        "slug": "travel-airport-long-day",
        "title": "Travel day · smart casual · long day",
        "event": {
            "type": "travel day", "occasion": "travel", "dress_code": "smart casual",
            "indoor_outdoor": "indoor airport, short outdoor transfer",
            "start_hour": 6, "duration_hours": 12, "accessories": "minimal",
        },
        "weather": weather(29, 40, 25, 31, 72, 14),
    },
    {
        "slug": "date-night-rainy",
        "title": "Dinner date · smart casual · rainy evening",
        "event": {
            "type": "dinner date", "occasion": "date", "dress_code": "smart casual",
            "indoor_outdoor": "indoor restaurant, short outdoor walk",
            "start_hour": 20, "duration_hours": 3, "prefer_categories": ["dress", "skirt"],
        },
        "weather": weather(24, 60, 21, 26, 88, 20),
    },
]


def event_for(overrides):
    event = copy.deepcopy(BASE_EVENT)
    event.update(overrides)
    return event


def weather_label(w):
    if w is None:
        return ("unknown (assumed mild/dry: 25°C feels, 0% rain) — not weather-informed")
    return (f"feels {w['feels_like_c_max']}°C, rain {w['rain_probability_pct_max']}%, "
            f"range {w['temp_c_range'][0]}–{w['temp_c_range'][1]}°C")


def escape_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def signature(picks):
    return sorted(outfit_key(c) for c in picks)


def run_scenario(wardrobe, profile, scenario, used=None):
    event = event_for(scenario["event"])
    w = scenario["weather"]
    svc = RecommendationService(wardrobe, profile, event, llm=None,
                                aesthetic_cache=None, run_log=None)
    valid = svc.valid_candidates(w)
    pool = svc.build_pool(w)
    chosen, notes, problems = [], {}, {}
    if pool:
        chosen = pick_outfits(pool, used=used)
        notes = svc.get_notes(chosen, w, False)
        problems = svc.validate_chosen(chosen, notes, w)
    return {
        "event": event,
        "weather": w,
        "valid_count": len(valid),
        "pool": pool,
        "chosen": chosen,
        "notes": notes,
        "problems": problems,
        "diagnostic": "" if pool else svc.diagnose_empty_pool(w),
    }


def render_scenario(index, scenario, result, image_prefix="../data/final"):
    event = result["event"]
    lines = [f"## {index}. {scenario['title']}", ""]
    lines.append(
        f"- **Event:** {event['type']} · occasion `{event.get('occasion', '')}` · "
        f"dress code `{event['dress_code']}` · start {event['start_hour']:02d}:00 · "
        f"{event['duration_hours']}h · {event['indoor_outdoor']}"
    )
    lines.append(f"- **Weather:** {weather_label(result['weather'])}")
    avoid = ", ".join(event.get("avoid_colors", [])) or "none"
    prefer = ", ".join(event.get("prefer_categories", [])) or "none"
    lines.append(f"- **Colour restrictions:** avoid `{avoid}` ({event.get('avoid_colors_mode', 'soft')}); "
                 f"prefer `{prefer}` · accessories `{event.get('accessories', 'any')}`")
    lines.append(
        f"- **Candidate shortlist:** {len(result['pool'])} of {result.get('valid_count', '?')} valid "
        f"candidate(s) (diversity-aware shortlist within 0.8 rule points of best, capped at {TOP_K}; "
        "not every valid outfit)")

    chosen = result["chosen"]
    if not chosen:
        lines.append(f"- **Result:** no outfit returned")
        lines.append("")
        lines.append(f"> {result['diagnostic']}")
        lines.append("")
        return lines

    lines.append(
        "- **Limited validation:** "
        + ("limited checks passed (validation scope: " + VALIDATION_SCOPE + ")"
           if not result["problems"]
           else f"{len(result['problems'])} outfit(s) with limited-check problems (validation scope: {VALIDATION_SCOPE})")
    )
    lines.append("")
    for rank, c in enumerate(chosen, 1):
        note = result["notes"].get(rank - 1, {})
        lines.append(f"### {index}.{rank} {note.get('name', make_name(c))} — rule score {c['rule']:.2f}")
        lines.append("")
        for it in c["core"] + c.get("outer", []) + c["acc"]:
            lines.append(
                f"- `[{it['id']:02d}]` **{it['category']}** — {label(it)} "
                f"<img src=\"{image_prefix}/item_{it['id']:03d}.jpg\" width=\"80\" alt=\"item {it['id']}\">"
            )
        contributions = c.get("contributions") or {}
        if contributions:
            lines.append(f"- **Score contributions:** {format_contributions(contributions)}")
        lines.append(f"- **Why:** {note.get('reasoning', '')}")
        if note.get("missing_pieces"):
            lines.append(f"- **Missing:** {', '.join(note['missing_pieces'])}")
        if note.get("flags"):
            lines.append(f"- **Flags:** {'; '.join(note['flags'])}")
        all_ids = [i["id"] for i in c["core"] + c.get("outer", []) + c["acc"]]
        lines.append(f"- **Outfit item IDs:** `{all_ids}`")
        lines.append("")
    return lines


def _first_pick_names(res):
    if not res["chosen"]:
        return "none"
    return "; ".join(make_name(c) for c in res["chosen"])


def render_observations(results):
    nonempty = [(s, r) for s, r in results if r["chosen"]]
    empty = [(s, r) for s, r in results if not r["chosen"]]
    dress_picks = []
    total_outfits = 0
    issues = 0
    for scenario, res in results:
        total_outfits += len(res["chosen"])
        issues += len(res["problems"])
        if res["chosen"] and any(
            any(i.get("category") == "dress" or "skirt" in i.get("type", "").lower() for i in c["core"])
            for c in res["chosen"]
        ):
            dress_picks.append(scenario["title"])

    by_slug = {s.get("slug"): (idx, s, r) for idx, (s, r) in enumerate(results, 1)}

    def label_for(slug):
        idx, scenario, _ = by_slug[slug]
        return f"scenario {idx} ({scenario['title']})"

    lines = [
        "## Key findings",
        "",
        f"- **{len(results)} scenarios tested:** {len(nonempty)} scenarios returned recommendations "
        f"({total_outfits} outfit options total); {len(empty)} returned no outfit; "
        f"{issues} post-recommendation validation issue(s). Validation scope: {VALIDATION_SCOPE}.",
        ("- **No-outfit scenarios:** " + "; ".join(
            f"{s['title']} — {r['diagnostic']}" for s, r in empty
        )) if empty else "- **No-outfit scenarios:** none.",
        ("- **Dress/skirt appears in top picks:** " + "; ".join(dress_picks)) if dress_picks
        else "- **Dress/skirt appears in top picks:** none.",
    ]

    # Weather effect: office dry vs rainy commute (same smart-casual work day).
    office_dry = "office-mild-dry"
    office_rain = "office-rainy-commute"
    if office_dry in by_slug and office_rain in by_slug:
        _, _, r_dry = by_slug[office_dry]
        _, _, r_rain = by_slug[office_rain]
        lines.append(
            f"- **Weather effect:** {label_for(office_dry)} vs {label_for(office_rain)} "
            f"compare the same smart-casual office day with dry indoor weather versus a "
            f"rainy commute. First picks: "
            f"{make_name(r_dry['chosen'][0]) if r_dry['chosen'] else 'none'} vs "
            f"{make_name(r_rain['chosen'][0]) if r_rain['chosen'] else 'none'}; "
            f"valid candidates change from {r_dry.get('valid_count', '?')} to "
            f"{r_rain.get('valid_count', '?')} and the rainy commute's effective rain risk "
            "filters non-water-resistant shoes."
        )

    # Occasion effect: dress/skirt visibility plus formal interview support.
    occasion_bits = []
    if dress_picks:
        occasion_bits.append(
            f"dress or skirt appears in picks for {len(dress_picks)} of {len(nonempty)} "
            "recommendation scenarios")
    formal = "job-interview-formal"
    if formal in by_slug:
        _, _, r_formal = by_slug[formal]
        occasion_bits.append(
            f"{label_for(formal)} has {r_formal.get('valid_count', '?')} valid "
            f"formal candidate(s) in this wardrobe and returned {len(r_formal['chosen'])}")
    if occasion_bits:
        lines.append("- **Occasion effect:** " + "; ".join(occasion_bits) + ".")

    # Errand/grocery context.
    errand_slugs = [slug for slug, (_, s, r) in by_slug.items()
                    if r["event"].get("occasion") == "errands" or
                    any(k in str(r["event"].get("type", "")).lower()
                        for k in ("grocery", "shopping", "errand", "market"))]
    for slug in errand_slugs:
        _, _, res = by_slug[slug]
        acc_count = sum(len(c.get("acc", [])) for c in res["chosen"])
        contrib_keys = []
        for c in res["chosen"]:
            for key in (c.get("contributions") or {}):
                if key in ("movement", "walking footwear", "heat comfort", "cold comfort", "rain exposure") and key not in contrib_keys:
                    contrib_keys.append(key)
        detail = f", accessories returned: {acc_count}"
        if contrib_keys:
            detail += f", scored contributions include {', '.join(contrib_keys)}"
        lines.append(
            f"- **Errand context:** {label_for(slug)} uses occasion `errands`; "
            f"returned {len(res['chosen'])} pick(s){detail}."
        )

    # Cold-weather layering.
    cold = "errands-cold-dry"
    if cold in by_slug:
        _, _, res = by_slug[cold]
        with_outer = sum(1 for c in res["chosen"] if c.get("outer"))
        breathable_notes = sum(1 for note in res["notes"].values()
                               if "breathable" in str(note.get("reasoning", "")).lower())
        lines.append(
            f"- **Cold-weather scoring:** {label_for(cold)} includes an outer layer in "
            f"{with_outer} of {len(res['chosen'])} pick(s) and scores cold comfort; "
            f"reasoning notes mentioning breathable: {breathable_notes}."
        )

    # Unknown-weather disclosure.
    unknown_slugs = [slug for slug, (_, s, r) in by_slug.items()
                     if r.get("weather") is None]
    for slug in unknown_slugs:
        lines.append(
            f"- **Unknown weather:** {label_for(slug)} is labelled "
            f"`{weather_label(None)}` so its ranking is not presented as weather-informed."
        )

    # Church mass context (semi-formal indoor worship plus a short walk).
    church = "church-mass-sunday"
    if church in by_slug:
        _, _, res = by_slug[church]
        acc = sum(len(c.get("acc", [])) for c in res["chosen"])
        lines.append(
            f"- **Church mass:** {label_for(church)} uses a semi-formal `worship` context "
            f"with a short outdoor walk; returned {len(res['chosen'])} pick(s) with "
            f"{acc} accessory item(s) total."
        )

    used = Counter(item_id for _, res in results for c in res["chosen"]
                   for item_id in outfit_item_ids(c))
    if used:
        top_id, top_count = used.most_common(1)[0]
        lines.append(
            f"- **Variety:** {len(used)} distinct item(s) appear in chosen outfits; "
            f"most reused item id {top_id} appears {top_count} time(s)."
        )

    lines.append("")
    return lines


def render_item_numbering(wardrobe):
    lines = [
        "## Item numbering",
        "",
        "The numbers used in this report match `data/final/item_XXX.jpg` and the `id` field in "
        "`data/wardrobe.json`. ID `14` was the removed duplicate blouse, so numbering jumps from 13 to 15.",
        "",
        "| ID | Image | Category | Item | Fabric | Formality | Details |",
        "|---:|---|---|---|---|---:|---|",
    ]
    for it in sorted(wardrobe, key=lambda x: x["id"]):
        details = []
        for key in ("length", "rise", "sleeve_length", "neckline", "heel_height"):
            if it.get(key):
                details.append(f"{key.replace('_', ' ')}: {it[key]}")
        if "water_resistant" in it:
            details.append("water-resistant" if it["water_resistant"] else "not water-resistant")
        lines.append(
            f"| {it['id']} | `item_{it['id']:03d}.jpg` | {it['category']} | "
            f"{it['color']} {it['type']} | {it.get('fabric', '')} | {it['formality']} | "
            f"{escape_cell(', '.join(details) or '—')} |"
        )
    lines.append("")
    return lines


def summary_row(index, scenario, res, image_prefix):
    pick_parts = []
    for c in res["chosen"]:
        ids = [i["id"] for i in c["core"] + c.get("outer", []) + c["acc"]]
        thumbs = " ".join(
            f'<img src="{image_prefix}/item_{item_id:03d}.jpg" width="56" alt="item {item_id}">'
            for item_id in ids
        )
        contributions = format_contributions(c.get("contributions") or {})
        pick_parts.append(
            f"<strong>{escape_cell(make_name(c))}</strong> "
            f"[{','.join(str(x) for x in ids)}] (rule {c['rule']:.2f})"
            + (f"<br><small>{escape_cell(contributions)}</small>" if contributions else "")
            + f"<br>{thumbs}"
        )
    tops = "<br><br>".join(pick_parts) or "—"
    if res["chosen"]:
        has_fav = any(
            any(i.get("category") == "dress" or "skirt" in i.get("type", "").lower()
                for i in c["core"])
            for c in res["chosen"]
        )
        fav = "yes" if has_fav else "no"
    else:
        fav = "—"
    validation = ("—" if not res["chosen"]
                  else ("limited checks passed" if not res["problems"]
                        else f"{len(res['problems'])} limited-check issue(s)"))
    return (
        f"| {index} | {escape_cell(scenario['title'])} | {escape_cell(weather_label(res['weather']))} | "
        f"{res.get('valid_count', '?')} | {len(res['pool'])} | {escape_cell(tops)} | {fav} | {validation} |"
    )


def main():
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs" / "scenario-report.md"
    wardrobe = JsonWardrobeRepository(WARDROBE_FILE).load()
    profile = PROFILE

    results = []
    used_counts = Counter()
    for scenario in SCENARIOS:
        scenario_result = run_scenario(wardrobe, profile, scenario, used=used_counts)
        results.append((scenario, scenario_result))
        for c in scenario_result["chosen"]:
            used_counts.update(outfit_item_ids(c))

    counts = Counter(i["category"] for i in wardrobe)
    image_prefix = os.path.relpath(FINAL_DIR, out_path.parent).replace(os.sep, "/")
    lines = [
        "# Recommendation scenario report",
        "",
        f"Generated from the local wardrobe ({len(wardrobe)} items: "
        + ", ".join(f"{n} {cat}" for cat, n in sorted(counts.items())) + ").",
        "Rules mode only — deterministic, no LLM server required. Weather is set manually per scenario.",
        "",
        "Each scenario uses the user's profile (height 150 cm, rectangle shape) and the event settings above.",
        "Scores are rule points (not a calibrated measure of usefulness); every outfit lists its score "
        "contributions (formality, heat/cold comfort, movement, footwear, rain exposure, etc.).",
        "The candidate shortlist is a diversity-aware selection within 0.8 rule points of the best "
        f"candidate, capped at {TOP_K}; later scenarios softly penalise items already shown earlier "
        "so the report covers more of the wardrobe (not every valid outfit).",
        f"Validation scope: {VALIDATION_SCOPE}. Item numbers are shown in brackets with every outfit; "
        "thumbnail images point to local `data/final/` (local data, ignored by git).",
        "",
        "## Summary",
        "",
        "| # | Scenario | Weather | Valid | Shortlist | Top picks (rule score + contributions) | Dress/Skirt pick? | Limited validation |",
        "|---:|---|---|---:|---:|---|---|---|",
    ]
    for idx, (scenario, res) in enumerate(results, 1):
        lines.append(summary_row(idx, scenario, res, image_prefix))
    lines.append("")
    lines.extend(render_observations(results))
    lines.append("")
    for idx, (scenario, res) in enumerate(results, 1):
        lines.extend(render_scenario(idx, scenario, res, image_prefix))
    lines.extend(render_item_numbering(wardrobe))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {out_path} ({len(results)} scenarios)")


if __name__ == "__main__":
    main()
