import json
import unittest

from src.wardrobe.application.recommend import (
    LLM_WEIGHT,
    RecommendationService,
    STYLE_SYSTEM,
)
from src.wardrobe.domain.occasion import effective_event


def item(id, category, **kw):
    base = {"id": id, "category": category, "type": f"{category}-{id}", "color": "navy",
            "fabric": "cotton", "formality": 3, "season": "all"}
    base.update(kw)
    return base


class FakeLLM:
    model = "fake-model"

    def __init__(self, responses=None, answer=None):
        self.responses = responses or []
        self.answer = answer or {"score": 5, "reason": "good"}
        self.calls = []

    def post(self, path, payload):
        self.calls.append(payload)
        if self.responses:
            content = self.responses.pop(0)
        else:
            content = json.dumps(self.answer)
        return {"choices": [{"message": {"content": content}}]}

    def parse_json(self, text):
        from src.wardrobe.adapters.mlx import parse_json
        return parse_json(text)


class FakeCache:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value


class FakeLog:
    def __init__(self):
        self.entries = []

    def append(self, entry):
        self.entries.append(entry)

    def read_entries(self):
        return self.entries


def make_service(wardrobe, event=None, profile=None, llm=None, cache=None, log=None):
    event = event or {"type": "wedding (guest)", "dress_code": "semi-formal",
                      "indoor_outdoor": "outdoor", "start_hour": 17, "duration_hours": 5}
    profile = profile or {"height_cm": 150, "body_shape": "rectangle (H)",
                          "likes": [], "dislikes": []}
    return RecommendationService(wardrobe, profile, event, llm or FakeLLM(),
                                 cache or FakeCache(), log or FakeLog())


BASE_WARDROBE = [
    item(1, "top", type="shirt", formality=4),
    item(2, "bottom", type="trousers", formality=3, rise="high", length="ankle"),
    item(3, "shoes", type="flats", formality=4, water_resistant=True, closed=True, fabric="leather"),
    item(4, "top", type="blouse", formality=3, color="white"),
    item(5, "top", type="t-shirt", formality=3, color="white"),
    item(6, "accessory", type="gold hoop earrings", formality=3, color="gold"),
]

DRY = {"feels_like_c_max": 30, "temp_c_range": [28, 32], "rain_probability_pct_max": 0}
RAINY = {"feels_like_c_max": 36, "temp_c_range": [28, 32], "rain_probability_pct_max": 74}


