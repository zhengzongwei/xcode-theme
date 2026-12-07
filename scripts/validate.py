#!/usr/bin/env python3
"""Validate the generated themes, schemes and VSIX archive."""

from __future__ import annotations

import io
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette" / "xcode-27.2.json"
VSCODE_DIR = ROOT / "vscode"
VSCODE_UI_PATH = ROOT / "palette" / "vscode-2026-ui.json"
JETBRAINS_DIR = ROOT / "jetbrains"
TYPORA_DIR = ROOT / "typora"
DIST_DIR = ROOT / "dist"

HEX_COLOR = re.compile(r"^#?(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$")
XML_COLOR = re.compile(r"^(?:[0-9A-Fa-f]{6}|[0-9A-Fa-f]{8})$")

errors: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def load_json_strict(path: Path) -> Any:
    def hook(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
        result: dict[str, Any] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate key {key!r}")
            result[key] = value
        return result

    return json.loads(path.read_text(), object_pairs_hook=hook)


def validate_palette() -> dict:
    palette = load_json_strict(PALETTE_PATH)
    meta = palette.get("meta", {})
    check(meta.get("xcodeVersion") == "27.2", "palette was not extracted from Xcode 27.2")
    check(meta.get("xcodeBuild") == "27B52", "unexpected Xcode build number")

    anchors = {
        ("light", "roles", "keyword"): "#9B2393",
        ("dark", "roles", "keyword"): "#FC5FA3",
        ("light", "roles", "string"): "#C41A16",
        ("dark", "roles", "string"): "#FC6A5D",
        ("light", "editor", "background"): "#FFFFFF",
        ("dark", "editor", "background"): "#1F1F24",
    }
    for (mode, group, key), expected in anchors.items():
        actual = palette["themes"][mode][group][key]
        check(actual == expected, f"palette {mode}/{group}/{key} is {actual}, expected {expected}")

    required_roles = {
        "plain",
        "keyword",
        "string",
        "character",
        "number",
        "comment",
        "docComment",
        "docKeyword",
        "type",
        "typeSystem",
        "class",
        "classSystem",
        "function",
        "functionSystem",
        "variable",
        "variableSystem",
        "constant",
        "constantSystem",
        "attribute",
        "preprocessor",
        "macro",
        "markupCode",
        "markupAside",
        "url",
    }
    for mode in ("light", "dark"):
        missing = required_roles - set(palette["themes"][mode]["roles"])
        check(not missing, f"palette {mode} is missing roles: {sorted(missing)}")
        for group in ("roles", "editor", "ui"):
            for key, value in palette["themes"][mode][group].items():
                check(
                    isinstance(value, str) and HEX_COLOR.match(value) is not None,
                    f"invalid palette colour {mode}/{group}/{key}: {value!r}",
                )
    return palette


def validate_vscode_ui() -> dict:
    ui = load_json_strict(VSCODE_UI_PATH)
    meta = ui.get("meta", {})
    check(meta.get("name") == "VS Code 2026 UI", "VS Code UI palette must come from the 2026 themes")
    check(bool(meta.get("vscodeVersion")), "VS Code UI palette is missing its version")
    for mode in ("light", "dark"):
        colors = ui.get(mode, {})
        check(len(colors) > 300, f"VS Code UI palette {mode} has too few colours")
        for key, value in colors.items():
            check(
                isinstance(value, str) and HEX_COLOR.match(value) is not None,
                f"invalid VS Code UI colour {mode}/{key}={value!r}",
            )
        for required in (
            "sideBar.background",
            "activityBar.background",
            "titleBar.activeBackground",
            "statusBar.background",
            "panel.background",
            "tab.inactiveBackground",
            "focusBorder",
        ):
            check(required in colors, f"VS Code UI palette {mode} is missing {required}")
    return ui


def validate_vscode(palette: dict, vscode_ui: dict) -> tuple[int, int]:
    theme_count = 0
    rule_count = 0
    for mode, label in (("light", "Light"), ("dark", "Dark")):
        path = VSCODE_DIR / "themes" / f"xcode-{mode}-color-theme.json"
        check(path.is_file(), f"missing VS Code theme {path.name}")
        if not path.is_file():
            continue
        theme = load_json_strict(path)
        theme_count += 1

        check(theme.get("type") == mode, f"{path.name}: type must be {mode!r}")
        check(theme.get("name") == f"xcode-theme {label}", f"{path.name}: unexpected theme name")
        check(theme.get("semanticHighlighting") is True, f"{path.name}: semanticHighlighting must be true")

        colors = theme.get("colors", {})
        check(isinstance(colors, dict) and len(colors) > 100, f"{path.name}: too few workbench colours")
        for key, value in colors.items():
            check(
                isinstance(value, str) and HEX_COLOR.match(value) is not None,
                f"{path.name}: invalid colour {key}={value!r}",
            )
        required_colors = {
            "editor.background",
            "editor.foreground",
            "editor.lineHighlightBackground",
            "editor.selectionBackground",
            "editorLineNumber.foreground",
            "editorCursor.foreground",
            "activityBar.background",
            "sideBar.background",
            "statusBar.background",
            "tab.activeBackground",
            "tab.inactiveBackground",
            "panel.background",
            "terminal.background",
            "terminal.foreground",
            "list.activeSelectionBackground",
            "input.background",
            "badge.background",
        }
        missing_colors = required_colors - set(colors)
        check(not missing_colors, f"{path.name}: missing colours: {sorted(missing_colors)}")
        check(
            colors.get("editor.background") == palette["themes"][mode]["editor"]["background"],
            f"{path.name}: editor.background does not match the Xcode palette",
        )
        check(
            colors.get("editor.foreground") == palette["themes"][mode]["roles"]["plain"],
            f"{path.name}: editor.foreground does not match the Xcode palette",
        )
        check(
            colors.get("editor.lineHighlightBackground") == palette["themes"][mode]["editor"]["currentLine"],
            f"{path.name}: editor.lineHighlightBackground does not match the Xcode palette",
        )
        check(
            colors.get("editor.selectionBackground") == palette["themes"][mode]["editor"]["selection"],
            f"{path.name}: editor.selectionBackground does not match the Xcode palette",
        )
        check(
            colors.get("terminal.background") == palette["themes"][mode]["editor"]["background"],
            f"{path.name}: terminal.background must match the Xcode editor background",
        )
        for ui_key in (
            "sideBar.background",
            "activityBar.background",
            "titleBar.activeBackground",
            "statusBar.background",
            "panel.background",
            "tab.inactiveBackground",
        ):
            check(
                colors.get(ui_key) == vscode_ui[mode].get(ui_key),
                f"{path.name}: {ui_key} must come from the VS Code 2026 UI",
            )

        token_colors = theme.get("tokenColors", [])
        check(isinstance(token_colors, list) and len(token_colors) > 30, f"{path.name}: too few token rules")
        rule_count += len(token_colors)
        scopes: set[str] = set()
        foreground_by_scope: dict[str, str] = {}
        for rule in token_colors:
            check(isinstance(rule.get("scope"), list), f"{path.name}: token rule without scope list")
            rule_scopes = rule.get("scope", [])
            check(bool(rule_scopes), f"{path.name}: token rule has an empty scope list")
            scopes.update(rule_scopes)
            settings = rule.get("settings", {})
            foreground = settings.get("foreground")
            check(
                foreground is None or (isinstance(foreground, str) and HEX_COLOR.match(foreground)),
                f"{path.name}: invalid token colour {foreground!r}",
            )
            if isinstance(foreground, str):
                for scope in rule_scopes:
                    foreground_by_scope[scope] = foreground
        required_scopes = {
            "comment",
            "keyword",
            "string",
            "constant.numeric",
            "entity.name.function",
            "entity.name.type",
            "variable",
            "entity.other.attribute-name",
            "invalid",
            "markup.heading",
            "support.type",
        }
        missing_scopes = required_scopes - scopes
        check(not missing_scopes, f"{path.name}: missing token scopes: {sorted(missing_scopes)}")

        palette_roles = palette["themes"][mode]["roles"]
        expected_scope_colours = {
            "comment": palette_roles["comment"],
            "keyword": palette_roles["keyword"],
            "string": palette_roles["string"],
            "constant.numeric": palette_roles["number"],
            "entity.name.type": palette_roles["type"],
            "entity.name.function": palette_roles["function"],
            "variable": palette_roles["variable"],
            "entity.other.attribute-name": palette_roles["attribute"],
            "support.type": palette_roles["typeSystem"],
            "support.constant": palette_roles["constantSystem"],
            "entity.name.tag": palette_roles["keyword"],
            "support.type.property-name.json": palette_roles["attribute"],
        }
        for scope, expected in expected_scope_colours.items():
            actual = foreground_by_scope.get(scope)
            check(
                actual == expected,
                f"{path.name}: token {scope} is {actual}, expected {expected}",
            )

        semantic = theme.get("semanticTokenColors", {})
        for token_type in ("namespace", "type", "class", "function", "variable", "property", "keyword", "string", "comment", "decorator"):
            check(token_type in semantic, f"{path.name}: missing semantic token {token_type}")
        expected_semantic = {
            "type": palette_roles["type"],
            "type.defaultLibrary": palette_roles["typeSystem"],
            "function": palette_roles["function"],
            "function.defaultLibrary": palette_roles["functionSystem"],
            "variable": palette_roles["variable"],
            "property": palette_roles["variable"],
            "keyword": palette_roles["keyword"],
            "string": palette_roles["string"],
            "comment": palette_roles["comment"],
            "decorator": palette_roles["attribute"],
        }
        for token_type, expected in expected_semantic.items():
            check(
                semantic.get(token_type) == expected,
                f"{path.name}: semantic token {token_type} is {semantic.get(token_type)!r}, expected {expected}",
            )
    return theme_count, rule_count


def validate_icls(palette: dict) -> tuple[int, int]:
    scheme_count = 0
    attribute_count = 0
    names: set[str] = set()
    for mode, label, parent in (("light", "Light", "Default"), ("dark", "Dark", "Darcula")):
        path = JETBRAINS_DIR / f"xcode-theme {label}.icls"
        check(path.is_file(), f"missing JetBrains scheme {path.name}")
        if not path.is_file():
            continue
        root = ET.parse(path).getroot()
        scheme_count += 1
        check(root.tag == "scheme", f"{path.name}: root element must be <scheme>")
        check(root.get("name") == f"xcode-theme {label}", f"{path.name}: unexpected scheme name")
        check(root.get("parent_scheme") == parent, f"{path.name}: parent_scheme must be {parent}")
        check(root.get("name") not in names, f"{path.name}: duplicate scheme name")
        names.add(root.get("name", ""))

        colors_el = root.find("colors")
        attrs_el = root.find("attributes")
        check(colors_el is not None, f"{path.name}: missing <colors>")
        check(attrs_el is not None, f"{path.name}: missing <attributes>")
        if colors_el is None or attrs_el is None:
            continue

        colors: dict[str, str] = {}
        for option in colors_el.findall("option"):
            key = option.get("name", "")
            value = option.get("value", "")
            check(key not in colors, f"{path.name}: duplicate colour {key}")
            colors[key] = value
            check(XML_COLOR.match(value) is not None, f"{path.name}: invalid colour {key}={value!r}")

        attributes: dict[str, dict[str, str]] = {}
        for option in attrs_el.findall("option"):
            name = option.get("name", "")
            check(name not in attributes, f"{path.name}: duplicate attribute {name}")
            value: dict[str, str] = {}
            for child in option.iter("option"):
                child_name = child.get("name")
                if child_name:
                    value[child_name] = child.get("value", "")
            attributes[name] = value
            for color_name in ("FOREGROUND", "BACKGROUND", "EFFECT_COLOR"):
                if color_name in value:
                    check(
                        XML_COLOR.match(value[color_name]) is not None,
                        f"{path.name}: invalid {name}/{color_name}={value[color_name]!r}",
                    )
        attribute_count += len(attributes)
        check(len(colors) > 50, f"{path.name}: too few editor colours")
        check(len(attributes) > 80, f"{path.name}: too few text attributes")

        for required in (
            "TEXT",
            "DEFAULT_KEYWORD",
            "DEFAULT_STRING",
            "DEFAULT_NUMBER",
            "DEFAULT_LINE_COMMENT",
            "DEFAULT_CLASS_NAME",
            "DEFAULT_FUNCTION_DECLARATION",
            "DEFAULT_LOCAL_VARIABLE",
            "DEFAULT_PARAMETER",
            "DEFAULT_METADATA",
            "PY.KEYWORD",
            "PY.BUILTIN_NAME",
            "PY.FUNCTION_CALL",
            "PY.CLASS_DEFINITION",
            "PY.DECORATOR",
            "PY.SELF_PARAMETER",
        ):
            check(required in attributes, f"{path.name}: missing attribute {required}")

        check(
            attributes.get("TEXT", {}).get("BACKGROUND") == palette["themes"][mode]["editor"]["background"].lstrip("#"),
            f"{path.name}: TEXT background does not match the Xcode palette",
        )
        check(
            attributes.get("DEFAULT_KEYWORD", {}).get("FOREGROUND") == palette["themes"][mode]["roles"]["keyword"].lstrip("#"),
            f"{path.name}: DEFAULT_KEYWORD does not match the Xcode palette",
        )
        check(
            colors.get("SELECTION_BACKGROUND") == palette["themes"][mode]["editor"]["selection"].lstrip("#"),
            f"{path.name}: SELECTION_BACKGROUND does not match the Xcode palette",
        )
        check(
            colors.get("CARET_ROW_COLOR") == palette["themes"][mode]["editor"]["currentLine"].lstrip("#"),
            f"{path.name}: CARET_ROW_COLOR does not match the Xcode palette",
        )
        check(
            attributes.get("PY.BUILTIN_NAME", {}).get("FOREGROUND") == palette["themes"][mode]["roles"]["functionSystem"].lstrip("#"),
            f"{path.name}: PY.BUILTIN_NAME does not match the Xcode palette",
        )
        expected_attributes = {
            "TEXT": ("FOREGROUND", "plain"),
            "DEFAULT_STRING": ("FOREGROUND", "string"),
            "DEFAULT_NUMBER": ("FOREGROUND", "number"),
            "DEFAULT_CLASS_NAME": ("FOREGROUND", "type"),
            "DEFAULT_FUNCTION_CALL": ("FOREGROUND", "function"),
            "DEFAULT_LOCAL_VARIABLE": ("FOREGROUND", "variable"),
            "DEFAULT_METADATA": ("FOREGROUND", "attribute"),
            "DEFAULT_DOC_COMMENT_TAG": ("FOREGROUND", "docKeyword"),
            "PY.KEYWORD": ("FOREGROUND", "keyword"),
            "PY.CLASS_DEFINITION": ("FOREGROUND", "type"),
            "PY.DECORATOR": ("FOREGROUND", "attribute"),
            "PY.SELF_PARAMETER": ("FOREGROUND", "keyword"),
            "PY.LOCAL_VARIABLE": ("FOREGROUND", "variable"),
        }
        for attribute_name, (attribute_key, role_name) in expected_attributes.items():
            expected = palette["themes"][mode]["roles"][role_name]
            actual = attributes.get(attribute_name, {}).get(attribute_key)
            check(
                actual == expected.lstrip("#"),
                f"{path.name}: {attribute_name} is {actual}, expected {expected.lstrip('#')}",
            )
    return scheme_count, attribute_count


def validate_package() -> int:
    package = load_json_strict(VSCODE_DIR / "package.json")
    check(package.get("name") == "xcode-theme", "package.json: unexpected extension name")
    check(package.get("displayName") == "xcode-theme", "package.json: unexpected display name")
    check(package.get("icon") == "icon.png", "package.json: icon must be icon.png")
    check((VSCODE_DIR / "icon.png").is_file(), "package.json: icon.png is missing")
    check(
        isinstance(package.get("engines", {}).get("vscode"), str),
        "package.json: missing engines.vscode",
    )
    themes = package.get("contributes", {}).get("themes", [])
    check(len(themes) == 2, "package.json: expected exactly two contributed themes")
    labels = {"xcode-theme Light", "xcode-theme Dark"}
    for item in themes:
        check(item.get("label") in labels, f"package.json: unexpected theme label {item.get('label')!r}")
        path = (VSCODE_DIR / item.get("path", "")).resolve()
        check(path.is_file(), f"package.json: theme file is missing: {item.get('path')}")
    check(labels == {item.get("label") for item in themes}, "package.json: theme labels are incomplete")
    return len(themes)


def validate_vsix() -> str | None:
    candidates = sorted(DIST_DIR.glob("*.vsix"))
    if not candidates:
        return None
    path = candidates[-1]
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        for required in (
            "[Content_Types].xml",
            "extension.vsixmanifest",
            "extension/package.json",
            "extension/README.md",
            "extension/icon.png",
            "extension/themes/xcode-light-color-theme.json",
            "extension/themes/xcode-dark-color-theme.json",
            "extension/images/overview.png",
            "extension/images/light.png",
            "extension/images/dark.png",
        ):
            check(required in names, f"{path.name}: missing {required}")
        manifest = zf.read("extension.vsixmanifest").decode()
        package = json.loads(zf.read("extension/package.json"))
        check(f'Id="{package["name"]}"' in manifest, f"{path.name}: manifest id mismatch")
        check(f'Version="{package["version"]}"' in manifest, f"{path.name}: manifest version mismatch")
        check('Type="Microsoft.VisualStudio.Code.Manifest"' in manifest, f"{path.name}: manifest asset missing")
    return f"{path.name} ({path.stat().st_size / 1024:.1f} KiB)"


def validate_typora(palette: dict) -> str | None:
    required = (
        ":root",
        "--bg-color",
        "--xcode-keyword",
        "#write",
        "#typora-sidebar",
        ".md-fences",
        ".cm-s-inner .cm-keyword",
    )
    for mode in ("light", "dark"):
        path = TYPORA_DIR / f"xcode-theme-{mode}.css"
        check(path.is_file(), f"missing Typora theme {path.name}")
        if not path.is_file():
            continue
        text = path.read_text()
        for token in required:
            check(token in text, f"{path.name}: missing {token}")
        check("$" not in text, f"{path.name}: unresolved template placeholder")
        check(text.count("{") == text.count("}"), f"{path.name}: unbalanced braces")
        check(
            f"--bg-color: {palette['themes'][mode]['editor']['background']};" in text,
            f"{path.name}: background does not match the Xcode palette",
        )
        check(
            f"--xcode-keyword: {palette['themes'][mode]['roles']['keyword']};" in text,
            f"{path.name}: keyword color does not match the Xcode palette",
        )
        check(
            f"--xcode-string: {palette['themes'][mode]['roles']['string']};" in text,
            f"{path.name}: string color does not match the Xcode palette",
        )

    archive = DIST_DIR / "xcode-theme-typora.zip"
    check(archive.is_file(), "missing Typora theme ZIP")
    if archive.is_file():
        with zipfile.ZipFile(archive) as zf:
            names = set(zf.namelist())
            for name in (
                "xcode-theme-light.css",
                "xcode-theme-dark.css",
                "README.md",
                "LICENSE",
            ):
                check(name in names, f"{archive.name}: missing {name}")
        return f"{archive.name} ({archive.stat().st_size / 1024:.1f} KiB)"
    return None


def validate_jetbrains_icls() -> str | None:
    candidates = sorted(DIST_DIR.glob("xcode-theme-icls.zip"))
    if not candidates:
        return None
    path = candidates[-1]
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        for required in ("xcode-theme Light.icls", "xcode-theme Dark.icls", "INSTALL.txt", "LICENSE"):
            check(required in names, f"{path.name}: missing {required}")
        ET.fromstring(zf.read("xcode-theme Light.icls"))
        ET.fromstring(zf.read("xcode-theme Dark.icls"))
    return f"{path.name} ({path.stat().st_size / 1024:.1f} KiB)"


def validate_jetbrains_plugin() -> str | None:
    candidates = sorted(DIST_DIR.glob("xcode-theme-jetbrains-plugin-*.zip"))
    if not candidates:
        check(False, "missing JetBrains plugin ZIP")
        return None
    path = candidates[-1]
    jar_path = path.with_suffix(".jar")
    check(jar_path.is_file(), f"{path.name}: missing standalone JAR fallback")
    if jar_path.is_file():
        with zipfile.ZipFile(jar_path) as jar:
            check("META-INF/plugin.xml" in jar.namelist(), f"{jar_path.name}: missing plugin descriptor")
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        check("xcode-theme/lib/xcode-theme-jetbrains.jar" in names, f"{path.name}: missing plugin JAR")
        check("xcode-theme/LICENSE" in names, f"{path.name}: missing LICENSE")
        jar_bytes = zf.read("xcode-theme/lib/xcode-theme-jetbrains.jar")

    with zipfile.ZipFile(io.BytesIO(jar_bytes)) as jar:
        entries = set(jar.namelist())
        for required in (
            "META-INF/plugin.xml",
            "META-INF/pluginIcon.svg",
            "colorSchemes/xcode-theme-light.xml",
            "colorSchemes/xcode-theme-dark.xml",
            "themes/xcode-theme-islands-light.theme.json",
            "themes/xcode-theme-islands-dark.theme.json",
        ):
            check(required in entries, f"{path.name}: missing {required}")

        descriptor = ET.fromstring(jar.read("META-INF/plugin.xml"))
        check(descriptor.tag == "idea-plugin", f"{path.name}: invalid plugin descriptor")
        check(descriptor.findtext("id") == "com.zhengzongwei.xcode-theme", f"{path.name}: invalid plugin id")
        check(descriptor.findtext("name") == "xcode-theme", f"{path.name}: invalid plugin name")
        check(descriptor.findtext("version") == "1.0.2", f"{path.name}: invalid plugin version")
        idea_version = descriptor.find("idea-version")
        check(idea_version is not None and idea_version.get("since-build") == "263", f"{path.name}: invalid idea-version")

        schemes: set[str] = set()
        for exp in descriptor.iter():
            if exp.tag != "bundledColorScheme":
                continue
            scheme_id = exp.get("id", "")
            scheme_path = exp.get("path", "")
            schemes.add(scheme_id)
            scheme_entry = scheme_path.removeprefix("/") + ".xml"
            check(scheme_entry in entries, f"{path.name}: missing scheme {scheme_entry}")
            if scheme_entry in entries:
                scheme_root = ET.fromstring(jar.read(scheme_entry))
                check(
                    scheme_root.get("name") == scheme_id,
                    f"{path.name}: scheme id {scheme_id!r} != name {scheme_root.get('name')!r}",
                )
        check(schemes == {"xcode-theme Light", "xcode-theme Dark"}, f"{path.name}: unexpected bundled schemes")

        themes = []
        for exp in descriptor.iter():
            if exp.tag != "themeProvider":
                continue
            theme_path = exp.get("path", "").removeprefix("/")
            check(theme_path in entries, f"{path.name}: missing theme {theme_path}")
            check(exp.get("targetUi") == "islands", f"{path.name}: theme must target the Islands UI")
            if theme_path in entries:
                themes.append((theme_path, json.loads(jar.read(theme_path))))
        check(len(themes) == 2, f"{path.name}: expected two UI themes")
        for theme_path, theme in themes:
            mode = "light" if "light" in theme_path else "dark"
            expected_parent = "Islands Light" if mode == "light" else "Islands Dark"
            expected_scheme = f"xcode-theme {'Light' if mode == 'light' else 'Dark'}"
            check(theme.get("dark") is (mode == "dark"), f"{path.name}: wrong dark flag for {mode}")
            check(theme.get("parentTheme") == expected_parent, f"{path.name}: wrong parent theme for {mode}")
            check(theme.get("editorScheme") == expected_scheme, f"{path.name}: wrong editor scheme for {mode}")
            check(theme.get("name", "").endswith("(xcode-theme)"), f"{path.name}: wrong theme name for {mode}")
    return f"{path.name} ({path.stat().st_size / 1024:.1f} KiB)"


def main() -> int:
    palette = validate_palette()
    vscode_ui = validate_vscode_ui()
    theme_count, rule_count = validate_vscode(palette, vscode_ui)
    package_themes = validate_package()
    scheme_count, attribute_count = validate_icls(palette)
    vsix = validate_vsix()
    jetbrains_icls = validate_jetbrains_icls()
    jetbrains_plugin = validate_jetbrains_plugin()
    typora = validate_typora(palette)

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for error in errors:
            print(f"  - {error}")
        return 1

    print(f"Palette : Xcode {palette['meta']['xcodeVersion']} ({palette['meta']['xcodeBuild']})")
    print(
        f"VS Code : {theme_count} themes, {rule_count} token rules, {package_themes} contributed; "
        f"UI from VS Code {vscode_ui['meta']['vscodeVersion']}"
    )
    print(f"JetBrains: {scheme_count} schemes, {attribute_count} attributes")
    if vsix:
        print(f"VSIX    : {vsix}")
    if jetbrains_icls:
        print(f"JetBrains: {jetbrains_icls}")
    if jetbrains_plugin:
        print(f"JetBrains: {jetbrains_plugin}")
    if typora:
        print(f"Typora   : {typora}")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
