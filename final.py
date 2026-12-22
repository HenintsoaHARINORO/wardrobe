import shutil
from PIL import Image

shutil.copytree("cleaned_v3", "final")

# collar or waistband on the left: turn clockwise
clockwise = [2, 4, 10, 14, 15, 18, 22]
# on the right: turn counterclockwise
counter = [1, 13, 21, 26]

for numbers, turn in [(clockwise, Image.Transpose.ROTATE_270),
                      (counter, Image.Transpose.ROTATE_90)]:
    for n in numbers:
        path = f"final/item_{n:03d}.jpg"
        with Image.open(path) as img:
            rotated = img.transpose(turn)
        rotated.save(path, quality=95)