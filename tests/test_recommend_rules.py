import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wardrobe.application.recommend import RecommendationService
from wardrobe.domain.colours import belt_matches
from wardrobe.domain.models import hero_garment
from wardrobe.domain.occasion import effective_event, is_beach_event
from wardrobe.domain.rules import item_reason, rule_score, score_outfit
from wardrobe.domain.selection import pick_accessories, pick_outfits


class FakeLLM:
    model = "fake-model"

    def post(self, path, payload):
        return {"choices": [{"message": {"content": "{}"}}]}

    def parse_json(self, text):
        import json
        return json.loads(text)


class FakeCache:
    def get(self, key):
        return None

    def set(self, key, value):
        pass


class FakeLog:
    def append(self, entry):
        pass

    def read_entries(self):
        return []


def service(wardrobe, event=None, profile=None):
    event = event or {"type": "wedding", "dress_code": "semi-formal", "min_formality": 3,
                      "indoor_outdoor": "outdoor", "start_hour": 17, "duration_hours": 4}
    profile = profile or {"height_cm": 170, "likes": [], "dislikes": []}
    return RecommendationService(wardrobe, profile, event, FakeLLM(), FakeCache(), FakeLog())


def item(id, category, **kw):
    base = {"id": id, "category": category, "type": f"{category}-{id}", "color": "beige",
            "fabric": "cotton", "formality": 3, "season": "all"}
    base.update(kw)
    return base


class SelectionTests(unittest.TestCase):
    def test_repeated_top_prevented_when_alternatives(self):
        tops = [item(1, "top"), item(2, "top"), item(3, "top")]
        bottoms = [item(10, "bottom")]
        shoes = [item(20, "shoes", water_resistant=True, closed=True)]
        ranked = []
        for i, t in enumerate(tops):
            ranked.append({"core": [t, bottoms[0], shoes[0]], "score": 3.0 - i * 0.1, "acc": []})
        # Add alternates sharing tops
        ranked.append({"core": [tops[0], item(11, "bottom"), shoes[0]], "score": 2.9, "acc": []})
        chosen = pick_outfits(ranked, 3)
        self.assertEqual(len(chosen), 3)
        heroes = [hero_garment(c["core"])["id"] for c in chosen]
        self.assertEqual(len(set(heroes)), 3)

    def test_only_one_top_still_returns_three(self):
        top = item(1, "top")
        bottoms = [item(10 + i, "bottom") for i in range(3)]
        shoes = [item(20, "shoes", water_resistant=True, closed=True)]
        ranked = [{"core": [top, b, shoes[0]], "score": 3.0 - i * 0.2, "acc": []}
                  for i, b in enumerate(bottoms)]
        chosen = pick_outfits(ranked, 3)
        self.assertEqual(len(chosen), 3)
        self.assertTrue(all(hero_garment(c["core"])["id"] == 1 for c in chosen))

    def test_shoe_variety_penalised(self):
        top = item(1, "top")
        bottoms = [item(10, "bottom"), item(11, "bottom"), item(12, "bottom")]
        shoes = [item(20, "shoes", water_resistant=True, closed=True),
                 item(21, "shoes", water_resistant=True, closed=True)]
        ranked = [
            {"core": [top, bottoms[0], shoes[0]], "score": 3.0, "acc": []},
            {"core": [top, bottoms[1], shoes[0]], "score": 2.9, "acc": []},
            {"core": [top, bottoms[2], shoes[1]], "score": 2.5, "acc": []},
        ]
        chosen = pick_outfits(ranked, 2)
        # Second pick should prefer the alternative shoe over reusing shoes[0].
        self.assertEqual([c["core"][-1]["id"] for c in chosen], [20, 21])

    def test_single_shoe_still_returns_three(self):
        top = item(1, "top")
        bottoms = [item(10 + i, "bottom") for i in range(3)]
        shoe = item(20, "shoes", water_resistant=True, closed=True)
        ranked = [{"core": [top, b, shoe], "score": 3.0 - i * 0.1, "acc": []}
                  for i, b in enumerate(bottoms)]
        self.assertEqual(len(pick_outfits(ranked, 3)), 3)


