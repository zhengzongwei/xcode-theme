#!/usr/bin/env python3
"""Package the JetBrains color schemes into a small ZIP for sharing."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PYCHARM_DIR = ROOT / "pycharm"
DIST_DIR = ROOT / "dist"

INSTALL = """Xcode 27.2 for PyCharm / JetBrains IDEs
==========================================

Files
-----
Xcode 27.2 Light.icls   (parent: Default)
Xcode 27.2 Dark.icls    (parent: Darcula)

Install
-------
1. Open Settings / Preferences (macOS: Cmd+,).
2. Go to Editor -> Color Scheme.
3. Click the gear icon next to the Scheme dropdown and choose "Import Scheme...".
4. Select one of the .icls files, confirm, then repeat for the other file.
5. Choose "Xcode 27.2 Light" or "Xcode 27.2 Dark" in the Scheme dropdown.
6. Apply / OK.

Switch light and dark manually under Editor -> Color Scheme.

Recommended font: SF Mono or Menlo, 13 px, line spacing 1.1.

Colors are extracted from Xcode 27.2 (27B52) Default (Light) / Default (Dark).
Unofficial project, not affiliated with Apple. MIT licensed.
"""


def main() -> int:
    palette = json.loads((ROOT / "palette" / "xcode-27.2.json").read_text())
    version = palette.get("meta", {}).get("xcodeVersion", "27.2")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out = DIST_DIR / f"xcode-{version}-theme-pycharm.zip"

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(PYCHARM_DIR / f"Xcode {version} Light.icls", f"Xcode {version} Light.icls")
        zf.write(PYCHARM_DIR / f"Xcode {version} Dark.icls", f"Xcode {version} Dark.icls")
        zf.writestr("INSTALL.txt", INSTALL)
        zf.write(ROOT / "LICENSE", "LICENSE")
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
