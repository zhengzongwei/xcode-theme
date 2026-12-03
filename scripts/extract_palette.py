#!/usr/bin/env python3
"""Extract the Xcode 27.2 "Default (Light)" / "Default (Dark)" colors.

Xcode ships its built-in themes as property lists inside the app bundle:

    Xcode.app/Contents/SharedFrameworks/DVTUserInterfaceKit.framework/
        Versions/A/Resources/FontAndColorThemes/Default (Light).xccolortheme
        Versions/A/Resources/FontAndColorThemes/Default (Dark).xccolortheme

This script converts those files into the canonical palette used by the
generators in this repository.  Colours with an alpha channel are composited
over the editor background so that every value can be consumed by editors
that do not support alpha (JetBrains .icls, for example).
"""

from __future__ import annotations

import argparse
import json
import plistlib
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "palette" / "xcode-27.2.json"

# Xcode syntax token -> semantic role used by the generators.
ROLE_KEYS: dict[str, str] = {
    "plain": "xcode.syntax.plain",
    "keyword": "xcode.syntax.keyword",
    "string": "xcode.syntax.string",
    "character": "xcode.syntax.character",
    "number": "xcode.syntax.number",
    "comment": "xcode.syntax.comment",
    "docComment": "xcode.syntax.comment.doc",
    "docKeyword": "xcode.syntax.comment.doc.keyword",
    "mark": "xcode.syntax.mark",
    "markupCode": "xcode.syntax.markup.code",
    "markupAside": "xcode.syntax.markup.aside.kind",
    "attribute": "xcode.syntax.attribute",
    "url": "xcode.syntax.url",
    "preprocessor": "xcode.syntax.preprocessor",
    "macro": "xcode.syntax.identifier.macro",
    "type": "xcode.syntax.identifier.type",
    "typeSystem": "xcode.syntax.identifier.type.system",
    "class": "xcode.syntax.identifier.class",
    "classSystem": "xcode.syntax.identifier.class.system",
    "function": "xcode.syntax.identifier.function",
    "functionSystem": "xcode.syntax.identifier.function.system",
    "variable": "xcode.syntax.identifier.variable",
    "variableSystem": "xcode.syntax.identifier.variable.system",
    "constant": "xcode.syntax.identifier.constant",
    "constantSystem": "xcode.syntax.identifier.constant.system",
    "declarationType": "xcode.syntax.declaration.type",
    "declarationOther": "xcode.syntax.declaration.other",
}

EDITOR_KEYS: dict[str, str] = {
    "background": "DVTSourceTextBackground",
    "currentLine": "DVTSourceTextCurrentLineHighlightColor",
    "selection": "DVTSourceTextSelectionColor",
    "invisibles": "DVTSourceTextInvisiblesColor",
    "blockDim": "DVTSourceTextBlockDimBackgroundColor",
}

UI_KEYS: dict[str, str] = {
    "consoleBackground": "DVTConsoleTextBackgroundColor",
    "consoleText": "DVTConsoleDebuggerOutputTextColor",
    "consolePrompt": "DVTConsoleDebuggerPromptTextColor",
    "consoleSelection": "DVTConsoleTextSelectionColor",
    "markupBackground": "DVTMarkupTextBackgroundColor",
    "markupBorder": "DVTMarkupTextBorderColor",
    "markupLink": "DVTMarkupTextLinkColor",
    "markupText": "DVTMarkupTextNormalColor",
    "markupEmphasis": "DVTMarkupTextEmphasisColor",
    "markupInlineCode": "DVTMarkupTextInlineCodeColor",
    "scrollbarError": "DVTScrollbarMarkerErrorColor",
    "scrollbarWarning": "DVTScrollbarMarkerWarningColor",
    "scrollbarAnalyzer": "DVTScrollbarMarkerAnalyzerColor",
    "scrollbarRuntimeIssue": "DVTScrollbarMarkerRuntimeIssueColor",
    "scrollbarDiff": "DVTScrollbarMarkerDiffColor",
    "scrollbarDiffConflict": "DVTScrollbarMarkerDiffConflictColor",
    "scrollbarBreakpoint": "DVTScrollbarMarkerBreakpointColor",
}


