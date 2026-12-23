import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

from src.wardrobe.adapters import catalog_tagger


class TaggingTests(unittest.TestCase):
    def test_prompt_covers_dress_and_water_resistance(self):
        self.assertIn('"dress"', catalog_tagger.PROMPT)
        self.assertIn("water_resistant", catalog_tagger.PROMPT)
        self.assertIn("skirt", catalog_tagger.PROMPT)
        self.assertIn("jumpsuit", catalog_tagger.PROMPT)
        self.assertIn("combi trousers", catalog_tagger.PROMPT)
        self.assertIn("water_resistant", catalog_tagger.COLUMNS)

    def test_normalize_jumpsuit_and_combi_are_one_piece_dresses(self):
        for type_name in ("jumpsuit", "combi trousers"):
            item = catalog_tagger.normalize({
                "category": "bottom", "type": type_name, "color": "green",
                "pattern": "floral", "fabric": "viscose", "formality": 2,
                "season": "summer", "fit": "relaxed", "length": "ankle",
                "rise": "high",
            }, 41)
            self.assertEqual(item["category"], "dress", type_name)
            self.assertEqual(item["type"], type_name)
            self.assertNotIn("rise", item)

    def test_tag_calls_model_and_parses_json(self):
        with tempfile.TemporaryDirectory() as d:
            img_path = Path(d) / "item.jpg"
            Image.new("RGB", (64, 64), "white").save(img_path)
            fake = {"choices": [{"message": {"content": json.dumps({
                "category": "dress", "type": "slip dress", "color": "pink",
                "fabric": "silk", "formality": 3, "season": "all",
                "sleeve_length": "sleeveless", "neckline": "v-neck",
            })}}]}
            with mock.patch.object(catalog_tagger, "post", return_value=fake) as post:
                raw = catalog_tagger.tag(img_path)
            self.assertEqual(raw["category"], "dress")
            payload = post.call_args.args[1]
            self.assertEqual(payload["temperature"], 0.0)
            self.assertIn("water_resistant", payload["messages"][0]["content"][0]["text"])
            self.assertTrue(payload["messages"][0]["content"][1]["image_url"]["url"].startswith("data:image/jpeg;base64,"))

    def test_tag_retries_invalid_json_and_returns_none(self):
        with tempfile.TemporaryDirectory() as d:
            img_path = Path(d) / "item.jpg"
            Image.new("RGB", (32, 32), "white").save(img_path)
            fake = {"choices": [{"message": {"content": "not json"}}]}
            with mock.patch.object(catalog_tagger, "post", return_value=fake) as post:
                raw = catalog_tagger.tag(img_path)
            self.assertIsNone(raw)
            self.assertEqual(post.call_count, 3)

    def test_write_outputs_merges_cache_and_overrides(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            final = root / "final"
            final.mkdir()
            (final / "item_001.jpg").write_bytes(b"x")
            (final / "item_002.jpg").write_bytes(b"x")

            with (final / "catalog.csv").open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["file", "original", "sharpness", "notes", "type", "color", "owner"])
                w.writerow(["item_001.jpg", "orig1.jpg", "100", "", "", "", ""])
                w.writerow(["item_002.jpg", "orig2.jpg", "120", "blur", "", "", ""])

            (final / "tags.json").write_text(json.dumps({
                "item_001.jpg": {
                    "category": "top", "type": "blouse", "color": "white",
                    "pattern": "solid", "fabric": "cotton", "formality": "3",
                    "season": "all", "fit": "regular", "length": "hip",
                    "sleeve_length": "long", "neckline": "crew", "rise": "high",
                },
            }))
            (final / "tag_overrides.json").write_text(json.dumps({
                "item_001.jpg": {"color": "cream"},
            }))
            wardrobe_path = root / "wardrobe.json"

            with mock.patch.object(catalog_tagger, "FINAL", final), \
                 mock.patch.object(catalog_tagger, "CATALOG", final / "catalog.csv"), \
                 mock.patch.object(catalog_tagger, "RAW", final / "tags.json"), \
                 mock.patch.object(catalog_tagger, "OVERRIDES", final / "tag_overrides.json"), \
                 mock.patch.object(catalog_tagger, "WARDROBE", wardrobe_path):
                catalog_tagger.write_outputs()

            rows = list(csv.DictReader((final / "catalog.csv").open()))
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["id"], "1")
            self.assertEqual(rows[0]["category"], "top")
            self.assertEqual(rows[0]["color"], "cream")
            self.assertEqual(rows[0]["formality"], "3")
            self.assertIn("water_resistant", rows[0])

            wardrobe = json.loads(wardrobe_path.read_text())
            self.assertEqual(len(wardrobe), 1)
            item = wardrobe[0]
            self.assertEqual(item["id"], 1)
            self.assertEqual(item["color"], "cream")
            self.assertNotIn("rise", item)
            self.assertEqual(item["neckline"], "crew")


if __name__ == "__main__":
    unittest.main()
