"""Render the conceptual phase guide with Pillow."""
import argparse
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def make_frame(index, font_path):
    image = Image.new("RGB", (960, 470), "#f2f0e9")
    draw = ImageDraw.Draw(image)
    title = ImageFont.truetype(font_path, 37)
    body = ImageFont.truetype(font_path, 24)
    note = ImageFont.truetype(font_path, 19)
    ink, left, right = "#172228", "#007469", "#9f3c2f"
    draw.text((48, 34), "Two endpoint phases", font=title, fill=ink)
    draw.text((48, 93), "Each curve tracks (t, v′/k, v) in the action interval.", font=body, fill=ink)
    x_left, x_middle, x_right, y = 73, 480, 886, 237
    draw.line((x_left, y, x_right, y), fill="#b3b8ad", width=2)
    for x, label in ((x_left, "0"), (x_middle, "t*"), (x_right, "S")):
        draw.line((x, y - 57, x, y + 62), fill="#c6c7be", width=2)
        draw.text((x, y + 72), label, font=note, fill=ink, anchor="mt")
    draw.line((480, 237, 504, 224), fill="#777e73", width=2)
    draw.text((513, 207), "v′/k", font=note, fill=ink)
    draw.line((480, 237, 480, 183), fill="#777e73", width=2)
    draw.text((467, 178), "v", font=note, fill=ink, anchor="rt")
    draw.text((x_right + 18, 234), "t", font=note, fill=ink)
    draw.text((x_left, 156), "Regular branch", font=note, fill=left)
    draw.text((x_right, 156), "Bounded branch", font=note, fill=right, anchor="rt")

    progress = .12 + .88 * index / 24
    span = int((x_middle - x_left) * progress)
    for origin, direction, color in ((x_left, 1, left), (x_right, -1, right)):
        points = []
        length = abs(x_middle - origin)
        turns = 4 if direction == 1 else 3
        for step in range(span + 1):
            angle = turns * pi * step / length
            derivative = direction * cos(angle)
            value = sin(angle)
            points.append((origin + direction * step + 24 * derivative,
                           y - 13 * derivative - 37 * value))
        draw.line(points, fill=color, width=5)
        x, wave_y = points[-1]
        draw.ellipse((x - 5, wave_y - 5, x + 5, wave_y + 5), fill=color)

    if index >= 24:
        draw.text((x_middle, 153), "MATCH", font=note, fill=ink, anchor="mt")
        draw.text((48, 360), "At the nth threshold, the lifted phases add to nπ.", font=body, fill=ink)
        draw.text((48, 400), "Bessel zero counts anchor the two order-one phase shifts.", font=note, fill=ink)
    else:
        draw.text((48, 360), "Each angle propagates inward from its normalized branch.", font=body, fill=ink)
        draw.text((48, 400), "The projection is schematic. Both branches use the same t derivative.", font=note, fill=ink)
    return image


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--font", required=True, help="Path to an available TrueType font")
    options = parser.parse_args()
    frames = [make_frame(index, options.font) for index in range(25)]
    output = Path(__file__).with_name("guide.gif")
    frames[0].save(output, save_all=True, append_images=frames[1:],
                   duration=[1050] + [80] * 23 + [2600], loop=0)


if __name__ == "__main__":
    main()
