#!/usr/bin/env python3
"""Extract the resolved workbench colors of VS Code's 2026 Light/Dark themes.

VS Code 1.149 ships two new default themes in:

    Visual Studio Code.app/Contents/Resources/app/extensions/
        theme-defaults/themes/2026-light.json
        theme-defaults/themes/2026-dark.json

Each one uses ``include`` to inherit from ``light_modern`` / ``dark_modern``
and further down the chain.  This script resolves those includes and keeps only
the workbench ``colors`` map; the generated theme uses it as the UI layer and
overrides the code area with the Xcode palette.
"""

from __future__ import annotations

import argparse
import json
import plistlib
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "palette" / "vscode-2026-ui.json"
DEFAULT_APP = Path("/Applications/Visual Studio Code.app")


def normalize_color(value: str) -> str:
    if not isinstance(value, str):
        return value
    if re.fullmatch(r"#[0-9A-Fa-f]{3}", value):
        return "#" + "".join(ch * 2 for ch in value[1:]).upper()
    if re.fullmatch(r"#[0-9A-Fa-f]{4}", value):
        return "#" + "".join(ch * 2 for ch in value[1:]).upper()
    return value.upper() if value.startswith("#") else value


def app_version(app: Path) -> str:
    plist = app / "Contents" / "Info.plist"
    try:
        with plist.open("rb") as fh:
            return str(plistlib.load(fh).get("CFBundleShortVersionString", "unknown"))
    except (OSError, plistlib.InvalidFileException):
        return "unknown"


def resolve_theme(path: Path) -> dict[str, str]:
    data = json.loads(path.read_text())
    colors: dict[str, str] = {}
    include = data.get("include")
    if include:
        colors.update(resolve_theme((path.parent / include).resolve()))
    colors.update(
        {key: normalize_color(value) for key, value in data.get("colors", {}).items()}
    )
    return colors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app", type=Path, default=DEFAULT_APP)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)

    themes = (
        args.app
        / "Contents"
        / "Resources"
        / "app"
        / "extensions"
        / "theme-defaults"
        / "themes"
    )
    light_path = themes / "2026-light.json"
    dark_path = themes / "2026-dark.json"
    for path in (light_path, dark_path):
        if not path.is_file():
            raise SystemExit(
                f"Could not find {path}. VS Code 2026 themes are required."
            )

    palette = {
        "meta": {
            "name": "VS Code 2026 UI",
            "vscodeVersion": app_version(args.app),
            "source": [str(light_path), str(dark_path)],
            "generated": date.today().isoformat(),
            "notes": (
                "Resolved workbench colors (include chain merged) from VS Code's "
                "built-in 2026 Light and 2026 Dark themes."
            ),
        },
        "light": dict(sorted(resolve_theme(light_path).items())),
        "dark": dict(sorted(resolve_theme(dark_path).items())),
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(palette, indent=2, ensure_ascii=False) + "\n")
    print(
        f"Wrote {args.out} (VS Code {palette['meta']['vscodeVersion']}, "
        f"{len(palette['light'])}/{len(palette['dark'])} colors)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
