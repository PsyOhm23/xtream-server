"""Compose titled posters from raw plates and an SVG title layer.

Raw plates live in demo_plates/. When a plate is missing, the committed
fallback poster in demo_plates/fallback/ is copied as-is. Finished JPEGs
are written to demo_art/ and are not the source of truth.
"""

import base64
import os
import shutil
import subprocess
import tempfile

from PIL import Image

import demo_posters

ROOT = os.path.dirname(os.path.abspath(__file__))
PLATES = os.path.join(ROOT, "demo_plates")
FALLBACK = os.path.join(ROOT, "demo_plates", "fallback")
WIDTH = 800
HEIGHT = 1200
DESIGN_HEIGHT = 1066

FONTS = {
    "din": "DIN Condensed",
    "didot": "Didot",
    "bodoni": "Bodoni 72",
    "bodoni_book": "Bodoni 72",
    "avenir": "Avenir Next Condensed",
    "futura": "Futura",
    "gill": "Gill Sans",
    "optima": "Optima",
    "copper": "Copperplate",
}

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
        return "#18120E"
    return "#F6F1E7"


def _escape(text):
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _fit_size(text, start, max_width, tracking):
    """Approximate a size that keeps the line inside the poster."""
    size = start
    while size > 20:
        width = len(text) * size * 0.56 + max(0, len(text) - 1) * tracking
        if width <= max_width:
            return size
        size -= 2
    return size


def _words(title, caps):
    parts = title.split()
    if caps:
        return [part.upper() for part in parts]
    return parts


def _text(text, x, y, size, family, fill, tracking, anchor, stroke=0):
    stroke_attr = ""
    if stroke:
        outline = "#0C0A08" if fill == "#F6F1E7" else "#FFFCF6"
        stroke_attr = f' stroke="{outline}" stroke-width="{stroke}" paint-order="stroke"'
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
        f'fill="{fill}" letter-spacing="{tracking}" text-anchor="{anchor}"{stroke_attr}>'
        f"{_escape(text)}</text>"
    )


def _fade(gradient_id, color, top, bottom, reverse=False):
    """A veil that starts transparent, so the poster has no hard stripe."""
    if reverse:
        start, end = "0.72", "0"
    else:
        start, end = "0", "0.72"
    return (
        f'<linearGradient id="{gradient_id}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{color}" stop-opacity="{start}"/>'
        f'<stop offset="1" stop-color="{color}" stop-opacity="{end}"/>'
        f"</linearGradient>"
        f'<rect x="0" y="{top}" width="{WIDTH}" height="{max(1, bottom - top)}" fill="url(#{gradient_id})"/>'
    )


def _svg(image_href, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">'
        f'<image href="{image_href}" xlink:href="{image_href}" width="{WIDTH}" height="{HEIGHT}" '
        f'preserveAspectRatio="none"/>'
        f"{body}</svg>"
    )


