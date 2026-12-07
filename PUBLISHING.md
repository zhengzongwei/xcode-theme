# 发布指南：VS Code 与 JetBrains

本文只讲怎么把仓库里的两个可分发插件发布到各自的商店。Typora 主题不是插件商店
产品，按 README 复制 CSS 即可。

## 0. 发布前准备

1. 把仓库推到 GitHub，例如：

   ```text
   https://github.com/<你的账号>/xcode-theme
   ```

2. 发布用的产物由一条命令生成：

   ```bash
   python3 scripts/build_all.py
   ```

3. 确认 `dist/`：

   ```text
   xcode-theme-1.4.2.vsix
   xcode-theme-jetbrains-plugin-1.0.4.zip
   xcode-theme-jetbrains-plugin-1.0.4.jar
   xcode-theme-icls.zip
   xcode-theme-typora.zip
   ```

---

# 一、VS Code Marketplace

## 1. 创建 publisher

打开 https://marketplace.visualstudio.com/manage，用 Microsoft 账号登录，创建
publisher。

publisher ID 必须和 `vscode/package.json` 里的 `publisher` 一致：

```json
"publisher": "zhengzongwei"
```

如果 `zhengzongwei` 已被占用，改成你的 publisher ID，再重新打包。

## 2. 创建 Azure DevOps PAT

在 Azure DevOps 创建 Personal Access Token，权限选择：

```text
Marketplace → Manage
```

组织选择 `All accessible organizations`。

## 3. 处理 README 图片

VS Code 扩展详情页和 Marketplace 都只可靠地加载 **https 图片**。当前
`vscode/README.md` 用的是相对路径：

```markdown
![VS Code Light](images/vscode-light.png)
```

推到 GitHub 后改成：

```markdown
![VS Code Light](https://raw.githubusercontent.com/<你的账号>/xcode-theme/main/preview/vscode-light.png)
![VS Code Dark](https://raw.githubusercontent.com/<你的账号>/xcode-theme/main/preview/vscode-dark.png)
```

否则 `vsce package` 会直接报：

```text
Couldn't detect the repository... The image 'images/overview.png' will be broken
```

并在 `vscode/package.json` 加上仓库信息：

```json
"repository": {
  "type": "git",
  "url": "https://github.com/<你的账号>/xcode-theme.git"
},
"homepage": "https://github.com/<你的账号>/xcode-theme#readme",
"bugs": {
  "url": "https://github.com/<你的账号>/xcode-theme/issues"
}
```

## 4. 打包

```bash
cd vscode
npx @vscode/vsce package
```

产物会出现在 `vscode/xcode-theme-1.4.2.vsix`，也可以用仓库里的
`dist/xcode-theme-1.4.2.vsix`，但发布前建议用 vsce 重新打包。

## 5. 登录并发布

```bash
npx @vscode/vsce login zhengzongwei
npx @vscode/vsce publish
```

或者直接带 Token：

```bash
npx @vscode/vsce publish -p <你的PAT>
```

发布成功后扩展 ID 是：

```text
zhengzongwei.xcode-theme
```

之后每次发布前先改 `vscode/package.json` 的 `version`（或使用
`vsce publish patch/minor`）：

```bash
npx @vscode/vsce publish patch
```

## 6. 注意事项

- `vscode/LICENSE` 已存在，vsce 会打包为 `LICENSE.txt`。
- 图标 `vscode/icon.png` 为 256×256，满足要求。
- 分类是 `Themes`，关键词包含 xcode/theme/light/dark。
- “Xcode”是 Apple 商标；扩展描述已声明 Unofficial，不要使用 Apple 的图标或
  官方素材。
- 首次发布后扩展 ID、publisher、name 都不建议再改。

---

# 二、JetBrains Marketplace

## 1. 创建 JetBrains 账号 / vendor

打开 https://plugins.jetbrains.com/author/me 登录并完善 vendor 信息。

## 2. 上传插件

打开 https://plugins.jetbrains.com/plugin/add （或 vendor 页面 → Upload plugin），
上传：

```text
dist/xcode-theme-jetbrains-plugin-1.0.4.zip
```

如果 Marketplace 提示归档结构不合法，改用同目录的 JAR：

```text
dist/xcode-theme-jetbrains-plugin-1.0.4.jar
```

插件 ID：

```text
com.zhengzongwei.xcode-theme
```

## 3. 填写元数据

| 字段 | 值 |
| --- | --- |
| Name | `xcode-theme` |
| Version | `1.0.4` |
| Vendor | `zhengzongwei` |
| Category | UI |
| License | MIT |
| Compatibility | 2026.3（`since-build=263`，`until-build=263.*`） |
| Tags | xcode, islands, theme, light, dark |

- 描述和更新日志来自 `jetbrains-plugin/META-INF/plugin.xml` 的
  `<description>` / `<change-notes>`。
- 插件图标在 `META-INF/pluginIcon.svg`。
- 插件使用 IDE 内置 Islands 主题，不复制 JetBrains 资源。
- Marketplace 会自动给插件签名。

## 4. 提交与验证

上传后 JetBrains Marketplace 会运行插件验证。若提示兼容性问题：

- 确认 `plugin.xml` 的 `since-build` / `until-build`；
- 确认依赖只有 `com.intellij.modules.lang`；
- 用 `2 个` 目标 IDE（PyCharm、GoLand/IDEA）分别安装测试。

验证通过后提交审核，审核通过即可通过 Marketplace 安装。

## 5. 后续版本

修改：

```text
jetbrains-plugin/META-INF/plugin.xml   # version + change-notes
scripts/build_jetbrains_plugin.py      # VERSION
```

然后：

```bash
python3 scripts/build_all.py
```

重新上传新的 ZIP/JAR。Marketplace 发布后，插件 ID 不能修改。

---

# 三、版本记录建议

```bash
git tag v1.4.2-vscode
git tag v1.0.4-jetbrains
git push --tags
```

或继续使用仓库现有的统一 tag（当前是 `v1.7.10`）。
