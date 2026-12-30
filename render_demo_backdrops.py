"""Build 16:9 backdrops from raw plates, or from the restored poster.

Hero Blender backdrops stay untouched. Each generated title gets its own
1280x720 JPEG named after the poster slug.
"""

import os

from PIL import Image

import demo_posters
from render_demo_posters import fallback_path, plate_path

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "demo_art", "backdrops")
WIDTH = 1280
HEIGHT = 720


def _cover(image):
    scale = max(WIDTH / image.width, HEIGHT / image.height)
    resized = image.resize(
        (max(WIDTH, int(round(image.width * scale))), max(HEIGHT, int(round(image.height * scale)))),
        Image.Resampling.LANCZOS,
    )
    left = max(0, (resized.width - WIDTH) // 2)
    top = max(0, (resized.height - HEIGHT) // 2)
    return resized.crop((left, top, left + WIDTH, top + HEIGHT))


def _source_image(kind, slug):
    plate = plate_path(kind, slug)
    if os.path.isfile(plate):
        return Image.open(plate).convert("RGB")
    fallback = fallback_path(kind, slug)
    if os.path.isfile(fallback):
        return Image.open(fallback).convert("RGB")
    poster = os.path.join(ROOT, "demo_art", kind, f"{slug}.jpg")
    if os.path.isfile(poster):
        return Image.open(poster).convert("RGB")
    raise SystemExit(f"Missing backdrop source: {kind}/{slug}")


def render_all():
    os.makedirs(OUT, exist_ok=True)
    written = 0
    seen = set()
    for kind, pools in (("movies", demo_posters.MOVIES), ("series", demo_posters.SERIES)):
        for entries in pools.values():
            for entry in entries:
                slug = entry["slug"]
                if slug in seen:
                    continue
                seen.add(slug)
                image = _cover(_source_image(kind, slug))
                destination = os.path.join(OUT, f"{slug}.jpg")
                image.save(destination, "JPEG", quality=88, optimize=True)
                written += 1
    return written


def main():
    print(f"rendered {render_all()} backdrops")


if __name__ == "__main__":
    main()
