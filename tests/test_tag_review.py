import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("tag_review", ROOT / "scripts" / "tag_review.py")
tag_review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tag_review)


class TagReviewPageTests(unittest.TestCase):
    def test_render_has_tick_note_and_export_controls(self):
        html = tag_review.render([
            {"id": 1, "category": "top", "type": "blouse", "color": "white",
             "fabric": "cotton", "formality": 3},
        ], "../data/final")
        self.assertEqual(html.count('class="correct"'), 1)
        self.assertIn('class="note"', html)
        self.assertIn("Correct? ✓", html)
        self.assertIn("Copy review JSON", html)
        self.assertIn("Download JSON", html)
        self.assertIn("localStorage", html)


if __name__ == "__main__":
    unittest.main()
