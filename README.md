# xcode-theme

`xcode-theme` 是一套基于 **Xcode 27.2** 默认代码配色的编辑器主题，同时支持 **VS Code**、**JetBrains IDEs（PyCharm / IntelliJ IDEA / GoLand / WebStorm 等）**
与 **Typora**，包含亮色与暗色两个版本。

**代码配色**直接用脚本从 Xcode 自带的
`Default (Light).xccolortheme` / `Default (Dark).xccolortheme` 解析，
保证和 Xcode 27.2 (27B52) 的默认编辑器一致；**VS Code 的窗口 UI**
（侧边栏、标题栏、状态栏、面板、列表、输入框等）使用 VS Code 内置
`2026 Light` / `2026 Dark` 的配色，避免自绘 chrome 和 VS Code 原生观感不一致。

![xcode-theme 预览](preview/overview.png)

VS Code 1.149 实机效果（2026 Light/Dark UI + Xcode 代码色）：

| Light | Dark |
| --- | --- |
| ![VS Code Light](preview/vscode-light.png) | ![VS Code Dark](preview/vscode-dark.png) |

## 特性

- **亮 / 暗双主题**，分别对应 Xcode 的 `Default (Light)` 与 `Default (Dark)`。
- **三个平台**：
  - VS Code 扩展，可直接安装 `.vsix`；
  - JetBrains 插件，提供 **Islands Light/Dark + Xcode 配色** 的 UI 主题，另附独立 `.icls`；
  - Typora 单文件 CSS 主题，亮/暗自动切换，覆盖 Markdown 预览、代码块、侧边栏和源码模式。
- **VS Code 原生 UI + Xcode 代码色**：工作台使用 VS Code 2026 亮/暗主题的
  UI 颜色；编辑器背景、选区、当前行、行号和语法颜色使用 Xcode。
- **区分系统符号与项目符号**：SDK 类型/函数/变量使用 Xcode 的紫色系，
  自定义类型/函数/变量使用青绿色系。
- **覆盖完整**：关键字、字符串、数字、注释、文档注释、属性、宏、
  Markdown、HTML/CSS、终端 ANSI、Diff、Git 装饰、语义高亮。
- **可复现**：同一份 palette 生成三个平台的配色；Xcode 升级后可重新提取。

## 快速开始

| 平台 | 文件 | 安装方式 |
| --- | --- | --- |
| VS Code | `dist/xcode-theme-1.4.2.vsix` | 扩展面板 → `...` → *Install from VSIX* |
| VS Code（命令行） | 同上 | `code --install-extension dist/xcode-theme-1.4.2.vsix` |
| JetBrains 插件（推荐） | `dist/xcode-theme-jetbrains-plugin-1.0.4.zip` | Settings → Plugins → 齿轮 → Install Plugin from Disk |
| JetBrains 插件（备用） | `dist/xcode-theme-jetbrains-plugin-1.0.4.jar` | 同一入口直接选择 JAR |
| JetBrains .icls（备用） | `dist/xcode-theme-icls.zip` | 解压后按下方说明导入 |
| JetBrains | `jetbrains/xcode-light.icls` | Settings → Editor → Color Scheme → 齿轮 → Import Scheme |
| JetBrains | `jetbrains/xcode-dark.icls` | 同上 |
| Typora | `dist/xcode-theme-typora.zip` | 解压到 Typora 主题目录 |
| Typora | `typora/xcode-theme.css` | Preferences → Appearance → Open Theme Folder |

选择主题：

- VS Code：`Cmd+K Cmd+T` / `Ctrl+K Ctrl+T` → `xcode-theme Light` 或 `xcode-theme Dark`。
- JetBrains 插件：Settings → Appearance & Behavior → Appearance → Theme →
  `xcode-light` 或 `xcode-dark`；编辑器配色会自动切换到
  `xcode-light` / `xcode-dark`。
- JetBrains .icls：Settings → Editor → Color Scheme → 选择 `xcode-light` / `xcode-dark`。
- Typora：菜单 **Themes** → `xcode-theme`；Appearance 选 **System** 即可自动明暗。

更详细的安装说明见 [vscode/README.md](vscode/README.md)、
[jetbrains/README.md](jetbrains/README.md) 和 [typora/README.md](typora/README.md)。

要把 VS Code 扩展和 JetBrains 插件发布到各自商店，见
[PUBLISHING.md](PUBLISHING.md)。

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

