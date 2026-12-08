#!/usr/bin/env python3
"""Place a portrait hero image on an exact 828x1640 title-safe canvas."""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

WIDTH = 828
HEIGHT = 1640


def parse_color(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    if len(value) != 6:
        raise argparse.ArgumentTypeError("Color must be a 6-digit hex value such as #EAF7FC")
    try:
        return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Invalid hex color") from exc


def average_row(image: Image.Image, y: int) -> list[tuple[int, int, int]]:
    row = []
    for x in range(image.width):
        pixels = [image.getpixel((x, yy))[:3] for yy in range(max(0, y - 8), min(image.height, y + 9))]
        row.append(tuple(round(sum(pixel[c] for pixel in pixels) / len(pixels)) for c in range(3)))
    return row


def make_extension(width: int, height: int, start: list[tuple[int, int, int]],
                   end: list[tuple[int, int, int]]) -> Image.Image:
    extension = Image.new("RGB", (width, max(1, height)))
    draw = ImageDraw.Draw(extension)
    for y in range(height):
        t = y / max(1, height - 1)
        row = [tuple(round(a[c] * (1 - t) + b[c] * t) for c in range(3))
               for a, b in zip(start, end)]
        draw.line((0, y, width - 1, y), fill=row[0])
        # Preserve a very gentle horizontal hue shift from the source edge.
        for x, color in enumerate(row):
            draw.point((x, y), fill=color)
    return extension


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Portrait ImageGen output")
    parser.add_argument("output", type=Path, help="Final 828x1640 PNG path")
    parser.add_argument("--scene-y", type=int, required=True,
                        help="Y position where the generated scene begins on the final canvas")
    parser.add_argument("--bottom-color", type=parse_color, default=parse_color("#EAF7FC"),
                        help="Pale background color for the lower fade (default: #EAF7FC)")
    args = parser.parse_args()

    if not args.source.is_file():
        parser.error(f"Source image does not exist: {args.source}")
    if not 0 <= args.scene_y < HEIGHT:
        parser.error("--scene-y must be between 0 and 1639")

    source = Image.open(args.source).convert("RGB")
    scale = WIDTH / source.width
    scene_h = round(source.height * scale)
    if args.scene_y + scene_h > HEIGHT:
        scale = min(WIDTH / source.width, (HEIGHT - args.scene_y) / source.height)
        scene_w = round(source.width * scale)
        scene_h = round(source.height * scale)
    else:
        scene_w = WIDTH

    source = source.resize((scene_w, scene_h), Image.Resampling.LANCZOS)
    x = (WIDTH - scene_w) // 2
    scene_y = args.scene_y
    scene_bottom = min(HEIGHT, scene_y + scene_h)

    canvas = Image.new("RGB", (WIDTH, HEIGHT), args.bottom_color)

    # Extend the generated image's top edge into the title-safe background area.
    if scene_y:
        top_edge = average_row(source, 0)
        upper = make_extension(scene_w, scene_y, top_edge, top_edge)
        canvas.paste(upper, (x, 0))

    canvas.paste(source, (x, scene_y))

    # Extend and softly fade the lower edge into a pale background.
    if scene_bottom < HEIGHT:
        edge = average_row(source, scene_h - 1)
        bottom_row = Image.new("RGB", (scene_w, 1))
        for px, color in enumerate(edge):
            bottom_row.putpixel((px, 0), color)
        bottom_row = bottom_row.resize((scene_w, HEIGHT - scene_bottom), Image.Resampling.BILINEAR)
        fade = Image.new("RGB", bottom_row.size)
        fd = ImageDraw.Draw(fade)
        for y in range(fade.height):
            t = y / max(1, fade.height - 1)
            row = [tuple(round(a[c] * (1 - t) + args.bottom_color[c] * t) for c in range(3))
                   for a in edge]
            for px, color in enumerate(row):
                fd.point((px, y), fill=color)
        canvas.paste(fade, (x, scene_bottom))

    # Fill any side gutters with the matching source edge color.
    if x:
        left_edge = average_row(source, 0)[0]
        right_edge = average_row(source, 0)[-1]
        ImageDraw.Draw(canvas).rectangle((0, 0, x - 1, HEIGHT - 1), fill=left_edge)
        ImageDraw.Draw(canvas).rectangle((x + scene_w, 0, WIDTH - 1, HEIGHT - 1), fill=right_edge)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(args.output, optimize=True)
    print(f"Saved {args.output} ({canvas.width}x{canvas.height})")


if __name__ == "__main__":
    main()
