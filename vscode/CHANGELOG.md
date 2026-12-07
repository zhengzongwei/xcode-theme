# Changelog

## 1.4.2 — 2026-12-07

- Preview/README wording updated from PyCharm-only to JetBrains IDEs.
- No VS Code theme color changes.

## 1.4.1 — 2026-12-03

- 新图标：亮/暗分屏 + 左右花括号，使用 Xcode 的关键字色。
- 补充 VS Code 亮色/暗色实机截图，README 中并列展示。
- 截图同时打包进 VSIX，方便离线查看。

## 1.4.0 — 2026-12-03

- VS Code 工作台回到 **VS Code 2026 Light / 2026 Dark**：直接使用 2026 主题
  解析后的工作台颜色（侧边栏 `#FAFAFD`、标题栏/状态栏 `#FAFAFD`，
  暗色 `#191A1B` 等）。
- 编辑器背景、选区、当前行、行号、终端和语法/语义颜色继续使用 **Xcode 27.2**。
- 1.3.0 的 Xcode 暖灰工作台不再使用；保留其历史记录。

## 1.2.0 — 2026-12-03

- 扩展与主题名称统一为 **`xcode-theme`**；VS Code 中的主题标签为
  `xcode-theme Light` / `xcode-theme Dark`。
- 扩展 ID 变为 `zhengzongwei.xcode-theme`。如果之前安装过
  `zhengzongwei.xcode-27-theme`，请先卸载旧扩展，避免两个扩展并存。
- 工作台继续使用 VS Code 2026 Light/Dark UI，代码配色继续使用 Xcode 27.2。

## 1.1.0 — 2026-12-03

- VS Code 工作台（侧边栏、标题栏、状态栏、面板、列表、输入框等）改为使用
  VS Code 内置 **2026 Light / 2026 Dark** 的 UI 配色。
- 编辑器背景、选区、当前行、行号、缩进参考线和语法/语义颜色继续使用
  **Xcode 27.2** 的调色板。
- 标签页、面包屑、Minimap、Sticky Scroll 的背景跟随 Xcode 编辑器背景，
  避免编辑器与 2026 UI 之间出现断层。

## 1.0.0 — 2026-12-03

- 首次发布。
- 新增 **Xcode 27.2 Light** 与 **Xcode 27.2 Dark**。
- 颜色提取自 Xcode 27.2 (27B52) 的 `Default (Light)` / `Default (Dark)` 主题。
- 覆盖 TextMate 语法、语义高亮、编辑器 UI、终端 ANSI 色与 Markdown。