> Xcode 的普通文本使用 85% 不透明度的黑/白，上表是合成到背景色后的实色值。
> 代码调色板在 [`palette/xcode-27.2.json`](palette/xcode-27.2.json)；
> VS Code 2026 UI 调色板在
> [`palette/vscode-2026-ui.json`](palette/vscode-2026-ui.json)。

## 目录结构

```text
.
├── palette/
│   ├── xcode-27.2.json          # Xcode 代码配色
│   └── vscode-2026-ui.json      # VS Code 2026 工作台 UI 配色
├── scripts/
│   ├── extract_palette.py       # 解析 .xccolortheme → 代码 palette
│   ├── extract_vscode_ui.py     # 解析 VS Code 2026 主题 → UI palette
│   ├── vscode_theme.py          # 生成 VS Code 主题
│   ├── jetbrains_scheme.py      # 生成 JetBrains .icls
│   ├── build.py                 # 生成全部产物
│   ├── package_vsix.py          # 打包 .vsix
│   ├── package_jetbrains_icls.py # 打包 JetBrains .icls zip
│   ├── build_jetbrains_plugin.py # 打包 JetBrains Islands 插件
│   ├── build_typora.py          # 生成 Typora CSS 主题
│   ├── typora_theme.py          # Typora CSS 模板
│   ├── build_all.py             # 一键构建全部平台
│   ├── make_preview.py          # 生成预览图
│   ├── make_icon.py             # 生成扩展图标
│   └── validate.py              # 校验颜色 / JSON / XML / VSIX
├── vscode/
│   ├── package.json
│   ├── icon.png
│   ├── themes/*.json
│   └── README.md
├── jetbrains/
│   ├── xcode-light.icls
│   ├── xcode-dark.icls
│   └── README.md
├── jetbrains-plugin/
│   ├── META-INF/plugin.xml
│   ├── colorSchemes/*.xml
│   └── themes/*.theme.json
├── typora/
│   ├── xcode-theme.css
│   └── README.md
├── preview/                     # README 预览图
├── dist/                        # 打包产物
└── README.md
```

## 实现方式

### 1. 提取 Xcode palette

Xcode 27.2 的内置主题位于：

```text
Xcode.app/Contents/SharedFrameworks/DVTUserInterfaceKit.framework/
  Versions/A/Resources/FontAndColorThemes/Default (Light).xccolortheme
  Versions/A/Resources/FontAndColorThemes/Default (Dark).xccolortheme
```

这些是 plist 文件。`scripts/extract_palette.py` 读取其中的
`DVTSourceTextSyntaxColors`、当前行、选区、控制台与滚动条标记颜色，
把带 alpha 的值合成到背景色，输出语义化的 palette。

### 2. 提取 VS Code 2026 UI

VS Code 1.149 的内置默认主题位于：

```text
Visual Studio Code.app/Contents/Resources/app/extensions/
  theme-defaults/themes/2026-light.json
  theme-defaults/themes/2026-dark.json
```

这两个文件通过 `include` 继承 `light_modern` / `dark_modern` 等基础主题。
`scripts/extract_vscode_ui.py` 递归合并 include 链，只取工作台 `colors`，
输出 `palette/vscode-2026-ui.json`。

### 3. 生成各平台的配置

- `scripts/vscode_theme.py` 以 2026 UI 为底，覆盖编辑器表面（背景、选区、
  当前行、行号、缩进线）和语法/语义颜色为 Xcode，然后生成主题 JSON。
- `scripts/jetbrains_scheme.py` 生成 JetBrains `.icls` XML，包含
  `TEXT`、`SELECTION_BACKGROUND`、`CARET_ROW_COLOR` 等编辑器颜色，
  以及 `DEFAULT_*`、`PY.*` 语法属性。

各平台的代码颜色都来自同一份 Xcode palette，避免“亮色一个样、暗色另一个样”。

### 4. JetBrains 插件：Islands + Xcode

JetBrains 插件不是重新画一套 UI，而是复用内置 Islands 主题：

- `themes/xcode-theme-islands-light.theme.json` / `-dark` 通过 `parentTheme`
  引用 JetBrains IDE 2026.3 内置的 Islands 主题，只覆盖 `name` 和 `editorScheme`；
- `editorScheme` 指向插件内置的 `xcode-light` / `xcode-dark`；
- 因此在 IDE 的 **Appearance → Theme** 里选择
  `xcode-light` / `xcode-dark` 时，Islands 窗口样式保留，编辑器自动变成
  Xcode 配色。

