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
    "type": "wedding (guest)", "occasion": "wedding", "dress_code": "semi-formal",
    "indoor_outdoor": "outdoor ceremony, indoor reception", "start_hour": 17,
    "duration_hours": 5, "avoid_colors": [], "avoid_colors_mode": "soft",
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


def simple_outfit(id_offset=0, **kw):
    return outfit([garment(10 + id_offset, "top", "blouse"),
                   garment(11 + id_offset, "bottom", "trousers"),
                   garment(12 + id_offset, "shoes", "flats")], **kw)


class ReportSummaryTests(unittest.TestCase):
    def build_results(self):
        filler = lambda i: ({"slug": f"filler-{i}", "title": f"Filler {i}", "event": EVENT},
                            result(chosen=[simple_outfit(i * 10)], valid_count=1))
        entries = {}
        entries[1] = (
            {"slug": "wedding-semi-formal-hot-rainy",
             "title": "Wedding · semi-formal · hot & rainy (current default)"},
            result(weather_data=weather(34, 74),
                   chosen=[outfit([TOP, BOTTOM, SHOES], 1.6,
                                  {"heat comfort": 0.7})], valid_count=196, pool=[1]),
        )
        entries[2] = (
            {"slug": "wedding-semi-formal-hot-dry", "title": "Wedding · semi-formal · hot & dry"},
            result(weather_data=weather(35, 0), chosen=[outfit([DRESS, SHOES], 2.5)],
                   valid_count=10),
        )
        entries[7] = (
            {"slug": "wedding-formal-evening", "title": "Wedding · formal · evening"},
            result(chosen=[simple_outfit(70), simple_outfit(80)], valid_count=2),
        )
        entries[15] = (
            {"slug": "wedding-semi-formal-late-evening",
             "title": "Wedding · semi-formal · late evening dry"},
            result(weather_data=weather(33, 0), chosen=[outfit([DRESS, SHOES], 2.5)],
                   valid_count=10),
        )
        entries[16] = (
            {"slug": "wedding-formal-hot-rainy", "title": "Wedding · formal · hot & rainy"},
            result(weather_data=weather(34, 70), valid_count=0, pool=[],
                   diagnostic="No shoes pass formal rain rules."),
        )
        entries[17] = (
            {"slug": "grocery-errands-hot-humid",
             "title": "Groceries · errands · hot & humid (short outdoor walk)"},
            result(event=dict(EVENT, type="grocery shopping", occasion="errands",
                              dress_code="casual", accessories="none"),
                   weather_data=weather(35, 27),
                   chosen=[outfit([garment(48, "top", "blouse"), garment(8, "bottom", "joggers"),
                                   garment(31, "shoes", "mary jane flats")],
                                  3.4, {"heat comfort": 1.0, "movement": 0.5,
                                        "walking footwear": 0.35})],
                   valid_count=100),
        )
        results = []
        for idx in range(1, 18):
            if idx in entries:
                scenario, res = entries[idx]
                results.append((dict(scenario, event=res["event"]), res))
            else:
                scenario, res = filler(idx)
                results.append((dict(scenario, event=res["event"]), res))
        return results

    def test_findings_use_clear_counts_and_named_weather_controlled_time_comparison(self):
        text = "\n".join(report.render_observations(self.build_results()))
        self.assertIn("**17 scenarios tested:** 16 scenarios returned recommendations "
                      "(17 outfit options total); 1 returned no outfit", text)
        self.assertIn("Validation scope:", text)
        self.assertIn("scenario 15 (Wedding · semi-formal · late evening dry)", text)
        self.assertIn("scenario 2 (Wedding · semi-formal · hot & dry)", text)
        self.assertIn("matching picks", text)
        self.assertIn("scenario 1 (Wedding · semi-formal · hot & rainy (current default))", text)
        self.assertIn("picks differ", text)
        self.assertIn("scenario 7 (Wedding · formal · evening) has 2 valid", text)
        self.assertIn("scenario 16 (Wedding · formal · hot & rainy) has 0 valid", text)
        self.assertIn("Errand context", text)
        self.assertIn("scenario 17", text)
        self.assertIn("accessories returned: 0", text)
        self.assertIn("movement", text)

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


if __name__ == "__main__":
    unittest.main()
