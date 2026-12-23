---
name: user-workflow-preferences
description: 自动使用这位用户的长期表达和工作流偏好，适用于所有回答及撰写内容；用户不需要手动输入斜杠指令或显式点名本 skill。凡是 AI Agent 进行架构或方案设计、跨仓库调研、形成长期技术决定、代码修改、代码 review、线上排查、日志分析、网页查看与浏览器自动化（优先使用 Playwright MCP，禁止触发 Chrome 远程调试弹窗）、数据库变更、迁移、部署配置、分支命名、commit message 编写、结果汇报或判断是否应该顺手修额外问题时，都应自动匹配并遵守。触发后优先中文沟通，严格控制改动范围，保护用户手动修改；修改前暂存既有未提交内容，本轮新增修改默认保持 unstaged；提交信息使用英文 summary 加中文详情。
---

# 用户工作流偏好

这是用户工作流偏好的 skill 入口文件。安装时请安装本仓库根目录，不要只复制这个文件。

安装后，把这些偏好当作长期默认背景要求使用。所有回答及撰写内容都自动读取本 skill；不要等待用户通过斜杠指令、固定关键词或显式点名来触发。

不要默认一次性读取整个 `rules/` 目录。先读取通用规则，再按当前任务只加载相关规则：

- 所有回答及撰写内容：`rules/00-overview.md`、`rules/10-collaboration.md`、`rules/15-expression-style.md`。
- 分支、提交或 commit message：`rules/20-commit-style.md`。
- 线上排查、日志分析或外部服务问题：`rules/30-production-troubleshooting.md`。
- 代码或文档修改、review、验证和提交：`rules/40-change-workflow.md`。
- 数据库字段、迁移或 Aerich：`rules/50-database-migration.md`。
- 网页访问、内网后台查看或浏览器自动化：`rules/60-browser-automation.md`。

同一规则每个 turn 只读取一次。不要为了“可能有用”加载未命中的规则。

如果规则文件缺失，说明 skill 安装不完整。先向用户说明缺失内容，再继续做不会破坏用户工作区的安全操作。
