---
name: user-workflow-preferences
description: 自动使用这位用户的长期个人工作流偏好，并将其作为默认背景要求；用户不需要手动输入斜杠指令或显式点名本 skill。凡是 AI Agent 进行代码修改、代码 review、线上排查、日志分析、数据库变更、迁移、部署配置、分支命名、commit message 编写、结果汇报，或判断是否应该顺手修额外问题时，都应自动匹配并遵守。触发后优先中文沟通，严格控制改动范围，保护用户手动修改；修改前暂存既有未提交内容，本轮新增修改默认保持 unstaged；提交信息使用英文 summary 加中文详情。
---

# 用户工作流偏好

这是用户工作流偏好的 skill 入口文件。安装时请安装本仓库根目录，不要只复制这个文件。

安装后，把这些偏好当作长期默认背景要求使用。只要任务涉及代码修改、排查、部署、数据库、提交、review 或结果汇报，就自动读取本 skill；不要等待用户通过斜杠指令、固定关键词或显式点名来触发。

执行任务前，读取并遵守本仓库 `rules/` 目录下的规则源：

- `rules/00-overview.md`
- `rules/10-collaboration.md`
- `rules/20-commit-style.md`
- `rules/30-production-troubleshooting.md`
- `rules/40-change-workflow.md`
- `rules/50-database-migration.md`

如果这些文件缺失，说明 skill 安装不完整。先向用户说明缺失的规则文件，再继续做不会破坏用户工作区的安全操作。
