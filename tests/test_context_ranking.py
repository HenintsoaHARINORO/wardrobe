import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wardrobe.application.recommend import LLM_WEIGHT, RecommendationService
from wardrobe.application.validation import VALIDATION_SCOPE
from wardrobe.domain.colours import color_matches, is_neutral
from wardrobe.domain.models import kind
from wardrobe.domain.occasion import (
    accessory_policy,
    effective_event,
    prefers_item,
    prefer_bonus,
    rain_risk,
)
from wardrobe.domain.rules import score_outfit, weather_context
from wardrobe.domain.selection import (
    pick_accessories,
    pick_outfits,
    shortlist_diverse,
)


def item(id, category, **kw):
    base = {"id": id, "category": category, "type": f"{category}-{id}", "color": "beige",
            "fabric": "cotton", "formality": 3, "season": "all"}
    base.update(kw)
    return base


def weather(feels, rain, low=None, high=None):
    low = feels if low is None else low
    high = feels if high is None else high
    return {"temp_c_range": [low, high], "feels_like_c_max": feels,
            "rain_probability_pct_max": rain, "humidity_pct_avg": 60, "wind_kmh_max": 10}


class FakeLLM:
    model = "fake-model"

    def post(self, path, payload):
        return {"choices": [{"message": {"content": '{"score": 5, "reason": "ok"}'}}]}

    def parse_json(self, text):
        import json
        return json.loads(text)


class FakeCache:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value):
        self.data[key] = value


class FakeLog:
    def read_entries(self):
        return []

    def append(self, entry):
        pass


def service(wardrobe, event, profile=None):
    profile = profile or {"height_cm": 150, "body_shape": "rectangle (H)",
                          "likes": [], "dislikes": []}
    return RecommendationService(wardrobe, profile, event, FakeLLM(), FakeCache(), FakeLog())


ERRAND_EVENT = {
    "type": "grocery shopping", "occasion": "errands", "dress_code": "casual",
    "indoor_outdoor": "indoor market, short outdoor walk",
    "start_hour": 8, "duration_hours": 2, "avoid_colors": [], "prefer_categories": [],
    "accessories": "none",
}
WEDDING_EVENT = {
    "type": "wedding (guest)", "occasion": "wedding", "dress_code": "semi-formal",
    "indoor_outdoor": "outdoor ceremony, indoor reception",
    "start_hour": 17, "duration_hours": 5,
    "avoid_colors": ["white", "ivory"], "avoid_colors_mode": "soft",
    "avoid_colors_categories": ["top", "bottom", "dress"],
    "prefer_categories": ["dress", "skirt"],
}


