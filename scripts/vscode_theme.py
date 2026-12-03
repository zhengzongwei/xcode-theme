"""Generate VS Code colour themes from the extracted Xcode palette."""

from __future__ import annotations

from typing import Any


def _rgb(hex_color: str) -> tuple[int, int, int]:
    value = hex_color.lstrip("#")
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def _hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(*rgb)


def mix(fg: str, bg: str, amount: float) -> str:
    """Composite ``fg`` over ``bg`` at ``amount`` opacity."""
    fr, fg_, fb = _rgb(fg)
    br, bg_, bb = _rgb(bg)
    out = tuple(
        int(round(f * amount + b * (1.0 - amount))) for f, b in ((fr, br), (fg_, bg_), (fb, bb))
    )
    return _hex(out)  # type: ignore[arg-type]


def alpha(hex_color: str, value: int) -> str:
    return f"#{hex_color.lstrip('#')}{value:02X}"


def _token(
    name: str,
    scopes: list[str],
    color: str,
    font_style: str | None = None,
) -> dict[str, Any]:
    settings: dict[str, Any] = {"foreground": color}
    if font_style is not None:
        settings["fontStyle"] = font_style
    return {"name": name, "scope": scopes, "settings": settings}


def _code_ui(mode: str) -> dict:
    """Colors used by code/markup tokens that are not part of the syntax map."""
    if mode == "light":
        return {
            "error": "#D70015",
            "warning": "#9A6700",
            "success": "#1A7F37",
            "ansi": {
                "Black": "#000000",
                "Red": "#C41A16",
                "Green": "#007400",
                "Yellow": "#826B28",
                "Blue": "#0000FF",
                "Magenta": "#A90D91",
                "Cyan": "#0E7C86",
                "White": "#C7C7CC",
                "BrightBlack": "#6E6E73",
                "BrightRed": "#D70015",
                "BrightGreen": "#248A3D",
                "BrightYellow": "#B25000",
                "BrightBlue": "#0033CC",
                "BrightMagenta": "#9B2393",
                "BrightCyan": "#008695",
                "BrightWhite": "#FFFFFF",
            },
        }
    return {
        "error": "#FF6B60",
        "warning": "#EFB759",
        "success": "#30D158",
        "ansi": {
            "Black": "#4C4C54",
            "Red": "#FC6A5D",
            "Green": "#67B7A4",
            "Yellow": "#D0BF69",
            "Blue": "#5482FF",
            "Magenta": "#FC5FA3",
            "Cyan": "#5DD8FF",
            "White": "#DDDDDE",
            "BrightBlack": "#8E8E93",
            "BrightRed": "#FF8177",
            "BrightGreen": "#8FE3C8",
            "BrightYellow": "#E8D98A",
            "BrightBlue": "#7FA6FF",
            "BrightMagenta": "#FF7FB8",
            "BrightCyan": "#8FE6FF",
            "BrightWhite": "#FFFFFF",
        },
    }


