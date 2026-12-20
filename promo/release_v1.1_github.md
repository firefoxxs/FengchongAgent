# Release v1.1 · Python 工具链 + CLI 插件

> 用途：GitHub Release 发布页的标题与描述文案（ promo/release_v1.1_github.md ）
> 发布步骤：GitHub 仓库 → Releases → Draft a new release → Tag 填 `v1.1`（选 master）→ 下方描述粘贴「发布描述正文」→ 附件拖入 FengchongAgent.zip → Publish

## 标题

v1.1 · Python Toolchain + CLI Plugins（Python 工具链 + CLI 插件）

---

## 发布描述正文（直接粘贴）

"Code as plugins" lands in two capability lines: a **sandboxed Python toolchain** and a **CLI plugin system**. This release is itself a demo — the agent edited its own docs, produced its own promotional cover art, and pushed its own release.

**（中文）**「代码即插件」落地为两条能力线：沙箱化 Python 工具链 + CLI 插件体系。本版本本身即是演示——智能体自己改写了文档、自己制作了推广封面、自己完成了这次发布。

## ✨ Python Toolchain（Python 工具链）

| Tool | Purpose |
|---|---|
| `python_run` | Run arbitrary Python code (shared venv, UTF-8, timeout, stdout/stderr separation, large-output auto-dump) |
| `python_save_tool` | Save scripts as named, versioned tools |
| `python_run_tool` | Run saved tools with args / env / stdin / background mode |
| `python_list_tool` / `python_read_tool` | List & inspect tools (metadata + source + last run) |
| `python_delete_tool` | Soft delete (restorable) |
| `python_task` | Background task query / list / wait |
| `python_history` | Search run history (time / script / args / exit code / duration) |

- Shared venv, `-X utf8` for CJK output; missing deps auto `pip install` (opt-out), PyPI package-name whitelist only
- Sandboxed: workspace-only execution, network policy audit & intercept, env-var values never logged

## 🧩 CLI Plugin System（CLI 插件体系）

- `cli_anything`: one CLI per capability family, subcommands as plugins
- **gimp plugin** (Pillow engine): `project_new` / `layer_add` / `filter_add` / `draw_text` / `export` / `layer_list` — verified end-to-end; **this release's cover was produced by it**
- **drawio plugin**: full project/page/connector/render pipeline (141 validation checks across 3 historical rounds)
- Conventions: containerized params, structured JSON returns, explicit exit codes

## 🔧 Fixes（修复与调整）

- `gimp project_new` background param crash → canvas base color via draw commands
- `filter_add` layer param must be an index, not a name
- README rewritten v1.0 → v1.1 (Web frontend, dual-model collaboration, memory candidates)
- New `promo/` directory (announcements, article drafts, cover sources)

## ⚠️ Known Issues（已知问题）

- `gimp draw_text`: plugin-internal crash for both CN/EN input. Workaround: render text overlay with GDI+/PIL, composite via gimp
- Toutiao editor direct media upload unavailable. Workaround: paste image into body / manual upload

## 📦 Downloads

- `FengchongAgent.zip` — full Windows release package
- 国内镜像（faster for CN users）：[GitCode](https://gitcode.com/qq_26581133/FengchongAgent) ｜ [Gitee](https://gitee.com/firefoxxs/FengchongAgent)

---

**Full Changelog**: 见仓库 [docs/CHANGELOG.md](docs/CHANGELOG.md) ｜ **English README**: [README_EN.md](README_EN.md)
