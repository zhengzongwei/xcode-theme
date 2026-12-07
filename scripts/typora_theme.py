"""Generate the Typora CSS themes from the Xcode/VS Code palettes."""

from __future__ import annotations

from string import Template

CSS_TEMPLATE = Template(
    r"""/*
 * xcode-theme · Light / Dark (automatic)
 * Code colors: Xcode 27.2 (27B52) Default (Light / Dark)
 * UI colors: VS Code 2026 Light/Dark
 * Unofficial theme; not affiliated with Apple.
 */

:root {
    --bg-color: $bg;
    --side-bar-bg-color: $sidebar;
    --text-color: $text;
    --control-text-color: $control;
    --control-text-hover-color: $control_hover;
    --select-text-bg-color: $selection;
    --select-text-font-color: $text;
    --search-select-bg-color: $selection;
    --search-select-text-color: $text;
    --active-file-bg-color: $active_bg;
    --active-file-text-color: $active_fg;
    --active-file-border-color: $primary;
    --item-hover-bg-color: $hover_bg;
    --item-hover-text-color: $text;
    --primary-color: $primary;
    --window-border: 1px solid $border;
    --window-border-color: $border;
    --rawblock-edit-panel-bd: $border;
    --monospace: "SF Mono", Menlo, Monaco, Consolas, "Liberation Mono", monospace;

    --xcode-bg: $bg;
    --xcode-sidebar: $sidebar;
    --xcode-text: $text;
    --xcode-border: $border;
    --xcode-border-strong: $border_strong;
    --xcode-code-bg: $code_bg;
    --xcode-inline-bg: $inline_bg;
    --xcode-table-head: $table_head;
    --xcode-table-alt: $table_alt;
    --xcode-table-border: $table_border;
    --xcode-blockquote-bg: $blockquote_bg;
    --xcode-muted: $muted;
    --xcode-link: $link;
    --xcode-inline-code: $inline_code;
    --xcode-selection: $selection;
    --xcode-current-line: $current_line;
    --xcode-line-number: $line_number;
    --xcode-mark-bg: $mark_bg;

    --xcode-keyword: $keyword;
    --xcode-string: $string;
    --xcode-number: $number;
    --xcode-comment: $comment;
    --xcode-type: $type;
    --xcode-type-system: $type_system;
    --xcode-function: $function;
    --xcode-variable: $variable;
    --xcode-attribute: $attribute;
    --xcode-preprocessor: $preprocessor;
    --xcode-error: $error;
    --xcode-success: $success;

    --code-bg: $code_bg;
    --inline-code-bg: $inline_bg;
    --table-head-bg: $table_head;
    --border-color: $border_strong;
    --menu-bg: $menu_bg;
    --menu-text: $menu_text;
    --menu-border: $menu_border;
    --menu-shadow: $menu_shadow;
    --menu-item-hover: $menu_hover;
    --menu-divider: $menu_border;
}

html {
    font-size: 16px;
    -webkit-font-smoothing: antialiased;
}

html,
body {
    background: var(--bg-color);
    color: var(--text-color);
}

body {
    margin: 0;
    padding: 0;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue",
        "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
    font-size: 16px;
    line-height: 1.75;
    -webkit-text-size-adjust: 100%;
}

content,
#typora-source {
    background: var(--bg-color);
}

#write {
    max-width: none;
    margin: 0;
    padding: 24px 28px 64px;
    background: var(--bg-color);
    color: var(--text-color);
    line-height: 1.62;
    word-break: break-word;
}

@media (max-width: 900px) {
    #write {
        padding: 20px 20px 48px;
    }
}

#write > :first-child {
    margin-top: 0;
}

#write p,
#write ul,
#write ol,
#write dl,
#write table,
#write blockquote,
#write pre,
#write .md-fences,
#write .md-math-block {
    margin-top: 0.65em;
    margin-bottom: 0.65em;
}

#write h1,
#write h2,
#write h3,
#write h4,
#write h5,
#write h6 {
    color: var(--text-color);
    font-weight: 600;
    line-height: 1.3;
    margin-top: 1.15em;
    margin-bottom: 0.4em;
    page-break-after: avoid;
}

#write h1 {
    font-size: 1.9em;
    padding-bottom: 0;
    border-bottom: 0;
}

#write h2 {
    font-size: 1.45em;
    padding-bottom: 0;
    border-bottom: 0;
}

#write h3 {
    font-size: 1.2em;
}

#write h4 {
    font-size: 1.05em;
}

#write h5 {
    font-size: 1em;
}

#write h6 {
    font-size: 0.92em;
    color: var(--xcode-muted);
}

#write strong {
    font-weight: 650;
}

#write em {
    font-style: italic;
}

#write del {
    color: var(--xcode-muted);
}

#write a {
    color: var(--xcode-link);
    text-decoration: underline;
    text-underline-offset: 2px;
    text-decoration-thickness: 1px;
}

#write a:hover {
    text-decoration-thickness: 2px;
}

#write hr {
    border: 0;
    border-top: 1px solid var(--xcode-border);
    margin: 2em 0;
}

#write blockquote {
    margin: 0.9em 0;
    padding: 0 0 0 14px;
    border-left: 3px solid var(--xcode-border-strong);
    border-radius: 0;
    background: transparent;
    color: var(--text-color);
}

#write blockquote p {
    margin: 0.25em 0;
}

#write ul,
#write ol {
    padding-left: 1.75em;
}

#write ul {
    list-style-type: disc;
}

#write ul ul {
    list-style-type: circle;
}

#write ul ul ul {
    list-style-type: square;
}

#write ol {
    list-style-type: decimal;
}

#write ol ol {
    list-style-type: lower-alpha;
}

#write li {
    margin: 0.2em 0;
}

#write ul > li::marker {
    color: var(--primary-color);
    font-size: 0.9em;
}

#write ol > li::marker {
    color: var(--primary-color);
    font-weight: 600;
    font-variant-numeric: tabular-nums;
}

#write li > p {
    margin: 0.2em 0;
}

#write .md-task-list-item > input {
    accent-color: var(--primary-color);
}

#write .md-task-list-item > input:checked ~ p {
    color: var(--xcode-muted);
}

#write code,
#write tt {
    font-family: var(--monospace);
    font-size: 0.9em;
    color: var(--xcode-inline-code);
    background: var(--xcode-inline-bg);
    border: 0;
    border-radius: 3px;
    padding: 1px 4px;
}

#write .md-fences code,
#write .md-fences tt,
#write pre code {
    color: inherit;
    background: transparent;
    border: 0;
    border-radius: 0;
    padding: 0;
    font-size: inherit;
}

#write pre,
#write .md-fences {
    font-family: var(--monospace);
    background: var(--xcode-code-bg);
    border: 0;
    border-radius: 0;
    padding: 12px 16px;
    font-size: 0.86em;
    line-height: 1.55;
    color: var(--text-color);
    overflow-x: auto;
}

#write .md-fences {
    position: relative;
    margin: 0.9em 0;
    padding: 12px 16px;
}

#write .md-fences[lang] {
    padding-top: 30px;
}

#write .md-fences[lang]:before {
    content: attr(lang);
    position: absolute;
    top: 8px;
    left: 14px;
    font-family: var(--monospace);
    font-size: 11px;
    line-height: 1;
    color: var(--xcode-line-number);
    text-transform: none;
    pointer-events: none;
}

#write .md-fences .CodeMirror {
    background: transparent;
    color: var(--text-color);
    font-family: var(--monospace);
    font-size: inherit;
    line-height: inherit;
}

#write .md-fences .CodeMirror-lines {
    padding: 0;
}

#write .md-fences .CodeMirror pre {
    padding: 0;
    margin: 0;
    background: transparent;
    border: 0;
    border-radius: 0;
}

#write .md-fences .CodeMirror-gutters {
    background: transparent;
    border-right: 0;
}

#write .md-fences .CodeMirror-linenumber,
#write .CodeMirror-linenumber {
    color: var(--xcode-line-number);
}

#write .CodeMirror-cursor {
    border-left: 2px solid var(--primary-color);
}

#write .CodeMirror-activeline-background,
#write .CodeMirror-activeline .CodeMirror-linebackground {
    background: transparent;
}

#write .md-fences .CodeMirror-activeline-background,
#write .md-fences .CodeMirror-activeline .CodeMirror-linebackground {
    background: transparent;
}

/* Code token colors (code fences) */
.cm-s-inner .cm-keyword,
.cm-s-inner .cm-atom,
.cm-s-typora-default .cm-keyword,
.cm-s-typora-default .cm-atom {
    color: var(--xcode-keyword);
}

.cm-s-inner .cm-string,
.cm-s-inner .cm-string-2,
.cm-s-typora-default .cm-string {
    color: var(--xcode-string);
}

.cm-s-inner .cm-number,
.cm-s-typora-default .cm-number {
    color: var(--xcode-number);
}

.cm-s-inner .cm-comment,
.cm-s-inner.cm-comment,
.cm-s-typora-default .cm-comment,
.cm-s-typora-default .cm-code {
    color: var(--xcode-comment);
}

.cm-s-inner .cm-def,
.cm-s-inner .cm-property,
.cm-s-inner .cm-variable,
.cm-s-inner .cm-variable-2,
.cm-s-typora-default .cm-property,
.cm-s-typora-default .cm-variable,
.cm-s-typora-default .cm-variable-2 {
    color: var(--text-color);
}

.cm-s-inner .cm-variable-3,
.cm-s-inner .cm-type,
.cm-s-inner .cm-qualifier,
.cm-s-typora-default .cm-type,
.cm-s-typora-default .cm-qualifier {
    color: var(--xcode-type);
}

.cm-s-inner .cm-builtin {
    color: var(--xcode-type-system);
}

.cm-s-inner .cm-tag,
.cm-s-typora-default .cm-tag {
    color: var(--xcode-keyword);
}

.cm-s-inner .cm-attribute {
    color: var(--xcode-attribute);
}

.cm-s-inner .cm-meta,
.cm-s-typora-default .cm-meta {
    color: var(--xcode-preprocessor);
}

.cm-s-inner .cm-link,
.cm-s-typora-default .cm-link {
    color: var(--xcode-link);
}

.cm-s-inner .cm-operator,
.cm-s-inner .cm-bracket,
.cm-s-inner .cm-punctuation,
.cm-s-typora-default .cm-operator,
.cm-s-typora-default .cm-bracket {
    color: var(--text-color);
}

.cm-s-inner .cm-error,
.cm-s-typora-default .cm-error,
.cm-s-inner .cm-negative {
    color: var(--xcode-error);
}

.cm-s-inner .cm-positive {
    color: var(--xcode-success);
}

.cm-s-inner .cm-header,
.cm-s-typora-default .cm-header {
    color: var(--text-color);
    font-weight: 600;
}

/* Prism / highlight.js fallback for rendered code blocks */
.token.keyword,
.token.control,
.token.important,
.token.atrule,
.hljs-keyword,
.hljs-selector-tag,
.hljs-literal,
.hljs-doctag {
    color: var(--xcode-keyword);
}

.token.string,
.token.char,
.token.regex,
.token.attr-value,
.hljs-string,
.hljs-regexp {
    color: var(--xcode-string);
}

.token.number,
.token.boolean,
.token.constant,
.token.symbol,
.hljs-number {
    color: var(--xcode-number);
}

.token.comment,
.token.prolog,
.token.doctype,
.token.cdata,
.hljs-comment,
.hljs-quote {
    color: var(--xcode-comment);
}

.token.function,
.token.method,
.hljs-function,
.hljs-title.function_ {
    color: var(--text-color);
}

.token.class-name,
.token.type,
.token.selector,
.token.namespace,
.hljs-class .hljs-title,
.hljs-type {
    color: var(--xcode-type);
}

.token.builtin,
.hljs-built_in,
.hljs-builtin-name {
    color: var(--xcode-type-system);
}

.token.variable,
.token.parameter,
.token.property,
.hljs-variable,
.hljs-params {
    color: var(--text-color);
}

.token.attr-name,
.token.decorator,
.hljs-attr,
.hljs-attribute {
    color: var(--xcode-attribute);
}

.token.tag,
.hljs-tag {
    color: var(--xcode-keyword);
}

.token.meta,
.hljs-meta {
    color: var(--xcode-preprocessor);
}

.token.operator,
.token.punctuation,
.token.bracket {
    color: var(--text-color);
}

.token.url,
.hljs-link {
    color: var(--xcode-link);
}

.token.deleted,
.hljs-deletion {
    color: var(--xcode-error);
}

.token.inserted,
.hljs-addition {
    color: var(--xcode-success);
}

.token.bold {
    font-weight: 600;
}

.token.italic {
    font-style: italic;
}

/* INI/conf files are essentially plain text in Xcode: keep keys/values
   neutral and only tint comments. */
#write .md-fences[lang="ini"] .cm-keyword,
#write .md-fences[lang="ini"] .cm-atom,
#write .md-fences[lang="ini"] .cm-variable,
#write .md-fences[lang="ini"] .cm-variable-2,
#write .md-fences[lang="ini"] .cm-property,
#write .md-fences[lang="ini"] .cm-def,
#write .md-fences[lang="ini"] .cm-string,
#write .md-fences[lang="ini"] .cm-string-2,
#write .md-fences[lang="ini"] .cm-link,
#write .md-fences[lang="ini"] .cm-number,
#write .md-fences[lang="ini"] .token.keyword,
#write .md-fences[lang="ini"] .token.string,
#write .md-fences[lang="ini"] .token.number,
#write .md-fences[lang="ini"] .token.variable,
#write .md-fences[lang="ini"] .token.property {
    color: var(--text-color);
}

/* Source mode */
#typora-source,
#typora-source .CodeMirror,
.cm-s-typora-default {
    background: var(--bg-color);
    color: var(--text-color);
}

.cm-s-typora-default .CodeMirror-cursor {
    border-left: 2px solid var(--primary-color);
}

.cm-s-typora-default .CodeMirror-activeline-background {
    background: var(--xcode-current-line);
}

.CodeMirror-selected,
.CodeMirror-selectedtext {
    background: var(--xcode-selection) !important;
    color: var(--text-color) !important;
    text-shadow: none;
}

::selection {
    background: var(--xcode-selection);
    color: var(--text-color);
    text-shadow: none;
}

/* Tables */
#write .table-wrapper {
    overflow-x: auto;
}

#write table {
    border-collapse: collapse;
    border-spacing: 0;
    width: 100%;
    margin: 1em 0;
    font-size: 0.92em;
    line-height: 1.55;
}

#write table th,
#write table td {
    border: 1px solid var(--xcode-border-strong);
    padding: 7px 10px;
    vertical-align: top;
}

#write table th {
    background: var(--xcode-table-head);
    font-weight: 600;
}

#write table tbody tr:nth-child(2n) td {
    background: var(--xcode-table-alt);
}

#write table tbody tr:hover td {
    background: var(--item-hover-bg-color);
}

#write table code {
    font-size: 0.86em;
}

/* GitHub-style alerts in Typora */
#write .md-alert {
    margin: 0.9em 0;
    padding: 0.55em 0.9em;
    border: 0;
    border-left: 3px solid var(--primary-color);
    border-radius: 0;
    background: var(--xcode-blockquote-bg);
}

#write .md-alert-note {
    border-left-color: var(--primary-color);
}

#write .md-alert-tip {
    border-left-color: var(--xcode-success);
}

#write .md-alert-important {
    border-left-color: var(--xcode-keyword);
}

#write .md-alert-warning {
    border-left-color: var(--xcode-attribute);
}

#write .md-alert-caution {
    border-left-color: var(--xcode-error);
}

#write .md-alert-text {
    font-weight: 600;
}

#write .md-alert-text-note {
    color: var(--primary-color);
}

#write .md-alert-text-tip {
    color: var(--xcode-success);
}

#write .md-alert-text-important {
    color: var(--xcode-keyword);
}

#write .md-alert-text-warning {
    color: var(--xcode-attribute);
}

#write .md-alert-text-caution {
    color: var(--xcode-error);
}

#write img {
    max-width: 100%;
    height: auto;
}

/* Mark / kbd / footnotes */
#write mark {
    background: var(--xcode-mark-bg);
    color: inherit;
    padding: 0 0.12em;
    border-radius: 2px;
}

#write kbd {
    font-family: var(--monospace);
    font-size: 0.82em;
    padding: 1px 6px;
    color: var(--text-color);
    background: var(--xcode-inline-bg);
    border: 1px solid var(--xcode-border-strong);
    border-bottom-width: 2px;
    border-radius: 4px;
}

#write .footnotes,
#write .footnote-line {
    color: var(--xcode-muted);
    font-size: 0.9em;
}

#write sup.md-footnote {
    background: var(--xcode-inline-bg);
    color: var(--xcode-link);
}

/* Sidebar */
#typora-sidebar,
#typora-sidebar .sidebar-content,
#typora-sidebar .sidebar-content-content,
#typora-sidebar #file-library,
#typora-sidebar #outline-content {
    background: var(--side-bar-bg-color);
    color: var(--text-color);
}

#typora-sidebar {
    border: 0;
}

#typora-sidebar .sidebar-footer {
    background: transparent;
    border: 0;
    color: var(--control-text-color);
}

#typora-sidebar .sidebar-tabs,
#typora-sidebar .sidebar-content,
#typora-sidebar .sidebar-content-content,
#typora-sidebar #file-library,
#typora-sidebar #file-library-tree,
#typora-sidebar #file-library-list {
    border-top: 0 !important;
    border-bottom: 0 !important;
}

#typora-sidebar .file-list-item,
#typora-sidebar .file-node-content {
    color: var(--text-color);
    border-radius: 4px;
    border-bottom: 0;
}

#typora-sidebar .file-list-item.select,
#typora-sidebar .file-list-item.active {
    outline: none !important;
    border-bottom: 0 !important;
    border-left: 0;
}

/* Tree mode: Typora draws the selection/underline on .file-node-background. */
#typora-sidebar .file-list-item,
#typora-sidebar .file-list-item *,
#typora-sidebar .file-node-content,
#typora-sidebar .file-node-content *,
#typora-sidebar .file-node-background,
#typora-sidebar .file-list-item-file-name {
    text-decoration: none !important;
    border-bottom: 0 !important;
    outline: none !important;
    box-shadow: none !important;
}

#typora-sidebar .file-tree-node.active > .file-node-content,
#typora-sidebar .file-tree-node.active > .file-node-background,
#typora-sidebar .file-tree-node.select > .file-node-background {
    border: 0 !important;
    outline: none !important;
    box-shadow: none !important;
}

#typora-sidebar .file-list-item:hover,
#typora-sidebar .file-node-content:hover,
#typora-sidebar .file-node-content:hover .file-node-background {
    background: var(--item-hover-bg-color);
    color: var(--item-hover-text-color);
}

#typora-sidebar .file-list-item.active,
#typora-sidebar .file-node-content.active,
#typora-sidebar .file-node-content.active .file-node-background {
    background: var(--active-file-bg-color);
    color: var(--active-file-text-color);
}


#typora-sidebar .file-list-item-parent-loc,
#typora-sidebar .file-list-item-summary,
#typora-sidebar .file-list-item-time,
#typora-sidebar .file-info-field,
#typora-sidebar .file-info-field-value {
    color: var(--xcode-muted);
}

#typora-sidebar .info-panel-tab:hover,
#typora-sidebar .sidebar-tabs .tab:hover {
    color: var(--control-text-hover-color);
}

#typora-sidebar .active-tab-files #info-panel-tab-file,
#typora-sidebar .active-tab-outline #info-panel-tab-outline {
    color: var(--primary-color);
}

#typora-sidebar .outline-item.active,
#typora-sidebar .outline-item:hover {
    color: var(--primary-color);
}

#typora-sidebar .outline-item.active {
    background: var(--active-file-bg-color);
    border-radius: 4px;
}

#typora-sidebar .sidebar-footer-item:hover,
#typora-sidebar .sidebar-footer-item:focus {
    color: var(--control-text-hover-color);
}

/* Search / notifications / menus */
#md-searchpanel,
#md-notification,
#typora-quick-open,
.typora-quick-open-item,
.modal-content,
.dropdown-menu,
.megamenu-menu {
    background: var(--menu-bg);
    color: var(--menu-text);
    border-color: var(--menu-border);
}

#md-searchpanel,
#md-notification {
    border-bottom: 1px solid var(--menu-border);
}

#md-searchpanel input,
#typora-quick-open input,
.modal-content input,
.modal-content textarea,
.modal-content select {
    background: var(--bg-color);
    color: var(--text-color);
    border: 1px solid var(--menu-border);
}

#typora-quick-open {
    border: 1px solid var(--menu-border);
    border-radius: 8px;
    box-shadow: var(--menu-shadow);
}

.typora-quick-open-item:hover,
.typora-quick-open-item.active,
.dropdown-menu > li > a:hover,
.dropdown-menu > li > a:focus {
    background: var(--menu-item-hover);
    color: var(--menu-text);
}

.modal-content {
    border: 1px solid var(--menu-border);
    box-shadow: var(--menu-shadow);
}

.modal-header,
.modal-footer {
    border-color: var(--menu-border);
}

/* Footer / status */
footer.ty-footer {
    background: transparent;
    border-top: 1px solid var(--xcode-border);
    color: var(--control-text-color);
}

footer.ty-footer .footer-item:hover,
footer.ty-footer .footer-btn:hover {
    color: var(--control-text-hover-color);
}

/* Keep Typora's native scrollbars; global scrollbar styling forces a
   horizontal bar onto the empty sidebar. */

/* Print keeps a light page even for the dark theme */
@media print {
    html,
    body,
    content,
    #write {
        background: #FFFFFF !important;
        color: #262626 !important;
    }
}
"""
)


