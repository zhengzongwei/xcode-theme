#!/usr/bin/env python3
"""Build the VS Code themes and JetBrains color schemes from the palette."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from jetbrains_scheme import build_scheme  # noqa: E402
from vscode_theme import build_theme  # noqa: E402

PALETTE_PATH = ROOT / "palette" / "xcode-27.2.json"
VSCODE_UI_PATH = ROOT / "palette" / "vscode-2026-ui.json"
VSCODE_DIR = ROOT / "vscode" / "themes"
JETBRAINS_DIR = ROOT / "jetbrains"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--palette", type=Path, default=PALETTE_PATH)
    parser.add_argument("--only", choices=("vscode", "jetbrains"), default=None)
    args = parser.parse_args(argv)

    palette = json.loads(args.palette.read_text())
    vscode_ui = json.loads(VSCODE_UI_PATH.read_text())
    version = palette.get("meta", {}).get("xcodeVersion", "27.2")
    VSCODE_DIR.mkdir(parents=True, exist_ok=True)
    JETBRAINS_DIR.mkdir(parents=True, exist_ok=True)

    if args.only in (None, "vscode"):
        for mode in ("light", "dark"):
            theme = build_theme(mode, palette, vscode_ui)
            path = VSCODE_DIR / f"xcode-{mode}-color-theme.json"
            path.write_text(json.dumps(theme, indent=2, ensure_ascii=False) + "\n")
            print(f"Wrote {path.relative_to(ROOT)}")

    if args.only in (None, "jetbrains"):
        for mode, label in (("light", "Light"), ("dark", "Dark")):
            scheme = build_scheme(mode, palette)
            path = JETBRAINS_DIR / f"xcode-{label.lower()}.icls"
            path.write_text(scheme)
            print(f"Wrote {path.relative_to(ROOT)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
