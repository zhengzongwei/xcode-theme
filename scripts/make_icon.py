#!/usr/bin/env python3
"""Create the VS Code extension icon (256x256 PNG).

The icon mirrors the theme: a light/dark split with Xcode's brace colours.
"""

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

    left_top = (252, 252, 255)
    left_bottom = (238, 238, 244)
    right_top = (32, 32, 37)
    right_bottom = (23, 23, 27)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        left = tuple(int(left_top[i] + (left_bottom[i] - left_top[i]) * t) for i in range(3))
        right = tuple(int(right_top[i] + (right_bottom[i] - right_top[i]) * t) for i in range(3))
        draw.line([(0, y), (SIZE // 2, y)], fill=left + (255,))
        draw.line([(SIZE // 2, y), (SIZE, y)], fill=right + (255,))

    mask = Image.new("L", (SIZE, SIZE), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, SIZE - 1, SIZE - 1], radius=RADIUS, fill=255
    )
    img.putalpha(mask)

    # Xcode-blue divider between the light and dark halves.
    draw.rectangle(
        [SIZE // 2 - 2, 32, SIZE // 2 + 1, SIZE - 32],
        fill=(0, 122, 255, 255),
    )

    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 120, index=1)
    draw.text((76, 112), "{", font=font, fill=(155, 35, 147, 255), anchor="mm")
    draw.text((180, 112), "}", font=font, fill=(252, 95, 163, 255), anchor="mm")

    draw.rounded_rectangle(
        [1, 1, SIZE - 2, SIZE - 2],
        radius=RADIUS - 1,
        outline=(0, 122, 255, 90),
        width=2,
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
