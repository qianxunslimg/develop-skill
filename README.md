# develop-skill

<p align="center">
  <img src="assets/develop-skill-lockup.svg" alt="develop-skill: reusable AI workflow preferences" width="760">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Codex_Skill-ready-111827?style=flat-square" alt="Codex Skill">
  <img src="https://img.shields.io/badge/Claude_Code-adapter-2563eb?style=flat-square" alt="Claude Code Adapter">
  <img src="https://img.shields.io/badge/Generic_AGENTS.md-supported-059669?style=flat-square" alt="Generic AGENTS.md">
  <img src="https://img.shields.io/badge/Docs-Markdown-7c3aed?style=flat-square" alt="Markdown Docs">
</p>

个人 AI 协作技能库，用来沉淀跨模型可复用的工作偏好、提交规范、线上排查方法和交付边界。

这个仓库不是 prompt 大杂烩，而是把稳定偏好整理成一个小型规则系统：`core/` 维护事实源，`adapters/` 为不同 Agent 输出它们能识别的入口。

## 它解决什么

| 常见问题 | 这里的做法 |
|----------|------------|
| 每次换工具都要重新交代偏好 | 把长期偏好沉淀在 `core/`，再分发到 Codex、Claude 和通用 Agent 入口 |
| 规则散落在对话历史里 | 把协作、提交、排查、数据库边界拆成可维护的规则文件 |
| 不同 Agent 入口格式不一样 | 用 `adapters/` 输出各工具能识别的轻量入口 |
| README 越写越像规则正文 | README 只做导航，具体规则留在 `core/` 和对应 adapter 中 |

## 架构

```mermaid
flowchart LR
  U[用户长期偏好] --> C[core 事实源]
  C --> O[00-overview.md]
  C --> W[10-collaboration.md]
  C --> G[20-commit-style.md]
  C --> P[30-production-troubleshooting.md]

  C --> A[adapters]
  A --> Codex[Codex Skill<br/>SKILL.md]
  A --> Claude[Claude Code<br/>CLAUDE.md]
  A --> Generic[通用 Agent<br/>AGENTS.md]

  Codex --> R[自动背景要求]
  Claude --> R
  Generic --> R
```

## 规则生命周期

```mermaid
sequenceDiagram
  participant User as 用户反馈
  participant Core as core/
  participant Adapter as adapters/
  participant Agent as AI Agent

  User->>Core: 沉淀可复用偏好
  Core->>Adapter: 同步到工具适配入口
  Adapter->>Agent: 作为背景规则加载
  Agent->>User: 按规则执行、验证、汇报
  User-->>Core: 继续修正不合理之处
```

## 快速使用

### Codex

通过软链安装为 Codex skill：

```sh
mkdir -p ~/.codex/skills
ln -sfn <repo-path>/adapters/codex/user-workflow-preferences \
  ~/.codex/skills/user-workflow-preferences
```

验证：

```sh
ls ~/.codex/skills/user-workflow-preferences/SKILL.md
```

安装后，Codex 会根据 `SKILL.md` 的 `description` 在代码修改、线上排查、数据库变更、部署、提交和汇报等场景自动匹配。日常不需要每次手动输入 skill 名称。

### Claude Code

让 Claude Code 读取：

```text
adapters/claude/CLAUDE.md
```

### 通用 Agent

不支持专用 skill 机制的工具，可以读取：

```text
adapters/generic/AGENTS.md
core/*.md
```

## 当前规则集

| 模块 | 文件 | 内容 |
|------|------|------|
| 总览 | `core/00-overview.md` | 协作目标、边界和整体原则 |
| 协作 | `core/10-collaboration.md` | 中文沟通、范围控制、敏感信息处理、汇报方式 |
| 提交 | `core/20-commit-style.md` | 分支命名和 commit message 格式 |
| 排查 | `core/30-production-troubleshooting.md` | 线上排查顺序、Docker 命令风格、外部通知排查 |
| Codex | `adapters/codex/user-workflow-preferences/SKILL.md` | Codex 可自动发现的 skill 入口 |
| Claude | `adapters/claude/CLAUDE.md` | Claude Code 入口摘要 |
| Generic | `adapters/generic/AGENTS.md` | 通用 Agent 入口摘要 |

## 目录结构

```text
develop-skill/
├── assets/
│   └── develop-skill-lockup.svg
├── core/
│   ├── 00-overview.md
│   ├── 10-collaboration.md
│   ├── 20-commit-style.md
│   └── 30-production-troubleshooting.md
└── adapters/
    ├── codex/
    │   └── user-workflow-preferences/
    │       ├── SKILL.md
    │       └── agents/openai.yaml
    ├── claude/
    │   └── CLAUDE.md
    └── generic/
        └── AGENTS.md
```

## 维护原则

| 原则 | 说明 |
|------|------|
| `core/` 是事实源 | 通用规则优先写进 `core/`，避免多个 adapter 各写一套导致漂移 |
| adapter 只做适配 | 适配层保留工具必须识别的格式、入口描述和少量摘要 |
| README 只做入口 | 不把具体示例、迁移流程和长规则堆在首页 |
| 规则文件承载细节 | 提交格式、数据库边界、线上排查等细节进入对应 `core/` 文件 |
| 不记录敏感细节 | public skill 仓库不沉淀具体业务系统名、内网域名、IP、账号、token 或一次性事故细节 |
