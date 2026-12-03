# Changelog

## 1.3.0 — 2026-12-03

- VS Code 工作台改为 **Xcode 风格**：侧边栏、工具栏、状态栏、标签栏和列表
  使用从 Xcode 27.2 亮色界面提取的暖灰色调；不再使用 VS Code 2026 的冷色 UI。
- 侧边栏 `#EEECEA`、标题栏 `#F7F5F3`、状态栏 `#F2F0EE`、列表选中 `#D9D6D2`，
  暗色对应 `#252527` / `#2B2B2E` / `#3A3A3C`。
- 编辑器背景、选区、当前行、行号和语法/语义颜色继续使用 Xcode 调色板。
- Xcode 的侧边栏使用半透明材质；VS Code 侧栏不支持壁纸透色，因此使用实色近似。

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
