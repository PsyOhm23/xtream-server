"""Draw the demo channel bugs and write one square JPEG per brand.

Real bouquet icons are flat wordmarks, not photographs. This script is the
source of demo_art/channels. Run it again after a name or color change.
"""

import os

from PIL import Image, ImageDraw, ImageFont

import demo_channels

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "demo_art", "channels")
SIZE = 400

FONTS = {
    "sans": ("/System/Library/Fonts/Avenir Next Condensed.ttc", 8),
    "din": ("/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf", 0),
    "didot": ("/System/Library/Fonts/Supplemental/Didot.ttc", 2),
    "italic": ("/System/Library/Fonts/Supplemental/Futura.ttc", 1),
    "condensed": ("/System/Library/Fonts/Supplemental/Futura.ttc", 4),
}


def _font(key, size):
    path, index = FONTS[key]
    return ImageFont.truetype(path, size, index=index)


def _rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[index:index + 2], 16) for index in (0, 2, 4))


def _fit(text, key, max_width, start):
    size = start
    while size > 28 and _font(key, size).getlength(text) > max_width:
        size -= 2
    return _font(key, size)


def _center_text(draw, text, font, fill, box):
    left, top, right, bottom = box
    bbox = font.getbbox(text)
    width = bbox[2] - bbox[0]
    height = bbox[3] - bbox[1]
    x = left + (right - left - width) / 2 - bbox[0]
    y = top + (bottom - top - height) / 2 - bbox[1]
    draw.text((x, y), text, font=font, fill=fill)


def _word(draw, channel):
    font = _fit(channel["mark"], "condensed", 320, 108)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (24, 70, 376, 300))
    bar_width = min(180, max(72, int(font.getlength(channel["mark"]) * 0.38)))
    y = 292
    draw.rectangle(
        ((SIZE - bar_width) / 2, y, (SIZE + bar_width) / 2, y + 8),
        fill=_rgb(channel["accent"]),
    )


def _band(draw, channel):
    draw.rectangle((0, 148, SIZE, 252), fill=_rgb(channel["accent"]))
    font = _fit(channel["mark"], "condensed", 340, 86)
    _center_text(draw, channel["mark"], font, _rgb(channel["on"]), (20, 148, 380, 252))


def _tiles(draw, channel):
    letters = channel["mark"]
    count = len(letters)
    gap = 10
    tile = min(78, int((340 - gap * (count - 1)) / count))
    total = count * tile + (count - 1) * gap
    x = (SIZE - total) / 2
    y = (SIZE - tile) / 2
    font = _fit("M", "condensed", tile - 16, int(tile * 0.72))
    for letter in letters:
        draw.rounded_rectangle((x, y, x + tile, y + tile), radius=10, fill=_rgb(channel["accent"]))
        _center_text(draw, letter, font, _rgb(channel["on"]), (x, y - 2, x + tile, y + tile))
        x += tile + gap


def _monogram(draw, channel):
    box = (100, 48, 300, 248)
    draw.ellipse(box, fill=_rgb(channel["accent"]))
    letter = channel["mark"][:1]
    _center_text(draw, letter, _fit(letter, "didot", 120, 120), _rgb(channel["on"]), box)
    name = channel["name"].upper()
    font = _fit(name, "sans", 300, 42)
    _center_text(draw, name, font, _rgb(channel["fg"]), (24, 268, 376, 360))


def _frame(draw, channel):
    draw.rounded_rectangle((28, 28, 372, 372), radius=4, outline=_rgb(channel["accent"]), width=8)
    draw.rounded_rectangle((44, 44, 356, 356), radius=2, outline=_rgb(channel["accent"]), width=2)
    font = _fit(channel["mark"], "didot", 280, 58)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (48, 120, 352, 280))


def _peak(draw, channel):
    draw.polygon([(200, 58), (78, 228), (322, 228)], fill=_rgb(channel["accent"]))
    font = _fit(channel["mark"], "sans", 300, 52)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (24, 250, 376, 360))


def _italic(draw, channel):
    draw.polygon([(0, 400), (0, 250), (400, 0), (400, 150)], fill=_rgb(channel["accent"]))
    font = _fit(channel["mark"], "italic", 300, 78)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (30, 150, 370, 310))


def _slash(draw, channel):
    draw.polygon([(250, 0), (400, 0), (150, 400), (0, 400)], fill=_rgb(channel["accent"]))
    font = _fit(channel["mark"], "condensed", 280, 84)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (40, 130, 360, 280))


def _rounded(draw, channel):
    draw.rounded_rectangle((36, 110, 364, 290), radius=48, fill=_rgb(channel["accent"]))
    font = _fit(channel["mark"], "sans", 260, 72)
    _center_text(draw, channel["mark"], font, _rgb(channel["on"] or "#FFFFFF"), (50, 110, 350, 290))


def _shift(value, amount):
    return tuple(max(0, min(255, channel + amount)) for channel in _rgb(value))


def _dots(draw, channel):
    colors = (_rgb(channel["accent"]), _rgb(channel["fg"]), _shift(channel["accent"], -55))
    for x, color in zip((92, 168, 244), colors):
        draw.ellipse((x, 78, x + 64, 142), fill=color)
    font = _fit(channel["mark"], "sans", 300, 64)
    _center_text(draw, channel["mark"], font, _rgb(channel["fg"]), (24, 180, 376, 340))


PAINTERS = {
    "word": _word,
    "band": _band,
    "tiles": _tiles,
    "monogram": _monogram,
    "frame": _frame,
    "peak": _peak,
    "italic": _italic,
    "slash": _slash,
    "rounded": _rounded,
    "dots": _dots,
}


def _render(channel):
    image = Image.new("RGB", (SIZE, SIZE), _rgb(channel["bg"]))
    draw = ImageDraw.Draw(image)
    PAINTERS[channel["style"]](draw, channel)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{channel['slug']}.jpg")
    image.save(path, "JPEG", quality=92, optimize=True)
    return path


def main():
    written = 0
    for channels in demo_channels.CHANNELS.values():
        for channel in channels:
            _render(channel)
            written += 1
    print(f"rendered {written} channel logos")


if __name__ == "__main__":
    main()
