"""Paint a title onto each poster plate and write the finished JPEG.

Plates live in build/poster-plates, which git ignores. The files under
demo_art/movies and demo_art/series are the only posters the app serves.
The layout changes from one title to the next: typeface, placement, and
color follow the picture instead of one shared bottom caption.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

import demo_posters

ROOT = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(ROOT, "build", "poster-plates")
WIDTH = 800
# TMDB posters are 2:3 (w500 is 500×750). A shorter frame gets cropped in that slot.
HEIGHT = 1200
DESIGN_HEIGHT = 1066

FONTS = {
    "din": ("/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf", 0),
    "didot": ("/System/Library/Fonts/Supplemental/Didot.ttc", 0),
    "didot_bold": ("/System/Library/Fonts/Supplemental/Didot.ttc", 2),
    "bodoni": ("/System/Library/Fonts/Supplemental/Bodoni 72.ttc", 2),
    "bodoni_book": ("/System/Library/Fonts/Supplemental/Bodoni 72.ttc", 0),
    "avenir": ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),
    "futura": ("/System/Library/Fonts/Supplemental/Futura.ttc", 4),
    "gill": ("/System/Library/Fonts/Supplemental/GillSans.ttc", 1),
    "optima": ("/System/Library/Fonts/Optima.ttc", 0),
    "baskerville": ("/System/Library/Fonts/Supplemental/Baskerville.ttc", 1),
    "copper": ("/System/Library/Fonts/Supplemental/Copperplate.ttc", 2),
}

# Neighboring posters in a category cycle through these, in order.
STYLES = (
    "billboard",
    "masthead",
    "lower_left",
    "giant",
    "split",
    "band",
    "right_stack",
    "midline",
)


def _y(value):
    """Map a coordinate from the old 3:4 layout onto the 2:3 frame."""
    return int(round(float(value) * HEIGHT / DESIGN_HEIGHT))


def _cover(image):
    """Scale the plate until it covers the frame, then crop the extra from the center."""
    scale = max(WIDTH / image.width, HEIGHT / image.height)
    resized = image.resize(
        (max(WIDTH, int(round(image.width * scale))), max(HEIGHT, int(round(image.height * scale)))),
        Image.Resampling.LANCZOS,
    )
    left = max(0, (resized.width - WIDTH) // 2)
    top = max(0, (resized.height - HEIGHT) // 2)
    return resized.crop((left, top, left + WIDTH, top + HEIGHT))


def _font(key, size):
    path, index = FONTS[key]
    return ImageFont.truetype(path, size, index=index)


def _width(text, font, tracking):
    if not text:
        return 0
    total = sum(font.getlength(char) for char in text)
    if len(text) > 1 and tracking:
        total += tracking * (len(text) - 1)
    return total


def _fit(text, key, max_width, start, tracking):
    size = start
    while size > 20 and _width(text, _font(key, size), tracking) > max_width:
        size -= 2
    return _font(key, size)


def _pixels(image):
    if hasattr(image, "get_flattened_data"):
        return image.get_flattened_data()
    return image.getdata()


def _luminance(image, box):
    crop = image.crop(box).resize((24, 24))
    total = 0
    count = 0
    for red, green, blue in _pixels(crop):
        total += 0.2126 * red + 0.7152 * green + 0.0722 * blue
        count += 1
    return total / max(1, count)


def _accent(image):
    """A color already in the picture, strong enough to read as a title accent."""
    sample = image.resize((36, 48))
    chosen = (212, 168, 92)
    best = 0
    for red, green, blue in _pixels(sample):
        peak = max(red, green, blue)
        floor = min(red, green, blue)
        if peak < 40:
            continue
        saturation = (peak - floor) / peak
        light = 0.2126 * red + 0.7152 * green + 0.0722 * blue
        if saturation < 0.28 or not 45 < light < 210:
            continue
        score = saturation * min(light, 255 - light)
        if score > best:
            best = score
            chosen = (red, green, blue)
    return chosen


def _ink(light):
    if light > 168:
        return (24, 18, 14, 255)
    return (246, 241, 231, 255)


def _scrim(box, direction, color, strength):
    layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    left, top, right, bottom = box
    if direction in ("up", "down"):
        span = max(1, bottom - top)
        for step in range(span):
            amount = step / (span - 1) if span > 1 else 1
            if direction == "down":
                amount = 1 - amount
            alpha = int(strength * (amount ** 1.35))
            draw.line([(left, top + step), (right, top + step)], fill=color + (alpha,))
    else:
        span = max(1, right - left)
        for step in range(span):
            amount = step / (span - 1) if span > 1 else 1
            if direction == "left":
                amount = 1 - amount
            alpha = int(strength * (amount ** 1.2))
            draw.line([(left + step, top), (left + step, bottom)], fill=color + (alpha,))
    return layer


def _veil_for(image, box, direction):
    light = _luminance(image, box)
    if light > 168:
        return _ink(light), (255, 250, 242), 130
    strength = 60 if light < 75 else 150
    return _ink(light), (0, 0, 0), strength


def _paint(base, text, x, y, font, fill, tracking, align="left"):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    width = _width(text, font, tracking)
    if align == "center":
        x -= width / 2
    elif align == "right":
        x -= width
    cursor = x
    shadow = (0, 0, 0, 120) if fill[0] > 80 else (255, 255, 255, 70)
    for char in text:
        draw.text((cursor + 2, y + 3), char, font=font, fill=shadow)
        draw.text((cursor, y), char, font=font, fill=fill)
        cursor += font.getlength(char) + tracking
    return Image.alpha_composite(base, layer)


def _words(title, caps):
    parts = title.split()
    if caps:
        return [part.upper() for part in parts]
    return parts


def _style_billboard(image, title):
    words = _words(title, caps=True)
    box = (0, _y(760), WIDTH, HEIGHT)
    ink, veil, strength = _veil_for(image, box, "up")
    base = Image.alpha_composite(image.convert("RGBA"), _scrim(box, "up", veil, strength))
    tracking = 2
    face = _fit(words[0], "din", 720, 108, tracking)
    base = _paint(base, words[0], WIDTH / 2, _y(860), face, ink, tracking, "center")
    if len(words) > 1:
        rest = " ".join(words[1:])
        small = _fit(rest, "din", 680, 40, 8)
        base = _paint(base, rest, WIDTH / 2, _y(980), small, ink, 8, "center")
    return base


def _style_masthead(image, title):
    words = _words(title, caps=False)
    box = (0, 0, WIDTH, _y(280))
    ink, veil, strength = _veil_for(image, box, "down")
    base = Image.alpha_composite(image.convert("RGBA"), _scrim(box, "down", veil, strength))
    line = " ".join(words)
    face = _fit(line, "didot", 700, 54, 4)
    title_y = _y(72)
    base = _paint(base, line, WIDTH / 2, title_y, face, ink, 4, "center")
    rule_y = title_y + face.getbbox(line)[3] + 18
    rule = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(rule).line(
        [(WIDTH / 2 - 90, rule_y), (WIDTH / 2 + 90, rule_y)],
        fill=ink[:3] + (180,),
        width=1,
    )
    return Image.alpha_composite(base, rule)


def _style_lower_left(image, title):
    words = _words(title, caps=True)
    accent = _accent(image)
    box = (0, _y(700), 520, HEIGHT)
    ink, veil, strength = _veil_for(image, box, "right")
    base = Image.alpha_composite(image.convert("RGBA"), _scrim((0, _y(640), WIDTH, HEIGHT), "up", veil, strength))
    rule = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(rule).rectangle((56, _y(860), 168, _y(866)), fill=accent + (255,))
    base = Image.alpha_composite(base, rule)
    face = _fit(words[0], "avenir", 640, 84, 1)
    base = _paint(base, words[0], 56, _y(880), face, ink, 1, "left")
    if len(words) > 1:
        rest = " ".join(words[1:])
        small = _fit(rest, "avenir", 640, 36, 3)
        tint = accent + (255,)
        if _luminance(image, box) < 90:
            tint = tuple(min(255, channel + 40) for channel in accent) + (255,)
        base = _paint(base, rest, 56, _y(980), small, tint, 3, "left")
    return base


def _style_giant(image, title):
    words = _words(title, caps=True)
    # Equal lengths keep the first word as the large line, so the title still reads in order.
    lead_index = max(range(len(words)), key=lambda index: (len(words[index]), -index))
    lead = words[lead_index]
    before = " ".join(words[:lead_index])
    after = " ".join(words[lead_index + 1 :])
    ink, veil, strength = _veil_for(image, (0, _y(680), WIDTH, HEIGHT), "up")
    base = Image.alpha_composite(image.convert("RGBA"), _scrim((0, _y(620), WIDTH, HEIGHT), "up", veil, max(40, strength - 30)))
    face = _fit(lead, "bodoni", 740, 132, 0)
    lead_y = _y(820)
    if before:
        small = _fit(before, "bodoni_book", 640, 30, 6)
        base = _paint(base, before, 52, lead_y - _y(48), small, ink, 6, "left")
    base = _paint(base, lead, 48, lead_y, face, ink, 0, "left")
    if after:
        small = _fit(after, "bodoni_book", 640, 34, 4)
        base = _paint(base, after, 52, lead_y + int(face.size * 0.78), small, ink, 4, "left")
    return base


def _style_split(image, title):
    words = _words(title, caps=True)
    top_ink, top_veil, top_strength = _veil_for(image, (0, 0, WIDTH, _y(240)), "down")
    low_ink, low_veil, low_strength = _veil_for(image, (0, _y(860), WIDTH, HEIGHT), "up")
    base = image.convert("RGBA")
    base = Image.alpha_composite(base, _scrim((0, 0, WIDTH, _y(260)), "down", top_veil, top_strength))
    base = Image.alpha_composite(base, _scrim((0, _y(820), WIDTH, HEIGHT), "up", low_veil, low_strength))
    face = _fit(words[0], "futura", 700, 64, 6)
    # Left side: the client draws the rating chip over the top-right corner.
    base = _paint(base, words[0], 56, _y(70), face, top_ink, 6, "left")
    if len(words) > 1:
        rest = " ".join(words[1:])
        small = _fit(rest, "gill", 640, 72, 2)
        base = _paint(base, rest, 56, _y(930), small, low_ink, 2, "left")
    return base


def _style_band(image, title):
    accent = _accent(image)
    bar = tuple(int(channel * 0.32) for channel in accent)
    if sum(bar) < 80:
        bar = tuple(min(255, channel + 28) for channel in bar)
    light = 0.2126 * bar[0] + 0.7152 * bar[1] + 0.0722 * bar[2]
    ink = (246, 241, 231, 255) if light < 140 else (20, 16, 12, 255)
    base = image.convert("RGBA")
    band = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(band).rectangle((0, _y(760), WIDTH, _y(900)), fill=bar + (228,))
    base = Image.alpha_composite(base, band)
    line = " ".join(_words(title, caps=True))
    face = _fit(line, "copper", 700, 58, 3)
    return _paint(base, line, WIDTH / 2, _y(790), face, ink, 3, "center")


def _style_right_stack(image, title):
    words = _words(title, caps=True)
    box = (480, _y(80), WIDTH, HEIGHT - _y(80))
    ink, veil, strength = _veil_for(image, box, "left")
    base = Image.alpha_composite(image.convert("RGBA"), _scrim((420, 0, WIDTH, HEIGHT), "left", veil, strength))
    y = _y(180)
    step = _y(86)
    for word in words:
        face = _fit(word, "gill", 300, 68, 1)
        base = _paint(base, word, WIDTH - 48, y, face, ink, 1, "right")
        y += step
    return base


def _soft_band(box, color, peak):
    """A veil that fades to nothing at both edges, so the poster has no hard stripe."""
    layer = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    left, top, right, bottom = box
    span = max(1, bottom - top - 1)
    for step in range(bottom - top):
        bell = math.sin((step / span) * math.pi) ** 1.6
        alpha = int(peak * bell)
        draw.line([(left, top + step), (right, top + step)], fill=color + (alpha,))
    return layer


def _style_midline(image, title):
    line = " ".join(_words(title, caps=False))
    band = (0, _y(460), WIDTH, _y(650))
    light = _luminance(image, (40, _y(490), WIDTH - 40, _y(620)))
    ink = _ink(light)
    veil = (255, 250, 242) if light > 168 else (0, 0, 0)
    peak = 110 if light > 168 else 85
    base = Image.alpha_composite(image.convert("RGBA"), _soft_band(band, veil, peak))
    face = _fit(line, "optima", 680, 52, 1)
    bbox = face.getbbox(line)
    text_height = bbox[3] - bbox[1]
    title_y = (band[1] + band[3]) / 2 - text_height / 2 - bbox[1]
    return _paint(base, line, WIDTH / 2, title_y, face, ink, 1, "center")


PAINTERS = {
    "billboard": _style_billboard,
    "masthead": _style_masthead,
    "lower_left": _style_lower_left,
    "giant": _style_giant,
    "split": _style_split,
    "band": _style_band,
    "right_stack": _style_right_stack,
    "midline": _style_midline,
}


def _render(kind, entry, style_name):
    plate_path = os.path.join(PLATES, kind, f"{entry['slug']}.jpg")
    if not os.path.isfile(plate_path):
        raise SystemExit(f"Missing plate: {plate_path}")
    image = _cover(Image.open(plate_path).convert("RGB"))
    painted = PAINTERS[style_name](image, entry["title"]).convert("RGB")
    folder = os.path.join(ROOT, "demo_art", kind)
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, f"{entry['slug']}.jpg")
    painted.save(destination, "JPEG", quality=88, optimize=True)
    return destination


def main():
    written = 0
    seen = set()
    for kind, pools in (("movies", demo_posters.MOVIES), ("series", demo_posters.SERIES)):
        for entries in pools.values():
            for index, entry in enumerate(entries):
                key = (kind, entry["slug"])
                if key in seen:
                    continue
                seen.add(key)
                _render(kind, entry, STYLES[index % len(STYLES)])
                written += 1
    print(f"rendered {written} posters")


if __name__ == "__main__":
    main()
