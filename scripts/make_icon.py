#!/usr/bin/env python3
"""Create the VS Code extension icon (256x256 PNG)."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "vscode" / "icon.png"

SIZE = 256
RADIUS = 56


def main() -> None:
    img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Blue vertical gradient, in the spirit of Xcode's selection blue.
    top = (10, 132, 255)
    bottom = (0, 78, 210)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        draw.line([(0, y), (SIZE, y)], fill=color + (255,))

    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, SIZE - 1, SIZE - 1], radius=RADIUS, fill=255
    )
    img.putalpha(mask)

    # Subtle inner highlight.
    highlight = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    hd = ImageDraw.Draw(highlight)
    hd.rounded_rectangle(
        [10, 10, SIZE - 11, SIZE - 11],
        radius=RADIUS - 8,
        outline=(255, 255, 255, 36),
        width=2,
    )
    img.alpha_composite(highlight)

    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 118, index=1)
    draw.text(
        (SIZE / 2, 108),
        "{ }",
        font=font,
        fill=(255, 255, 255, 255),
        anchor="mm",
        spacing=0,
    )

    # Three syntax-colour dots, echoing the theme's palette.
    for i, color in enumerate(((252, 95, 163), (252, 106, 93), (103, 183, 164))):
        cx = SIZE / 2 + (i - 1) * 30
        draw.ellipse([cx - 7, 194, cx + 7, 208], fill=color + (255,))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