class BeltTests(unittest.TestCase):
    def test_beige_shoe_accepts_warm_neutrals(self):
        for belt in ("beige", "tan", "brown", "cognac", "camel"):
            self.assertTrue(belt_matches(belt, "beige"), belt)

    def test_black_shoe_rules(self):
        self.assertTrue(belt_matches("black", "black"))
        self.assertTrue(belt_matches("charcoal", "black"))
        self.assertFalse(belt_matches("black", "beige"))

    def test_multicolour_shoe_token_matching(self):
        self.assertTrue(belt_matches("black", "beige and maroon"))
        self.assertTrue(belt_matches("beige", "beige and maroon"))
        self.assertFalse(belt_matches("black", "yellow and teal"))

    def test_unknown_shoe_colour_exact_match_only(self):
        self.assertTrue(belt_matches("teal", "teal"))
        self.assertFalse(belt_matches("brown", "teal"))


class AccessoryTests(unittest.TestCase):
    def test_accessory_rotation(self):
        shoes = item(20, "shoes", color="beige", water_resistant=True, closed=True)
        wardrobe = [
            item(30, "accessory", type="gold hoop earrings", color="gold", formality=3),
            item(31, "accessory", type="pearl earrings", color="white", formality=3),
        ]
        ev = effective_event({"dress_code": "semi-formal", "min_formality": 3, "start_hour": 17})
        a0 = pick_accessories(shoes, ev, None, False, wardrobe, variant=0)
        a1 = pick_accessories(shoes, ev, None, False, wardrobe, variant=1)
        # The earring kind is index 1 in the accessory order, so variants rotate 31 -> 30 -> 31.
        self.assertEqual([x["id"] for x in a0], [31])
        self.assertEqual([x["id"] for x in a1], [30])

    def test_single_accessory_reused(self):
        shoes = item(20, "shoes", color="beige", water_resistant=True, closed=True)
        wardrobe = [item(30, "accessory", type="gold hoop earrings", color="gold", formality=3)]
        ev = effective_event({"dress_code": "semi-formal", "min_formality": 3, "start_hour": 17})
        ids = {pick_accessories(shoes, ev, None, False, wardrobe, variant=v)[0]["id"]
               for v in (0, 1, 2)}
        self.assertEqual(ids, {30})


class OccasionTests(unittest.TestCase):
    def test_dress_code_min_formality(self):
        self.assertEqual(effective_event({"dress_code": "casual wedding"})["min_formality"], 2)
        self.assertEqual(effective_event({"dress_code": "semi-formal"})["min_formality"], 3)
        self.assertEqual(effective_event({"dress_code": "formal"})["min_formality"], 4)
        self.assertEqual(effective_event({"dress_code": "black tie"})["min_formality"], 5)
        # explicit override wins
        self.assertEqual(effective_event({"dress_code": "formal", "min_formality": 3})["min_formality"], 3)

    def test_avoid_colors_modes(self):
        garment = item(1, "top", color="white")
        hard = effective_event({"dress_code": "formal", "avoid_colors": ["white", "ivory"],
                                "avoid_colors_mode": "hard"})
        soft = effective_event({"dress_code": "formal", "avoid_colors": ["white", "ivory"],
                                "avoid_colors_mode": "soft"})
        off = effective_event({"dress_code": "formal", "avoid_colors": []})
        core = [garment, item(2, "bottom"), item(3, "shoes", water_resistant=True, closed=True)]
        self.assertIn("avoided colour", item_reason(garment, False, False, [], ev=hard))
        self.assertIsNone(item_reason(garment, False, False, [], ev=soft))
        soft_score = rule_score(core, soft, False, {"height_cm": 170, "likes": []})
        off_score = rule_score(core, off, False, {"height_cm": 170, "likes": []})
        self.assertAlmostEqual(off_score - soft_score, 0.8)

    def test_black_tie_empty_shoes_diagnostic(self):
        wardrobe = [
            item(1, "top", formality=5, color="navy"),
            item(2, "bottom", formality=5, color="navy"),
            item(3, "shoes", formality=2, water_resistant=True, closed=True),
        ]
        svc = service(wardrobe, event={"type": "wedding", "dress_code": "black tie",
                                       "indoor_outdoor": "indoor", "start_hour": 18,
                                       "duration_hours": 5})
        self.assertEqual(svc.build_pool(None), [])
        msg = svc.diagnose_empty_pool(None)
        self.assertIn("shoes", msg.lower())


