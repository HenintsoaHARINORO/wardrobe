"""Central project paths. Data lives locally under the ignored data/ folder."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = ROOT / "data"

CLOTHES_DIR = DATA_DIR / "clothes"
CUTOUT_DIR = CLOTHES_DIR / "cutouts"
FINAL_DIR = DATA_DIR / "final"
CLEANED_V3_DIR = DATA_DIR / "cleaned_v3"

WARDROBE_FILE = DATA_DIR / "wardrobe.json"
AESTHETIC_CACHE_FILE = DATA_DIR / "aesthetic_cache.json"
RUN_LOG_FILE = DATA_DIR / "runs.jsonl"
WEATHER_CACHE_FILE = DATA_DIR / "weather_cache.json"
