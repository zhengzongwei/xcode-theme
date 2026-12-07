#!/usr/bin/env python3
"""Build every distributable for all supported platforms.

Run from anywhere; the script uses its own location to find the project root.
Requires the checked-in palette files; no external tooling.
"""

from __future__ import annotations

import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"

STEPS = (
    ("Generate VS Code themes and JetBrains .icls", "build.py"),
    ("Package JetBrains .icls ZIP", "package_jetbrains_icls.py"),
    ("Package JetBrains Islands plugin", "build_jetbrains_plugin.py"),
    ("Generate Typora CSS and ZIP", "build_typora.py"),
    ("Package VS Code VSIX", "package_vsix.py"),
    ("Validate all artifacts", "validate.py"),
)


def main() -> int:
    for label, script in STEPS:
        print(f"\n==> [{datetime.now():%H:%M:%S}] {label} ({script})")
        subprocess.run(
            [sys.executable, str(SCRIPTS / script)],
            cwd=ROOT,
            check=True,
        )
    print("\nAll artifacts are in dist/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
