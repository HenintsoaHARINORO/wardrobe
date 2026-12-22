"""File-backed caches and logs."""

import json
import time
from pathlib import Path

from .paths import AESTHETIC_CACHE_FILE, RUN_LOG_FILE, WEATHER_CACHE_FILE


class JsonAestheticCache:
    def __init__(self, path: Path = AESTHETIC_CACHE_FILE):
        self.path = Path(path)

    def _load(self):
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}

    def get(self, key):
        return self._load().get(key)

    def set(self, key, value):
        cache = self._load()
        cache[key] = value
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(cache, indent=1), encoding="utf-8")


class JsonlRunLog:
    def __init__(self, path: Path = RUN_LOG_FILE):
        self.path = Path(path)

    def append(self, entry):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")

    def read_entries(self):
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]


class JsonWeatherCache:
    def __init__(self, path: Path = WEATHER_CACHE_FILE):
        self.path = Path(path)

    def load(self):
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {}

    def save(self, cache):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(cache, indent=1), encoding="utf-8")

    def save_forecast(self, key, weather):
        cache = self.load()
        cache[key] = {"saved": time.strftime("%Y-%m-%d %H:%M"), "weather": weather}
        self.save(cache)
