#!/usr/bin/env python3
"""Render README preview images for the xcode-theme colors."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette" / "xcode-27.2.json"
VSCODE_UI_PATH = ROOT / "palette" / "vscode-2026-ui.json"
OUT_DIR = ROOT / "preview"

CANVAS_W, CANVAS_H = 1680, 1080
WIN_W, WIN_H = 790, 890
WIN_X = (40, 850)
WIN_Y = 110
TITLE_H = 44
STATUS_H = 30
CODE_FONT_SIZE = 22
LINE_H = 32
PAD_TOP = 24
GUTTER = 60

WINDOW_RADIUS = 22

SAMPLE = [
    [("keyword", "import "), ("type", "SwiftUI")],
    [],
    [("comment", "/// A landmark with a name and a favorite flag.")],
    [
        ("keyword", "struct "),
        ("type", "Landmark"),
        ("fg", ": "),
        ("typeSystem", "Identifiable"),
        ("fg", " {"),
    ],
    [
        ("keyword", "    let "),
        ("variable", "id"),
        ("fg", " = "),
        ("typeSystem", "UUID"),
        ("fg", "()"),
    ],
    [
        ("keyword", "    var "),
        ("variable", "name"),
        ("fg", ": "),
        ("typeSystem", "String"),
    ],
    [
        ("keyword", "    var "),
        ("variable", "description"),
        ("fg", ": "),
        ("typeSystem", "String"),
    ],
    [
        ("keyword", "    var "),
        ("variable", "isFavorite"),
        ("fg", " = "),
        ("keyword", "false"),
    ],
    [],
    [
        ("keyword", "    func "),
        ("function", "distance"),
        ("fg", "("),
        ("variable", "to"),
        ("fg", " "),
        ("variable", "other"),
        ("fg", ": "),
        ("type", "Landmark"),
        ("fg", ") -> "),
        ("typeSystem", "Double"),
        ("fg", " {"),
    ],
    [("comment", "        // Distance is measured in meters.")],
    [
        ("keyword", "        let "),
        ("variable", "delta"),
        ("fg", " = "),
        ("number", "42.0"),
    ],
    [
        ("keyword", "        return "),
        ("functionSystem", "sqrt"),
        ("fg", "("),
        ("variable", "delta"),
        ("fg", ")"),
    ],
    [("fg", "    }")],
    [("fg", "}")],
    [],
    [("attribute", "@MainActor")],
    [
        ("keyword", "func "),
        ("function", "greet"),
        ("fg", "("),
        ("variable", "_"),
        ("fg", " "),
        ("variable", "landmark"),
        ("fg", ": "),
        ("type", "Landmark"),
        ("fg", ") -> "),
        ("typeSystem", "String"),
        ("fg", " {"),
    ],
    [
        ("string", '    "Hello, \\('),
        ("variable", "landmark"),
        ("fg", "."),
        ("variable", "name"),
        ("string", ')!"'),
    ],
    [("fg", "}")],
    [],
    [
        ("keyword", "let "),
        ("variable", "landmark"),
        ("fg", " = "),
        ("type", "Landmark"),
        ("fg", "()"),
    ],
    [
        ("functionSystem", "print"),
        ("fg", "("),
        ("function", "greet"),
        ("fg", "("),
        ("variable", "landmark"),
        ("fg", "))"),
    ],
]

CURRENT_LINE = 11
SELECT_LINE = 12
SELECT_TEXT = "sqrt(delta)"
CARET_LINE = 12
CARET_PREFIX = "        return sqrt("


def load_palette() -> dict:
    return json.loads(PALETTE_PATH.read_text())


def theme_colors(mode: str, palette: dict, vscode_ui: dict) -> dict[str, str]:
    theme = palette["themes"][mode]
    roles = theme["roles"]
    ui = vscode_ui[mode]
    if mode == "light":
        line_number = "#97979C"
        line_number_active = "#3A3A3C"
    else:
        line_number = "#6C7986"
        line_number_active = "#C7CDD4"
    return {
        "bg": theme["editor"]["background"],
        "fg": roles["plain"],
        "keyword": roles["keyword"],
        "string": roles["string"],
        "number": roles["number"],
        "comment": roles["comment"],
        "type": roles["type"],
        "typeSystem": roles["typeSystem"],
        "function": roles["function"],
        "functionSystem": roles["functionSystem"],
        "variable": roles["variable"],
        "attribute": roles["attribute"],
        "current": theme["editor"]["currentLine"],
        "selection": theme["editor"]["selection"],
        "chrome": ui.get("titleBar.activeBackground", ui.get("sideBar.background", "#FFFFFF")),
        "status": ui.get("statusBar.background", ui.get("sideBar.background", "#FFFFFF")),
        "border": ui.get("sideBar.border", ui.get("titleBar.border", "#E5E5E5")),
        "titleFg": ui.get("sideBar.foreground", ui.get("foreground", "#202020")),
        "muted": ui.get("statusBar.foreground", ui.get("descriptionForeground", "#606060")),
        "subtle": line_number,
        "accent": ui.get("editorCursor.foreground", ui.get("foreground", "#202020")),
        "lineNumberActive": line_number_active,
    }


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(
        "/System/Library/Fonts/Menlo.ttc", size, index=1 if bold else 0
    )


def rounded_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, size[0] - 1, size[1] - 1], radius=radius, fill=255
    )
    return mask


def top_mask(size: tuple[int, int], radius: int) -> Image.Image:
    """Rounded top corners, square bottom corners."""
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        [0, 0, size[0] - 1, size[1] * 2], radius=radius, fill=255
    )
    return mask


def bottom_mask(size: tuple[int, int], radius: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle(
        [0, -size[1], size[0] - 1, size[1] - 1], radius=radius, fill=255
    )
    return mask


def background() -> Image.Image:
    canvas = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 255))
    top = (246, 247, 250)
    bottom = (232, 234, 241)
    draw = ImageDraw.Draw(canvas)
    for y in range(CANVAS_H):
        t = y / (CANVAS_H - 1)
        draw.line(
            [(0, y), (CANVAS_W, y)],
            fill=tuple(
                int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)
            ),
        )
    glow = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-220, -260, 760, 380], fill=(10, 132, 255, 20))
    gd.ellipse([900, -280, 1880, 380], fill=(252, 95, 163, 12))
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    canvas.alpha_composite(glow)
    return canvas


def draw_window(
    canvas: Image.Image,
    x: int,
    y: int,
    mode: str,
    palette: dict,
    vscode_ui: dict,
) -> None:
    colors = theme_colors(mode, palette, vscode_ui)
    code_font = font(CODE_FONT_SIZE)
    code_bold = font(CODE_FONT_SIZE, bold=True)
    ui_font = font(13)
    ui_bold = font(13, bold=True)
    small_font = font(11)
    tiny_font = font(10, bold=True)

    # Shadow.
    shadow = Image.new("RGBA", (CANVAS_W, CANVAS_H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle(
        [x, y + 18, x + WIN_W, y + WIN_H + 18],
        radius=WINDOW_RADIUS,
        fill=(0, 0, 0, 64),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(26))
    canvas.alpha_composite(shadow)

    window = Image.new("RGBA", (WIN_W, WIN_H), (0, 0, 0, 0))
    window.paste(colors["bg"], (0, 0, WIN_W, WIN_H))

    title = Image.new("RGBA", (WIN_W, TITLE_H), colors["chrome"])
    window.paste(title, (0, 0), top_mask((WIN_W, TITLE_H), WINDOW_RADIUS))
    status = Image.new("RGBA", (WIN_W, STATUS_H), colors["status"])
    window.paste(
        status,
        (0, WIN_H - STATUS_H),
        bottom_mask((WIN_W, STATUS_H), WINDOW_RADIUS),
    )

    window.putalpha(rounded_mask((WIN_W, WIN_H), WINDOW_RADIUS))
    canvas.alpha_composite(window, (x, y))

    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(
        [x + 0.5, y + 0.5, x + WIN_W - 1.5, y + WIN_H - 1.5],
        radius=WINDOW_RADIUS,
        outline=colors["border"],
        width=1,
    )
    draw.line(
        [(x, y + TITLE_H), (x + WIN_W, y + TITLE_H)],
        fill=colors["border"],
        width=1,
    )
    draw.line(
        [(x, y + WIN_H - STATUS_H), (x + WIN_W, y + WIN_H - STATUS_H)],
        fill=colors["border"],
        width=1,
    )

    # Traffic lights.
    for i, color in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        cx = x + 22 + i * 20
        draw.ellipse([cx - 6, y + 16, cx + 6, y + 28], fill=color)

    draw.text(
        (x + 96, y + TITLE_H / 2),
        "Landmark.swift",
        font=ui_bold,
        fill=colors["titleFg"],
        anchor="lm",
    )
    draw.text(
        (x + WIN_W - 18, y + TITLE_H / 2),
        f"xcode-theme · {'Light' if mode == 'light' else 'Dark'}",
        font=small_font,
        fill=colors["muted"],
        anchor="rm",
    )

    # Editor.
    top = y + TITLE_H + PAD_TOP
    left = x + GUTTER
    line_y = top + CURRENT_LINE * LINE_H
    draw.rectangle(
        [x, line_y, x + WIN_W, line_y + LINE_H],
        fill=colors["current"],
    )

    select_start = None
    select_width = 0
    if SELECT_LINE < len(SAMPLE):
        prefix = "".join(t for _, t in SAMPLE[SELECT_LINE]).split(SELECT_TEXT)[0]
        select_start = left + int(draw.textlength(prefix, font=code_font))
        select_width = int(draw.textlength(SELECT_TEXT, font=code_font))
        sel_y = top + SELECT_LINE * LINE_H
        draw.rounded_rectangle(
            [
                select_start - 1,
                sel_y + 2,
                select_start + select_width + 1,
                sel_y + LINE_H - 2,
            ],
            radius=3,
            fill=colors["selection"],
        )

    # Line numbers and code.
    for index, segments in enumerate(SAMPLE):
        baseline = top + index * LINE_H + LINE_H / 2
        active = index == CURRENT_LINE
        draw.text(
            (x + GUTTER - 14, baseline),
            str(index + 1),
            font=code_bold if active else code_font,
            fill=colors["lineNumberActive"] if active else colors["subtle"],
            anchor="rm",
        )
        cursor = left
        for role, text in segments:
            draw.text(
                (cursor, baseline),
                text,
                font=code_font,
                fill=colors[role],
                anchor="lm",
            )
            cursor += int(draw.textlength(text, font=code_font))

    # Caret.
    if CARET_LINE < len(SAMPLE):
        caret_x = left + int(draw.textlength(CARET_PREFIX, font=code_font))
        caret_y = top + CARET_LINE * LINE_H
        draw.rectangle(
            [caret_x - 1, caret_y + 7, caret_x + 1, caret_y + LINE_H - 7],
            fill=colors["accent"],
        )

    # Status bar.
    status_baseline = y + WIN_H - STATUS_H / 2
    draw.text(
        (x + 18, status_baseline),
        "main",
        font=small_font,
        fill=colors["titleFg"],
        anchor="lm",
    )
    draw.ellipse(
        [x + 52, status_baseline - 3, x + 58, status_baseline + 3],
        fill=colors["muted"],
    )
    draw.text(
        (x + 66, status_baseline),
        "Swift   13:17   UTF-8",
        font=small_font,
        fill=colors["muted"],
        anchor="lm",
    )
    draw.text(
        (x + WIN_W - 18, status_baseline),
        "xcode-theme",
        font=small_font,
        fill=colors["muted"],
        anchor="rm",
    )


def make_overview(palette: dict, vscode_ui: dict) -> Image.Image:
    canvas = background()
    draw = ImageDraw.Draw(canvas)
    heading_font = font(30, bold=True)
    sub_font = font(14)
    footer_font = font(12)

    draw.text(
        (CANVAS_W / 2, 38),
        "xcode-theme",
        font=heading_font,
        fill=(28, 28, 32),
        anchor="mm",
    )
    draw.text(
        (CANVAS_W / 2, 76),
        "Xcode code colors  ·  VS Code 2026 UI  ·  JetBrains IDEs",
        font=sub_font,
        fill=(96, 98, 106),
        anchor="mm",
    )

    draw_window(canvas, WIN_X[0], WIN_Y, "light", palette, vscode_ui)
    draw_window(canvas, WIN_X[1], WIN_Y, "dark", palette, vscode_ui)

    draw.text(
        (CANVAS_W / 2, 1038),
        "Code: Xcode 27.2 (27B52)  ·  UI: VS Code 1.149 2026 Light / Dark",
        font=footer_font,
        fill=(110, 112, 120),
        anchor="mm",
    )
    return canvas.convert("RGB")


def main() -> None:
    palette = load_palette()
    vscode_ui = json.loads(VSCODE_UI_PATH.read_text())
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    overview = make_overview(palette, vscode_ui)
    overview.save(OUT_DIR / "overview.png", optimize=True)
    overview.crop((20, 94, 850, 1022)).save(OUT_DIR / "light.png", optimize=True)
    overview.crop((830, 94, 1660, 1022)).save(OUT_DIR / "dark.png", optimize=True)
    print("Wrote preview/overview.png, preview/light.png, preview/dark.png")


if __name__ == "__main__":
    main()
