# xcode-theme for Typora

Typora 主题：**VS Code 2026 Light/Dark 的工作台配色 + Xcode 27.2 的代码配色**。
提供亮色和暗色两个独立的 `.css` 文件。

| 主题 | 文件 |
| --- | --- |
| xcode-theme Light | `xcode-theme-light.css` |
| xcode-theme Dark | `xcode-theme-dark.css` |

## 安装

1. 打开 Typora 设置（macOS `Cmd+,`）。
2. 进入 **Appearance**，点击 **Open Theme Folder**。
3. 把 `xcode-theme-light.css` 和 `xcode-theme-dark.css` 复制进去。
4. 重启 Typora。
5. 在菜单 **Themes** 中选择：
   - `xcode-theme-light`
   - `xcode-theme-dark`

也可以解压 `../dist/xcode-theme-typora.zip`，把里面的 `.css` 复制到主题目录。

## 配色

- 编辑器背景：亮色 `#FFFFFF`，暗色 `#1F1F24`
- 侧边栏：`#FAFAFD` / `#191A1B`
- 关键字：`#9B2393` / `#FC5FA3`
- 字符串：`#C41A16` / `#FC6A5D`
- 数字：`#1C00CF` / `#D0BF69`
- 注释：`#5D6C79` / `#6C7986`
- 类型：`#1C464A` / `#9EF1DD`
- 系统类型：`#3900A0` / `#D0A8FF`
- 函数/变量：`#326D74` / `#67B7A4`
- 属性：`#815F03` / `#BF8555`

Typora 会根据背景亮度自动识别暗色主题；它使用系统字体和 `SF Mono`/`Menlo`
作为代码字体，不需要额外字体文件。

## 说明

- 主题只覆盖 Typora 的 Markdown 预览、源码模式、侧边栏、代码块、表格、
  引用、搜索框和菜单等 CSS。
- 亮/暗主题不会跟随系统自动切换，需要在 **Themes** 菜单中手动选择。
- 卸载：关闭 Typora，删除主题目录中对应的 `.css` 文件，重启即可。

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目与 Apple、Typora 均无关联。
