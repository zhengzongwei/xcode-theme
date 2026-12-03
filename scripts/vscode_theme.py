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


def _mode_palette(mode: str) -> dict[str, Any]:
    """Chrome colours derived from the Xcode palette."""
    if mode == "light":
        accent = "#007AFF"
        accent_hover = "#0062CC"
        chrome = "#E9E6E3"
        titlebar = "#F7F5F3"
        sidebar = "#EEECEA"
        panel = "#F7F5F3"
        border = "#DCD8D4"
        border_soft = "#E6E2DE"
        status = "#F2F0EE"
        muted = "#6E6E73"
        subtle = "#9A9AA0"
        fg = "#1D1D1F"
        error = "#D70015"
        error_ruler = "#F74A4A"
        warning = "#9A6700"
        warning_ruler = "#EFB759"
        success = "#1A7F37"
        success_ruler = "#34C759"
        added = "#1A7F37"
        modified = "#007AFF"
        deleted = "#D70015"
        selection_text = "#1D1D1F"
        find = "#FFD60A"
        list_active = "#D9D6D2"
        list_inactive = "#E6E2DE"
        ansi = {
            "black": "#000000",
            "red": "#C41A16",
            "green": "#007400",
            "yellow": "#826B28",
            "blue": "#0000FF",
            "magenta": "#A90D91",
            "cyan": "#0E7C86",
            "white": "#C7C7CC",
            "brightBlack": "#6E6E73",
            "brightRed": "#D70015",
            "brightGreen": "#248A3D",
            "brightYellow": "#B25000",
            "brightBlue": "#0033CC",
            "brightMagenta": "#9B2393",
            "brightCyan": "#008695",
            "brightWhite": "#FFFFFF",
        }
    else:
        accent = "#0A84FF"
        accent_hover = "#409CFF"
        chrome = "#232325"
        titlebar = "#2B2B2E"
        sidebar = "#252527"
        panel = "#252527"
        border = "#3A3A3C"
        border_soft = "#303033"
        status = "#252527"
        muted = "#9A9AA2"
        subtle = "#6C7986"
        fg = "#DDDDDE"
        error = "#FF6B60"
        error_ruler = "#F74A4A"
        warning = "#EFB759"
        warning_ruler = "#EFB759"
        success = "#30D158"
        success_ruler = "#30D158"
        added = "#30D158"
        modified = "#64D2FF"
        deleted = "#FF453A"
        selection_text = "#FFFFFF"
        find = "#FFD60A"
        list_active = "#3A3A3C"
        list_inactive = "#2F2F32"
        ansi = {
            "black": "#4C4C54",
            "red": "#FC6A5D",
            "green": "#67B7A4",
            "yellow": "#D0BF69",
            "blue": "#5482FF",
            "magenta": "#FC5FA3",
            "cyan": "#5DD8FF",
            "white": "#DDDDDE",
            "brightBlack": "#8E8E93",
            "brightRed": "#FF8177",
            "brightGreen": "#8FE3C8",
            "brightYellow": "#E8D98A",
            "brightBlue": "#7FA6FF",
            "brightMagenta": "#FF7FB8",
            "brightCyan": "#8FE6FF",
            "brightWhite": "#FFFFFF",
        }

    return {
        "accent": accent,
        "accentHover": accent_hover,
        "chrome": chrome,
        "titlebar": titlebar,
        "sidebar": sidebar,
        "status": status,
        "panel": panel,
        "border": border,
        "borderSoft": border_soft,
        "muted": muted,
        "subtle": subtle,
        "fg": fg,
        "error": error,
        "errorRuler": error_ruler,
        "warning": warning,
        "warningRuler": warning_ruler,
        "success": success,
        "successRuler": success_ruler,
        "added": added,
        "modified": modified,
        "deleted": deleted,
        "selectionText": selection_text,
        "find": find,
        "listActive": list_active,
        "listInactive": list_inactive,
        "ansi": ansi,
    }


