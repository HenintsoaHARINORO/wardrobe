"""JSON-file wardrobe repository adapter."""

import json
from pathlib import Path

from .paths import WARDROBE_FILE


class JsonWardrobeRepository:
    def __init__(self, path: Path = WARDROBE_FILE):
        self.path = Path(path)

    def load(self) -> list[dict]:
        if not self.path.exists():
            raise FileNotFoundError(
                f"{self.path} not found. Run: python tag_catalog.py"
            )
        return json.loads(self.path.read_text(encoding="utf-8"))
