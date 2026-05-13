# 分支与提交规范

## 分支命名

使用小写英文，类型前缀加短横线描述。

推荐格式：

```text
feat/add-ops-obs-browser
fix/clipboard-copy-fallback
chore/update-offline-package-metadata
docs/update-deploy-guide
```

优先匹配仓库历史里的类型前缀，例如 `feat`、`fix`、`chore`、`docs`、`refactor`。

## Commit Message

默认格式是：英文 Conventional Commit summary，加一个空行，再写中文详情。中文详情每行描述一个具体变化，默认使用 `- ` 开头。

模板：

```text
feat: add operations resource browser

- 新增管理端资源浏览页，支持层级查看、列表展示、下载、复制、预览和删除确认
- 新增服务端资源管理接口，支持分层列表、详情读取、下载和删除
- 复用项目现有配置与鉴权能力，避免单独引入新的运维服务
- 修复线上复制失败问题，增加剪贴板 fallback
- 调整部署元数据为结构化文件，避免复用旧环境变量导致页面信息不一致
- 为相关服务增加必要网络配置，支持外部通知出网
- 暂时隐藏尚未开放的时间配置输入
```

如果只有一个很小的改动，可以只给一行 commit message。

如果用户问“给我个分支和 commit msg”，优先直接给分支名和完整 commit message，不展开过多解释。
