# develop-skill

<p align="center">
  <img src="assets/develop-skill-lockup.svg" alt="develop-skill: reusable AI workflow preferences" width="760">
</p>

<p align="center">
  <img alt="Installable skill" src="https://img.shields.io/badge/installable-skill-111827?style=for-the-badge">
  <img alt="Markdown rules" src="https://img.shields.io/badge/rules-markdown-2563eb?style=for-the-badge">
  <img alt="Portable package" src="https://img.shields.io/badge/package-portable-059669?style=for-the-badge">
  <img alt="No secrets" src="https://img.shields.io/badge/secrets-not_stored-7c3aed?style=for-the-badge">
</p>

<p align="center">
  <strong>个人 AI 协作偏好包。</strong>
  <br>
  把长期稳定的代码协作、排查、提交和交付习惯整理成一个可安装的 skill。
</p>

## Highlights

| Capability | What It Keeps Stable |
|------------|----------------------|
| Scope control | 严格贴合当前请求，不顺手扩大改动范围 |
| Workspace safety | 修改前保护已有未提交内容，本轮改动保持可辨认 |
| Production diagnosis | 优先相信服务器、容器、配置、日志和真实请求结果 |
| Commit style | 英文 Conventional Commit summary 加中文详情 |
| Delivery report | 汇报完成情况、必要的验证结果和实际影响 |

## Install

把**仓库根目录**交给负责安装的 AI 或安装工具，让它安装整个目录。

安装结果必须同时包含：

```text
SKILL.md
rules/
```

`SKILL.md` 是入口和按任务加载规则的路由表，`rules/` 是长期要求的正文。不要只复制单个入口文件。

手动安装时，建议保留目录名：

```text
user-workflow-preferences
```

安装后可以用下面的结构做自检：

```sh
test -f SKILL.md && test -d rules
```

## Package Layout

```text
develop-skill/
├── SKILL.md
├── README.md
├── assets/
│   └── develop-skill-lockup.svg
└── rules/
    ├── 00-overview.md
    ├── 10-collaboration.md
    ├── 15-expression-style.md
    ├── 20-commit-style.md
    ├── 30-production-troubleshooting.md
    ├── 40-change-workflow.md
    └── 50-database-migration.md
```

## Rule Source

`rules/` 是唯一事实源。新增、删除或调整偏好时，只改这里。

| File | Purpose |
|------|---------|
| `rules/00-overview.md` | 协作目标、适用范围和默认语言 |
| `rules/10-collaboration.md` | 范围控制、敏感信息和交付汇报 |
| `rules/15-expression-style.md` | 所有回答和成稿的表达偏好 |
| `rules/20-commit-style.md` | 分支命名和 commit message 格式 |
| `rules/30-production-troubleshooting.md` | 线上排查顺序、Docker 命令风格和外部服务排查 |
| `rules/40-change-workflow.md` | 工作区保护、编辑原则和格式化习惯 |
| `rules/50-database-migration.md` | 数据库字段、迁移和 Aerich 执行边界 |

项目目录保持零侵入：skill 不创建项目内 `.agent/`，也不为自身状态修改 `.gitignore` 或其他 Git 配置。同名项目通过规范化绝对路径的哈希区分。

## Maintenance

- 公共 skill 要求只写在 `rules/`。
- `SKILL.md` 只声明入口和加载规则源，不复制规则正文。
- README 只说明安装、结构和维护方式，不承载具体协作规则。
