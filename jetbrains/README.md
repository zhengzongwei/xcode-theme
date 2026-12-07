# xcode-theme for JetBrains IDEs

适用于 **PyCharm / IntelliJ IDEA / GoLand / WebStorm / CLion / RustRover**
等 2026.3 版本 JetBrains IDE 的插件与配色方案：

- **Islands 窗口 UI + Xcode 27.2 编辑器配色**
- 同一个插件在 PyCharm、IDEA、GoLand 等 IDE 中通用，不绑定某一个产品

![xcode-theme Light](../preview/light.png)

## 插件（推荐）

| 项目 | 值 |
| --- | --- |
| 插件包 | `../dist/xcode-theme-jetbrains-plugin-1.0.2.zip` |
| 备用 JAR | `../dist/xcode-theme-jetbrains-plugin-1.0.2.jar` |
| 要求 | JetBrains IDE 2026.3（build 263，Islands UI） |
| UI 主题 | `Islands Light (xcode-theme)` / `Islands Dark (xcode-theme)` |
| 编辑器方案 | `xcode-theme Light` / `xcode-theme Dark` |

插件复用 IDE 自带的 **Islands** 主题，只把 `editorScheme` 指向 Xcode 配色。
选择 Islands 主题时，窗口、侧边栏、工具栏保持 Islands 原样，编辑器自动变成
Xcode 的亮/暗代码配色。

### 安装

1. 下载 `../dist/xcode-theme-jetbrains-plugin-1.0.2.zip`。
2. 打开 **Settings / Preferences** → **Plugins**。
3. 点击右上角齿轮 → **Install Plugin from Disk...**，选择该 ZIP。
4. 如果提示“无法加载插件描述符”，改用同目录的
   `../dist/xcode-theme-jetbrains-plugin-1.0.2.jar`。
5. 重启 IDE。
6. 打开 **Settings → Appearance & Behavior → Appearance**，在 **Theme** 中
   选择：
   - `Islands Light (xcode-theme)`
   - `Islands Dark (xcode-theme)`

选择主题后，**Editor → Color Scheme** 会自动切换到对应的
`xcode-theme Light/Dark`。如果之前手动改过配色，重新选择一次主题即可。

### 兼容说明

- 插件只依赖 `com.intellij.modules.lang` 和平台自带的 Islands 主题，
  因此 PyCharm、IntelliJ IDEA、GoLand、WebStorm 等 2026.3 IDE 都可以安装。
- 编辑器方案里的 `PY.*` 属性只会被 Python 插件使用；在 GoLand/IDEA 中
  会忽略它们，通用 `DEFAULT_*` 属性仍然生效。
- 更老的 IDE 版本不会显示 Islands 主题，也不会满足插件的
  `since-build="263"` 要求。
- 卸载：Settings → Plugins → 卸载 `xcode-theme`，重启。

## 独立配色方案（备用）

如果不想装插件，也可以只导入编辑器配色，适合所有支持 `.icls` 的
JetBrains IDE：

| 方案 | 文件 | 父方案 |
| --- | --- | --- |
| xcode-theme Light | `xcode-theme Light.icls` | `Default` |
| xcode-theme Dark | `xcode-theme Dark.icls` | `Darcula` |

![xcode-theme Dark](../preview/dark.png)

1. **Settings → Editor → Color Scheme**。
2. 齿轮 → **Import Scheme...**，选择 `.icls`。
3. 在 **Scheme** 下拉框选择 `xcode-theme Light` 或 `xcode-theme Dark`。

也可以解压 `../dist/xcode-theme-icls.zip`，里面的 `INSTALL.txt` 包含同样步骤。

> 独立 `.icls` 只改编辑器配色，不改变窗口皮肤，也不会随系统亮暗自动切换；
> 需要配合 Islands 等 UI 主题时，请用上面的插件。

## 覆盖范围

- **Python**：关键字、内建函数/类型（紫色系）、装饰器、类型注解、
  docstring 与 doc tag、f-string 片段、参数、局部变量、类型参数、`self`、
  函数/方法调用。
- **通用语法**：类/接口、函数、变量、常量、属性、字符串、数字、注释、
  HTML/XML 标签与属性、YAML、Markdown、Diff、控制台 ANSI 输出。
- **编辑器 UI**：背景、当前行、选区、行号、缩进参考线、右侧边界线、
  VCS 注释、文件状态颜色、文档弹窗背景。

## 推荐字体

IDE 不会从插件或 `.icls` 中设置字体。建议：

- **Editor → Font**：`SF Mono` 或 `Menlo`，13 px
- **Line spacing**：`1.1`

## 与 VS Code 版本一致

VS Code 侧工作台使用其内置的 2026 Light/Dark 配色，代码区域使用 Xcode；
JetBrains 插件则使用 Islands UI + 同一套 Xcode 代码配色。两个平台的语法颜色
来自同一份 `palette/xcode-27.2.json`：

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

## License

MIT。Xcode、Apple 是 Apple Inc. 的商标；本项目与 Apple、JetBrains 均无关联。
