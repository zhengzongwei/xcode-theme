# xcode-theme

`xcode-theme` 是一套基于 **Xcode 27.2** 默认代码配色的编辑器主题，同时支持 **VS Code** 与
**PyCharm / JetBrains IDE**，包含亮色与暗色两个版本。

**代码配色**直接用脚本从 Xcode 自带的
`Default (Light).xccolortheme` / `Default (Dark).xccolortheme` 解析，
保证和 Xcode 27.2 (27B52) 的默认编辑器一致；**VS Code 的窗口 UI**
（侧边栏、工具栏、状态栏、标签栏、列表选中色）也按 Xcode 的暖灰色调实现，
而不是套用 VS Code 自己的 2026 主题配色。

![xcode-theme 预览](preview/overview.png)

VS Code 1.149 实机效果（Xcode 风格 UI + Xcode Light 代码色）：

![VS Code 实机截图](preview/vscode-light.png)

## 特性

- **亮 / 暗双主题**，分别对应 Xcode 的 `Default (Light)` 与 `Default (Dark)`。
- **两个平台**：
  - VS Code 扩展，可直接安装 `.vsix`；
  - PyCharm 配色方案 `.icls`，通过 *Import Scheme* 导入。
- **Xcode 风格 UI + Xcode 代码色**：侧边栏、工具栏、状态栏、标签栏和列表
  使用 Xcode 的暖灰色调；编辑器背景、选区、当前行、行号和语法颜色也使用 Xcode。
- **区分系统符号与项目符号**：SDK 类型/函数/变量使用 Xcode 的紫色系，
  自定义类型/函数/变量使用青绿色系。
- **覆盖完整**：关键字、字符串、数字、注释、文档注释、属性、宏、
  Markdown、HTML/CSS、终端 ANSI、Diff、Git 装饰、语义高亮。
- **可复现**：同一份 palette 生成两个平台的配色；Xcode 升级后可重新提取。

## 快速开始

| 平台 | 文件 | 安装方式 |
| --- | --- | --- |
| VS Code | `dist/xcode-theme-1.3.0.vsix` | 扩展面板 → `...` → *Install from VSIX* |
| VS Code（命令行） | 同上 | `code --install-extension dist/xcode-theme-1.3.0.vsix` |
| PyCharm（打包） | `dist/xcode-theme-pycharm.zip` | 解压后按下方说明导入 |
| PyCharm | `pycharm/xcode-theme Light.icls` | Settings → Editor → Color Scheme → 齿轮 → Import Scheme |
| PyCharm | `pycharm/xcode-theme Dark.icls` | 同上 |

选择主题：

- VS Code：`Cmd+K Cmd+T` / `Ctrl+K Ctrl+T` → `xcode-theme Light` 或 `xcode-theme Dark`。
- PyCharm：Settings → Editor → Color Scheme → 选择 `xcode-theme Light/Dark`。

更详细的安装说明见 [vscode/README.md](vscode/README.md) 和
[pycharm/README.md](pycharm/README.md)。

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
> VS Code 工作台的暖灰色调定义在 `scripts/vscode_theme.py` 的 `_mode_palette()`。

## 目录结构

```text
.
├── palette/
│   └── xcode-27.2.json          # Xcode 代码配色
├── scripts/
│   ├── extract_palette.py       # 解析 .xccolortheme → 代码 palette
│   ├── vscode_theme.py          # 生成 VS Code 主题（Xcode 风格工作台）
│   ├── jetbrains_scheme.py      # 生成 PyCharm .icls
│   ├── build.py                 # 生成全部产物
│   ├── package_vsix.py          # 打包 .vsix
│   ├── package_pycharm.py       # 打包 PyCharm .icls zip
│   ├── make_preview.py          # 生成预览图
│   ├── make_icon.py             # 生成扩展图标
│   └── validate.py              # 校验颜色 / JSON / XML / VSIX
├── vscode/
│   ├── package.json
│   ├── icon.png
│   ├── themes/*.json
│   └── README.md
├── pycharm/
│   ├── xcode-theme Light.icls
│   ├── xcode-theme Dark.icls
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

### 2. Xcode 风格工作台配色

VS Code 侧不使用 VS Code 2026 主题的 UI 色，而是按 Xcode 27.2 的界面取色：

| 区域 | Light | Dark |
| --- | --- | --- |
| 侧边栏 / 活动栏 | `#EEECEA` | `#252527` |
| 标题栏 / 工具栏 | `#F7F5F3` | `#2B2B2E` |
| 标签栏 / 面板 | `#E9E6E3` / `#F7F5F3` | `#232325` / `#252527` |
| 状态栏 | `#F2F0EE` | `#252527` |
| 列表选中 | `#D9D6D2` | `#3A3A3C` |
| 强调色 | `#007AFF` | `#0A84FF` |

