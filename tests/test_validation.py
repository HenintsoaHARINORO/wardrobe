import unittest

from src.wardrobe.application.validation import check_outfit


def item(id, category, **kw):
    base = {"id": id, "category": category, "type": f"{category}-{id}", "color": "navy",
            "fabric": "cotton", "formality": 3, "season": "all"}
    base.update(kw)
    return base


WARDROBE = [
    item(1, "top", type="shirt", formality=4),
    item(2, "bottom", type="trousers", formality=3),
    item(3, "shoes", type="loafers", formality=4, water_resistant=True, closed=True),
    item(4, "dress", type="slip dress", formality=3),
    item(5, "accessory", type="gold hoop earrings", formality=3),
    item(6, "shoes", type="sandals", formality=4, water_resistant=False, closed=False),
]
BY_ID = {i["id"]: i for i in WARDROBE}
EVENT = {"type": "wedding", "dress_code": "semi-formal", "min_formality": 3}
WET = {"rain_probability_pct_max": 80}


class ValidationTests(unittest.TestCase):
    def check(self, ids, reasoning="", weather=None, event=EVENT):
        return check_outfit({"item_ids": ids, "reasoning": reasoning}, BY_ID, event, weather, WARDROBE)

    def test_valid_separates_outfit(self):
        self.assertEqual(self.check([1, 2, 3, 5], "Navy shirt with trousers and loafers."), [])

    def test_valid_dress_outfit(self):
        self.assertEqual(self.check([4, 3, 5], "Slip dress with loafers."), [])

    def test_dress_with_top_or_bottom_is_rejected(self):
        problems = self.check([4, 1, 3], "Slip dress and shirt.")
        self.assertIn("dress outfit should not include a top or bottom", problems)

    def test_missing_shoes_and_wrong_counts(self):
        problems = self.check([1, 2], "")
        self.assertTrue(any("category 'shoes'" in p for p in problems))

    def test_hallucinated_ids(self):
        self.assertIn("hallucinated ids: [99]", self.check([1, 2, 3, 99], ""))

    def test_too_many_accessories(self):
        extra = [item(10 + i, "accessory", type="ring", formality=3) for i in range(4)]
        ward = WARDROBE + extra
        by_id = {i["id"]: i for i in ward}
        problems = check_outfit({"item_ids": [1, 2, 3, 10, 11, 12, 13], "reasoning": ""},
                                by_id, EVENT, None, ward)
        self.assertIn("more than 3 accessories", problems)

    def test_formality_dress_code(self):
        event = {k: v for k, v in EVENT.items() if k != "min_formality"}
        event["dress_code"] = "formal"
        problems = self.check([4, 3], "Slip dress with loafers.", event=event)
        self.assertTrue(any("too casual" in p for p in problems))

    def test_rain_rejects_non_water_resistant_shoes(self):
        problems = self.check([1, 2, 6], "Shirt and trousers.", weather=WET)
        self.assertTrue(any("water-resistant" in p for p in problems))

    def test_rain_allows_water_resistant_shoes(self):
        self.assertEqual(self.check([1, 2, 3], "Shirt and trousers.", weather=WET), [])

    def test_beach_rain_allows_non_water_resistant_shoes(self):
        beach = {"type": "beach outing", "dress_code": "casual", "indoor_outdoor": "outdoor beach"}
        self.assertEqual(self.check([1, 2, 6], "Shirt, trousers and sandals.", weather=WET, event=beach), [])

    def test_reasoning_straggler(self):
        problems = self.check([1, 2, 3], "Wear the shirt with trousers and slip dress.")
        self.assertTrue(any("slip dress" in p for p in problems) or
                        any("dress-4" in p for p in problems))

    def test_reasoning_ignores_hyphenated_superstring_and_duplicate_selected_types(self):
        ward = WARDROBE + [
            item(7, "top", type="t-shirt", formality=3),
            item(8, "bottom", type="trousers", formality=3, color="black"),
        ]
        by_id = {i["id"]: i for i in ward}
        problems = check_outfit(
            {"item_ids": [7, 2, 3], "reasoning": "Wear the t-shirt with trousers and loafers."},
            by_id, EVENT, None, ward,
        )
        self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
