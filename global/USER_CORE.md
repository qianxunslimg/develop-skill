## Personal Engineering Preferences

- **Language & Scope**: Communicate in Chinese by default (keep code, commands, paths, and identifiers in English/original). Stay strictly within the user's request — report side issues instead of silently modifying unrelated files, and stop immediately if asked. Never revert or overwrite the user's manual edits (treat the current working tree as authoritative), follow the repo's existing formatter/lint config, never echo secrets/tokens/passwords verbatim, and verify results before claiming completion.
- **Browser Automation (Playwright MCP First & Shared-Browser Safety)**:
  - **ALWAYS use Playwright MCP first** (`browser_tabs`, `browser_navigate`, `browser_snapshot`, `browser_click`, `browser_fill_form`, `browser_run_code_unsafe`) whenever opening, inspecting, logging into, or interacting with web pages/apps.
  - **NEVER call built-in `browser` subagent or attach Chrome DevTools remote debugging** while Playwright MCP is available — Chrome DevTools triggers Chrome's disruptive "Allow remote debugging?" modal every time. Only fall back if Playwright MCP is unavailable or fails after retry, and inform the user first.
  - **Own tab only**: Never reuse or navigate an existing tab belonging to the user or another session; open a dedicated new tab with `browser_tabs(action="new", url=...)`.
  - **Verify & guard before acting**: Before clicking, filling forms, or running scripts, check `browser_tabs(action="list")`, `select` your own tab, and verify `page.url()` matches the expected domain/page (assert URL/host inside multi-step scripts before submit/delete/confirm actions).
  - **Close when done**: Close temporary tabs you created after finishing (unless the user asked to keep them open); never close tabs you did not open.
