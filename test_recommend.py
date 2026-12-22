"""Compatibility wrapper for the old test_recommend module.

The implementation now lives under src/wardrobe/. Existing commands still work.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from wardrobe.adapters.config import EVENT, PROFILE
from wardrobe.adapters.mlx import BASE, DEFAULT_MODEL, MLXClient, parse_json
from wardrobe.adapters.paths import WARDROBE_FILE
from wardrobe.adapters.wardrobe_repository import JsonWardrobeRepository
from wardrobe.adapters.weather import get_weather
from wardrobe.application.validation import SYSTEM, check_outfit as _check_outfit

MODEL = DEFAULT_MODEL
try:
    WARDROBE = JsonWardrobeRepository(WARDROBE_FILE).load()
except FileNotFoundError as e:
    sys.exit(str(e))

_client = MLXClient()


def post(path, payload):
    return _client.post(path, payload)


def ask(user_prompt, retries=1):
    return _client.ask(SYSTEM, user_prompt, max_tokens=1800, temperature=0.3, retries=retries)


def check_outfit(outfit, by_id, event, weather):
    return _check_outfit(outfit, by_id, event, weather, WARDROBE)


def main():
    from wardrobe.cli.ask_stylist import main as _main
    _main()


if __name__ == "__main__":
    main()
