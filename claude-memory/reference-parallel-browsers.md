---
name: reference-parallel-browsers
description: Three Playwright MCP servers (win1, win2, win3) with separate Chrome profiles for running application agents in parallel
metadata:
  type: reference
---

Set up 2026-12-09 to speed up applications: MCP servers `win1` and `win2` (local scope, job_apps project), each `npx @playwright/mcp@latest --browser chrome` with its own profile (`~/pw-win1`, `~/pw-win2`).

**How to apply:** For parallel work, give each subagent exactly one server (Agent A → win1 tools, Agent B → win2 tools) so they never share a tab. Keep all apps for a given company/ATS account on the same window so logins aren't needed twice. Each profile needs its own ATS logins. Still follow [[feedback-new-tabs]] and [[feedback-login-lockout]].


2026-12-09: user asked for a third window. Added `win3` (`~/pw-win3`, local scope) mid-session; it only loads after a session restart. Until then the built-in `plugin:playwright` server works as a third window (Agent C → mcp__plugin_playwright_playwright__* tools). Run three agents in parallel by default.
