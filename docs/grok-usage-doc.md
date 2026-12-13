# Kaye Library: Grok Usage Documentation

English | [简体中文](grok-usage-doc.zh-CN.md)

Install `kaye-library` in the Grok terminal (`grok`) or the Grok Agents Window, from the marketplace or the installer.

> [!WARNING]
> Grok support is not yet thoroughly tested in the real Grok clients: some steps may not work as described.

> [!WARNING]
> Grok loads `~/.claude/CLAUDE.md` by default. If that file exists, see [Stop the Claude Clash](#stop-the-claude-clash).

## for Grok Terminal

### ⓐ Add the Marketplace

1. Run this in a terminal:

   ```text
   grok plugin marketplace add kami-lel/kaye-library-marketplace
   ```

2. Install the plugin, and trust it:

   ```text
   grok plugin install kaye-library --trust
   ```

3. Check it is listed and enabled:

   ```text
   grok plugin list
   ```

### ⓑ Install with the Installer

1. Open the latest release page and download the file for your system:
   - Linux: `kaye-library-VERSION-grok-installer-linux.run`
   - Windows: `kaye-library-VERSION-grok-installer-Win.zip`, then unzip it
2. Run the installer:
   - Linux: `bash kaye-library-VERSION-grok-installer-linux.run`
   - Windows: run `install-grok.cmd`
3. The installer writes the prompt to `~/.grok/AGENTS.md` and the plugins to `~/.grok/plugins/`. Set `GROK_HOME` first to use another folder.
4. Run `grok inspect` to see the prompt file that loads.

### Stop the Claude Clash

Grok reads `~/.claude/CLAUDE.md` as well as its own prompt. If you do not want that, add these 2 lines to `~/.grok/config.toml`:

```toml
[compat.claude]
agents = false
```

The installer prints these lines when it finds `~/.claude/CLAUDE.md`. It never edits that file or your Claude settings.

## for Grok Agents Window

The Agents Window shares `~/.cursor/` with the Cursor editor, so its half of the installer is opt-in.

### ⓐ Install with the Agents Window

1. Run the installer with the Agents Window flag:
   - Linux: `bash kaye-library-VERSION-grok-installer-linux.run --agents-window`
   - Windows: run `install-grok.cmd` with the same flag
2. The installer places the plugin in `~/.cursor/plugins/local/kaye-library/` (Windows: `%USERPROFILE%\.cursor\plugins\local\kaye-library\`, not yet tested).
3. Open the Agents Window and run **Developer: Reload Window**, or restart it.

### ⓑ Paste the Rules

The Agents Window does not read rules from disk. Paste them by hand:

1. Open the file `kaye-user-rules.md`, beside `AGENTS.md` in your Grok folder.
2. Open **Customize → Rules** in the Agents Window.
3. Paste the whole file as a new user rule, then save.

## Plan Limits

- **Teams and Enterprise**: in the Agents Window, the marketplace import from a repository is documented for these plans only. Other plans use the installer there.
- **Enterprise**: an admin must allow local plugin imports before the Agents Window shows the installed plugin.
- **Agents Window tool names**: Grok documents no tool names for the Agents Window, so it uses the fallback text.