class ErrandContextTests(unittest.TestCase):
    def core(self, bottom_fit="regular", shoe=None):
        top = item(1, "top", type="blouse", fit="relaxed", fabric="cotton",
                   sleeve_length="short", color="white")
        bottom = item(2, "bottom", type="skirt", fit=bottom_fit, fabric="cotton",
                      length="midi", color="beige")
        shoe = shoe or item(3, "shoes", type="flats", closed=True, heel_height="flat",
                            water_resistant=True, fabric="leather")
        return [top, bottom, shoe]

    def test_grocery_contributions_are_explicit_and_sum(self):
        ev = effective_event(ERRAND_EVENT)
        total, breakdown = score_outfit(self.core(), ev, weather(35, 27, 31, 32),
                                        {"height_cm": 150, "likes": []})
        for key in ("formality", "heat comfort", "movement", "walking footwear"):
            self.assertIn(key, breakdown)
        self.assertGreater(breakdown["heat comfort"], 0)
        self.assertGreater(breakdown["movement"], 0)
        self.assertGreater(breakdown["walking footwear"], 0)
        self.assertNotIn("rain exposure", breakdown)  # water-resistant shoes
        self.assertAlmostEqual(total, round(sum(breakdown.values()), 2))

    def test_skirt_not_penalised_for_movement_when_fit_matches(self):
        ev = effective_event(ERRAND_EVENT)
        skirt_core = self.core()
        trousers_core = self.core()
        trousers_core[1] = item(2, "bottom", type="trousers", fit="regular", fabric="cotton",
                                length="ankle", color="beige")
        _, skirt = score_outfit(skirt_core, ev, weather(30, 0), {"height_cm": 170})
        _, trousers = score_outfit(trousers_core, ev, weather(30, 0), {"height_cm": 170})
        self.assertEqual(skirt["movement"], trousers["movement"])

    def test_walking_footwear_uses_closure_and_heel_data(self):
        ev = effective_event(ERRAND_EVENT)
        flat = item(3, "shoes", type="sneakers", closed=True, heel_height="flat",
                    water_resistant=True, fabric="canvas")
        heel = item(3, "shoes", type="pumps", closed=True, heel_height="high",
                    water_resistant=True, fabric="leather")
        open_shoe = item(3, "shoes", type="sandals", closed=False, heel_height="flat",
                         water_resistant=True, fabric="leather")
        _, flat_b = score_outfit(self.core(shoe=flat), ev, weather(30, 0), {"height_cm": 170})
        _, heel_b = score_outfit(self.core(shoe=heel), ev, weather(30, 0), {"height_cm": 170})
        _, open_b = score_outfit(self.core(shoe=open_shoe), ev, weather(30, 0), {"height_cm": 170})
        flat_score = flat_b["walking footwear"]
        heel_score = heel_b.get("walking footwear", 0.0)
        open_score = open_b.get("walking footwear", 0.0)
        self.assertGreater(flat_score, heel_score)
        self.assertGreater(flat_score, open_score)
        # A sneaker gets no special bonus just for being a sneaker: same data = same score.
        leather_flat = item(3, "shoes", type="mary jane flats", closed=True, heel_height="flat",
                            water_resistant=True, fabric="leather")
        _, mary_b = score_outfit(self.core(shoe=leather_flat), ev, weather(30, 0), {"height_cm": 170})
        self.assertEqual(flat_b["walking footwear"], mary_b["walking footwear"])

    def test_rain_is_graded_by_probability_and_exposure(self):
        ev = effective_event(ERRAND_EVENT)
        risk, label = rain_risk(weather(30, 27), ev)
        self.assertAlmostEqual(risk, 0.135)
        self.assertIn("short", label)

        sneaker = item(3, "shoes", type="sneakers", closed=True, heel_height="flat",
                       water_resistant=False, fabric="canvas")
        rainy_cute = self.core(shoe=sneaker)
        total, breakdown = score_outfit(rainy_cute, ev, weather(35, 27, 31, 32), {"height_cm": 150})
        self.assertLess(breakdown["rain exposure"], 0)
        self.assertGreater(total, 0)

        svc = service([item(1, "top", fit="relaxed"), item(2, "bottom", fit="relaxed"),
                       sneaker, item(4, "shoes", type="mary jane flats", closed=True,
                                     heel_height="flat", water_resistant=True, fabric="leather")],
                      ERRAND_EVENT)
        shoe_ids = {c["core"][-1]["id"] for c in svc.valid_candidates(weather(35, 27, 31, 32))}
        self.assertEqual(shoe_ids, {3, 4})  # eligible at 27%, but penalised
        # Heavy rain fully outdoors still hard-filters non-water-resistant shoes.
        heavy = service([item(1, "top"), item(2, "bottom"), sneaker],
                        dict(ERRAND_EVENT, indoor_outdoor="outdoor", duration_hours=4))
        self.assertEqual(heavy.valid_candidates(weather(30, 70)), [])
        # Same 80% rain indoors has a small effective exposure and remains eligible.
        indoor = service([item(1, "top"), item(2, "bottom"), sneaker],
                         dict(ERRAND_EVENT, indoor_outdoor="indoor office"))
        self.assertTrue(indoor.valid_candidates(weather(30, 80)))

    def test_accessories_can_be_none_or_minimal(self):
        shoes = item(3, "shoes", color="black", closed=True, heel_height="flat")
        wardrobe = [
            item(10, "accessory", type="gold hoop earrings", formality=3),
            item(11, "accessory", type="black belt", color="black", formality=3),
        ]
        base = {"dress_code": "casual", "min_formality": 2, "start_hour": 8}
        self.assertEqual(accessory_policy(base), "any")
        self.assertEqual(len(pick_accessories(shoes, base, None, False, wardrobe)), 2)
        self.assertEqual(len(pick_accessories(shoes, dict(base, accessories="minimal"), None,
                                              False, wardrobe)), 1)
        self.assertEqual(pick_accessories(shoes, dict(base, accessories="none"), None,
                                          False, wardrobe), [])

    def test_style_contribution_is_added(self):
        svc = service([item(1, "top"), item(2, "bottom"), item(3, "shoes", water_resistant=True)],
                      ERRAND_EVENT)
        pool = svc.build_pool(weather(22, 0))
        styled = svc.apply_aesthetic(pool[:1])[0]
        self.assertAlmostEqual(styled["contributions"]["style"],
                               LLM_WEIGHT * (5 - 3))

    def test_graded_colour_harmony_tolerates_two_colourful_pieces(self):
        ev = effective_event(ERRAND_EVENT)
        shoes = item(3, "shoes", closed=True, heel_height="flat", water_resistant=True,
                     fabric="leather")
        one_colour = [item(1, "top", color="white"), item(2, "bottom", color="green"), shoes]
        two_colours = [item(1, "top", color="pink"), item(2, "bottom", color="green"), shoes]
        _, one = score_outfit(one_colour, ev, weather(22, 0), {"height_cm": 170})
        _, two = score_outfit(two_colours, ev, weather(22, 0), {"height_cm": 170})
        self.assertEqual(one["colour harmony"], 1.0)
        self.assertAlmostEqual(two["colour harmony"], 0.6)
        self.assertTrue(is_neutral("beige and cream"))
        self.assertFalse(is_neutral("beige and maroon"))


