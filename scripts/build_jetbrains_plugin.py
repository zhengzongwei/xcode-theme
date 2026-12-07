#!/usr/bin/env python3
"""Build the JetBrains IDE plugin: Islands UI themes + Xcode editor schemes.

The plugin is a plain JetBrains plugin ZIP (no Gradle needed):

    xcode-theme-jetbrains-plugin-1.0.2.zip
    └── xcode-theme/lib/xcode-theme-jetbrains.jar
        ├── META-INF/plugin.xml
        ├── colorSchemes/xcode-theme-light.xml
        ├── colorSchemes/xcode-theme-dark.xml
        └── themes/xcode-theme-islands-light.theme.json
            themes/xcode-theme-islands-dark.theme.json

The UI themes are tiny: they inherit the built-in Islands themes through
``parentTheme`` and only override the editor scheme.  This keeps the native
Islands chrome and follows the IDE's own Islands updates.
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JETBRAINS_DIR = ROOT / "jetbrains"
PLUGIN_DIR = ROOT / "jetbrains-plugin"
DIST_DIR = ROOT / "dist"
VERSION = "1.0.2"

THEMES = (
    {
        "name": "Islands Light (xcode-theme)",
        "dark": False,
        "author": "zhengzongwei",
        "parentTheme": "Islands Light",
        "editorScheme": "xcode-theme Light",
    },
    {
        "name": "Islands Dark (xcode-theme)",
        "dark": True,
        "author": "zhengzongwei",
        "parentTheme": "Islands Dark",
        "editorScheme": "xcode-theme Dark",
    },
)


def write_zip_entry(zf: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=(2026, 12, 3, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def main() -> int:
    themes_dir = PLUGIN_DIR / "themes"
    schemes_dir = PLUGIN_DIR / "colorSchemes"
    themes_dir.mkdir(parents=True, exist_ok=True)
    schemes_dir.mkdir(parents=True, exist_ok=True)

    # Copy the editor schemes under the names referenced by bundledColorScheme.
    for mode in ("Light", "Dark"):
        source = JETBRAINS_DIR / f"xcode-theme {mode}.icls"
        target = schemes_dir / f"xcode-theme-{mode.lower()}.xml"
        target.write_bytes(source.read_bytes())

    # UI themes only add the Xcode editor scheme to the built-in Islands theme.
    for theme, mode in ((THEMES[0], "light"), (THEMES[1], "dark")):
        target = themes_dir / f"xcode-theme-islands-{mode}.theme.json"
        target.write_text(json.dumps(theme, indent=2) + "\n")

    jar_buffer = Path("/tmp/xcode-theme-jetbrains.jar")
    with zipfile.ZipFile(jar_buffer, "w", zipfile.ZIP_DEFLATED) as jar:
        write_zip_entry(jar, "META-INF/plugin.xml", (PLUGIN_DIR / "META-INF/plugin.xml").read_bytes())
        for icon in ("pluginIcon.svg", "pluginIcon_dark.svg"):
            write_zip_entry(jar, f"META-INF/{icon}", (PLUGIN_DIR / "META-INF" / icon).read_bytes())
        for mode in ("light", "dark"):
            write_zip_entry(
                jar,
                f"colorSchemes/xcode-theme-{mode}.xml",
                (schemes_dir / f"xcode-theme-{mode}.xml").read_bytes(),
            )
            write_zip_entry(
                jar,
                f"themes/xcode-theme-islands-{mode}.theme.json",
                (themes_dir / f"xcode-theme-islands-{mode}.theme.json").read_bytes(),
            )

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out = DIST_DIR / f"xcode-theme-jetbrains-plugin-{VERSION}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        # JetBrains expects a plugin directory at the archive root.
        write_zip_entry(
            zf,
            "xcode-theme/lib/xcode-theme-jetbrains.jar",
            jar_buffer.read_bytes(),
        )
        write_zip_entry(zf, "xcode-theme/LICENSE", (ROOT / "LICENSE").read_bytes())

    # Also ship the bare plugin JAR: "Install Plugin from Disk" accepts both
    # ZIP and JAR, and the JAR is a useful fallback for older installers.
    jar_out = DIST_DIR / f"xcode-theme-jetbrains-plugin-{VERSION}.jar"
    jar_out.write_bytes(jar_buffer.read_bytes())

    jar_buffer.unlink(missing_ok=True)
    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