插件优先级：选择 UI 主题自动切换编辑器方案；如果手动改回别的配色，
需要重新选择一次主题或手动选 `xcode-theme`。

### 5. Typora：CSS 主题

Typora 使用单文件 CSS 主题。`scripts/typora_theme.py` 用同一份 palette 生成
`typora/xcode-theme.css`：

- 亮色变量作为基础；
- 通过 `@media (prefers-dark-interface), (prefers-color-scheme: dark)` 覆盖
  为暗色变量；
- 编辑器背景、代码块 token 颜色、当前行、选区、行号来自 Xcode；侧边栏、
  菜单、搜索框等使用 VS Code 2026 Light/Dark 的 UI 颜色。

因此只需要安装一个主题，Typora 的 Appearance 设为 **System** 时会跟随系统
自动切换明暗。

### 6. 校验

```bash
python3 scripts/validate.py
```

会检查：

- palette 是否来自 Xcode 27.2 (27B52)；
- VS Code 2026 UI palette 是否完整、主题是否同时使用了 2026 UI 与 Xcode 代码色；
- VS Code JSON 的合法性、颜色格式、必要作用域；
- `.icls` XML 结构、父方案、颜色格式与关键属性；
- Typora CSS 是否包含完整的变量、代码块 token 规则和括号是否平衡；
- `.vsix`、JetBrains 插件和 Typora zip 的包内结构。

## 重新生成

```bash
# 一键构建全部产物（推荐）
python3 scripts/build_all.py

# 或者从本机 Xcode 重新提取后再构建
python3 scripts/extract_palette.py

# 1b. 从本机 VS Code 重新提取 2026 UI 配色（VS Code 升级后可用）
python3 scripts/extract_vscode_ui.py

# 2. 生成 VS Code 主题 + JetBrains 配色
python3 scripts/build.py

# 3. 生成预览图（需要 Pillow）
python3 scripts/make_preview.py

# 4. 打包 VSIX、JetBrains .icls zip、JetBrains 插件与 Typora zip
python3 scripts/package_vsix.py
python3 scripts/package_jetbrains_icls.py
python3 scripts/build_jetbrains_plugin.py
python3 scripts/build_typora.py

# 5. 校验
python3 scripts/validate.py
```

## 设计取舍

- **VS Code UI 用 2026，代码用 Xcode**：Xcode 的窗口、工具栏由 AppKit 绘制，
  没有可直接复用的 VS Code 工作台配色；因此 VS Code 侧直接采用其内置
  `2026 Light` / `2026 Dark` 的 UI 颜色，只把代码区域替换为 Xcode 调色板。
  这样既保留 VS Code 原生的侧边栏/标题栏/状态栏观感，又保持 Xcode 的代码配色。
- **注释保持正体**：Xcode 默认不斜体注释，因此主题没有额外加斜体。
- **系统符号用紫色**：`String`、`print`、`UUID` 这类系统符号与用户代码
  用不同色系，这是 Xcode 默认主题的重要特征。
- **JetBrains 双形态**：插件复用 Islands UI 并自动应用 Xcode 编辑器配色，
  适合日常使用；独立 `.icls` 则跨 PyCharm/IntelliJ/CLion/GoLand 通用，
  适合只想要编辑器配色的场景。
- **Typora 用 CSS 变量映射**：Typora 没有工作台概念，因此用 2026 UI 的
  侧边栏/菜单颜色搭配 Xcode 的编辑器与代码 token 颜色；亮暗通过媒体查询
  切换同一组 CSS 变量，只安装一个主题文件。

## 兼容性

- **VS Code**：`1.80+`；UI 颜色以 VS Code `1.149.0` 的 2026 Light/Dark 为基准。
  更低版本会忽略不认识的 2026 颜色键，但代码配色仍然生效。
- **JetBrains 插件**：2026.3（build 263，Islands UI，PyCharm/IDEA/GoLand/WebStorm 等）；依赖内置 Islands 主题。
- **JetBrains .icls**：2023.3+；按 PyCharm 2026.3 的 `PyHighlighter` 键名核对，其他 IDE 忽略 Python 专属属性。
- **Typora**：1.x（按 Typora 1.14.18 的主题 CSS 结构核对）；Appearance 设为
  **System** 时自动跟随系统亮暗。

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目为个人作品，与 Apple 无关联。