class VarietyTests(unittest.TestCase):
    def test_accessory_kinds_cover_necklace_bracelet_and_cap(self):
        self.assertEqual(kind({"type": "gold necklace"}), "necklace")
        self.assertEqual(kind({"type": "beaded bracelet"}), "bracelet")
        self.assertEqual(kind({"type": "baseball cap"}), "cap")

    def test_all_accessory_items_are_reachable_by_rotation(self):
        shoes = item(3, "shoes", color="black", closed=True, heel_height="flat")
        wardrobe = [
            item(33, "accessory", type="baseball cap", color="pink", formality=1),
            item(57, "accessory", type="black belt", color="black", formality=3),
            item(66, "accessory", type="pink necklace", color="pink", formality=2),
            item(67, "accessory", type="gold necklace", color="gold", formality=3),
            item(68, "accessory", type="gold bracelet", color="gold", formality=3),
            item(69, "accessory", type="gold hoop earrings", color="gold", formality=3),
            item(70, "accessory", type="gold necklace", color="gold", formality=3),
        ]
        ev = effective_event({"dress_code": "casual", "min_formality": 2, "start_hour": 9})
        seen = {a["id"] for variant in range(24)
                for a in pick_accessories(shoes, ev, None, False, wardrobe, variant=variant)}
        self.assertEqual(seen, {33, 57, 66, 67, 68, 69, 70})
        minimal = pick_accessories(shoes, dict(ev, accessories="minimal"), None,
                                   False, wardrobe, variant=2)
        self.assertEqual(len(minimal), 1)

    def test_shortlist_diverse_spreads_tied_candidates(self):
        ranked = []
        for i in range(30):
            ranked.append({
                "core": [item(i + 1, "top"), item(500, "bottom"), item(600, "shoes")],
                "outer": [], "acc": [], "rule": 5.0, "score": 5.0,
            })
        pool = shortlist_diverse(ranked, limit=6, window=0.8)
        self.assertEqual(len(pool), 6)
        top_ids = {c["core"][0]["id"] for c in pool}
        self.assertEqual(len(top_ids), 6)

    def test_used_penalty_varies_pick_outfits(self):
        a = {"core": [item(1, "top"), item(2, "bottom"), item(3, "shoes")],
             "outer": [], "acc": [], "rule": 3.0, "score": 3.0}
        b = {"core": [item(4, "top"), item(5, "bottom"), item(6, "shoes")],
             "outer": [], "acc": [], "rule": 2.9, "score": 2.9}
        self.assertEqual(pick_outfits([a, b], 1)[0]["core"][0]["id"], 1)
        self.assertEqual(pick_outfits([a, b], 1, used={1: 3})[0]["core"][0]["id"], 4)