def xcode_app_from_developer_dir() -> Path:
    try:
        developer = subprocess.check_output(
            ["xcode-select", "-p"], text=True, stderr=subprocess.DEVNULL
        ).strip()
    except (OSError, subprocess.CalledProcessError):
        developer = "/Applications/Xcode.app/Contents/Developer"
    # .../Xcode.app/Contents/Developer -> .../Xcode.app
    p = Path(developer).resolve()
    for parent in [p, *p.parents]:
        if parent.suffix == ".app":
            return parent
    return Path("/Applications/Xcode.app")


def theme_dir(app: Path) -> Path:
    preferred = (
        app
        / "Contents/SharedFrameworks/DVTUserInterfaceKit.framework"
        / "Versions/A/Resources/FontAndColorThemes"
    )
    if (preferred / "Default (Light).xccolortheme").is_file():
        return preferred
    matches = sorted(
        app.glob(
            "Contents/SharedFrameworks/*/Versions/A/Resources/"
            "FontAndColorThemes/Default (Light).xccolortheme"
        )
    )
    if not matches:
        raise FileNotFoundError("Could not find Xcode's built-in FontAndColorThemes")
    return matches[0].parent


def parse_rgba(value: str) -> tuple[tuple[float, float, float], float]:
    parts = [float(p) for p in value.split()]
    if len(parts) == 3:
        parts.append(1.0)
    if len(parts) != 4:
        raise ValueError(f"Unsupported colour value: {value!r}")
    return (parts[0], parts[1], parts[2]), parts[3]


def to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def composite(rgba: str, background: str) -> str:
    (r, g, b), alpha = parse_rgba(rgba)
    (br, bg, bb), _ = parse_rgba(background)
    out = []
    for channel, base in ((r, br), (g, bg), (b, bb)):
        value = channel * alpha + base * (1.0 - alpha)
        out.append(max(0, min(255, int(value * 255.0 + 0.5))))
    return to_hex(tuple(out))


def xcode_version(app: Path) -> tuple[str, str]:
    try:
        out = subprocess.check_output(
            ["xcodebuild", "-version"], text=True, stderr=subprocess.DEVNULL
        )
    except (OSError, subprocess.CalledProcessError):
        return "unknown", "unknown"
    version = build = "unknown"
    for line in out.splitlines():
        if line.startswith("Xcode "):
            version = line.split()[1]
        elif line.startswith("Build version "):
            build = line.split()[-1]
    return version, build


def extract_theme(path: Path) -> dict:
    with path.open("rb") as fh:
        data = plistlib.load(fh)
    background = data[EDITOR_KEYS["background"]]
    syntax = data["DVTSourceTextSyntaxColors"]
    roles = {role: composite(syntax[key], background) for role, key in ROLE_KEYS.items()}
    editor = {
        role: composite(data[key], background) for role, key in EDITOR_KEYS.items()
    }
    ui = {role: composite(data[key], background) for role, key in UI_KEYS.items()}
    return {"roles": roles, "editor": editor, "ui": ui}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--xcode", type=Path, default=None, help="path to Xcode.app")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)

    app = args.xcode or xcode_app_from_developer_dir()
    themes = theme_dir(app)
    version, build = xcode_version(app)

    palette = {
        "meta": {
            "name": "Xcode Default",
            "xcodeVersion": version,
            "xcodeBuild": build,
            "source": [
                str(themes / "Default (Light).xccolortheme"),
                str(themes / "Default (Dark).xccolortheme"),
            ],
            "generated": date.today().isoformat(),
            "notes": (
                "Colors extracted from Xcode's built-in Default themes. "
                "Alpha values are composited over the editor background."
            ),
        },
        "sourceKeys": {"roles": ROLE_KEYS, "editor": EDITOR_KEYS, "ui": UI_KEYS},
        "themes": {
            "light": extract_theme(themes / "Default (Light).xccolortheme"),
            "dark": extract_theme(themes / "Default (Dark).xccolortheme"),
        },
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(palette, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {args.out} (Xcode {version} {build})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