def build_theme(mode: str, palette: dict[str, Any]) -> dict[str, Any]:
    assert mode in ("light", "dark")
    theme_data = palette["themes"][mode]
    role = theme_data["roles"]
    editor = theme_data["editor"]
    xui = theme_data["ui"]
    ui = _mode_palette(mode)

    bg = editor["background"]
    fg = role["plain"]
    accent = ui["accent"]
    border = ui["border"]
    chrome = ui["chrome"]
    sidebar = ui["sidebar"]
    panel = ui["panel"]
    muted = ui["muted"]
    subtle = ui["subtle"]

    hover = mix(ui["fg"], sidebar, 0.06)
    hover_strong = mix(ui["fg"], bg, 0.11)
    inactive_selection = mix(accent, bg, 0.10)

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
        _token("String escapes", ["constant.character.escape"], tok["string"]),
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

    colors: dict[str, str] = {
        # Base
        "foreground": ui["fg"],
        "descriptionForeground": muted,
        "errorForeground": ui["error"],
        "icon.foreground": muted,
        "focusBorder": accent,
        "selection.background": alpha(accent, 0x33),
        "widget.shadow": alpha("#000000", 0x26 if mode == "light" else 0x66),
        "sash.hoverBorder": accent,
        "window.activeBorder": border,
        "window.inactiveBorder": border,
        # Title bar / activity bar
        "titleBar.activeBackground": ui["titlebar"],
        "titleBar.activeForeground": ui["fg"],
        "titleBar.inactiveBackground": ui["titlebar"],
        "titleBar.inactiveForeground": muted,
        "titleBar.border": border,
        "activityBar.background": sidebar,
        "activityBar.foreground": accent,
        "activityBar.inactiveForeground": muted,
        "activityBar.border": border,
        "activityBar.activeBorder": "#00000000",
        "activityBar.activeBackground": "#00000000",
        "activityBarBadge.background": accent,
        "activityBarBadge.foreground": "#FFFFFF",
        # Side bar
        "sideBar.background": sidebar,
        "sideBar.foreground": ui["fg"],
        "sideBar.border": border,
        "sideBarTitle.foreground": ui["fg"],
        "sideBarSectionHeader.background": sidebar,
        "sideBarSectionHeader.foreground": ui["fg"],
        "sideBarSectionHeader.border": border,
        "sideBar.dropBackground": alpha(accent, 0x33),
        # Lists
        "list.activeSelectionBackground": ui["listActive"],
        "list.activeSelectionForeground": ui["selectionText"],
        "list.activeSelectionIconForeground": accent,
        "list.inactiveSelectionBackground": ui["listInactive"],
        "list.inactiveSelectionForeground": ui["fg"],
        "list.inactiveSelectionIconForeground": muted,
        "list.hoverBackground": hover,
        "list.hoverForeground": ui["fg"],
        "list.focusBackground": ui["listActive"],
        "list.focusForeground": ui["selectionText"],
        "list.focusOutline": accent,
        "list.highlightForeground": accent,
        "list.invalidItemForeground": ui["error"],
        "list.errorForeground": ui["error"],
        "list.warningForeground": ui["warning"],
        "list.dropBackground": alpha(accent, 0x33),
        # Status bar
        "statusBar.background": ui["status"],
        "statusBar.foreground": muted,
        "statusBar.border": border,
        "statusBar.noFolderBackground": ui["status"],
        "statusBar.noFolderForeground": muted,
        "statusBar.debuggingBackground": ui["warning"],
        "statusBar.debuggingForeground": "#FFFFFF",
        "statusBarItem.remoteBackground": accent,
        "statusBarItem.remoteForeground": "#FFFFFF",
        "statusBarItem.hoverBackground": alpha(ui["fg"], 0x0F),
        "statusBarItem.activeBackground": alpha(ui["fg"], 0x1A),
        "statusBarItem.errorBackground": ui["error"],
        "statusBarItem.errorForeground": "#FFFFFF",
        "statusBarItem.warningBackground": ui["warning"],
        "statusBarItem.warningForeground": "#FFFFFF",
        # Editor groups / tabs
        "editorGroupHeader.tabsBackground": chrome,
        "editorGroupHeader.tabsBorder": border,
        "editorGroupHeader.noTabsBackground": chrome,
        "editorGroupHeader.border": border,
        "editorGroup.border": border,
        "editorGroup.emptyBackground": chrome,
        "tab.activeBackground": bg,
        "tab.activeForeground": ui["fg"],
        "tab.inactiveBackground": chrome,
        "tab.inactiveForeground": muted,
        "tab.border": border,
        "tab.activeBorder": bg,
        "tab.activeBorderTop": "#00000000",
        "tab.unfocusedActiveBorder": bg,
        "tab.unfocusedActiveBorderTop": "#00000000",
        "tab.unfocusedActiveBackground": bg,
        "tab.unfocusedActiveForeground": muted,
        "tab.unfocusedInactiveForeground": subtle,
        "tab.hoverBackground": hover,
        "tab.hoverForeground": ui["fg"],
        "tab.unfocusedHoverBackground": hover,
        "tab.activeModifiedBorder": accent,
        "tab.inactiveModifiedBorder": muted,
        "tab.lastPinnedBorder": border,
        # Editor
        "editor.background": bg,
        "editor.foreground": fg,
        "editor.lineHighlightBackground": editor["currentLine"],
        "editor.lineHighlightBorder": "#00000000",
        "editor.selectionBackground": editor["selection"],
        "editor.inactiveSelectionBackground": alpha(editor["selection"], 0x66),
        "editor.selectionHighlightBackground": alpha(editor["selection"], 0x59),
        "editor.selectionHighlightBorder": "#00000000",
        "editor.wordHighlightBackground": alpha(accent, 0x1F),
        "editor.wordHighlightStrongBackground": alpha(accent, 0x33),
        "editor.wordHighlightTextBackground": alpha(accent, 0x1F),
        "editor.findMatchBackground": alpha(ui["find"], 0x66),
        "editor.findMatchHighlightBackground": alpha(ui["find"], 0x33),
        "editor.findRangeHighlightBackground": alpha(ui["find"], 0x1F),
        "editor.findMatchBorder": "#00000000",
        "editor.findMatchHighlightBorder": "#00000000",
        "editor.hoverHighlightBackground": alpha(accent, 0x1A),
        "editor.rangeHighlightBackground": alpha(accent, 0x14),
        "editorLink.activeForeground": accent,
        "editorWhitespace.foreground": editor["invisibles"],
        "editorIndentGuide.background": mix(ui["fg"], bg, 0.10),
        "editorIndentGuide.activeBackground": mix(ui["fg"], bg, 0.22),
        "editorIndentGuide.background1": mix(ui["fg"], bg, 0.10),
        "editorIndentGuide.activeBackground1": mix(ui["fg"], bg, 0.22),
        "editorRuler.foreground": ui["borderSoft"],
        "editorCodeLens.foreground": muted,
        "editorBracketMatch.background": alpha(accent, 0x1A),
        "editorBracketMatch.border": alpha(accent, 0x66),
        "editorBracketHighlight.unexpectedBracket.foreground": ui["error"],
        "editorCursor.foreground": accent,
        "editorCursor.background": bg,
        "editorMultiCursor.primary.foreground": alpha(accent, 0xCC),
        "editorMultiCursor.secondary.foreground": alpha(accent, 0x88),
        "editorLineNumber.foreground": "#97979C" if mode == "light" else "#6C7986",
        "editorLineNumber.activeForeground": "#3A3A3C" if mode == "light" else "#C7CDD4",
        "editorGutter.background": bg,
        "editorGutter.modifiedBackground": ui["modified"],
        "editorGutter.addedBackground": ui["successRuler"],
        "editorGutter.deletedBackground": ui["errorRuler"],
        "editorGutter.commentRangeForeground": muted,
        "editorGutter.foldingControlForeground": muted,
        "editorError.foreground": ui["error"],
        "editorWarning.foreground": ui["warning"],
        "editorInfo.foreground": accent,
        "editorHint.foreground": muted,
        "editorLightBulb.foreground": ui["warning"],
        "editorLightBulbAutoFix.foreground": accent,
        "problemsErrorIcon.foreground": ui["error"],
        "problemsWarningIcon.foreground": ui["warning"],
        "problemsInfoIcon.foreground": accent,
        # Overview ruler
        "editorOverviewRuler.border": "#00000000",
        "editorOverviewRuler.findMatchForeground": alpha(ui["find"], 0xAA),
        "editorOverviewRuler.rangeHighlightForeground": alpha(accent, 0x55),
        "editorOverviewRuler.selectionHighlightForeground": alpha(editor["selection"], 0xAA),
        "editorOverviewRuler.errorForeground": ui["errorRuler"],
        "editorOverviewRuler.warningForeground": ui["warningRuler"],
        "editorOverviewRuler.infoForeground": accent,
        "editorOverviewRuler.addedForeground": ui["successRuler"],
        "editorOverviewRuler.modifiedForeground": ui["modified"],
        "editorOverviewRuler.deletedForeground": ui["errorRuler"],
        # Suggestions / hovers / widgets
        "editorSuggestWidget.background": panel,
        "editorSuggestWidget.border": border,
        "editorSuggestWidget.foreground": ui["fg"],
        "editorSuggestWidget.selectedBackground": ui["listActive"],
        "editorSuggestWidget.selectedForeground": ui["selectionText"],
        "editorSuggestWidget.highlightForeground": accent,
        "editorHoverWidget.background": panel,
        "editorHoverWidget.foreground": ui["fg"],
        "editorHoverWidget.border": border,
        "editorWidget.background": panel,
        "editorWidget.foreground": ui["fg"],
        "editorWidget.border": border,
        "editorWidget.resizeBorder": accent,
        "editorStickyScroll.background": panel,
        "editorStickyScrollHover.background": hover,
        # Peek view
        "peekView.border": accent,
        "peekViewEditor.background": panel,
        "peekViewEditor.matchHighlightBackground": alpha(ui["find"], 0x44),
        "peekViewResult.background": sidebar,
        "peekViewResult.selectionBackground": ui["listActive"],
        "peekViewResult.selectionForeground": ui["selectionText"],
        "peekViewResult.lineForeground": muted,
        "peekViewResult.fileForeground": ui["fg"],
        "peekViewResult.matchHighlightBackground": alpha(ui["find"], 0x44),
        "peekViewTitle.background": chrome,
        "peekViewTitleLabel.foreground": ui["fg"],
        "peekViewTitleDescription.foreground": muted,
        # Panel / terminal
        "panel.background": panel,
        "panel.border": border,
        "panelTitle.activeForeground": ui["fg"],
        "panelTitle.activeBorder": accent,
        "panelTitle.inactiveForeground": muted,
        "panelSection.border": border,
        "panelSectionHeader.background": chrome,
        "panelSectionHeader.foreground": ui["fg"],
        "terminal.background": bg,
        "terminal.foreground": fg,
        "terminal.selectionBackground": editor["selection"],
        "terminalCursor.foreground": accent,
        "terminal.border": border,
        "terminal.ansiBlack": ui["ansi"]["black"],
        "terminal.ansiRed": ui["ansi"]["red"],
        "terminal.ansiGreen": ui["ansi"]["green"],
        "terminal.ansiYellow": ui["ansi"]["yellow"],
        "terminal.ansiBlue": ui["ansi"]["blue"],
        "terminal.ansiMagenta": ui["ansi"]["magenta"],
        "terminal.ansiCyan": ui["ansi"]["cyan"],
        "terminal.ansiWhite": ui["ansi"]["white"],
        "terminal.ansiBrightBlack": ui["ansi"]["brightBlack"],
        "terminal.ansiBrightRed": ui["ansi"]["brightRed"],
        "terminal.ansiBrightGreen": ui["ansi"]["brightGreen"],
        "terminal.ansiBrightYellow": ui["ansi"]["brightYellow"],
        "terminal.ansiBrightBlue": ui["ansi"]["brightBlue"],
        "terminal.ansiBrightMagenta": ui["ansi"]["brightMagenta"],
        "terminal.ansiBrightCyan": ui["ansi"]["brightCyan"],
        "terminal.ansiBrightWhite": ui["ansi"]["brightWhite"],
        # Debug
        "debugToolBar.background": chrome,
        "debugToolBar.border": border,
        "debugConsole.errorForeground": ui["error"],
        "debugConsole.infoForeground": accent,
        "debugConsole.warningForeground": ui["warning"],
        "debugIcon.breakpointForeground": accent,
        "debugIcon.breakpointDisabledForeground": subtle,
        "debugIcon.breakpointCurrentStackframeForeground": ui["warning"],
        "debugIcon.breakpointStackframeForeground": ui["success"],
        "debugIcon.startForeground": ui["success"],
        "editor.stackFrameHighlightBackground": alpha(ui["warning"], 0x33),
        "editor.focusedStackFrameHighlightBackground": alpha(ui["success"], 0x33),
        # Inputs / buttons / dropdowns
        "input.background": bg,
        "input.foreground": ui["fg"],
        "input.border": border,
        "input.placeholderForeground": muted,
        "inputOption.activeBackground": alpha(accent, 0x22),
        "inputOption.activeBorder": accent,
        "inputOption.activeForeground": ui["fg"],
        "inputValidation.errorBackground": alpha(ui["error"], 0x1A),
        "inputValidation.errorBorder": ui["error"],
        "inputValidation.warningBackground": alpha(ui["warning"], 0x1A),
        "inputValidation.warningBorder": ui["warning"],
        "inputValidation.infoBackground": alpha(accent, 0x1A),
        "inputValidation.infoBorder": accent,
        "dropdown.background": panel,
        "dropdown.border": border,
        "dropdown.foreground": ui["fg"],
        "dropdown.listBackground": panel,
        "button.background": accent,
        "button.foreground": "#FFFFFF",
        "button.hoverBackground": ui["accentHover"],
        "button.border": border,
        "button.secondaryBackground": mix(ui["fg"], bg, 0.08),
        "button.secondaryForeground": ui["fg"],
        "button.secondaryHoverBackground": mix(ui["fg"], bg, 0.13),
        "button.separator": border,
        "badge.background": accent,
        "badge.foreground": "#FFFFFF",
        "progressBar.background": accent,
        "pickerGroup.border": border,
        "pickerGroup.foreground": accent,
        "quickInput.background": panel,
        "quickInput.foreground": ui["fg"],
        "quickInputList.focusBackground": ui["listActive"],
        "quickInputList.focusForeground": ui["selectionText"],
        "quickInputList.focusIconForeground": accent,
        "keybindingLabel.background": mix(ui["fg"], bg, 0.06),
        "keybindingLabel.foreground": ui["fg"],
        "keybindingLabel.border": border,
        "keybindingLabel.bottomBorder": border,
        # Breadcrumbs
        "breadcrumb.foreground": muted,
        "breadcrumb.background": bg,
        "breadcrumb.focusForeground": ui["fg"],
        "breadcrumb.activeSelectionForeground": ui["fg"],
        "breadcrumbPicker.background": panel,
        # Scrollbars / minimap
        "scrollbar.shadow": "#00000000",
        "scrollbarSlider.background": alpha(ui["fg"], 0x1F),
        "scrollbarSlider.hoverBackground": alpha(ui["fg"], 0x33),
        "scrollbarSlider.activeBackground": alpha(ui["fg"], 0x4D),
        "minimap.background": bg,
        "minimap.selectionHighlight": alpha(editor["selection"], 0x88),
        "minimap.findMatchHighlight": alpha(ui["find"], 0x88),
        "minimapSlider.background": alpha(ui["fg"], 0x14),
        "minimapSlider.hoverBackground": alpha(ui["fg"], 0x22),
        "minimapSlider.activeBackground": alpha(ui["fg"], 0x33),
        # Notifications
        "notifications.background": panel,
        "notifications.foreground": ui["fg"],
        "notifications.border": border,
        "notificationCenterHeader.background": chrome,
        "notificationCenterHeader.foreground": ui["fg"],
        "notificationLink.foreground": accent,
        "notificationToast.border": border,
        "notificationsErrorIcon.foreground": ui["error"],
        "notificationsWarningIcon.foreground": ui["warning"],
        "notificationsInfoIcon.foreground": accent,
        # Git / diff
        "gitDecoration.addedResourceForeground": ui["added"],
        "gitDecoration.modifiedResourceForeground": ui["modified"],
        "gitDecoration.deletedResourceForeground": ui["deleted"],
        "gitDecoration.untrackedResourceForeground": ui["added"],
        "gitDecoration.ignoredResourceForeground": muted,
        "gitDecoration.conflictingResourceForeground": ui["warning"],
        "gitDecoration.submoduleResourceForeground": ui["modified"],
        "diffEditor.insertedTextBackground": alpha(ui["success"], 0x22),
        "diffEditor.removedTextBackground": alpha(ui["error"], 0x22),
        "diffEditor.insertedLineBackground": alpha(ui["success"], 0x14),
        "diffEditor.removedLineBackground": alpha(ui["error"], 0x14),
        "diffEditor.border": border,
        "diffEditor.diagonalFill": alpha(ui["fg"], 0x14),
        # Misc
        "editorSuggestWidget.focusHighlightForeground": accent,
        "testing.iconPassed": ui["success"],
        "testing.iconFailed": ui["error"],
        "testing.iconErrored": ui["error"],
        "testing.iconQueued": muted,
        "testing.iconSkipped": muted,
        "testing.runAction": ui["success"],
        "symbolIcon.classForeground": tok["type"],
        "symbolIcon.structForeground": tok["type"],
        "symbolIcon.interfaceForeground": tok["type"],
        "symbolIcon.functionForeground": tok["function"],
        "symbolIcon.methodForeground": tok["function"],
        "symbolIcon.variableForeground": tok["variable"],
        "symbolIcon.constantForeground": tok["constant"],
        "symbolIcon.keywordForeground": tok["keyword"],
        "symbolIcon.stringForeground": tok["string"],
        "symbolIcon.numberForeground": tok["number"],
    }

    # Remove duplicate keys introduced by convenience edits above.
    colors = dict(colors)

    version = palette.get("meta", {}).get("xcodeVersion", "27.2")
    title = "xcode-theme " + ("Light" if mode == "light" else "Dark")
    return {
        "$schema": "vscode://schemas/color-theme",
        "name": title,
        "type": mode,
        "semanticHighlighting": True,
        "semanticTokenColors": semantic,
        "colors": colors,
        "tokenColors": rules,
    }