class ColdWeatherTests(unittest.TestCase):
    def wardrobe(self):
        return [
            item(1, "top", type="shirt", formality=3, fabric="cotton", sleeve_length="long",
                 fit="regular", color="beige"),
            item(2, "bottom", type="trousers", formality=3, fabric="cotton", length="ankle",
                 rise="mid", fit="regular", color="beige"),
            item(3, "shoes", type="flats", formality=3, fabric="leather", closed=True,
                 heel_height="flat", water_resistant=True, color="black"),
            item(50, "outerwear", type="blazer", formality=4, fabric="wool", color="grey"),
            item(51, "outerwear", type="cardigan", formality=3, fabric="cotton", color="beige"),
        ]

    def test_outerwear_is_in_candidates_and_scored(self):
        svc = service(self.wardrobe(), WEDDING_EVENT)
        cold = weather(8, 0, 6, 10)
        pool = svc.valid_candidates(cold)
        self.assertTrue(pool)
        self.assertTrue(all(c["outer"] for c in pool))
        self.assertEqual({c["outer"][0]["id"] for c in pool}, {50, 51})
        first = pool[0]
        self.assertIn(first["outer"][0]["category"], ("outerwear",))
        self.assertIn("cold comfort", first["contributions"])
        self.assertGreater(first["contributions"]["cold comfort"], 0)
        shortlist = svc.build_pool(cold)
        chosen = pick_outfits(shortlist, 2)
        self.assertEqual({c["outer"][0]["id"] for c in chosen}, {50, 51})

    def test_cold_notes_do_not_call_layers_breathable(self):
        svc = service(self.wardrobe(), WEDDING_EVENT)
        cold = weather(8, 0, 6, 10)
        pool = svc.build_pool(cold)
        notes = svc.get_notes(pool[:1], cold, False)
        reasoning = notes[0]["reasoning"].lower()
        self.assertIn("outer layer", reasoning)
        self.assertNotIn("breathable", reasoning)
        facts = " ".join(svc.facts(pool[0], cold)["facts"]).lower()
        self.assertNotIn("breathable", facts)
        self.assertIn("outer layer", facts)


class MissingWeatherTests(unittest.TestCase):
    def test_missing_weather_is_labelled_as_assumption(self):
        ev = effective_event(WEDDING_EVENT)
        ctx = weather_context(None, ev)
        self.assertTrue(ctx["assumed"])
        self.assertFalse(ctx["provided"])
        self.assertEqual(ctx["feels"], 25)
        self.assertEqual(ctx["rain_pct"], 0)

        wardrobe = [
            item(1, "top", type="blouse", formality=3),
            item(2, "bottom", type="trousers", formality=3, rise="high", length="ankle"),
            item(3, "shoes", type="flats", formality=3, water_resistant=True, closed=True),
        ]
        svc = service(wardrobe, WEDDING_EVENT)
        pool = svc.build_pool(None)
        self.assertTrue(pool)
        notes = svc.get_notes(pool[:1], None, False)
        reasoning = notes[0]["reasoning"].lower()
        self.assertIn("not weather-informed", reasoning)
        self.assertIn("assumed", reasoning)
        facts = " ".join(svc.facts(pool[0], None)["facts"]).lower()
        self.assertIn("weather not provided", facts)


