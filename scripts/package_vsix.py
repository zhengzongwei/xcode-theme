#!/usr/bin/env python3
"""Package the VS Code extension folder into a .vsix archive.

The archive is built without any external tooling so that packaging works in a
clean checkout.  It follows the Open Packaging Conventions layout used by
VS Code: ``[Content_Types].xml``, ``extension.vsixmanifest`` and an
``extension/`` directory.
"""

from __future__ import annotations

import json
import shutil
import zipfile
from datetime import datetime
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
EXT_DIR = ROOT / "vscode"
DIST_DIR = ROOT / "dist"
PREVIEW_DIR = ROOT / "preview"


def _write_zip_entry(zf: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, date_time=datetime.now().timetuple()[:6])
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def _manifest(package: dict) -> str:
    version = package["version"]
    engine = package["engines"]["vscode"]
    return f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{escape(package['name'])}" Version="{escape(version)}" Publisher="{escape(package['publisher'])}" />
    <DisplayName>{escape(package['displayName'])}</DisplayName>
    <Description xml:space="preserve">{escape(package['description'])}</Description>
    <Tags>{escape(','.join(package.get('keywords', [])))}</Tags>
    <Categories>{escape(', '.join(package.get('categories', [])))}</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{escape(engine)}" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui" />
      <Property Id="Microsoft.VisualStudio.Code.LocalizedLanguages" Value="" />
    </Properties>
    <Icon>extension/icon.png</Icon>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Changelog" Path="extension/CHANGELOG.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/icon.png" Addressable="true" />
  </Assets>
</PackageManifest>
"""


CONTENT_TYPES = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json" />
  <Default Extension=".vsixmanifest" ContentType="text/xml" />
  <Default Extension=".md" ContentType="text/markdown" />
  <Default Extension=".png" ContentType="image/png" />
  <Default Extension=".txt" ContentType="text/plain" />
</Types>
"""


def sync_preview_images() -> None:
    """Copy preview PNGs into the extension so the packaged README renders."""
    target = EXT_DIR / "images"
    target.mkdir(parents=True, exist_ok=True)
    for name in ("overview.png", "light.png", "dark.png", "vscode-light.png", "vscode-dark.png"):
        source = PREVIEW_DIR / name
        if source.is_file():
            shutil.copy2(source, target / name)


def main() -> int:
    package = json.loads((EXT_DIR / "package.json").read_text())
    sync_preview_images()

    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out = DIST_DIR / f"{package['name']}-{package['version']}.vsix"

    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        _write_zip_entry(zf, "[Content_Types].xml", CONTENT_TYPES.encode())
        _write_zip_entry(zf, "extension.vsixmanifest", _manifest(package).encode())

        files = [
            EXT_DIR / "package.json",
            EXT_DIR / "README.md",
            EXT_DIR / "CHANGELOG.md",
            EXT_DIR / "icon.png",
        ]
        files += sorted((EXT_DIR / "themes").glob("*.json"))
        files += sorted((EXT_DIR / "images").glob("*.png"))
        for path in files:
            _write_zip_entry(zf, f"extension/{path.relative_to(EXT_DIR)}", path.read_bytes())

        license_path = ROOT / "LICENSE"
        if license_path.is_file():
            _write_zip_entry(zf, "extension/LICENSE", license_path.read_bytes())

    print(f"Wrote {out.relative_to(ROOT)} ({out.stat().st_size / 1024:.1f} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
