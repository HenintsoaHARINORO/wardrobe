import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("scenario_report", ROOT / "scripts" / "scenario_report.py")
report = importlib.util.module_from_spec(spec)
spec.loader.exec_module(report)


def garment(id, category, type_, color="beige"):
    return {"id": id, "category": category, "type": type_, "color": color}


def outfit(core, rule=1.0, contributions=None, acc=None, outer=None):
    return {"core": core, "outer": outer or [], "acc": acc or [],
            "rule": rule, "score": rule, "contributions": contributions or {}}


def weather(feels, rain):
    return {"temp_c_range": [feels, feels], "feels_like_c_max": feels,
            "rain_probability_pct_max": rain, "humidity_pct_avg": 60, "wind_kmh_max": 10}


EVENT = {
    "type": "errand", "occasion": "errands", "dress_code": "casual",
    "indoor_outdoor": "indoor market, short outdoor walk", "start_hour": 9,
    "duration_hours": 2, "avoid_colors": [], "avoid_colors_mode": "soft",
    "prefer_categories": [], "accessories": "any",
}


def result(event=None, weather_data=None, chosen=None, valid_count=0, pool=None,
           problems=None, diagnostic="", notes=None):
    chosen = chosen or []
    return {
        "event": event or EVENT,
        "weather": weather_data if weather_data is not None else weather(24, 0),
        "valid_count": valid_count,
        "pool": pool if pool is not None else ([{}] if chosen else []),
        "chosen": chosen,
        "problems": problems or {},
        "notes": notes or {i: {"reasoning": ""} for i in range(len(chosen))},
        "diagnostic": diagnostic,
    }


TOP = garment(10, "top", "blouse")
BOTTOM = garment(11, "bottom", "trousers")
SHOES = garment(12, "shoes", "flats")
DRESS = garment(43, "dress", "slip dress", color="pink")


