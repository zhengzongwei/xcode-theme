#!/usr/bin/env python3
"""Build the Typora light/dark CSS themes and a shareable ZIP."""

from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from typora_theme import build_css  # noqa: E402

TYPORA_DIR = ROOT / "typora"
DIST_DIR = ROOT / "dist"
PALETTE = ROOT / "palette" / "xcode-27.2.json"
VSCODE_UI = ROOT / "palette" / "vscode-2026-ui.json"


def write_zip_entry(zf: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=(2026, 12, 7, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def main() -> int:
    palette = json.loads(PALETTE.read_text())
    vscode_ui = json.loads(VSCODE_UI.read_text())
    TYPORA_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("light", "dark"):
        css = build_css(mode, palette, vscode_ui)
        path = TYPORA_DIR / f"xcode-theme-{mode}.css"
        path.write_text(css)
        print(f"Wrote {path.relative_to(ROOT)}")

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out = DIST_DIR / "xcode-theme-typora.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in ("xcode-theme-light.css", "xcode-theme-dark.css"):
            write_zip_entry(zf, name, (TYPORA_DIR / name).read_bytes())
        write_zip_entry(zf, "README.md", (TYPORA_DIR / "README.md").read_bytes())
        write_zip_entry(zf, "LICENSE", (ROOT / "LICENSE").read_bytes())
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
