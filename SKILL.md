---
name: user-workflow-preferences
description: 用户个人增量工程扩展规则入口。日常对话、通用编程与 Playwright 优先规则已直接同步到全局指令文件（GEMINI.md / AGENTS.md / CLAUDE.md），常规任务不要触发或读取本 skill；仅当用户显式提到本 skill，或后续在 rules/ 中新增特定场景规则时再按需读取。
---

# 个人工程偏好（按需扩展规则）

高频常驻规则统一维护在 `global/USER_CORE.md`，通过 `python3 scripts/sync.py` 同步到 `GEMINI.md` / `AGENTS.md` / `CLAUDE.md`（走 Prompt Cache，0 额外工具调用）。

本 `SKILL.md` 仅作为**未来低频场景的增量扩展位**：

- 当前 `rules/` 为空（零冗余占位，避免常规对话误触发）。
- 后续如果沉淀出特定低频场景 SOP（例如某套发布流程、数据库迁移规范、特殊排障清单），将其放到 `rules/<topic>.md` 并在此补充一行路由即可。
