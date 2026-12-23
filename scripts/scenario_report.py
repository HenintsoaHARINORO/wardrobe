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
from wardrobe.domain.models import hero_garment, label, make_name, outfit_key
from wardrobe.domain.rules import format_contributions
from wardrobe.domain.selection import pick_outfits

BASE_EVENT = {
    "type": "wedding (guest)",
    "occasion": "wedding",
    "dress_code": "semi-formal",
    "indoor_outdoor": "outdoor ceremony, indoor reception",
    "city": "Port Louis",
    "date": "2026-12-26",
    "start_hour": 17,
    "duration_hours": 5,
    "avoid_colors": ["white", "ivory"],
    "avoid_colors_mode": "soft",
    "avoid_colors_categories": ["top", "bottom", "dress"],
    "prefer_categories": ["dress", "skirt"],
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
        "slug": "wedding-semi-formal-hot-rainy",
        "title": "Wedding · semi-formal · hot & rainy (current default)",
        "event": {},
        "weather": weather(34, 74, 27, 30, 77, 11),
    },
    {
        "slug": "wedding-semi-formal-hot-dry",
        "title": "Wedding · semi-formal · hot & dry",
        "event": {},
        "weather": weather(35, 0, 29, 36, 50, 12),
    },
    {
        "slug": "wedding-semi-formal-mild-dry",
        "title": "Wedding · semi-formal · mild & dry",
        "event": {},
        "weather": weather(24, 0, 21, 26, 60, 8),
    },
    {
        "slug": "wedding-semi-formal-cool-rainy",
        "title": "Wedding · semi-formal · cool & rainy",
        "event": {},
        "weather": weather(16, 70, 14, 18, 85, 20),
    },
    {
        "slug": "wedding-semi-formal-cold-dry",
        "title": "Wedding · semi-formal · cold & dry",
        "event": {"type": "wedding (guest) · winter", "season": "winter"},
        "weather": weather(8, 10, 6, 10, 55, 15),
    },
    {
        "slug": "wedding-casual-afternoon",
        "title": "Wedding · casual · afternoon",
        "event": {
            "type": "wedding (guest) · casual", "dress_code": "casual wedding",
            "start_hour": 15, "duration_hours": 4,
        },
        "weather": weather(32, 20, 28, 33, 70, 15),
    },
    {
        "slug": "wedding-formal-evening",
        "title": "Wedding · formal · evening",
        "event": {
            "type": "wedding (guest) · formal", "dress_code": "formal",
            "start_hour": 18, "duration_hours": 5,
        },
        "weather": weather(26, 10, 23, 27, 65, 10),
    },
    {
        "slug": "wedding-black-tie-evening",
        "title": "Wedding · black tie · evening",
        "event": {
            "type": "wedding (guest) · black tie", "dress_code": "black tie",
            "start_hour": 19, "duration_hours": 5,
        },
        "weather": weather(25, 0, 22, 27, 55, 6),
    },
    {
        "slug": "wedding-semi-formal-hard-avoid",
        "title": "Wedding · semi-formal · white/ivory hard restriction",
        "event": {
            "avoid_colors": ["white", "ivory"], "avoid_colors_mode": "hard",
        },
        "weather": weather(30, 0, 26, 32, 60, 10),
    },
    {
        "slug": "wedding-semi-formal-unrestricted",
        "title": "Wedding · semi-formal · no colour restrictions or preferences",
        "event": {"avoid_colors": [], "prefer_categories": []},
        "weather": weather(34, 74, 27, 30, 77, 11),
    },
    {
        "slug": "office-smart-casual-morning",
        "title": "Office · smart casual · morning",
        "event": {
            "type": "office day", "occasion": "work", "dress_code": "smart casual",
            "indoor_outdoor": "indoor office", "start_hour": 9, "duration_hours": 8,
            "avoid_colors": [], "prefer_categories": [],
        },
        "weather": weather(22, 20, 19, 24, 70, 8),
    },
    {
        "slug": "dinner-date-evening",
        "title": "Dinner date · smart casual · evening",
        "event": {
            "type": "dinner date", "occasion": "date", "dress_code": "smart casual",
            "indoor_outdoor": "indoor restaurant", "start_hour": 20, "duration_hours": 3,
            "avoid_colors": [], "prefer_categories": ["dress", "skirt"],
        },
        "weather": weather(26, 10, 23, 28, 65, 5),
    },
    {
        "slug": "brunch-casual-midday",
        "title": "Brunch · casual · midday",
        "event": {
            "type": "brunch", "occasion": "casual", "dress_code": "casual",
            "indoor_outdoor": "outdoor cafe", "start_hour": 12, "duration_hours": 2,
            "avoid_colors": [], "prefer_categories": [],
        },
        "weather": weather(30, 10, 27, 32, 65, 10),
    },
    {
        "slug": "wedding-semi-formal-no-weather",
        "title": "Wedding · semi-formal · weather unknown",
        "event": {},
        "weather": None,
    },
    {
        "slug": "wedding-semi-formal-late-evening",
        "title": "Wedding · semi-formal · late evening dry",
        "event": {"start_hour": 21, "duration_hours": 3},
        "weather": weather(33, 0, 29, 34, 60, 10),
    },
    {
        "slug": "wedding-formal-hot-rainy",
        "title": "Wedding · formal · hot & rainy",
        "event": {
            "type": "wedding (guest) · formal", "dress_code": "formal",
            "start_hour": 17, "duration_hours": 5,
        },
        "weather": weather(34, 70, 28, 34, 80, 12),
    },
    {
        "slug": "grocery-errands-hot-humid",
        "title": "Groceries · errands · hot & humid (short outdoor walk)",
        "event": {
            "type": "grocery shopping", "occasion": "errands", "dress_code": "casual",
            "indoor_outdoor": "indoor market, short outdoor walk",
            "start_hour": 8, "duration_hours": 2,
            "avoid_colors": [], "prefer_categories": [], "accessories": "none",
        },
        "weather": weather(35, 27, 31, 32, 64, 15),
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


def run_scenario(wardrobe, profile, scenario):
    event = event_for(scenario["event"])
    w = scenario["weather"]
    svc = RecommendationService(wardrobe, profile, event, llm=None,
                                aesthetic_cache=None, run_log=None)
    valid = svc.valid_candidates(w)
    pool = svc.build_pool(w)
    chosen, notes, problems = [], {}, {}
    if pool:
        chosen = pick_outfits(pool)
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
        f"candidate(s) (shortlist = within 0.8 rule points of best, capped at {TOP_K}; "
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

    # Weather effect: compare the default hot & rainy case with the hot & dry control.
    hot_rain = "wedding-semi-formal-hot-rainy"
    hot_dry = "wedding-semi-formal-hot-dry"
    if hot_rain in by_slug and hot_dry in by_slug:
        _, _, r_rain = by_slug[hot_rain]
        _, _, r_dry = by_slug[hot_dry]
        lines.append(
            f"- **Weather effect:** {label_for(hot_rain)} returned first pick "
            f"{make_name(r_rain['chosen'][0]) if r_rain['chosen'] else 'none'}; "
            f"{label_for(hot_dry)} returned first pick "
            f"{make_name(r_dry['chosen'][0]) if r_dry['chosen'] else 'none'}. "
            "Rain exposure is graded by probability × time outdoors, so dry and rainy "
            "conditions can change both shortlist and order."
        )

    # Occasion effect: dress/skirt visibility plus explicit formal comparisons.
    occasion_bits = []
    if dress_picks:
        occasion_bits.append(
            f"dress or skirt appears in picks for {len(dress_picks)} of {len(nonempty)} "
            "recommendation scenarios")
    formal_dry = "wedding-formal-evening"
    formal_hot_rain = "wedding-formal-hot-rainy"
    if formal_dry in by_slug and formal_hot_rain in by_slug:
        _, _, r_fd = by_slug[formal_dry]
        _, _, r_fh = by_slug[formal_hot_rain]
        occasion_bits.append(
            f"{label_for(formal_dry)} has {r_fd.get('valid_count', '?')} valid dry-formal "
            f"combination(s) in this wardrobe and returned {len(r_fd['chosen'])}; "
            f"{label_for(formal_hot_rain)} has {r_fh.get('valid_count', '?')} valid "
            f"combination(s) and returned {len(r_fh['chosen'])}")
    if occasion_bits:
        lines.append("- **Occasion effect:** " + "; ".join(occasion_bits) + ".")

    # Time effect: compare late evening with dry control and with rainy default.
    late = "wedding-semi-formal-late-evening"
    if late in by_slug and hot_dry in by_slug and hot_rain in by_slug:
        _, _, r_late = by_slug[late]
        _, _, r_dry = by_slug[hot_dry]
        _, _, r_rain = by_slug[hot_rain]
        sig_late = signature(r_late["chosen"])
        same_dry = sig_late == signature(r_dry["chosen"])
        same_rain = sig_late == signature(r_rain["chosen"])
        lines.append(
            f"- **Time effect (weather-controlled comparison):** {label_for(late)} vs "
            f"{label_for(hot_dry)} (both hot and dry) returned "
            f"{'matching' if same_dry else 'different'} picks; vs {label_for(hot_rain)} "
            f"(hot and rainy) picks {'match' if same_rain else 'differ'}. "
            "This isolates rain rather than time of day. The wardrobe has no sunglasses, "
            "the only accessory with a time rule."
        )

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
                if key in ("movement", "walking footwear", "heat comfort", "rain exposure") and key not in contrib_keys:
                    contrib_keys.append(key)
        detail = f", accessories returned: {acc_count}"
        if contrib_keys:
            detail += f", scored contributions include {', '.join(contrib_keys)}"
        lines.append(
            f"- **Errand context:** {label_for(slug)} uses occasion `errands`; "
            f"returned {len(res['chosen'])} pick(s){detail}."
        )

    # Cold-weather layering.
    cold = "wedding-semi-formal-cold-dry"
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
    for scenario in SCENARIOS:
        results.append((scenario, run_scenario(wardrobe, profile, scenario)))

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
        "The candidate shortlist is a capped set of valid candidates within 0.8 rule points of the best one, "
        f"not every valid outfit (max {TOP_K}).",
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
