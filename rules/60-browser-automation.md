# 浏览器自动化（Playwright MCP 优先）

## 默认工具选择

凡是需要访问、查看、操作或登录网页（含内网 CI、Git 平台、管理后台、动态渲染页及需要登录态的页面）：

- **优先使用已配置的 Playwright MCP**（`browser_tabs`、`browser_navigate`、`browser_snapshot`、`browser_click`、`browser_fill_form`、`browser_run_code_unsafe` 等）。
- **禁止在 Playwright MCP 可用时调用内置 `browser` 子代理或直接拉起 Chrome DevTools 远程调试**（后者每次附着都会弹出 Chrome「要允许远程调试吗？」系统授权弹窗，打断用户且容易抢焦点）。
- 仅在 Playwright MCP 未安装、连接失败且重启无果，或用户明确要求使用其他浏览器工具时，再退回替代方案，并先告知原因。
- 纯静态接口、文档或公开信息优先直接用 HTTP/CLI 或搜索工具读取，不必强开浏览器。

## 共享浏览器防串台安全规范

所有并发会话共享同一个 Chrome Playwright Extension 桥接与活动标签页焦点，操作时必须严格隔离标签页：

1. **只动自己新建的 Tab**：禁止复用、跳转或覆盖用户自己打开的标签页或其他会话的标签页。每个任务先用 `browser_tabs(action="new", url=...)` 创建专属新标签页，后续只操作自己创建的标签页。
2. **操作前先校验 Tab 与 URL**：执行任何点击、填表或脚本（`browser_click`、`browser_fill_form`、`browser_run_code_unsafe`）前，先用 `browser_tabs(action="list")` 确认并 `select` 自己的标签页，核对 `page.url()` 命中目标域名和路径后再变更页面状态。
3. **多步脚本内做域名前置断言**：在 `browser_run_code_unsafe` 等多步脚本中，触发提交、删除、确认类按钮前必须先断言当前 `page.url()` / `host`；一旦发现焦点漂移到无关标签页，立即中止执行。
4. **用完即关**：任务结束后关闭本会话创建的临时标签页（除非用户明确要求保留查看）；严禁关闭非本会话打开的标签页。
