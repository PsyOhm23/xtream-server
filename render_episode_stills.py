"""Cut a different 16:9 still from each series plate, one per episode.

The series poster stays the cover. Each frame is a different crop, then a
light color wash or a horizontal flip so neighboring rows do not match.
Plates live in build/poster-plates.
"""

import os

from PIL import Image, ImageOps

import demo_posters

ROOT = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(ROOT, "build", "poster-plates", "series")
OUT = os.path.join(ROOT, "demo_art", "episodes")
WIDTH = 960
HEIGHT = 540

# Center (x, y) and zoom. Zoom 1 is the widest 16:9 slice that fits the plate.
# The points sit in different corners so a portrait plate does not yield twelve faces.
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

# Tint and strength stay low. Odd frames are also mirrored.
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


def main():
    os.makedirs(OUT, exist_ok=True)
    written = 0
    seen = set()
    for entries in demo_posters.SERIES.values():
        for entry in entries:
            slug = entry["slug"]
            if slug in seen:
                continue
            seen.add(slug)
            plate_path = os.path.join(PLATES, f"{slug}.jpg")
            if not os.path.isfile(plate_path):
                raise SystemExit(f"Missing plate: {plate_path}")
            image = Image.open(plate_path).convert("RGB")
            for index, window in enumerate(WINDOWS):
                season = 1 if index < 6 else 2
                episode = (index % 6) + 1
                frame = _treat(_still(image, *window), index)
                path = os.path.join(OUT, f"{slug}_s{season:02d}e{episode:02d}.jpg")
                frame.save(path, "JPEG", quality=86, optimize=True)
                written += 1
    print(f"rendered {written} episode stills")


if __name__ == "__main__":
    main()
