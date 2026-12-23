# develop-skill

<p align="center">
  <img src="assets/develop-skill-lockup.svg" alt="develop-skill: reusable AI workflow preferences" width="760">
</p>

<p align="center">
  <img alt="Multi-Agent Skill" src="https://img.shields.io/badge/skill-Antigravity%20%7C%20Codex%20%7C%20Claude-111827?style=for-the-badge">
  <img alt="On-Demand Rules" src="https://img.shields.io/badge/rules-on--demand%20routing-2563eb?style=for-the-badge">
  <img alt="Zero Repo Intrusion" src="https://img.shields.io/badge/workspace-zero%20intrusion-059669?style=for-the-badge">
  <img alt="No Secrets" src="https://img.shields.io/badge/secrets-never%20stored-7c3aed?style=for-the-badge">
</p>

<p align="center">
  <strong>跨 Agent 复用的个人工程协作偏好包（<code>user-workflow-preferences</code>）。</strong>
  <br>
  将长期稳定的沟通表达、代码改动保护、线上排查、浏览器自动化、提交规范与数据库边界沉淀为单一事实源，一次维护，多端生效。
</p>

---

## Why This Exists

换一个 AI 编程工具或开一段新会话，往往要反复叮嘱同一批习惯：别顺手改无关文件、别覆写手动改动、别弹出 Chrome 远程调试确认框、线上问题先看容器现场、commit 写英文 summary 配中文明细。

`develop-skill` 把这些稳定偏好拆成**按需加载的模块化规则**：

- **入口轻、按需读**：`SKILL.md` 只做触发描述和路由表，避免每轮对话把整套规则硬塞进上下文。
- **单一事实源**：所有规则正文统一维护在 `rules/`，软链安装后修改即同步到全部 Agent。
- **零仓库侵入**：不向业务仓库写入 `.agent/`、不修改 `.gitignore` 或任何项目级 Git 配置。

## Capabilities

| Module | What It Enforces |
|---|---|
| **沟通与表达** (`00`, `10`, `15`) | 中文优先、直接给结论与依据、删去免责赘述、严守改动范围、本地文件交付附带父目录链接 |
| **工作区保护** (`40`) | 动手前先 `git add .` 封存既有改动，本轮新增保持 `unstaged`；以工作区当前状态为权威，不回滚用户手动修改 |
| **分支与提交** (`20`) | 小写 `<type>/<slug>` 分支命名；英文 Conventional Commit summary + 中文 `- ` 明细列表 |
| **线上排查** (`30`) | 优先核验服务器/容器现场（镜像 tag、环境变量、编排、日志与网络连通），命令可直接粘贴且不硬编码密钥 |
| **数据库迁移** (`50`) | 默认只改代码不动库；`aerich migrate/upgrade` 仅在明确授权后于对应容器内执行并核对可见性 |
| **浏览器自动化** (`60`) | 优先使用 Playwright MCP，禁止触发 Chrome DevTools 远程调试弹窗；强制新开专属 Tab、操作前校验 URL、用完即关 |

## Quick Install

推荐通过**符号链接（symlink）**安装整个仓库根目录（目录名固定为 `user-workflow-preferences`），这样更新本仓库后所有 Agent 立即同步，无需重复拷贝：

```sh
REPO_DIR="/path/to/develop-skill"

# Antigravity / Gemini
mkdir -p ~/.gemini/config/skills
ln -sfn "$REPO_DIR" ~/.gemini/config/skills/user-workflow-preferences

# Codex CLI / Codex IDE
mkdir -p ~/.codex/skills
ln -sfn "$REPO_DIR" ~/.codex/skills/user-workflow-preferences

# Claude Code
mkdir -p ~/.claude/skills
ln -sfn "$REPO_DIR" ~/.claude/skills/user-workflow-preferences

# Cross-agent shared skills dir (optional)
mkdir -p ~/.agents/skills
ln -sfn "$REPO_DIR" ~/.agents/skills/user-workflow-preferences
```

> 安装产物必须同时包含 `SKILL.md` 与 `rules/`，**不要**只复制单个 `SKILL.md`。

### Antigravity / Gemini 浏览器强约束（推荐）

Antigravity 内置了带 Chrome DevTools 远程调试能力的 `browser` 子代理，其系统提示词优先级高于普通 skill。如果你希望在任何会话里都**强制优先使用 Playwright MCP**、彻底杜绝 Chrome「要允许远程调试吗？」弹窗，建议在 `~/.gemini/GEMINI.md` 中同步保留一条最高优先级的全局规则块（与 `rules/60-browser-automation.md` 对齐）。

### Verify Installation

```sh
for dir in \
  ~/.gemini/config/skills/user-workflow-preferences \
  ~/.codex/skills/user-workflow-preferences \
  ~/.claude/skills/user-workflow-preferences; do
  [ -f "$dir/SKILL.md" ] && [ -d "$dir/rules" ] && echo "OK: $dir" || echo "MISSING: $dir"
done
```

## Package Layout

```text
develop-skill/
├── SKILL.md                             # 入口与按任务路由表（不存放规则正文）
├── README.md                            # 安装、结构与维护说明
├── assets/
│   └── develop-skill-lockup.svg
└── rules/                               # 唯一事实源（按需加载）
    ├── 00-overview.md                   # 协作目标、适用范围与默认语言
    ├── 10-collaboration.md              # 作用域控制、敏感信息、交付汇报与本地文件链接
    ├── 15-expression-style.md           # 回答与成稿的表达偏好
    ├── 20-commit-style.md               # 分支命名与 Conventional Commit 格式
    ├── 30-production-troubleshooting.md # 线上排查顺序、Docker 诊断命令与网络代理核验
    ├── 40-change-workflow.md            # staged/unstaged 分层保护、编辑原则与格式化
    ├── 50-database-migration.md         # 数据库字段变更与 Aerich 执行边界
    └── 60-browser-automation.md         # Playwright MCP 优先与共享浏览器防串台安全规范
```

## Rule Routing

Agent 命中本 skill 时，**不会**一次性读完整个 `rules/` 目录，而是按当前任务类型按需加载：

| Task Type | Loaded Rules |
|---|---|
| 所有回答与成稿 | `00-overview.md` · `10-collaboration.md` · `15-expression-style.md` |
| 分支、提交或 commit message | `+ 20-commit-style.md` |
| 线上排查、日志或外部服务 | `+ 30-production-troubleshooting.md` |
| 代码/文档修改、review 与交付 | `+ 40-change-workflow.md` |
| 数据库字段、迁移或 Aerich | `+ 50-database-migration.md` |
| 网页访问、内网后台或浏览器自动化 | `+ 60-browser-automation.md` |

## Maintenance

- **单一事实源**：新增、修订或精简偏好时只改 `rules/`，每条规则按关注点归位，避免跨文件重复。
- **职责分离**：`SKILL.md` 只维护 frontmatter 与路由表；`README.md` 只负责安装、目录说明与维护约定，不复制规则细则。
- **安全与隐私**：仓库面向通用复用，严禁写入任何内网域名、账号、Token、私有路径或业务项目代号。
