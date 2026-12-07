# xcode-theme for Typora

Typora 主题：**一份 CSS，亮/暗自动切换**。

代码配色来自 Xcode 27.2，窗口/侧边栏/菜单使用 VS Code 2026 Light/Dark 的 UI 色。
主题通过 `prefers-dark-interface` / `prefers-color-scheme` 自动切换明暗。

| 主题 | 文件 |
| --- | --- |
| xcode-theme | `xcode-theme.css` |

## 安装

1. 打开 Typora 设置（macOS `Cmd+,`）。
2. 进入 **Appearance**，点击 **Open Theme Folder**。
3. 把 `xcode-theme.css` 复制进去。
4. 重启 Typora。
5. 在菜单 **Themes** 中选择 `xcode-theme`。
6. 在 Typora 的 **Appearance** 里选择 **System**，即可跟随系统亮暗自动切换。

也可以解压 `../dist/xcode-theme-typora.zip`，把里面的 `xcode-theme.css`
复制到主题目录。

> 想在 Typora 内强制亮色/暗色时，把 Appearance 改成 Light/Dark 即可；
> 选 System 时主题会随系统切换。

## 配色

| 元素 | Light | Dark |
| --- | --- | --- |
| 背景 | `#FFFFFF` | `#1F1F24` |
| 侧边栏 | `#FAFAFD` | `#191A1B` |
| 关键字 | `#9B2393` | `#FC5FA3` |
| 字符串 | `#C41A16` | `#FC6A5D` |
| 数字 | `#1C00CF` | `#D0BF69` |
| 注释 | `#5D6C79` | `#6C7986` |
| 类型 | `#1C464A` | `#9EF1DD` |
| 系统类型 | `#3900A0` | `#D0A8FF` |
| 函数/变量 | `#326D74` | `#67B7A4` |
| 属性 | `#815F03` | `#BF8555` |

## 样式

- 内容接近全宽，紧凑排版；
- 标题无下划线，块引用使用细左侧竖线；
- 行内代码为浅灰底、Xcode markup 紫；
- 侧边栏选中文件只用背景色，不显示 outline/下划线；
- 表格：表头浅灰底、细网格、无斑马纹/无悬停，保持 Xcode 的干净表格；
- 列表：蓝色 marker、有序列表数字加粗、任务列表复选框；
- 链接默认带下划线；
- Note / Tip / Warning 等提示框使用左侧色条。
- 代码块为 Xcode 编辑器的扁平浅灰底，带语言标签；
- 代码 token 同时覆盖 Typora 的 CodeMirror、Prism 和 highlight.js 类名；
- INI/conf 保持接近 Xcode 的克制配色，变量/属性不再整段着色。

## 覆盖范围

- Markdown 正文、标题、链接、加粗/斜体、删除线
- 行内代码、代码块、代码 token 高亮
- 表格、引用、列表、任务列表、分割线、脚注
- Typora 源码模式
- 侧边栏、文件列表选中态、搜索框、菜单、滚动条、状态栏

主题使用系统字体和 `SF Mono`/`Menlo` 作为代码字体，不需要额外字体文件。

## 卸载

关闭 Typora，删除主题目录中的 `xcode-theme.css`，重启即可。

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目与 Apple、Typora 均无关联。