def build_theme(
    mode: str,
    palette: dict[str, Any],
    vscode_ui: dict[str, Any],
) -> dict[str, Any]:
    """Combine the VS Code 2026 UI with Xcode's code palette.

    Workbench chrome, widgets and list colours come from VS Code's built-in
    2026 Light/Dark themes.  The editor surface and all syntax/semantic colours
    come from Xcode 27.2.
    """
    assert mode in ("light", "dark")
    theme_data = palette["themes"][mode]
    role = theme_data["roles"]
    editor = theme_data["editor"]
    ui = _code_ui(mode)

    bg = editor["background"]
    fg = role["plain"]
    base_colors = vscode_ui[mode]
    colors = dict(base_colors)

    indent = mix(fg, bg, 0.10)
    indent_active = mix(fg, bg, 0.22)
    cursor = base_colors.get("terminalCursor.foreground") or base_colors.get(
        "editorCursor.foreground", fg
    )

    # Xcode owns the code surface.  Only colours that would otherwise clash
    # with the editor background (tabs, breadcrumbs, minimap, terminal) are
    # brought along.
    colors.update(
        {
            "editor.background": bg,
            "editor.foreground": fg,
            "editor.lineHighlightBackground": editor["currentLine"],
            "editor.selectionBackground": editor["selection"],
            "editor.inactiveSelectionBackground": alpha(editor["selection"], 0x66),
            "editor.selectionHighlightBackground": alpha(editor["selection"], 0x59),
            "editor.selectionHighlightBorder": "#00000000",
            "editorLineNumber.foreground": "#97979C" if mode == "light" else "#6C7986",
            "editorLineNumber.activeForeground": "#3A3A3C" if mode == "light" else "#C7CDD4",
            "editorGutter.background": bg,
            "editorWhitespace.foreground": editor["invisibles"],
            "editorIndentGuide.background": indent,
            "editorIndentGuide.activeBackground": indent_active,
            "editorIndentGuide.background1": indent,
            "editorIndentGuide.activeBackground1": indent_active,
            "editorRuler.foreground": mix(fg, bg, 0.12),
            "editorStickyScroll.background": bg,
            "breadcrumb.background": bg,
            "minimap.background": bg,
            "tab.activeBackground": bg,
            "tab.unfocusedActiveBackground": bg,
            "tab.activeBorder": bg,
            "tab.unfocusedActiveBorder": bg,
            "terminal.background": bg,
            "terminal.foreground": fg,
            "terminal.selectionBackground": editor["selection"],
            "terminalCursor.foreground": cursor,
        }
    )
    for name, value in ui["ansi"].items():
        colors[f"terminal.ansi{name}"] = value

    # Semantic token colours shared by the JSON theme and the rules below.
    tok = {
        "fg": fg,
        "comment": role["comment"],
        "docComment": role["docComment"],
        "docKeyword": role["docKeyword"],
        "keyword": role["keyword"],
        "string": role["string"],
        "character": role["character"],
        "number": role["number"],
        "type": role["type"],
        "typeSystem": role["typeSystem"],
        "function": role["function"],
        "functionSystem": role["functionSystem"],
        "variable": role["variable"],
        "variableSystem": role["variableSystem"],
        "constant": role["constant"],
        "constantSystem": role["constantSystem"],
        "attribute": role["attribute"],
        "preprocessor": role["preprocessor"],
        "macro": role["macro"],
        "markupCode": role["markupCode"],
        "markupAside": role["markupAside"],
        "url": role["url"],
        "error": ui["error"],
        "warning": ui["warning"],
        "success": ui["success"],
    }

    # Outline symbols are code-level icons; give them Xcode colours when the
    # 2026 UI does not already define them.
    symbol_roles = {
        "array": "fg",
        "boolean": "keyword",
        "class": "type",
        "constant": "constant",
        "constructor": "function",
        "enum": "type",
        "enumMember": "constant",
        "event": "variable",
        "field": "variable",
        "file": "fg",
        "function": "function",
        "interface": "type",
        "key": "attribute",
        "keyword": "keyword",
        "method": "function",
        "module": "type",
        "namespace": "type",
        "null": "keyword",
        "number": "number",
        "object": "fg",
        "operator": "fg",
        "package": "type",
        "property": "variable",
        "reference": "fg",
        "snippet": "fg",
        "string": "string",
        "struct": "type",
        "text": "fg",
        "typeParameter": "type",
        "variable": "variable",
    }
    for name, role_name in symbol_roles.items():
        colors.setdefault(f"symbolIcon.{name}Foreground", tok[role_name])

    rules = [
        _token("Comments", ["comment", "punctuation.definition.comment"], tok["comment"]),
        _token(
            "Documentation comments",
            ["comment.block.documentation", "comment.line.documentation"],
            tok["docComment"],
        ),
        _token(
            "Documentation keywords",
            ["keyword.other.documentation", "comment.line.documentation.keyword"],
            tok["docKeyword"],
        ),
        _token(
            "Keywords and storage",
            [
                "keyword",
                "keyword.control",
                "keyword.other",
                "keyword.declaration",
                "storage",
                "storage.type",
                "storage.modifier",
            ],
            tok["keyword"],
        ),
        _token(
            "Word operators",
            [
                "keyword.operator.word",
                "keyword.operator.logical",
                "keyword.operator.new",
                "keyword.operator.delete",
                "keyword.operator.typeof",
                "keyword.operator.instanceof",
                "keyword.operator.void",
                "keyword.operator.expression",
            ],
            tok["keyword"],
        ),
        _token("Language constants", ["constant.language"], tok["keyword"]),
        _token("Operators", ["keyword.operator"], tok["fg"]),
        _token("Punctuation", ["punctuation", "meta.brace"], tok["fg"]),
        _token(
            "Strings",
            ["string", "string.template", "string.quoted", "punctuation.definition.string"],
            tok["string"],
        ),
        _token("Regular expressions", ["string.regexp"], tok["string"]),
        _token("Docstrings", ["string.quoted.docstring"], tok["docComment"]),
        _token("Characters", ["constant.character"], tok["character"]),
        _token("String escapes", ["constant.character.escape"], tok["string"]),
        _token("Numbers", ["constant.numeric"], tok["number"]),
        _token(
            "Types and classes",
            [
                "entity.name.type",
                "entity.name.class",
                "entity.name.struct",
                "entity.name.enum",
                "entity.name.union",
                "entity.name.interface",
                "entity.name.trait",
                "entity.name.namespace",
                "entity.name.module",
                "entity.other.inherited-class",
            ],
            tok["type"],
        ),
        _token("System types", ["support.type", "support.class"], tok["typeSystem"]),
        _token(
            "Functions",
            [
                "entity.name.function",
                "entity.name.function.member",
                "variable.function",
            ],
            tok["function"],
        ),
        _token("System functions", ["support.function"], tok["functionSystem"]),
        _token(
            "Variables",
            [
                "variable",
                "variable.other",
                "variable.parameter",
                "variable.other.readwrite",
                "variable.other.property",
                "variable.other.object",
                "entity.name.variable",
            ],
            tok["variable"],
        ),
        _token("Language variables", ["variable.language"], tok["keyword"]),
        _token(
            "Constants",
            ["variable.other.constant", "variable.other.enummember", "constant.other"],
            tok["constant"],
        ),
        _token("System constants", ["support.constant"], tok["constantSystem"]),
        _token("System variables", ["support.variable"], tok["variableSystem"]),
        _token(
            "Attributes and decorators",
            [
                "entity.other.attribute-name",
                "storage.type.annotation",
                "punctuation.decorator",
                "entity.name.function.decorator",
            ],
            tok["attribute"],
        ),
        _token(
            "Preprocessor and macros",
            [
                "keyword.control.preprocessor",
                "keyword.control.directive",
                "entity.name.function.preprocessor",
                "support.function.macro",
            ],
            tok["preprocessor"],
        ),
        _token("Markup headings", ["markup.heading", "entity.name.section"], tok["fg"], "bold"),
        _token("Bold markup", ["markup.bold"], tok["fg"], "bold"),
        _token("Italic markup", ["markup.italic"], tok["fg"], "italic"),
        _token("Strikethrough markup", ["markup.strikethrough"], tok["fg"], "strikethrough"),
        _token("Quotes", ["markup.quote"], tok["markupAside"], "italic"),
        _token(
            "Inline and fenced code",
            ["markup.inline.raw", "markup.raw.inline", "markup.raw.block", "markup.fenced_code"],
            tok["markupCode"],
        ),
        _token(
            "Links",
            ["markup.underline.link", "string.other.link", "constant.other.reference.link"],
            tok["url"],
        ),
        _token("Inserted text", ["markup.inserted"], tok["success"]),
        _token("Deleted text", ["markup.deleted"], tok["error"]),
        _token("Changed text", ["markup.changed"], tok["attribute"]),
        _token("Diff headers", ["meta.diff.header"], tok["comment"]),
        _token("Tags", ["entity.name.tag"], tok["keyword"]),
        _token("Tag punctuation", ["punctuation.definition.tag"], tok["fg"]),
        _token("YAML keys", ["entity.name.tag.yaml"], tok["attribute"]),
        _token("JSON keys", ["support.type.property-name.json"], tok["attribute"]),
        _token(
            "CSS property names",
            ["support.type.property-name.css", "meta.property-name.css"],
            tok["variable"],
        ),
        _token(
            "CSS values",
            ["support.constant.property-value"],
            tok["constant"],
        ),
        _token("Property names", ["support.type.property-name"], tok["variable"]),
        _token("Invalid", ["invalid", "invalid.illegal"], tok["error"]),
        _token("Deprecated", ["invalid.deprecated"], tok["comment"], "strikethrough"),
    ]

    semantic = {
        "namespace": tok["type"],
        "type": tok["type"],
        "type.defaultLibrary": tok["typeSystem"],
        "class": tok["type"],
        "class.defaultLibrary": tok["typeSystem"],
        "interface": tok["type"],
        "enum": tok["type"],
        "enum.defaultLibrary": tok["typeSystem"],
        "struct": tok["type"],
        "typeParameter": tok["type"],
        "parameter": tok["variable"],
        "variable": tok["variable"],
        "variable.readonly": tok["constant"],
        "variable.defaultLibrary": tok["variableSystem"],
        "property": tok["variable"],
        "property.readonly": tok["constant"],
        "property.defaultLibrary": tok["variableSystem"],
        "enumMember": tok["constant"],
        "event": tok["variable"],
        "function": tok["function"],
        "function.defaultLibrary": tok["functionSystem"],
        "method": tok["function"],
        "method.defaultLibrary": tok["functionSystem"],
        "macro": tok["preprocessor"],
        "keyword": tok["keyword"],
        "modifier": tok["keyword"],
        "comment": tok["comment"],
        "string": tok["string"],
        "number": tok["number"],
        "regexp": tok["string"],
        "operator": tok["fg"],
        "decorator": tok["attribute"],
        "label": tok["fg"],
    }

    version = palette.get("meta", {}).get("xcodeVersion", "27.2")
    title = f"Xcode {version} " + ("Light" if mode == "light" else "Dark")
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": title,
        "type": mode,
        "semanticHighlighting": True,
        "semanticTokenColors": semantic,
        "colors": colors,
        "tokenColors": rules,
    }
