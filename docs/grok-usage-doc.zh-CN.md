# Kaye Library：Grok 使用文档

[English](grok-usage-doc.md) | 简体中文

在 Grok 终端（`grok`）或 Grok Agents Window 里，通过插件市场或安装程序安装 `kaye-library`。

> [!WARNING]
> Grok 支持尚未在真实的 Grok 客户端里经过充分测试，部分步骤可能和实际情况对不上。

> [!WARNING]
> Grok 默认也会读取 `~/.claude/CLAUDE.md`。如果该文件存在，请见下文「阻止 Claude 冲突」一节。

## Grok 终端

### ⓐ 添加插件市场

1. 在终端里运行：

   ```text
   grok plugin marketplace add kami-lel/kaye-library-marketplace
   ```

2. 安装插件，并信任它：

   ```text
   grok plugin install kaye-library --trust
   ```

3. 检查它已列出并启用：

   ```text
   grok plugin list
   ```

### ⓑ 使用安装程序安装

1. 打开最新的发布页面，下载对应系统的文件：
   - Linux：`kaye-library-VERSION-grok-installer-linux.run`
   - Windows：`kaye-library-VERSION-grok-installer-Win.zip`，然后解压
2. 运行安装程序：
   - Linux：`bash kaye-library-VERSION-grok-installer-linux.run`
   - Windows：运行 `install-grok.cmd`
3. 安装程序会把提示词写入 `~/.grok/AGENTS.md`，把插件写入 `~/.grok/plugins/`。如需其他文件夹，请先设置 `GROK_HOME`。
4. 运行 `grok inspect`，查看实际加载的提示词文件。

### 阻止 Claude 冲突

Grok 除了自身的提示词，还会读取 `~/.claude/CLAUDE.md`。如果不想这样，请在 `~/.grok/config.toml` 里添加下面 2 行：

```toml
[compat.claude]
agents = false
```

安装程序发现 `~/.claude/CLAUDE.md` 时会打印这 2 行。它不会修改该文件，也不会修改你的 Claude 设置。

## Grok Agents Window

Agents Window 与 Cursor 编辑器共用 `~/.cursor/`，因此其安装部分需要显式选择。

### ⓐ 使用 Agents Window 安装

1. 带上 Agents Window 参数运行安装程序：
   - Linux：`bash kaye-library-VERSION-grok-installer-linux.run --agents-window`
   - Windows：带相同参数运行 `install-grok.cmd`
2. 安装程序会把插件放到 `~/.cursor/plugins/local/kaye-library/`（Windows：`%USERPROFILE%\.cursor\plugins\local\kaye-library\`，尚未测试）。
3. 打开 Agents Window，运行 **Developer: Reload Window**，或重启它。

### ⓑ 粘贴规则

Agents Window 不会从磁盘读取规则，需要手动粘贴：

1. 打开 Grok 文件夹里、`AGENTS.md` 旁边的 `kaye-user-rules.md`。
2. 在 Agents Window 中打开 **Customize → Rules**。
3. 把整个文件粘贴为一条新的用户规则，然后保存。

## 计划限制

- **Teams 与 Enterprise**：在 Agents Window 中，从仓库导入插件市场的功能仅这两种计划有文档说明。其他计划请在此使用安装程序。
- **Enterprise**：管理员必须允许本地插件导入，Agents Window 才会显示已安装的插件。
- **Agents Window 工具名称**：Grok 未为 Agents Window 提供工具名称文档，因此使用回退文本。
