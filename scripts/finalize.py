#!/usr/bin/env python3
"""Thin launcher for the legacy finalize helper."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from wardrobe.cli.finalize import main  # noqa: F401

if __name__ == "__main__":
    main()
