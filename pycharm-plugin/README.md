# PyCharm plugin source

Builds the PyCharm plugin that combines the built-in **Islands** UI with the
Xcode 27.2 editor color schemes.

## Build

```bash
python3 scripts/build_pycharm_plugin.py
```

The script copies the Xcode `.icls` schemes, writes two tiny UI theme
descriptors that inherit the built-in Islands themes via `parentTheme`, and
packages them:

```text
dist/xcode-theme-pycharm-plugin-1.0.1.zip
└── xcode-theme/
    ├── lib/xcode-theme-pycharm.jar
    └── LICENSE
    ├── META-INF/plugin.xml
    ├── META-INF/pluginIcon.svg
    ├── colorSchemes/xcode-theme-light.xml
    ├── colorSchemes/xcode-theme-dark.xml
    └── themes/xcode-theme-islands-light.theme.json
        themes/xcode-theme-islands-dark.theme.json
```

## Install

PyCharm → Settings → Plugins → gear → **Install Plugin from Disk...** →
select the ZIP (or the `.jar` fallback) → restart → **Appearance** → Theme →
`Islands Light (xcode-theme)` / `Islands Dark (xcode-theme)`.

## Notes

- Requires PyCharm 2026.3 (build 263) with the Islands UI.
- The UI themes only reference the built-in Islands themes (`parentTheme`)
  and override `editorScheme`; no JetBrains theme assets are redistributed.
- The editor schemes are the same `xcode-theme` `.icls` files used by the
  standalone import, so both installation paths stay in sync.