def _style_svg(image, title, style_name, image_href):
    if style_name == "billboard":
        words = _words(title, caps=True)
        light = _luminance(image, (0, _y(760), WIDTH, HEIGHT))
        ink = _ink(light)
        veil = "#FFFAF2" if light > 168 else "#000000"
        body = _fade("veil", veil, _y(620), HEIGHT)
        size = _fit_size(words[0], 108, 720, 2)
        body += _text(words[0], WIDTH / 2, _y(860) + size * 0.78, size, FONTS["din"], ink, 2, "middle")
        if len(words) > 1:
            rest = " ".join(words[1:])
            small = _fit_size(rest, 40, 680, 8)
            body += _text(rest, WIDTH / 2, _y(980) + small * 0.78, small, FONTS["din"], ink, 8, "middle")
        return _svg(image_href, body)

    if style_name == "masthead":
        line = " ".join(_words(title, caps=False))
        light = _luminance(image, (0, 0, WIDTH, _y(280)))
        ink = _ink(light)
        veil = "#FFFAF2" if light > 168 else "#000000"
        body = _fade("veil", veil, 0, _y(360), reverse=True)
        size = _fit_size(line, 54, 700, 4)
        title_y = _y(72) + size * 0.78
        body += _text(line, WIDTH / 2, title_y, size, FONTS["didot"], ink, 4, "middle")
        rule_y = title_y + 18
        body += (
            f'<line x1="{WIDTH / 2 - 90}" y1="{rule_y}" x2="{WIDTH / 2 + 90}" y2="{rule_y}" '
            f'stroke="{ink}" stroke-opacity="0.7" stroke-width="1"/>'
        )
        return _svg(image_href, body)

    if style_name == "lower_left":
        words = _words(title, caps=True)
        light = _luminance(image, (0, _y(700), 520, HEIGHT))
        ink = _ink(light)
        veil = "#FFFAF2" if light > 168 else "#000000"
        accent = _accent(image)
        if light < 90:
            accent = tuple(min(255, channel + 40) for channel in accent)
        accent_hex = "#{:02X}{:02X}{:02X}".format(*accent)
        body = _fade("veil", veil, _y(560), HEIGHT)
        body += f'<rect x="56" y="{_y(860)}" width="112" height="6" fill="{accent_hex}"/>'
        size = _fit_size(words[0], 84, 640, 1)
        body += _text(words[0], 56, _y(880) + size * 0.78, size, FONTS["avenir"], ink, 1, "start")
        if len(words) > 1:
            rest = " ".join(words[1:])
            small = _fit_size(rest, 36, 640, 3)
            body += _text(rest, 56, _y(980) + small * 0.78, small, FONTS["avenir"], accent_hex, 3, "start")
        return _svg(image_href, body)

    if style_name == "giant":
        words = _words(title, caps=True)
        lead_index = max(range(len(words)), key=lambda index: (len(words[index]), -index))
        lead = words[lead_index]
        before = " ".join(words[:lead_index])
        after = " ".join(words[lead_index + 1 :])
        light = _luminance(image, (0, _y(680), WIDTH, HEIGHT))
        ink = _ink(light)
        veil = "#FFFAF2" if light > 168 else "#000000"
        body = _fade("veil", veil, _y(540), HEIGHT)
        lead_y = _y(820)
        size = _fit_size(lead, 132, 740, 0)
        if before:
            small = _fit_size(before, 30, 640, 6)
            body += _text(before, 52, lead_y - _y(48) + small * 0.78, small, FONTS["bodoni_book"], ink, 6, "start")
        body += _text(lead, 48, lead_y + size * 0.78, size, FONTS["bodoni"], ink, 0, "start")
        if after:
            small = _fit_size(after, 34, 640, 4)
            body += _text(after, 52, lead_y + int(size * 0.78) + small * 0.78, small, FONTS["bodoni_book"], ink, 4, "start")
        return _svg(image_href, body)

    if style_name == "split":
        words = _words(title, caps=True)
        top_light = _luminance(image, (0, 0, WIDTH, _y(240)))
        low_light = _luminance(image, (0, _y(860), WIDTH, HEIGHT))
        top_ink = _ink(top_light)
        low_ink = _ink(low_light)
        top_veil = "#FFFAF2" if top_light > 168 else "#000000"
        low_veil = "#FFFAF2" if low_light > 168 else "#000000"
        body = _fade("top", top_veil, 0, _y(340), reverse=True)
        body += _fade("low", low_veil, _y(740), HEIGHT)
        size = _fit_size(words[0], 64, 700, 6)
        body += _text(words[0], 56, _y(70) + size * 0.78, size, FONTS["futura"], top_ink, 6, "start")
        if len(words) > 1:
            rest = " ".join(words[1:])
            small = _fit_size(rest, 72, 640, 2)
            body += _text(rest, 56, _y(930) + small * 0.78, small, FONTS["gill"], low_ink, 2, "start")
        return _svg(image_href, body)

    if style_name == "band":
        line = " ".join(_words(title, caps=True))
        light = _luminance(image, (40, _y(860), WIDTH - 40, _y(980)))
        ink = _ink(light)
        size = _fit_size(line, 58, 700, 3)
        body = _text(line, WIDTH / 2, _y(900) + size * 0.78, size, FONTS["copper"], ink, 3, "middle", stroke=2)
        return _svg(image_href, body)

    if style_name == "right_stack":
        words = _words(title, caps=True)
        light = _luminance(image, (460, _y(140), WIDTH - 36, _y(140) + _y(86) * max(1, len(words))))
        ink = _ink(light)
        body = ""
        y = _y(180)
        step = _y(86)
        for word in words:
            size = _fit_size(word, 68, 300, 1)
            body += _text(word, WIDTH - 48, y + size * 0.78, size, FONTS["gill"], ink, 1, "end", stroke=2)
            y += step
        return _svg(image_href, body)

    line = " ".join(_words(title, caps=False))
    light = _luminance(image, (40, _y(490), WIDTH - 40, _y(620)))
    ink = _ink(light)
    veil = "#FFFAF2" if light > 168 else "#000000"
    peak = 0.43 if light > 168 else 0.33
    body = (
        f'<linearGradient id="mid" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{veil}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{veil}" stop-opacity="{peak}"/>'
        f'<stop offset="1" stop-color="{veil}" stop-opacity="0"/>'
        f"</linearGradient>"
        f'<rect x="0" y="{_y(460)}" width="{WIDTH}" height="{_y(650) - _y(460)}" fill="url(#mid)"/>'
    )
    size = _fit_size(line, 52, 680, 1)
    title_y = (_y(460) + _y(650)) / 2 + size * 0.35
    body += _text(line, WIDTH / 2, title_y, size, FONTS["optima"], ink, 1, "middle")
    return _svg(image_href, body)


