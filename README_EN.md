# FengchongAgent (风虫智体)

> **FengchongAgent** is a multimodal AI agent desktop application for Windows — it wires an LLM to a full suite of executable tools, and can even manage its own code repository.
>
> **中文文档**：[README.md](README.md) ｜ **Full help**: [帮助.md](帮助.md) (Chinese)
>
> 🌟 If you find this useful, please give it a ⭐ Star!

## What is this?

One sentence: **a self-hosted AI agent that runs on your Windows machine and actually gets things done** — reading/writing files, running commands, automating browsers, editing documents, building diagrams, publishing articles, and managing long-running projects, all driven by natural language.

It is also a self-referential demo: **the agent maintains its own repository** — writing docs, fixing bugs, generating promotional assets (covers, diagrams), and pushing releases to Git hosting platforms by itself.

## ✨ Highlights

- **Multiple entry points**: Dear ImGui GUI, Web frontend (browser), CLI chat, HTTP service, QQ bot, WeCom (Enterprise WeChat) bot.
- **Multimodal**: image / audio / video messages (OpenAI-compatible `image_url` / `input_audio` / `video_url`).
- **60+ tool ecosystem**: files, commands, network, documents (Word/Excel/PPT), screen control, web automation, image editing (GIMP-style), diagrams (draw.io), WeCom business domains (MCP), speech, Python runtime + CLI plugin system, and more.
- **Skill system**: reusable capability packaging + auto discovery + 5 collaboration modes + **evolution loop** (retrospect → suggest → branch new skills).
- **Knowledge base (RAG)**: Qdrant vector store + BM25 hybrid retrieval, auto-chunking, auto context injection.
- **Long-term memory + review queue**: cross-session memory retrieval; agent-extracted memories enter a candidate queue and are only persisted after human confirmation.
- **Session persistence & digest**: sessions survive restarts; automatic summaries (overview / decisions / todos); one-click cleanup of tool traces and short messages.
- **Dual-model layered collaboration**: the base model acts as *project manager* (planning, delegation, acceptance), the complex-task model acts as *engineer* (coding, compiling, testing, reporting) — the project management tool drives large tasks end-to-end.
- **Scheduled tasks**: let the agent execute tasks on a timer, autonomously.
- **Tool routing**: semantic routing filters the tool set by domain to fit context budgets.
- **Failover**: multi-backend automatic switching, resilient to KV-cache exhaustion / 5xx / empty responses.
- **Voice**: TTS / STT, local-first with cloud fallback; voice round-trips on QQ / WeCom.
- **Safety**: tiered command execution policy (deny-listed keywords rejected outright; confirm-listed keywords require human approval), sandboxed tool access.

## 🏗️ Architecture

```
Entry      GUI (main window / help menu) | Web frontend | CLI | HTTP | QQ bot | WeCom bot
           └────────────── UI runtime / session management ──────────────┘
Agent      Agent loop (run_agent / run_agent_stream)
           ├─ Failover (multi-backend)
           ├─ Tool Router (semantic filtering)
           └─ Context Budget manager
 capability Skills (manage / execute / evolve) | KB (RAG) | Memory | Scheduling | Projects
           Tool suite (files / commands / screen / docs / web / WeCom / voice / ...)
Infra      config.json | Qdrant | embedding service | llama.cpp (TTS/STT) | browser (CDP) | MCP gateway
```

## 🚀 Quick Start

### Requirements
- Windows 10/11 (64-bit)
- One OpenAI-compatible LLM backend (local or cloud)
- Optional: Qdrant, local embedding service, local TTS/STT, QQ/WeCom open-platform credentials

### Run
```bash
风虫智体.exe                 # GUI (default)
风虫智体.exe --serve         # HTTP service mode (+ Web frontend)
风虫智体.exe --文字          # CLI chat mode
```

### CLI commands
```text
/help  /reset  /reload  /tools  /history  /save <file>
/技能 [list|enable|disable|search|retrospect|optimize|apply|branch|market]  /quit
```

## 🌐 Web Frontend

Start with `--serve`, then open `http://127.0.0.1:18080` in your browser:

- **Multi-session management**: create / switch / rename / delete sessions; sessions survive restarts.
- **Streaming chat**: SSE real-time rendering with Markdown.
- **Tool-call visualization**: every tool call renders as a collapsible card (running / success / failure).
- **Command confirmation dialog**: commands hitting the "confirm" policy pop up in the frontend for human approval.
- **Session digest & slimming**: automatic summaries; one-click cleanup keeps long sessions within context budget.
- **Memory review queue**: agent-extracted memories require explicit confirm ('persist' / 'discard') before entering long-term memory.

## ⚙️ Configuration

See `帮助.md` (Chinese) — the core is the `backends` array (LLM backends) and the per-module `启用` (enable) switches.

## 🤖 QQ / WeCom Integration

- **QQ bot**: fill `AppID` / `AppSecret` in the `QQ机器人` section of `config.json`; long connection via QQ open-platform gateway.
- **WeCom bot**: fill `BotID` / `Secret` / `长连接地址`; long-connection message callbacks.
- **WeCom business gateway (MCP)**: mail / docs / todos / calendar / meetings / drive / contacts via admin APIs — see `mcp/servers.json`.

## 📄 Version History

- **v1.1** (current): Web frontend (multi-session / streaming / tool cards / confirmations / memory queue), dual-model layered collaboration, session persistence & digest, MCP WeCom business gateway, Python toolchain + CLI plugin system.
- **v1.0**: multimodal messages, skill evolution loop, knowledge base, tool routing, voice, QQ/WeCom integration, GUI & help menu.

## 📮 Contact

- Author: 苦风
- Email: firefoxxs@qq.com

> Chinese users: 国内访问更顺畅的镜像 → [Gitee](https://gitee.com/firefoxxs/FengchongAgent) ｜ [GitCode](https://gitcode.com/qq_26581133/FengchongAgent)