class DiagnosticsAndPolicyTests(unittest.TestCase):
    def test_empty_pool_mentions_too_casual_garments(self):
        wardrobe = [
            item(1, "top", type="t-shirt", formality=1),
            item(2, "bottom", type="shorts", formality=1),
            item(3, "shoes", type="flats", formality=3, water_resistant=True, closed=True),
        ]
        svc = service(wardrobe, WEDDING_EVENT)
        msg = svc.diagnose_empty_pool(weather(24, 0))
        self.assertIn("too casual", msg)
        self.assertIn("top", msg)
        self.assertIn("bottom", msg)

    def test_empty_pool_mentions_combo_formality_average(self):
        wardrobe = [
            item(1, "top", type="shirt", formality=2),
            item(2, "bottom", type="trousers", formality=2),
            item(3, "shoes", type="flats", formality=3, water_resistant=True, closed=True),
        ]
        svc = service(wardrobe, WEDDING_EVENT)
        self.assertEqual(svc.build_pool(weather(24, 0)), [])
        msg = svc.diagnose_empty_pool(weather(24, 0))
        self.assertIn("formality average", msg)

    def test_validation_scope_is_explicit(self):
        self.assertIn("structure", VALIDATION_SCOPE)
        self.assertIn("rain-safe", VALIDATION_SCOPE)

    def test_preference_word_dress_does_not_match_dress_trousers(self):
        self.assertFalse(prefers_item({"category": "bottom", "type": "dress trousers"}, "dress"))
        self.assertFalse(prefers_item({"category": "top", "type": "dress shirt"}, "dress"))
        self.assertTrue(prefers_item({"category": "dress", "type": "romper"}, "dress"))
        self.assertTrue(prefers_item({"category": "dress", "type": "slip dress"}, "dress"))
        self.assertTrue(prefers_item({"category": "bottom", "type": "midi skirt"}, "skirt"))
        self.assertFalse(prefers_item({"category": "bottom", "type": "trousers"}, "skirt"))

        shoes = item(3, "shoes")
        ev = effective_event(dict(WEDDING_EVENT, prefer_categories=["dress"]))
        dress_core = [item(1, "dress", type="slip dress", color="pink"), shoes]
        trousers_core = [item(2, "bottom", type="dress trousers"), item(1, "top"), shoes]
        self.assertAlmostEqual(prefer_bonus(dress_core, ev), 0.3)
        self.assertEqual(prefer_bonus(trousers_core, ev), 0.0)

    def test_white_family_policy_includes_cream_and_off_white(self):
        for item_color in ("white", "ivory", "cream", "off-white"):
            self.assertTrue(color_matches(item_color, "white"), item_color)
            self.assertTrue(color_matches(item_color, "ivory"), item_color)
        self.assertFalse(color_matches("beige", "white"))
        self.assertFalse(color_matches("light blue", "white"))
        self.assertFalse(color_matches("cream", "black"))

    def test_hard_white_ivory_restriction_excludes_white_and_cream_items(self):
        wardrobe = [
            item(1, "top", type="blouse", color="white", formality=3),
            item(2, "top", type="blouse", color="cream", formality=3),
            item(3, "top", type="shirt", color="beige", formality=3),
            item(4, "bottom", type="trousers", color="navy", formality=3),
            item(5, "shoes", type="flats", color="black", formality=3,
                 water_resistant=True, closed=True),
        ]
        ev = dict(WEDDING_EVENT, avoid_colors=["white", "ivory"], avoid_colors_mode="hard")
        svc = service(wardrobe, ev)
        top_ids = {c["core"][0]["id"] for c in svc.valid_candidates(weather(24, 0))}
        self.assertEqual(top_ids, {3})


if __name__ == "__main__":
    unittest.main()