class ReportSummaryTests(unittest.TestCase):
    def build_results(self):
        results = [
            ({"slug": "grocery-hot-humid",
              "title": "Groceries · errands · hot & humid (short outdoor walk)"},
             result(chosen=[outfit([TOP, BOTTOM, SHOES], 3.4,
                                   {"heat comfort": 1.0, "movement": 0.5,
                                    "walking footwear": 0.35})], valid_count=100)),
            ({"slug": "grocery-rainy-commute",
              "title": "Groceries · errands · rainy commute"},
             result(weather_data=weather(26, 70),
                    chosen=[outfit([TOP, BOTTOM, SHOES], 2.8,
                                   {"rain exposure": -0.5})], valid_count=80)),
            ({"slug": "office-mild-dry", "title": "Office · smart casual · mild & dry"},
             result(chosen=[outfit([TOP, BOTTOM, SHOES], 1.5, {"heat comfort": 0.5})],
                    valid_count=50)),
            ({"slug": "office-rainy-commute",
              "title": "Office · smart casual · rainy commute"},
             result(weather_data=weather(22, 65),
                    chosen=[outfit([TOP, BOTTOM, SHOES], 1.2, {"rain exposure": -0.4})],
                    valid_count=40)),
            ({"slug": "brunch-hot-midday", "title": "Brunch · casual · hot midday"},
             result(chosen=[outfit([TOP, BOTTOM, SHOES], 2.1)], valid_count=30)),
            ({"slug": "dinner-date-evening",
              "title": "Dinner date · smart casual · evening"},
             result(chosen=[outfit([DRESS, SHOES], 2.5)], valid_count=20)),
            ({"slug": "beach-picnic-hot",
              "title": "Beach picnic · casual · hot & sunny"},
             result(chosen=[outfit([TOP, BOTTOM, SHOES], 2.2)], valid_count=25)),
            ({"slug": "errands-cold-dry", "title": "Errands · casual · cold & dry"},
             result(chosen=[outfit([TOP, BOTTOM, SHOES], 2.6,
                                   {"cold comfort": 0.96},
                                   outer=[garment(50, "outerwear", "blazer")])],
                    valid_count=60, notes={0: {"reasoning": "Cold note"}})),
            ({"slug": "job-interview-formal", "title": "Job interview · formal · indoor"},
             result(chosen=[], valid_count=0, pool=[],
                    diagnostic="All shoes are too casual for formal.")),
            ({"slug": "errands-unknown-weather",
              "title": "Errands · casual · weather unknown"},
             result(weather_data=None, chosen=[outfit([TOP, BOTTOM, SHOES], 2.0)],
                    valid_count=15)),
            ({"slug": "church-mass-sunday",
              "title": "Church mass · semi-formal · Sunday morning"},
             result(event=dict(EVENT, type="church mass", occasion="worship",
                               dress_code="semi-formal", accessories="minimal"),
                    chosen=[outfit([DRESS, SHOES], 2.4,
                                   acc=[garment(69, "accessory", "hoop earrings")])],
                    valid_count=12)),
        ]
        # The unknown-weather scenario explicitly carries no weather.
        results[9][1]["weather"] = None
        return results

    def test_findings_cover_weather_cold_errands_unknown_and_church(self):
        text = "\n".join(report.render_observations(self.build_results()))
        self.assertIn("**11 scenarios tested:** 10 scenarios returned recommendations "
                      "(10 outfit options total); 1 returned no outfit", text)
        self.assertIn("Validation scope:", text)
        self.assertIn("scenario 3 (Office · smart casual · mild & dry)", text)
        self.assertIn("scenario 4 (Office · smart casual · rainy commute)", text)
        self.assertIn("valid candidates change from 50 to 40", text)
        self.assertIn("filters non-water-resistant shoes", text)
        self.assertIn("scenario 9 (Job interview · formal · indoor) has 0 valid", text)
        self.assertIn("Errand context", text)
        self.assertIn("scenario 1", text)
        self.assertIn("accessories returned: 0", text)
        self.assertIn("movement", text)
        self.assertIn("Cold-weather scoring:** scenario 8 (Errands · casual · cold & dry) "
                      "includes an outer layer in 1 of 1 pick(s)", text)
        self.assertIn("reasoning notes mentioning breathable: 0", text)
        self.assertIn("Unknown weather:** scenario 10 (Errands · casual · weather unknown)", text)
        self.assertIn("not weather-informed", text)
        self.assertIn("Church mass:** scenario 11 (Church mass · semi-formal · Sunday morning)", text)
        self.assertIn("1 accessory item(s) total", text)
        self.assertIn("Variety:**", text)
        self.assertIn("distinct item(s) appear in chosen outfits", text)
        self.assertNotIn("wedding", text.lower())

    def test_summary_row_uses_valid_and_shortlist_counts_and_limited_validation(self):
        chosen = [outfit([TOP, BOTTOM, SHOES], 2.0, {"heat comfort": 1.0})]
        res = result(chosen=chosen, valid_count=3, pool=[1, 2])
        res["weather"] = None
        row = report.summary_row(3, {"title": "Test scenario"}, res, "../data/final")
        self.assertTrue(row.startswith("| 3 | Test scenario |"))
        self.assertIn("assumed mild/dry", row)
        self.assertIn("| 3 | 2 |", row)
        self.assertIn("limited checks passed", row)
        self.assertIn("heat comfort +1.00", row)
        self.assertNotIn("| OK |", row)

    def test_render_scenario_lists_contributions_outerwear_and_limited_validation(self):
        event = dict(EVENT, type="grocery shopping", occasion="errands",
                     dress_code="casual", accessories="none")
        chosen = outfit([TOP, BOTTOM, SHOES], 3.4, {"heat comfort": 1.0, "movement": 0.5},
                        outer=[garment(50, "outerwear", "blazer")])
        res = result(event=event, weather_data=weather(35, 27), chosen=[chosen],
                     valid_count=5, pool=[1, 2],
                     notes={0: {"name": "Test outfit", "reasoning": "Why text",
                                "missing_pieces": [], "flags": []}})
        lines = report.render_scenario(17, {"title": "Groceries"}, res)
        text = "\n".join(lines)
        self.assertIn("Candidate shortlist:** 2 of 5 valid", text)
        self.assertIn("Score contributions:** heat comfort +1.00, movement +0.50", text)
        self.assertIn("Limited validation:** limited checks passed", text)
        self.assertIn("**outerwear**", text)
        self.assertIn("Outfit item IDs:** `[10, 11, 12, 50]`", text)

    def test_unknown_weather_label_discloses_assumption(self):
        label = report.weather_label(None)
        self.assertIn("assumed mild/dry", label)
        self.assertIn("not weather-informed", label)

    def test_scenario_list_is_wedding_free_and_includes_church_mass(self):
        titles = [s["title"] for s in report.SCENARIOS]
        slugs = [s["slug"] for s in report.SCENARIOS]
        self.assertEqual(len(report.SCENARIOS), 21)
        self.assertIn("church-mass-sunday", slugs)
        self.assertIn("night-out-evening", slugs)
        self.assertIn("beach-rainy-hot", slugs)
        self.assertIn("office-cold-commute", slugs)
        self.assertIn("errands-cold-rainy", slugs)
        self.assertIn("gala-formal-evening", slugs)
        self.assertIn("travel-airport-long-day", slugs)
        self.assertTrue(all("wedding" not in t.lower() for t in titles))


if __name__ == "__main__":
    unittest.main()
