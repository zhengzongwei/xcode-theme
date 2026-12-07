# xcode-theme for VS Code

非官方主题。代码配色直接提取自 **Xcode 27.2 (27B52)** 自带的
`Default (Light)` / `Default (Dark)`；窗口 UI 使用 VS Code 内置
`2026 Light` / `2026 Dark` 的配色，因此侧边栏、标题栏、状态栏等保持
VS Code 原生观感，而编辑器内部是 Xcode 的代码色。

![xcode-theme](images/overview.png)

VS Code 1.149 实机截图（2026 Light/Dark UI + Xcode 代码色）：

| Light | Dark |
| --- | --- |
| ![VS Code Light](images/vscode-light.png) | ![VS Code Dark](images/vscode-dark.png) |

## 包含主题

| 主题 | 类型 |
| --- | --- |
| `xcode-theme Light` | 浅色 |
| `xcode-theme Dark` | 深色 |

## 安装

### 方式一：安装 VSIX（推荐）

```bash
# 在项目根目录执行
code --install-extension dist/xcode-theme-1.4.2.vsix
```

也可以在 VS Code 的扩展面板右上角 `...` → **Install from VSIX...** 选择
`dist/xcode-theme-1.4.2.vsix`。

> 1.2.0 起扩展 ID 是 `zhengzongwei.xcode-theme`。如果安装过旧版
> `zhengzongwei.xcode-27-theme`，请先卸载旧扩展再安装，避免两个扩展并存。

### 方式二：开发模式

用 VS Code 打开本目录下的 `vscode/`，按 `F5` 启动 Extension Development Host，
然后在命令面板里选择主题。

## 切换主题

`Cmd+K Cmd+T`（macOS）或 `Ctrl+K Ctrl+T`（Windows/Linux），选择：

- **xcode-theme Light**
- **xcode-theme Dark**

### 跟随系统亮暗自动切换

在 `settings.json` 中加入：

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredLightColorTheme": "xcode-theme Light",
  "workbench.preferredDarkColorTheme": "xcode-theme Dark"
}
```

## 配色

| 元素 | Light | Dark |
| --- | --- | --- |
| 编辑器背景 | `#FFFFFF` | `#1F1F24` |
| 普通文本 | `#262626` | `#DDDDDE` |
| 当前行 | `#E8F2FF` | `#23252B` |
| 选区 | `#A4CDFF` | `#515B70` |
| 关键字 | `#9B2393` | `#FC5FA3` |
| 字符串 | `#C41A16` | `#FC6A5D` |
| 数字 / 字符 | `#1C00CF` | `#D0BF69` |
| 注释 | `#5D6C79` | `#6C7986` |
| 文档注释标记 | `#4A5560` | `#92A1B1` |
| 类型（自己的代码） | `#1C464A` | `#9EF1DD` |
| 系统 / SDK 类型 | `#3900A0` | `#D0A8FF` |
| 函数（自己的代码） | `#326D74` | `#67B7A4` |
| 系统 / SDK 函数 | `#6C36A9` | `#A167E6` |
| 变量 / 常量 | `#326D74` | `#67B7A4` |
| 属性 / 装饰器 | `#815F03` | `#BF8555` |
| 宏 / 预处理 | `#643820` | `#FD8F3F` |
| 链接 | `#0E0EFF` | `#5482FF` |

上表是**代码区域**的颜色。VS Code 2026 UI 的侧边栏、标题栏、状态栏、
面板等颜色来自项目根目录的 `palette/vscode-2026-ui.json`。

## 覆盖范围

- **语言**：Swift、Objective-C、C/C++、Python、JavaScript/TypeScript、JSON、
  YAML、Markdown、HTML/CSS、Shell、Rust、Go、Java、Kotlin 等基于 TextMate
  语法的语言。
- **语义高亮**：为 `namespace`、`type`、`class`、`function`、`method`、
  `variable`、`property`、`keyword`、`decorator` 等语义 token 提供了颜色，
  并区分系统库符号（`defaultLibrary`）。
- **VS Code UI**：侧边栏、标题栏、状态栏、活动栏、标签页、面板、列表、
  输入框、通知等使用 VS Code 2026 Light/Dark 的原生配色。
- **编辑器与终端**：背景、选区、当前行、行号、缩进线、终端 ANSI 色来自 Xcode；
  Diff、Git 装饰、Minimap、Breadcrumbs、Peek View、Suggest Widget 使用 2026 样式。
- **Markdown**：标题加粗、行内代码、引用、链接、Diff 标记。

## 设计说明

- **忠实于 Xcode**：语法颜色、当前行、选区、文档注释、Markdown、控制台提示色
  都来自 Xcode 的 `.xccolortheme`。Xcode 的普通文本使用 85% 不透明度的黑/白，
  这里已按背景色合成为实色，避免不同编辑器对 alpha 的支持差异。
- **系统符号 vs 项目符号**：Xcode 用紫色系区分类似 `String`、`print` 这样的
  SDK 符号，用青绿色表示用户代码里的类型/函数/变量；主题保留了这一层次。
- **注释不斜体**：Xcode 默认注释是正体，主题没有额外加斜体。
- **UI 用 VS Code 2026，代码用 Xcode**：Xcode 的窗口 chrome 由 AppKit 绘制，
  无法直接复用到 VS Code；因此工作台采用 VS Code 内置 2026 主题的 UI 颜色，
  编辑器表面与语法颜色则保留 Xcode 调色板。标签页/面包屑/Minimap 等与编辑器
  相邻的背景会跟随 Xcode 背景，避免出现断层。
- **字体不绑定**：主题不控制字体。推荐 `SF Mono` 或 `Menlo`，13px，行高 1.1，
  最接近 Xcode 默认观感。

## 开发

项目根目录提供了一套可复现的生成流程：

```bash
python3 scripts/extract_palette.py     # 从本机 Xcode 重新提取代码 palette
python3 scripts/extract_vscode_ui.py   # 从本机 VS Code 重新提取 2026 UI palette
python3 scripts/build.py               # 生成 VS Code 主题与 JetBrains 配色
python3 scripts/package_vsix.py      # 打包 .vsix
python3 scripts/validate.py          # 校验颜色、JSON、XML、VSIX
```

预览图依赖 Pillow：

```bash
python3 scripts/make_preview.py
```

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目与 Apple 无关联。
