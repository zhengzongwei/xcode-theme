#!/usr/bin/env python3
"""Package the JetBrains editor color schemes into a small ZIP."""

from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JETBRAINS_DIR = ROOT / "jetbrains"
DIST_DIR = ROOT / "dist"

INSTALL = """xcode-theme for JetBrains IDEs
==========================================

Files
-----
xcode-light.icls  (parent: Default)
xcode-dark.icls   (parent: Darcula)

Install (editor color scheme only)
-------------------------------------
1. Open Settings / Preferences (macOS: Cmd+,).
2. Go to Editor -> Color Scheme.
3. Click the gear icon next to the Scheme dropdown and choose "Import Scheme...".
4. Select one of the .icls files, confirm, then repeat for the other file.
5. Choose "xcode-light" or "xcode-dark" in the Scheme dropdown.
6. Apply / OK.

Switch light and dark manually under Editor -> Color Scheme.

Recommended font: SF Mono or Menlo, 13 px, line spacing 1.1.

Colors are extracted from Xcode 27.2 (27B52) Default (Light) / Default (Dark).
Unofficial project, not affiliated with Apple. MIT licensed.
"""


def main() -> int:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out = DIST_DIR / "xcode-theme-icls.zip"

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(JETBRAINS_DIR / "xcode-light.icls", "xcode-light.icls")
        zf.write(JETBRAINS_DIR / "xcode-dark.icls", "xcode-dark.icls")
        zf.writestr("INSTALL.txt", INSTALL)
        zf.write(ROOT / "LICENSE", "LICENSE")
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