class ApplicationServiceTests(unittest.TestCase):
    def test_build_pool_prefers_configured_categories(self):
        dress = item(10, "dress", type="slip dress", formality=3, length="midi")
        base_event = {
            "type": "wedding", "dress_code": "semi-formal", "start_hour": 17,
            "indoor_outdoor": "outdoor", "duration_hours": 5,
        }
        preferred = make_service(BASE_WARDROBE + [dress],
                                 event=dict(base_event, prefer_categories=["dress"]))
        plain = make_service(BASE_WARDROBE + [dress], event=base_event)
        dress_pref = max(c["rule"] for c in preferred.build_pool(DRY)
                         if c["core"][0]["category"] == "dress")
        dress_plain = max(c["rule"] for c in plain.build_pool(DRY)
                          if c["core"][0]["category"] == "dress")
        self.assertAlmostEqual(dress_pref - dress_plain, 0.3)

    def test_avoid_colors_hard_removes_white_tops(self):
        svc = make_service(BASE_WARDROBE, event={
            "type": "wedding", "dress_code": "semi-formal", "start_hour": 17,
            "indoor_outdoor": "outdoor", "duration_hours": 5,
            "avoid_colors": ["white"], "avoid_colors_mode": "hard",
        })
        pool = svc.build_pool(DRY)
        top_ids = {c["core"][0]["id"] for c in pool}
        self.assertEqual(top_ids, {1})

    def test_avoid_colors_soft_penalizes_white_tops(self):
        ev = {"type": "wedding", "dress_code": "semi-formal", "start_hour": 17,
              "indoor_outdoor": "outdoor", "duration_hours": 5,
              "avoid_colors": ["white"], "avoid_colors_mode": "soft"}
        svc = make_service(BASE_WARDROBE, event=ev)
        pool = svc.build_pool(DRY)
        by_top = {c["core"][0]["id"]: c["rule"] for c in pool}
        if 1 in by_top and 4 in by_top:
            self.assertGreater(by_top[1], by_top[4])

    def test_disabled_avoid_colors_penalizes_nothing(self):
        svc = make_service(BASE_WARDROBE, event={
            "type": "wedding", "dress_code": "semi-formal", "start_hour": 17,
            "indoor_outdoor": "outdoor", "duration_hours": 5,
            "avoid_colors": [],
        })
        pool = svc.build_pool(DRY)
        top_ids = {c["core"][0]["id"] for c in pool}
        self.assertIn(4, top_ids)

    def test_style_score_uses_cache(self):
        cache = FakeCache()
        llm = FakeLLM()
        svc = make_service(BASE_WARDROBE, llm=llm, cache=cache)
        svc2 = make_service(BASE_WARDROBE, llm=llm, cache=cache)
        pool = svc.build_pool(DRY)
        styled = svc.apply_aesthetic(pool)
        calls_after_first = len(llm.calls)
        self.assertTrue(calls_after_first > 0)
        self.assertEqual(styled[0]["score"],
                         styled[0]["rule"] + LLM_WEIGHT * (5 - 3))
        # second service with same cache must not call the model again
        svc2.apply_aesthetic(svc2.build_pool(DRY))
        self.assertEqual(len(llm.calls), calls_after_first)
        self.assertIn(STYLE_SYSTEM, [m["content"] for m in llm.calls[0]["messages"]])

    def test_facts_mentions_water_resistant_and_height(self):
        svc = make_service(BASE_WARDROBE)
        pool = svc.build_pool(DRY)
        fx = svc.facts(pool[0], DRY)
        joined = " ".join(fx["facts"])
        self.assertIn("water-resistant shoes", joined)
        self.assertIn("lengthens", joined)
        self.assertIn("average formality 3+", joined)
        self.assertNotIn("on every core piece", joined)

    def test_facts_lists_umbrella_when_rainy(self):
        svc = make_service(BASE_WARDROBE)
        pool = svc.build_pool(RAINY)
        self.assertTrue(pool)
        fx = svc.facts(pool[0], RAINY)
        self.assertIn("umbrella", fx["missing"])

    def test_get_notes_flags_stray_items_from_llm(self):
        llm = FakeLLM(responses=[json.dumps(
            {"reasoning": "This shirt with trousers works. The slip dress is not included."})])
        extra = item(9, "dress", type="slip dress", formality=3)
        svc = make_service(BASE_WARDROBE + [extra], llm=llm)
        pool = svc.build_pool(DRY)
        notes = svc.get_notes([pool[0]], DRY, use_llm=False)
        self.assertIn("reasoning", notes[0])
        # With LLM on, reasoning is replaced and flagged.
        llm2 = FakeLLM(responses=[json.dumps(
            {"reasoning": "This shirt with trousers works. The slip dress is not included."})])
        svc2 = make_service(BASE_WARDROBE + [extra], llm=llm2)
        notes2 = svc2.get_notes([pool[0]], DRY, use_llm=True)
        self.assertTrue(any("slip dress" in flag for flag in notes2[0]["flags"]))

    def test_validate_chosen_passes_valid_recommendations(self):
        svc = make_service(BASE_WARDROBE)
        pool = svc.build_pool(DRY)
        chosen = pool[:1]
        notes = svc.get_notes(chosen, DRY, False)
        problems = svc.validate_chosen(chosen, notes, DRY)
        self.assertEqual(problems, {})
        self.assertEqual(notes[0]["flags"], [])

    def test_validate_chosen_flags_invalid_outfit(self):
        top = item(20, "top", type="t-shirt", formality=1)
        bottom = item(21, "bottom", type="shorts", formality=1)
        shoes = item(22, "shoes", type="sandals", formality=1, water_resistant=False, closed=False)
        svc = make_service(BASE_WARDROBE)
        chosen = [{"core": [top, bottom, shoes], "acc": [], "rule": 1, "score": 1}]
        notes = {}
        problems = svc.validate_chosen(chosen, notes, DRY)
        self.assertIn(0, problems)
        self.assertTrue(notes[0]["flags"])
        self.assertTrue(all(flag.startswith("validation:") for flag in notes[0]["flags"]))

    def test_validate_chosen_flags_rain_unsafe_shoes(self):
        sandals = item(60, "shoes", type="sandals", formality=4, water_resistant=False, closed=False)
        svc = make_service(BASE_WARDROBE + [sandals])
        chosen = [{
            "core": [BASE_WARDROBE[0], BASE_WARDROBE[1], sandals],
            "acc": [], "rule": 1, "score": 1,
        }]
        notes = {}
        problems = svc.validate_chosen(chosen, notes, RAINY)
        self.assertIn(0, problems)
        self.assertTrue(any("water-resistant" in p for p in problems[0]))

    def test_log_adds_timestamp(self):
        log = FakeLog()
        svc = make_service(BASE_WARDROBE, log=log)
        svc.log({"type": "run"})
        self.assertIn("ts", log.entries[0])

    def test_empty_pool_messages_for_missing_categories(self):
        svc = make_service([item(1, "top", formality=1)])
        msg = svc.diagnose_empty_pool(DRY)
        self.assertIn("No shoes", msg)

    def test_black_tie_diagnostic_mentions_shoes(self):
        wardrobe = [
            item(1, "top", formality=5),
            item(2, "bottom", formality=5),
            item(3, "shoes", formality=2, water_resistant=True, closed=True),
        ]
        svc = make_service(wardrobe, event={
            "type": "wedding", "dress_code": "black tie", "start_hour": 18,
            "indoor_outdoor": "indoor", "duration_hours": 5,
        })
        self.assertEqual(svc.build_pool(None), [])
        self.assertIn("shoes", svc.diagnose_empty_pool(None).lower())

    def test_trace_rules_runs(self):
        import contextlib
        import io
        svc = make_service(BASE_WARDROBE)
        # Just make sure the trace helper does not crash for combined weather.
        with contextlib.redirect_stdout(io.StringIO()):
            svc.trace_rules(RAINY)


if __name__ == "__main__":
    unittest.main()