class WardrobeCoverageTests(unittest.TestCase):
    def test_dress_outfit_and_skirt_bottom(self):
        dress = item(1, "dress", type="slip dress", length="midi", formality=3)
        skirt = item(2, "bottom", type="skirt", length="midi", formality=3)
        top = item(3, "top", formality=3)
        shoes = item(4, "shoes", formality=4, water_resistant=True, closed=True)
        svc = service([dress, skirt, top, shoes])
        pool = svc.build_pool({"feels_like_c_max": 22, "temp_c_range": [18, 24],
                               "rain_probability_pct_max": 0})
        cores = [tuple(i["id"] for i in c["core"]) for c in pool]
        self.assertIn((1, 4), cores)       # dress + shoes
        self.assertIn((3, 2, 4), cores)    # top + skirt + shoes

    def test_no_suitable_items_message(self):
        wardrobe = [item(1, "top", formality=1), item(2, "bottom", formality=1),
                    item(3, "shoes", formality=1, water_resistant=False, closed=False)]
        svc = service(wardrobe)
        weather = {"feels_like_c_max": 30, "temp_c_range": [28, 32], "rain_probability_pct_max": 80}
        self.assertEqual(svc.build_pool(weather), [])
        msg = svc.diagnose_empty_pool(weather)
        self.assertTrue(msg)


class WeatherTests(unittest.TestCase):
    def test_heavy_water_resistant_shoe_rejected_in_heat(self):
        shoe = item(1, "shoes", fabric="wool", water_resistant=True, closed=True)
        reason = item_reason(shoe, hot=True, cold=False, dislikes=[], rainy=False)
        self.assertIn("heavy", reason)

    def test_no_water_resistant_shoes_reports_rain(self):
        wardrobe = [
            item(1, "top", formality=3),
            item(2, "bottom", formality=3),
            item(3, "shoes", formality=4, water_resistant=False, closed=False),
        ]
        svc = service(wardrobe)
        weather = {"feels_like_c_max": 36, "temp_c_range": [28, 32], "rain_probability_pct_max": 74}
        self.assertEqual(svc.build_pool(weather), [])
        msg = svc.diagnose_empty_pool(weather)
        self.assertIn("water-resistant", msg)

    def test_hot_rainy_requires_both_conditions(self):
        top = item(1, "top", formality=3)
        bottom = item(2, "bottom", formality=3)
        heavy = item(3, "shoes", formality=4, fabric="wool", water_resistant=True, closed=True)
        good = item(4, "shoes", formality=4, fabric="leather", water_resistant=True, closed=True)
        svc = service([top, bottom, heavy, good])
        weather = {"feels_like_c_max": 36, "temp_c_range": [28, 32], "rain_probability_pct_max": 74}
        pool = svc.build_pool(weather)
        self.assertTrue(pool)
        shoe_ids = {c["core"][-1]["id"] for c in pool}
        self.assertEqual(shoe_ids, {4})

    def test_beach_allows_sandals_in_rain(self):
        sandals = item(3, "shoes", water_resistant=False, closed=False)
        svc = service([item(1, "top"), item(2, "bottom"), sandals],
                      event={"type": "beach outing", "dress_code": "casual",
                             "indoor_outdoor": "outdoor beach", "duration_hours": 4})
        weather = {"feels_like_c_max": 39, "rain_probability_pct_max": 63}
        self.assertTrue(svc.build_pool(weather))

    def test_beach_scoring_prefers_open_flat_shoes_short_hems_and_non_white(self):
        beach = {"type": "beach outing", "dress_code": "casual",
                 "indoor_outdoor": "outdoor beach", "duration_hours": 4}
        self.assertTrue(is_beach_event(beach))
        self.assertFalse(is_beach_event({"type": "office day", "indoor_outdoor": "indoor"}))
        weather = {"feels_like_c_max": 39, "rain_probability_pct_max": 63}
        top = item(1, "top", formality=2)
        short_skirt = item(2, "bottom", formality=2, length="short", color="maroon")
        white_ankle = item(4, "bottom", formality=2, length="ankle", color="white")
        sandals = item(28, "shoes", formality=2, closed=False, heel_height="flat",
                       fabric="synthetic", water_resistant=False)
        leather_closed = item(31, "shoes", formality=3, closed=True, heel_height="flat",
                              fabric="leather", water_resistant=False)
        s_beach, bd_beach = score_outfit([top, short_skirt, sandals], beach, weather, {})
        s_trousers, bd_trousers = score_outfit([top, white_ankle, leather_closed], beach, weather, {})
        self.assertGreater(bd_beach["beach footwear"], 0)
        self.assertGreater(bd_beach["beach footwear"], bd_trousers["beach footwear"])
        self.assertEqual(bd_beach["beach length"], 0.2)
        self.assertEqual(bd_trousers["beach length"], -0.2)
        self.assertEqual(bd_trousers["beach sand"], -0.15)
        self.assertAlmostEqual(bd_beach["rain exposure"], -round(0.3 * 0.63, 2))
        self.assertGreater(s_beach, s_trousers)


if __name__ == "__main__":
    unittest.main()
