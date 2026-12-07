"""Generate JetBrains IDE ``.icls`` colour schemes."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Any

# JetBrains font style bit mask.
PLAIN = 0
BOLD = 1
ITALIC = 2


def _hex(color: str) -> str:
    return color.lstrip("#").upper()


def _mode_ui(mode: str) -> dict[str, str]:
    if mode == "light":
        return {
            "accent": "#007AFF",
            "error": "#D70015",
            "warning": "#9A6700",
            "success": "#1A7F37",
            "modified": "#007AFF",
            "deleted": "#D70015",
            "gutter": "#F7F7F9",
            "lineNumber": "#9A9AA0",
            "lineNumberActive": "#3A3A3C",
            "indent": "#E3E3E8",
            "indentSelected": "#C7C7CC",
            "indentVisual": "#ECECF0",
            "whitespace": "#CCCCCC",
            "rightMargin": "#E5E5EA",
            "tearline": "#D9D9DE",
            "tearlineSelected": "#8E8E93",
            "separator": "#D9D9DE",
            "popup": "#F7F7F9",
            "muted": "#6E6E73",
            "scrollbar": "00000030",
            "scrollbarHover": "00000050",
            "docLink": "#0E0EFF",
            "annotations": "#262626",
        }
    return {
        "accent": "#0A84FF",
        "error": "#FF6B60",
        "warning": "#EFB759",
        "success": "#30D158",
        "modified": "#64D2FF",
        "deleted": "#FF453A",
        "gutter": "#1B1B1F",
        "lineNumber": "#6C7986",
        "lineNumberActive": "#C7CDD4",
        "indent": "#2E3138",
        "indentSelected": "#4A4F59",
        "indentVisual": "#262A31",
        "whitespace": "#424D5B",
        "rightMargin": "#34343B",
        "tearline": "#34343B",
        "tearlineSelected": "#6C7986",
        "separator": "#34343B",
        "popup": "#232327",
        "muted": "#9A9AA2",
        "scrollbar": "FFFFFF26",
        "scrollbarHover": "FFFFFF40",
        "docLink": "#5482FF",
        "annotations": "#DDDDDE",
    }


def build_scheme(mode: str, palette: dict[str, Any]) -> str:
    assert mode in ("light", "dark")
    theme = palette["themes"][mode]
    role = theme["roles"]
    editor = theme["editor"]
    xui = theme["ui"]
    ui = _mode_ui(mode)

    label = "Light" if mode == "light" else "Dark"
    parent = "Default" if mode == "light" else "Darcula"

    if mode == "light":
        vcs_annotations = ("#D6E2F2", "#E4ECF8", "#EFF4FA", "#F7F9FC", "#FBFCFE")
    else:
        vcs_annotations = ("#2C3A4D", "#283444", "#242F3C", "#212932", "#1F242B")

    colors: dict[str, str] = {
        "CARET_COLOR": ui["accent"],
        "CARET_ROW_COLOR": editor["currentLine"],
        "SELECTION_BACKGROUND": editor["selection"],
        "GUTTER_BACKGROUND": ui["gutter"],
        "LINE_NUMBERS_COLOR": ui["lineNumber"],
        "LINE_NUMBER_ON_CARET_ROW_COLOR": ui["lineNumberActive"],
        "INDENT_GUIDE": ui["indent"],
        "SELECTED_INDENT_GUIDE": ui["indentSelected"],
        "VISUAL_INDENT_GUIDE": ui["indentVisual"],
        "WHITESPACES": ui["whitespace"],
        "WHITESPACES_MODIFIED_LINES_COLOR": role["attribute"],
        "RIGHT_MARGIN_COLOR": ui["rightMargin"],
        "TEARLINE_COLOR": ui["tearline"],
        "SELECTED_TEARLINE_COLOR": ui["tearlineSelected"],
        "SEPARATOR_ABOVE_COLOR": ui["separator"],
        "SEPARATOR_BELOW_COLOR": ui["separator"],
        "ADDED_LINES_COLOR": ui["success"],
        "MODIFIED_LINES_COLOR": ui["modified"],
        "DELETED_LINES_COLOR": ui["deleted"],
        "CONSOLE_BACKGROUND_KEY": editor["background"],
        "BLOCK_TERMINAL_DEFAULT_BACKGROUND": editor["background"],
        "BLOCK_TERMINAL_DEFAULT_FOREGROUND": role["plain"],
        "DOCUMENTATION_COLOR": ui["popup"],
        "INFORMATION_HINT": ui["popup"],
        "LOOKUP_COLOR": ui["popup"],
        "ANNOTATIONS_COLOR": ui["annotations"],
        "DOC_COMMENT_LINK": ui["docLink"],
        "ScrollBar.Mac.thumbColor": ui["scrollbar"],
        "ScrollBar.Mac.hoverThumbColor": ui["scrollbarHover"],
        "ScrollBar.thumbColor": ui["scrollbar"],
        "ScrollBar.hoverThumbColor": ui["scrollbarHover"],
        "FILESTATUS_ADDED": ui["success"],
        "FILESTATUS_COPIED": ui["success"],
        "FILESTATUS_DELETED": ui["deleted"],
        "FILESTATUS_MERGED": ui["accent"],
        "FILESTATUS_MODIFIED": ui["modified"],
        "FILESTATUS_NOT_CHANGED_IMMEDIATE": ui["modified"],
        "FILESTATUS_NOT_CHANGED_RECURSIVE": ui["modified"],
        "FILESTATUS_RENAMED": ui["accent"],
        "FILESTATUS_UNKNOWN": ui["warning"],
        "FILESTATUS_IGNORE.PROJECT_VIEW.IGNORED": ui["muted"],
        "FILESTATUS_IDEA_FILESTATUS_IGNORED": ui["muted"],
        "FILESTATUS_IDEA_FILESTATUS_DELETED_FROM_FILE_SYSTEM": ui["deleted"],
        "FILESTATUS_IDEA_FILESTATUS_MERGED_WITH_BOTH_CONFLICTS": ui["error"],
        "FILESTATUS_IDEA_FILESTATUS_MERGED_WITH_CONFLICTS": ui["error"],
        "FILESTATUS_IDEA_FILESTATUS_MERGED_WITH_PROPERTY_CONFLICTS": ui["error"],
        "FILESTATUS_IDEA_SVN_FILESTATUS_EXTERNAL": ui["warning"],
        "FILESTATUS_IDEA_SVN_FILESTATUS_OBSTRUCTED": ui["warning"],
        "FILESTATUS_IDEA_SVN_REPLACED": ui["success"],
        "FILESTATUS_addedOutside": ui["success"],
        "FILESTATUS_changelistConflict": ui["error"],
        "FILESTATUS_modifiedOutside": ui["modified"],
        "VCS_ANNOTATIONS_COLOR_1": vcs_annotations[0],
        "VCS_ANNOTATIONS_COLOR_2": vcs_annotations[1],
        "VCS_ANNOTATIONS_COLOR_3": vcs_annotations[2],
        "VCS_ANNOTATIONS_COLOR_4": vcs_annotations[3],
        "VCS_ANNOTATIONS_COLOR_5": vcs_annotations[4],
    }

    def attr(
        name: str,
        foreground: str | None = None,
        background: str | None = None,
        font_type: int = PLAIN,
        effect_type: int | None = None,
        effect_color: str | None = None,
    ) -> tuple[str, dict[str, str]]:
        value: dict[str, str] = {}
        if foreground is not None:
            value["FOREGROUND"] = _hex(foreground)
        if background is not None:
            value["BACKGROUND"] = _hex(background)
        if font_type:
            value["FONT_TYPE"] = str(font_type)
        if effect_type is not None:
            value["EFFECT_TYPE"] = str(effect_type)
        if effect_color is not None:
            value["EFFECT_COLOR"] = _hex(effect_color)
        return name, value

    core: list[tuple[str, dict[str, str]]] = [
        attr("TEXT", role["plain"], editor["background"]),
        attr("DEFAULT_IDENTIFIER", role["variable"]),
        attr("DEFAULT_KEYWORD", role["keyword"]),
        attr("DEFAULT_STRING", role["string"]),
        attr("DEFAULT_NUMBER", role["number"]),
        attr("DEFAULT_LINE_COMMENT", role["comment"]),
        attr("DEFAULT_BLOCK_COMMENT", role["comment"]),
        attr("DEFAULT_DOC_COMMENT", role["docComment"]),
        attr("DEFAULT_DOC_COMMENT_TAG", role["docKeyword"]),
        attr("DEFAULT_DOC_COMMENT_TAG_VALUE", role["docComment"]),
        attr("DEFAULT_DOC_MARKUP", role["markupCode"]),
        attr("DEFAULT_CLASS_NAME", role["type"]),
        attr("DEFAULT_CLASS_REFERENCE", role["type"]),
        attr("DEFAULT_INTERFACE_NAME", role["type"]),
        attr("DEFAULT_FUNCTION_DECLARATION", role["function"]),
        attr("DEFAULT_FUNCTION_CALL", role["function"]),
        attr("DEFAULT_INSTANCE_METHOD", role["function"]),
        attr("DEFAULT_STATIC_METHOD", role["function"]),
        attr("DEFAULT_LOCAL_VARIABLE", role["variable"]),
        attr("DEFAULT_REASSIGNED_LOCAL_VARIABLE", role["variable"]),
        attr("DEFAULT_PARAMETER", role["variable"]),
        attr("DEFAULT_REASSIGNED_PARAMETER", role["variable"]),
        attr("DEFAULT_INSTANCE_FIELD", role["variable"]),
        attr("DEFAULT_STATIC_FIELD", role["variable"]),
        attr("DEFAULT_GLOBAL_VARIABLE", role["variable"]),
        attr("DEFAULT_CONSTANT", role["constant"]),
        attr("DEFAULT_METADATA", role["attribute"]),
        attr("DEFAULT_ATTRIBUTE", role["attribute"]),
        attr("DEFAULT_TAG", role["keyword"]),
        attr("DEFAULT_ENTITY", role["constant"]),
        attr("DEFAULT_LABEL", role["plain"]),
        attr("DEFAULT_OPERATION_SIGN", role["plain"]),
        attr("DEFAULT_BRACES", role["plain"]),
        attr("DEFAULT_BRACKETS", role["plain"]),
        attr("DEFAULT_PARENTHS", role["plain"]),
        attr("DEFAULT_COMMA", role["plain"]),
        attr("DEFAULT_SEMICOLON", role["plain"]),
        attr("DEFAULT_DOT", role["plain"]),
        attr("DEFAULT_VALID_STRING_ESCAPE", role["string"]),
        attr(
            "DEFAULT_INVALID_STRING_ESCAPE",
            ui["error"],
            effect_type=2,
            effect_color=ui["error"],
        ),
        attr("DEFAULT_PREDEFINED_SYMBOL", role["preprocessor"]),
        attr("CONSOLE_NORMAL_OUTPUT", role["plain"]),
        attr("CONSOLE_ERROR_OUTPUT", ui["error"]),
        attr("CONSOLE_SYSTEM_OUTPUT", role["comment"]),
        attr("CONSOLE_USER_INPUT", xui["consolePrompt"]),
        attr("CONSOLE_RED_OUTPUT", role["string"]),
        attr("CONSOLE_GREEN_OUTPUT", ui["success"]),
        attr("CONSOLE_YELLOW_OUTPUT", ui["warning"]),
        attr("CONSOLE_BLUE_OUTPUT", role["url"]),
        attr("CONSOLE_MAGENTA_OUTPUT", role["keyword"]),
        attr("CONSOLE_CYAN_OUTPUT", role["type"]),
        attr("CONSOLE_GRAY_OUTPUT", role["comment"]),
    ]

    python: list[tuple[str, dict[str, str]]] = [
        attr("PY.KEYWORD", role["keyword"]),
        attr("PY.STRING.B", role["string"]),
        attr("PY.STRING.U", role["string"]),
        attr("PY.NUMBER", role["number"]),
        attr("PY.OPERATION_SIGN", role["plain"]),
        attr("PY.PARENTHS", role["plain"]),
        attr("PY.BRACKETS", role["plain"]),
        attr("PY.BRACES", role["plain"]),
        attr("PY.COMMA", role["plain"]),
        attr("PY.DOT", role["plain"]),
        attr("PY.LINE_COMMENT", role["comment"]),
        attr("PY.DOC_COMMENT", role["docComment"]),
        attr("PY.DOC_COMMENT_TAG", role["docKeyword"]),
        attr("PY.DECORATOR", role["attribute"]),
        attr("PY.CLASS_DEFINITION", role["type"]),
        attr("PY.FUNC_DEFINITION", role["function"]),
        attr("PY.NESTED_FUNC_DEFINITION", role["function"]),
        attr("PY.PREDEFINED_DEFINITION", role["functionSystem"]),
        attr("PY.PREDEFINED_USAGE", role["functionSystem"]),
        attr("PY.BUILTIN_NAME", role["functionSystem"]),
        attr("PY.PARAMETER", role["variable"]),
        attr("PY.SELF_PARAMETER", role["keyword"]),
        attr("PY.KEYWORD_ARGUMENT", role["variable"]),
        attr("PY.LOCAL_VARIABLE", role["variable"]),
        attr("PY.FUNCTION_CALL", role["function"]),
        attr("PY.METHOD_CALL", role["function"]),
        attr("PY.ANNOTATION", role["type"]),
        attr("PY.TYPE_PARAMETER", role["type"]),
        attr("PY.VALID_STRING_ESCAPE", role["string"]),
        attr(
            "PY.INVALID_STRING_ESCAPE",
            ui["error"],
            effect_type=2,
            effect_color=ui["error"],
        ),
        attr("PY.FSTRING_FRAGMENT_BRACES", role["string"]),
        attr("PY.FSTRING_FRAGMENT_COLON", role["string"]),
        attr("PY.FSTRING_FRAGMENT_TYPE_CONVERSION", role["string"]),
        attr("PY.FSTRING_FORMAT_SPEC_SPECIAL_CHAR", role["string"]),
        attr("PY.FSTRING_FORMAT_SPEC_NUMBER", role["number"]),
    ]

    web = [
        attr("HTML_TAG_NAME", role["keyword"]),
        attr("HTML_ATTRIBUTE_NAME", role["attribute"]),
        attr("HTML_ATTRIBUTE_VALUE", role["string"]),
        attr("XML_TAG_NAME", role["keyword"]),
        attr("XML_ATTRIBUTE_NAME", role["attribute"]),
        attr("XML_ATTRIBUTE_VALUE", role["string"]),
        attr("XML_ENTITY_REFERENCE", role["constant"]),
        attr("XML_PROLOGUE", role["comment"]),
        attr("CSS.PROPERTY_NAME", role["variable"]),
        attr("CSS.PROPERTY_VALUE", role["constant"]),
        attr("CSS.TAG_NAME", role["keyword"]),
        attr("CSS.IDENT", role["attribute"]),
        attr("CSS.NUMBER", role["number"]),
        attr("CSS.URL", role["url"]),
        attr("CSS.COMMENT", role["comment"]),
        attr("CSS.FUNCTION", role["function"]),
        attr("YAML_SCALAR_KEY", role["attribute"]),
        attr("YAML_SCALAR_STRING", role["string"]),
        attr("YAML_SCALAR_DSTRING", role["string"]),
        attr("YAML_SCALAR_VALUE", role["string"]),
        attr("YAML_SCALAR_LIST", role["string"]),
        attr("YAML_TEXT", role["string"]),
        attr("YAML_COMMENT", role["comment"]),
        attr("YAML_SIGN", role["plain"]),
    ]

    root = ET.Element(
        "scheme",
        {
            "name": f"xcode-{label.lower()}",
            "version": "142",
            "parent_scheme": parent,
        },
    )
    colors_el = ET.SubElement(root, "colors")
    for key in sorted(colors):
        ET.SubElement(colors_el, "option", {"name": key, "value": _hex(colors[key])})

    attributes_el = ET.SubElement(root, "attributes")
    for group_name, group in (("Core syntax", core), ("Python", python), ("Web and data", web)):
        attributes_el.append(ET.Comment(f" {group_name} "))
        for name, value in group:
            option = ET.SubElement(attributes_el, "option", {"name": name})
            value_el = ET.SubElement(option, "value")
            for value_name, value_value in value.items():
                ET.SubElement(value_el, "option", {"name": value_name, "value": value_value})

    ET.indent(root, space="  ")
    xml = ET.tostring(root, encoding="unicode")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + xml + "\n"
