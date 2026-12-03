# xcode-theme for PyCharm / JetBrains

非官方配色方案，亮色与暗色均来自 **Xcode 27.2 (27B52)** 的
`Default (Light)` / `Default (Dark)` 代码配色。

![xcode-theme Light](../preview/light.png)

| 方案 | 文件 | 父方案 |
| --- | --- | --- |
| xcode-theme Light | `xcode-theme Light.icls` | `Default` |
| xcode-theme Dark | `xcode-theme Dark.icls` | `Darcula` |

![xcode-theme Dark](../preview/dark.png)

## 安装

也可以直接解压 `dist/xcode-theme-pycharm.zip`，里面的 `INSTALL.txt`
包含同样的步骤。

1. 打开 **Settings / Preferences**（macOS `Cmd+,`）。
2. 进入 **Editor → Color Scheme**。
3. 点击方案下拉框右侧的齿轮图标，选择 **Import Scheme...**。
4. 选择 `xcode-theme Light.icls`，确认导入。
5. 重复一次，导入 `xcode-theme Dark.icls`。
6. 在 **Scheme** 下拉框中选择 `xcode-theme Light` 或 `xcode-theme Dark`，
   点击 **Apply / OK**。

导入后方案会保存在：

```text
~/Library/Application Support/JetBrains/PyCharm<版本>/colors/
```

## 亮暗切换

导入的 `.icls` 配色方案不会跟随系统外观自动切换，请在
**Editor → Color Scheme** 中手动选择亮色或暗色方案。UI 外观（窗口 chrome）
仍可在 **Appearance** 中单独设置。

`.icls` 是配色方案，不是 UI 主题插件，因此不包含窗口/工具栏的皮肤
（这与 VS Code 主题不同）。本项目的重点是**代码配色**，编辑器内的背景、
选区、当前行、行号、控制台、Diff、VCS 注释都会跟随方案。

## 覆盖范围

- **Python**：关键字、内建函数/类型（紫色系）、装饰器、类型注解、
  docstring 与 doc tag、f-string 片段、参数、局部变量、类型参数、`self`、
  函数/方法调用。
- **通用语法**：类/接口、函数、变量、常量、属性、字符串、数字、注释、
  HTML/XML 标签与属性、YAML、Markdown、Diff、控制台 ANSI 输出。
- **编辑器 UI**：背景、当前行、选区、行号、缩进参考线、右侧边界线、
  VCS 注释、文件状态颜色、文档弹窗背景。

## 推荐字体

PyCharm 不会从 `.icls` 中设置字体。建议：

- **Editor → Font**：`SF Mono` 或 `Menlo`，13 px
- **Line spacing**：`1.1`

这样与 Xcode 默认编辑器的观感最接近。

## 与 VS Code 版本一致

> VS Code 侧的窗口 UI 使用其内置的 2026 Light/Dark 配色；PyCharm 侧只提供
> 编辑器配色方案，不修改 IDE 的窗口皮肤。


两个平台使用同一份 `palette/xcode-27.2.json` 生成，语法颜色完全一致：

| 元素 | Light | Dark |
| --- | --- | --- |
| 背景 | `#FFFFFF` | `#1F1F24` |
| 关键字 | `#9B2393` | `#FC5FA3` |
| 字符串 | `#C41A16` | `#FC6A5D` |
| 数字 | `#1C00CF` | `#D0BF69` |
| 注释 | `#5D6C79` | `#6C7986` |
| 类型（项目） | `#1C464A` | `#9EF1DD` |
| 系统类型 | `#3900A0` | `#D0A8FF` |
| 函数/变量 | `#326D74` | `#67B7A4` |
| 装饰器/属性 | `#815F03` | `#BF8555` |

## 卸载

关闭 PyCharm，删除
`~/Library/Application Support/JetBrains/PyCharm<版本>/colors/` 下对应的
`.icls` 文件，重新启动即可。

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目与 Apple 无关联。