def _rasterize(svg_text, destination):
    with tempfile.TemporaryDirectory() as tmp:
        svg_path = os.path.join(tmp, "poster.svg")
        png_path = os.path.join(tmp, "poster.png")
        with open(svg_path, "w", encoding="utf-8") as handle:
            handle.write(svg_text)
        result = subprocess.run(
            ["rsvg-convert", "-w", str(WIDTH), "-h", str(HEIGHT), svg_path, "-o", png_path],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise SystemExit(result.stderr.strip() or "rsvg-convert failed")
        Image.open(png_path).convert("RGB").save(destination, "JPEG", quality=88, optimize=True)


def plate_path(kind, slug):
    return os.path.join(PLATES, kind, f"{slug}.jpg")


def fallback_path(kind, slug):
    return os.path.join(FALLBACK, kind, f"{slug}.jpg")


def _render(kind, entry, style_name):
    folder = os.path.join(ROOT, "demo_art", kind)
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, f"{entry['slug']}.jpg")
    source = plate_path(kind, entry["slug"])
    if not os.path.isfile(source):
        fallback = fallback_path(kind, entry["slug"])
        if not os.path.isfile(fallback):
            raise SystemExit(f"Missing plate and fallback: {kind}/{entry['slug']}")
        shutil.copyfile(fallback, destination)
        return destination

    image = _cover(Image.open(source).convert("RGB"))
    with tempfile.TemporaryDirectory() as tmp:
        plate_jpeg = os.path.join(tmp, "plate.jpg")
        image.save(plate_jpeg, "JPEG", quality=90)
        with open(plate_jpeg, "rb") as handle:
            encoded = base64.b64encode(handle.read()).decode("ascii")
    svg = _style_svg(image, entry["title"], style_name, f"data:image/jpeg;base64,{encoded}")
    _rasterize(svg, destination)
    return destination


def render_all():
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
    return written


def main():
    print(f"rendered {render_all()} posters")


if __name__ == "__main__":
    main()