def build_css(mode: str, palette: dict, vscode_ui: dict) -> str:
    theme = palette["themes"][mode]
    roles = theme["roles"]
    editor = theme["editor"]
    ui = vscode_ui[mode]
    is_light = mode == "light"

    border = ui.get("sideBar.border", "#E4E5E6")
    colors = {
        "label": "Light" if is_light else "Dark",
        "bg": editor["background"],
        "sidebar": ui.get("sideBar.background", "#FAFAFD"),
        "text": roles["plain"],
        "control": ui.get("statusBar.foreground", "#606060"),
        "control_hover": ui.get("foreground", "#202020"),
        "selection": editor["selection"],
        "active_bg": ui.get("list.activeSelectionBackground", "#00000025"),
        "active_fg": ui.get("list.activeSelectionForeground", "#202020"),
        "hover_bg": ui.get("list.hoverBackground", "#00000014"),
        "primary": ui.get("button.background", ui.get("focusBorder", "#0069CC")),
        "border": "#E5E5E5" if is_light else "#2A2B2C",
        "border_strong": "#D9D9DE" if is_light else "#3A3A3C",
        "code_bg": "#F5F5F5" if is_light else "#1F1F24",
        "inline_bg": "#F2F2F2" if is_light else "#2A2A30",
        "table_head": "#F7F7F7" if is_light else "#2A2A30",
        "table_alt": "#FAFAFA" if is_light else "#232327",
        "table_border": "#D0D0D5" if is_light else "#3A3A3C",
        "blockquote_bg": "#F8F8FB" if is_light else "#232326",
        "muted": roles["comment"],
        "link": roles["url"],
        "inline_code": roles["markupCode"] if is_light else roles["keyword"],
        "current_line": editor["currentLine"],
        "line_number": "#97979C" if is_light else "#6C7986",
        "mark_bg": "#FFD60A66" if is_light else "#FFD60A40",
        "menu_bg": ui.get("menu.background", ui.get("panel.background", "#FAFAFD")),
        "menu_text": ui.get("menu.foreground", ui.get("foreground", "#202020")),
        "menu_border": ui.get("menu.border", border),
        "menu_hover": ui.get("menu.selectionBackground", "#0069CC1A"),
        "menu_shadow": "0 4px 16px rgba(0, 0, 0, 0.10)"
        if is_light
        else "0 8px 24px rgba(0, 0, 0, 0.45)",
        "scrollbar": "#00000026" if is_light else "#FFFFFF26",
        "scrollbar_hover": "#00000040" if is_light else "#FFFFFF40",
        "keyword": roles["keyword"],
        "string": roles["string"],
        "number": roles["number"],
        "comment": roles["comment"],
        "type": roles["type"],
        "type_system": roles["typeSystem"],
        "function": roles["function"],
        "variable": roles["variable"],
        "attribute": roles["attribute"],
        "preprocessor": roles["preprocessor"],
        "error": "#D70015" if is_light else "#FF6B60",
        "success": "#1A7F37" if is_light else "#30D158",
    }
    return CSS_TEMPLATE.substitute(colors)


def build_auto_css(palette: dict, vscode_ui: dict) -> str:
    """Return one CSS file with a light base and a media-query dark override."""
    light = build_css("light", palette, vscode_ui)
    dark = build_css("dark", palette, vscode_ui)
    start = dark.index(":root {")
    end = dark.index("\n}", start) + 2
    dark_root = dark[start:end]
    indented = "\n".join("    " + line if line.strip() else line for line in dark_root.splitlines())
    return (
        light
        + "\n\n/* Automatic dark mode: follows the Typora/OS appearance. */\n"
        + "@media (prefers-dark-interface), (prefers-color-scheme: dark) {\n"
        + indented
        + "\n}\n"
    )
