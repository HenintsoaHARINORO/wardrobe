"""Legacy one-off finalize helper, kept as a script adapter."""

import shutil

from PIL import Image

from .paths import CLEANED_V3_DIR, FINAL_DIR


def main():
    shutil.copytree(CLEANED_V3_DIR, FINAL_DIR, dirs_exist_ok=True)

    # collar or waistband on the left: turn clockwise
    clockwise = [2, 4, 10, 14, 15, 18, 22]
    # on the right: turn counterclockwise
    counter = [1, 13, 21, 26]

    for numbers, turn in [(clockwise, Image.Transpose.ROTATE_270),
                          (counter, Image.Transpose.ROTATE_90)]:
        for n in numbers:
            path = FINAL_DIR / f"item_{n:03d}.jpg"
            with Image.open(path) as img:
                rotated = img.transpose(turn)
            rotated.save(path, quality=95)
