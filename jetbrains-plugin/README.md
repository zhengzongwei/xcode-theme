# JetBrains plugin source

Builds the plugin that combines the built-in **Islands** UI themes with the
Xcode 27.2 editor color schemes. The same plugin targets PyCharm, IntelliJ IDEA,
GoLand, WebStorm, CLion and other 2026.3 JetBrains IDEs.

## Build

```bash
python3 scripts/build_jetbrains_plugin.py
```

The script copies the Xcode `.icls` schemes, writes two tiny UI theme
descriptors that inherit the built-in Islands themes via `parentTheme`, and
packages them as both a plugin ZIP and a bare JAR:

```text
dist/xcode-theme-jetbrains-plugin-1.0.2.zip
└── xcode-theme/
    ├── lib/xcode-theme-jetbrains.jar
    └── LICENSE

dist/xcode-theme-jetbrains-plugin-1.0.2.jar   (fallback)
```

## Install

Settings → Plugins → gear → **Install Plugin from Disk...** → select the ZIP
(or the JAR fallback) → restart → **Appearance** → Theme →
`Islands Light (xcode-theme)` / `Islands Dark (xcode-theme)`.

## Notes

- Requires a 2026.3 JetBrains IDE (build 263) with the Islands UI.
- The UI themes only reference the built-in Islands themes (`parentTheme`) and
  override `editorScheme`; no JetBrains theme assets are redistributed.
- The editor schemes are the same `xcode-theme` `.icls` files used by the
  standalone import. Python-only attributes are ignored by other IDE products.
