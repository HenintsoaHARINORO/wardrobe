import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from src.wardrobe.adapters.catalog_tagger import COLUMNS, normalize
from src.wardrobe.adapters.mlx import parse_json
from src.wardrobe.adapters.storage import JsonAestheticCache, JsonlRunLog, JsonWeatherCache
from src.wardrobe.adapters.wardrobe_repository import JsonWardrobeRepository
from src.wardrobe.adapters.weather import get_weather
from src.wardrobe.cli.recommend import load_weather


class RepositoryAndStorageTests(unittest.TestCase):
    def test_json_wardrobe_repository_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "wardrobe.json"
            p.write_text(json.dumps([{"id": 1, "type": "shirt"}]))
            self.assertEqual(JsonWardrobeRepository(p).load()[0]["type"], "shirt")

    def test_missing_wardrobe_has_helpful_error(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(FileNotFoundError, "tag_catalog"):
                JsonWardrobeRepository(Path(d) / "missing.json").load()

    def test_aesthetic_cache_persists(self):
        with tempfile.TemporaryDirectory() as d:
            cache = JsonAestheticCache(Path(d) / "cache.json")
            cache.set("key", {"score": 4, "reason": "ok"})
            self.assertEqual(cache.get("key")["score"], 4)
            self.assertIsNone(cache.get("other"))

    def test_run_log_append_and_read(self):
        with tempfile.TemporaryDirectory() as d:
            log = JsonlRunLog(Path(d) / "runs.jsonl")
            log.append({"type": "run", "score": 1})
            log.append({"type": "compare", "winner": "rules"})
            self.assertEqual(len(log.read_entries()), 2)
            self.assertEqual(log.read_entries()[1]["winner"], "rules")

    def test_weather_cache_forecast(self):
        with tempfile.TemporaryDirectory() as d:
            cache = JsonWeatherCache(Path(d) / "weather.json")
            cache.save_forecast("city|date", {"feels_like_c_max": 30})
            hit = cache.load()["city|date"]
            self.assertEqual(hit["weather"]["feels_like_c_max"], 30)
            self.assertIn("saved", hit)


class ParseAndNormalizeTests(unittest.TestCase):
    def test_parse_json_variants(self):
        self.assertEqual(parse_json('{"a": 1}'), {"a": 1})
        self.assertEqual(parse_json('```json\n{"a": 2}\n```'), {"a": 2})
        self.assertEqual(parse_json('text before {"a": 3} after'), {"a": 3})

    def test_normalize_shoe_water_resistance(self):
        shoe = normalize({
            "category": "shoes", "type": "sneakers", "color": "white",
            "fabric": "canvas", "formality": 2, "season": "all",
            "closed": "true", "water_resistant": "yes", "rise": "high",
        }, 30)
        self.assertEqual(shoe["id"], 30)
        self.assertTrue(shoe["closed"])
        self.assertTrue(shoe["water_resistant"])
        self.assertNotIn("rise", shoe)
        self.assertNotIn("sleeve_length", shoe)
        self.assertFalse(normalize({"category": "shoes", "water_resistant": "no"}, 1)["water_resistant"])

    def test_normalize_keeps_dress_fields_and_drops_rise(self):
        dress = normalize({
            "category": "dress", "type": "slip dress", "color": "pink",
            "sleeve_length": "sleeveless", "neckline": "v-neck",
            "rise": "high", "formality": 9,
        }, 43)
        self.assertEqual(dress["category"], "dress")
        self.assertEqual(dress["sleeve_length"], "sleeveless")
        self.assertEqual(dress["neckline"], "v-neck")
        self.assertNotIn("rise", dress)
        self.assertEqual(dress["formality"], 5)

    def test_normalize_empty_returns_none(self):
        self.assertIsNone(normalize(None, 1))

    def test_columns_include_dress_and_water_resistance(self):
        self.assertIn("water_resistant", COLUMNS)
        self.assertIn("category", COLUMNS)


class FakeProvider:
    def __init__(self, fail=False):
        self.fail = fail
        self.calls = 0

    def forecast(self, city, date, start_hour, hours):
        self.calls += 1
        if self.fail:
            raise RuntimeError("offline")
        return {"temp_c_range": [20, 25], "feels_like_c_max": 24,
                "rain_probability_pct_max": 10, "humidity_pct_avg": 50,
                "wind_kmh_max": 5}


class WeatherLoadingTests(unittest.TestCase):
    def setUp(self):
        self.event = {"city": "Port Louis", "date": "2026-12-26", "start_hour": 17, "duration_hours": 5}

    def test_manual_weather_override(self):
        with tempfile.TemporaryDirectory() as d:
            w = load_weather(["--feels", "35", "--rain", "65"], self.event,
                             FakeProvider(), JsonWeatherCache(Path(d) / "w.json"))
            self.assertEqual(w["feels_like_c_max"], 35)
            self.assertEqual(w["rain_probability_pct_max"], 65)

    def test_no_weather_returns_none(self):
        with tempfile.TemporaryDirectory() as d:
            w = load_weather(["--no-weather"], self.event,
                             FakeProvider(), JsonWeatherCache(Path(d) / "w.json"))
            self.assertIsNone(w)

    def test_provider_success_caches(self):
        with tempfile.TemporaryDirectory() as d:
            provider = FakeProvider()
            cache = JsonWeatherCache(Path(d) / "w.json")
            w = load_weather([], self.event, provider, cache)
            self.assertEqual(w["feels_like_c_max"], 24)
            self.assertEqual(provider.calls, 1)
            self.assertIn("Port Louis|2026-12-26|17|5", cache.load())

    def test_provider_failure_uses_saved_forecast(self):
        with tempfile.TemporaryDirectory() as d:
            cache = JsonWeatherCache(Path(d) / "w.json")
            cache.save_forecast("Port Louis|2026-12-26|17|5",
                                {"temp_c_range": [22, 27], "feels_like_c_max": 28,
                                 "rain_probability_pct_max": 40, "humidity_pct_avg": 60,
                                 "wind_kmh_max": 8})
            with mock.patch.dict("os.environ", {"FAST_TEST": "1"}):
                w = load_weather([], self.event, FakeProvider(fail=True), cache)
            self.assertEqual(w["feels_like_c_max"], 28)

    def test_get_weather_geocoding_filters_to_mauritius(self):
        urls = []

        def fake_get_json(url):
            urls.append(url)
            if "geocoding-api" in url:
                return {"results": [{"latitude": -20.16, "longitude": 57.50}]}
            return {
                "hourly": {
                    "time": ["2026-12-24T10:00", "2026-12-24T11:00"],
                    "temperature_2m": [32.0, 33.0],
                    "apparent_temperature": [38.0, 39.0],
                    "precipitation_probability": [60, 63],
                    "relative_humidity_2m": [55, 57],
                    "wind_speed_10m": [18.0, 20.0],
                    "precipitation": [1.2, 0.8],
                }
            }

        with mock.patch("src.wardrobe.adapters.weather.get_json", side_effect=fake_get_json):
            w = get_weather("Port Louis", "2026-12-24", 10, 2)
        self.assertIn("countryCode=MU", urls[0])
        self.assertEqual(w["feels_like_c_max"], 39)
        self.assertEqual(w["rain_probability_pct_max"], 63)
        self.assertEqual(w["precipitation_mm_total"], 2.0)


if __name__ == "__main__":
    unittest.main()
