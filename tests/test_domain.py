import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from wardrobe.domain.models import is_dress, make_name, outfit_key
from wardrobe.domain.rules import combo_reason, item_reason
from wardrobe.domain.selection import pick_diverse

EVENT = {"min_formality": 3}
DRESS = {
    "id": 43, "category": "dress", "type": "slip dress", "color": "pink",
    "fabric": "silk", "formality": 3, "season": "all", "length": "midi",
    "sleeve_length": "sleeveless",
}
SHOES = {
    "id": 29, "category": "shoes", "type": "slingback flats", "color": "black",
    "fabric": "leather", "formality": 4, "season": "all", "closed": False,
}


class DomainTests(unittest.TestCase):
    def test_dress_outfit_naming_and_key(self):
        outfit = {"core": [DRESS, SHOES]}
        self.assertTrue(is_dress(outfit["core"]))
        self.assertEqual(make_name(outfit), "Pink slip dress")
        self.assertEqual(outfit_key(outfit), (43, 29))

    def test_dress_combo_rules(self):
        core = [DRESS, SHOES]
        self.assertIsNone(combo_reason(core, EVENT, rainy=False))
        self.assertIn("open shoes", combo_reason(core, EVENT, rainy=True))

    def test_heavy_fabric_rejected_in_heat(self):
        coat = {"type": "jacket", "fabric": "wool", "season": "winter"}
        self.assertIn("heavy fabric", item_reason(coat, hot=True, cold=False, dislikes=[]))

    def test_pick_diverse_returns_best(self):
        ranked = [
            {"core": [{"id": 1}], "score": 3.0},
            {"core": [{"id": 2}], "score": 2.0},
        ]
        chosen = pick_diverse(ranked, n=2)
        self.assertEqual([outfit_key(c) for c in chosen], [(1,), (2,)])


if __name__ == "__main__":
    unittest.main()
