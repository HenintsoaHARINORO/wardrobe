#!/usr/bin/env python3
"""Preprocess clothing photos.

Install:  pip install pillow pillow-heif "rembg[cpu]" numpy
Run:      python preprocess_clothes.py photos/ cleaned/
Options:  --size 1024  --keep-bg  --blur-threshold 30
"""
import argparse
import csv
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter, ImageOps

try:
    from pillow_heif import register_heif_opener
    register_heif_opener()  # iPhone HEIC support
except ImportError:
    pass

EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".heic", ".heif"}


def sharpness(img):
    """Variance of edge response; low values suggest blur."""
    gray = img.convert("L")
    gray.thumbnail((800, 800))
    edges = np.asarray(gray.filter(ImageFilter.FIND_EDGES), dtype=float)
    return edges[2:-2, 2:-2].var()


def dhash(img):
    """Small fingerprint for spotting near-identical shots."""
    a = np.asarray(img.convert("L").resize((9, 8)), dtype=int)
    return (a[:, 1:] > a[:, :-1]).flatten()


def process(img, size, session):
    if session:
        from rembg import remove
        # Large phone photos slow the model down without improving a 1024px result
        img = ImageOps.contain(img, (size, size), Image.LANCZOS)
        img = remove(img, session=session).convert("RGBA")
        # Ignore faint leftover pixels when cropping
        box = img.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox()
        if box is None:
            raise ValueError("no garment detected")
        img = img.crop(box)
    img = img.convert("RGBA")
    # Fit inside the square with a 5% margin, on white
    inner = int(size * 0.9)
    img = ImageOps.contain(img, (inner, inner), Image.LANCZOS)
    canvas = Image.new("RGBA", (size, size), "white")
    canvas.alpha_composite(img, ((size - img.width) // 2, (size - img.height) // 2))
    return canvas.convert("RGB")


def main(argv=None):
    p = argparse.ArgumentParser(description="Preprocess clothing photos")
    p.add_argument("input", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--size", type=int, default=1024)
    p.add_argument("--keep-bg", action="store_true", help="skip background removal")
    p.add_argument("--blur-threshold", type=float, default=30)
    args = p.parse_args(argv)

    if not args.input.is_dir():
        p.error(f"{args.input} is not a folder")
    args.output.mkdir(parents=True, exist_ok=True)

    session = None
    if not args.keep_bg:
        from rembg import new_session
        session = new_session("birefnet-general")  # downloads the model on first run

    seen, rows, count = [], [], 0
    files = sorted(f for f in args.input.iterdir() if f.suffix.lower() in EXTENSIONS)
    for path in files:
        try:
            with Image.open(path) as raw:
                img = ImageOps.exif_transpose(raw).convert("RGB")
            score = sharpness(img)
            h = dhash(img)
            notes = []
            if score < args.blur_threshold:
                notes.append("possibly blurry")
            match = next((n for n, other in seen if np.sum(h != other) <= 4), None)
            if match:
                notes.append(f"possible duplicate of {match}")
            seen.append((path.name, h))

            result = process(img, args.size, session)
            count += 1
            name = f"item_{count:03d}.jpg"
            result.save(args.output / name, quality=95)
            rows.append([name, path.name, round(score, 1), "; ".join(notes), "", "", ""])
        except Exception as e:
            rows.append(["", path.name, "", f"FAILED: {e}", "", "", ""])
        print(f"{path.name}: {rows[-1][3] or 'ok'}")

    with open(args.output / "catalog.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "original", "sharpness", "notes", "type", "color", "owner"])
        writer.writerows(rows)
    print(f"Done: {count} of {len(files)} images saved to {args.output}")


if __name__ == "__main__":
    main()
