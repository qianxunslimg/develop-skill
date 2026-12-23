# develop-skill

<p align="center">
  <img src="assets/develop-skill-lockup.svg" alt="develop-skill: personal AI agent preferences" width="760">
</p>

<p align="center">
  <img alt="Multi-Agent" src="https://img.shields.io/badge/agents-Antigravity%20%7C%20Codex%20%7C%20Claude-111827?style=for-the-badge">
  <img alt="Single Source of Truth" src="https://img.shields.io/badge/config-single%20source%20of%20truth-2563eb?style=for-the-badge">
  <img alt="Zero Extra Turns" src="https://img.shields.io/badge/overhead-0%20extra%20turns-059669?style=for-the-badge">
  <img alt="Incremental" src="https://img.shields.io/badge/rules-incremental%20growth-7c3aed?style=for-the-badge">
</p>

<p align="center">
  <strong>个人跨 Agent 工程偏好单一事实源（Antigravity / Gemini · Codex · Claude）。</strong>
  <br>
  一次维护，一条命令同步多端；高频常驻规则直写全局指令（0 额外轮次），低频规则留白做增量。
</p>

---

## Design Philosophy

过去的“大杂烩 skill”有两个通病：一是历史包袱越堆越厚（旧工具的 workaround、旧项目的框架约束），二是写着“适用于所有回答”，导致每个新会话一上来都要白跑 1–2 轮 `read_file` 工具调用。

现在这套重构采用**两层极简架构**：

1. **常驻核心层（`global/USER_CORE.md` → 全局指令文件）**
   - 只放真正**每轮都需要且精炼**的硬约束（目前仅 2 块：语言/作用域/工作区底线 + Playwright MCP 优先与共享浏览器防串台）。
   - 通过 `scripts/sync.py` 写入 `~/.gemini/GEMINI.md`、`~/.codex/AGENTS.md`、`~/.claude/CLAUDE.md` 的 `<!-- USER_PREFS_START -->` 区块，直接吃 Prompt Cache，**0 额外工具调用**，且优先级高于内置子代理。
2. **按需增量层（`SKILL.md` + `rules/` → 多端软链）**
   - 默认留白，不在常规问答与日常编码中触发。
   - 以后真的遇到值得沉淀的**低频专项 SOP**，再往 `rules/<topic>.md` 里做增量并在 `SKILL.md` 注册一行路由。

## Quick Sync

修改 `global/USER_CORE.md` 后，执行一条幂等命令同步到全部 Agent（默认同时同步指令块与 skill 软链）：

```sh
python3 scripts/sync.py
```

常用参数：

```sh
# 预览变更（不写入）
python3 scripts/sync.py --dry-run

# 仅同步指定 Agent
python3 scripts/sync.py --targets gemini codex
```

`sync.py` 会自动完成：
- 更新 `~/.gemini/GEMINI.md`、`~/.codex/AGENTS.md`、`~/.claude/CLAUDE.md` 中的 `<!-- USER_PREFS_START --> ... <!-- USER_PREFS_END -->` 区块（不碰文件里的其他规则块）；
- 清理已合并的旧 `<!-- PLAYWRIGHT_ISOLATION_START -->` 重复块；
- 确保 `~/.gemini/config/skills/user-workflow-preferences`、`~/.codex/skills/user-workflow-preferences`、`~/.claude/skills/user-workflow-preferences`、`~/.agents/skills/user-workflow-preferences` 均软链指向本仓库根目录（遇到旧静态目录自动备份后再替换）。

## Repository Layout

```text
develop-skill/
├── global/
│   └── USER_CORE.md         # 高频常驻核心偏好（唯一事实源，约 200 tokens）
├── scripts/
│   └── sync.py              # 幂等多端同步脚本（Gemini / Codex / Claude / .agents）
├── rules/                   # 低频专项扩展位（当前清空，按需增量添加）
├── SKILL.md                 # Skill 入口与按需路由表
├── README.md                # 架构与使用说明
└── assets/
    └── develop-skill-lockup.svg
```

## How to Add Rules Incrementally

- **高频、几乎每轮都会撞到的硬规则**（如工具禁令、安全底线）→ 精简成 1–3 行加进 `global/USER_CORE.md`，跑 `python3 scripts/sync.py` 一键同步三端。
- **低频、只在特定任务才用得上的长 SOP** → 新建 `rules/<topic>.md`，并在 `SKILL.md` 的触发条件与路由表中加一行；**永远不要**在 `SKILL.md` 里写“适用于所有回答”。
- **定期断舍离**：一旦某个限制是因为旧版本模型/旧插件缺陷才加的（模型升级后已不再犯错），直接删掉，保持上下文干净。