亮色值从 Xcode 27.2 亮色窗口截图取样；Xcode 的侧边栏是半透明材质，会透出
桌面壁纸，而 VS Code 侧栏是不透明实色，因此这里取截图中的基调色近似。
暗色使用 Xcode 深色外观对应的中性色。

### 3. 生成两个平台的配置

- `scripts/vscode_theme.py` 同时生成 Xcode 风格工作台配色和编辑器/语法颜色，
  输出 VS Code 主题 JSON。
- `scripts/jetbrains_scheme.py` 生成 JetBrains `.icls` XML，包含
  `TEXT`、`SELECTION_BACKGROUND`、`CARET_ROW_COLOR` 等编辑器颜色，
  以及 `DEFAULT_*`、`PY.*` 语法属性。

两个平台的代码颜色都来自同一份 Xcode palette，避免“亮色一个样、暗色另一个样”。

### 4. 校验

```bash
python3 scripts/validate.py
```

会检查：

- palette 是否来自 Xcode 27.2 (27B52)；
- 工作台是否使用 Xcode 风格的暖灰配色、编辑器是否使用 Xcode 代码色；
- VS Code JSON 的合法性、颜色格式、必要作用域；
- `.icls` XML 结构、父方案、颜色格式与关键属性；
- `.vsix` 包内是否包含 manifest、主题、图标等。

## 重新生成

```bash
# 1. 从本机 Xcode 重新提取代码配色（Xcode 升级后可用）
python3 scripts/extract_palette.py

# 2. 生成 VS Code 主题 + PyCharm 配色
python3 scripts/build.py

# 3. 生成预览图（需要 Pillow）
python3 scripts/make_preview.py

# 4. 打包 VSIX 与 PyCharm zip
python3 scripts/package_vsix.py
python3 scripts/package_pycharm.py

# 5. 校验
python3 scripts/validate.py
```

## 设计取舍

- **UI 与代码都向 Xcode 靠拢**：侧边栏、工具栏、状态栏、标签栏、列表选中
  使用从 Xcode 27.2 亮色界面取样并映射到 VS Code 的暖灰色调；暗色使用对应的
  深色中性色。Xcode 的侧栏是半透明材质，VS Code 只能使用实色，因此存在
  壁纸透色层面的差异。
- **注释保持正体**：Xcode 默认不斜体注释，因此主题没有额外加斜体。
- **系统符号用紫色**：`String`、`print`、`UUID` 这类系统符号与用户代码
  用不同色系，这是 Xcode 默认主题的重要特征。
- **PyCharm 用 `.icls` 而不是插件**：`.icls` 无需构建/安装插件，跨
  PyCharm、IntelliJ IDEA、CLion、GoLand 等 JetBrains IDE 通用；代价是
  不会随系统亮暗自动切换，也不修改 IDE 窗口皮肤。

## 兼容性

- **VS Code**：`1.80+`；工作台按 Xcode 27.2 的亮/暗界面取色，代码配色按
  Xcode 27.2 (27B52) 的默认主题取色。
- **PyCharm**：2023.3+；生成时按 PyCharm 2026.3 的 `PyHighlighter` 键名和
  内置 Twilight 方案格式核对。

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目为个人作品，与 Apple 无关联。
