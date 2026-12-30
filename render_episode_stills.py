"""Cut a different 16:9 still from each series plate, one per episode.

When the raw plate is gone, the committed fallback stills are copied.
The series poster stays the cover.
"""

import os
import shutil

from PIL import Image, ImageOps

import demo_posters
from render_demo_posters import plate_path

ROOT = os.path.dirname(os.path.abspath(__file__))
FALLBACK = os.path.join(ROOT, "demo_plates", "fallback", "episodes")
OUT = os.path.join(ROOT, "demo_art", "episodes")
WIDTH = 960
HEIGHT = 540

WINDOWS = (
    (0.50, 0.12, 1.00),
    (0.82, 0.18, 1.70),
    (0.78, 0.58, 1.55),
    (0.22, 0.72, 1.45),
    (0.50, 0.92, 1.35),
    (0.42, 0.40, 1.15),
    (0.88, 0.42, 1.80),
    (0.14, 0.48, 1.60),
    (0.62, 0.88, 1.40),
    (0.50, 0.28, 1.05),
    (0.30, 0.16, 1.50),
    (0.70, 0.74, 1.25),
)

GRADES = (
    ((255, 255, 255), 0.00, False),
    ((150, 190, 230), 0.16, True),
    ((220, 160, 90), 0.14, False),
    ((80, 160, 150), 0.15, True),
    ((190, 140, 120), 0.13, False),
    ((120, 140, 190), 0.16, True),
    ((230, 180, 120), 0.12, False),
    ((90, 130, 180), 0.17, True),
    ((170, 120, 100), 0.14, False),
    ((100, 170, 160), 0.13, True),
    ((200, 170, 140), 0.12, False),
    ((110, 150, 200), 0.16, True),
)


def _still(image, cx, cy, zoom):
    crop_w = image.width / zoom
    crop_h = crop_w * HEIGHT / WIDTH
    if crop_h > image.height:
        crop_h = image.height / zoom
        crop_w = crop_h * WIDTH / HEIGHT
    left = cx * image.width - crop_w / 2
    top = cy * image.height - crop_h / 2
    left = max(0, min(left, image.width - crop_w))
    top = max(0, min(top, image.height - crop_h))
    frame = image.crop((int(left), int(top), int(left + crop_w), int(top + crop_h)))
    return frame.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


def _treat(frame, index):
    tint, amount, flip = GRADES[index]
    if flip:
        frame = ImageOps.mirror(frame)
    if amount <= 0:
        return frame
    wash = Image.new("RGB", frame.size, tint)
    return Image.blend(frame, wash, amount)


def render_all():
    os.makedirs(OUT, exist_ok=True)
    written = 0
    seen = set()
    for entries in demo_posters.SERIES.values():
        for entry in entries:
            slug = entry["slug"]
            if slug in seen:
                continue
            seen.add(slug)
            source = plate_path("series", slug)
            if os.path.isfile(source):
                image = Image.open(source).convert("RGB")
                for index, window in enumerate(WINDOWS):
                    season = 1 if index < 6 else 2
                    episode = (index % 6) + 1
                    frame = _treat(_still(image, *window), index)
                    path = os.path.join(OUT, f"{slug}_s{season:02d}e{episode:02d}.jpg")
                    frame.save(path, "JPEG", quality=86, optimize=True)
                    written += 1
                continue
            for season in (1, 2):
                for episode in range(1, 7):
                    name = f"{slug}_s{season:02d}e{episode:02d}.jpg"
                    fallback = os.path.join(FALLBACK, name)
                    if not os.path.isfile(fallback):
                        raise SystemExit(f"Missing episode fallback: {name}")
                    shutil.copyfile(fallback, os.path.join(OUT, name))
                    written += 1
    return written


def main():
    print(f"rendered {render_all()} episode stills")


if __name__ == "__main__":
    main()
