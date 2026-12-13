---
name: feedback-rebalance-windows
description: When one browser window's agent finishes, immediately reassign work to it (take from the other window's queue or find new roles)
metadata:
  type: feedback
---

Never let a browser window (win1/win2) sit idle while applications remain. When one agent finishes, move not-yet-started roles from the other window's queue to it (tell the busy agent to skip them) or source new roles and launch a fresh agent on the idle window.

**Why:** User asked for this on 2026-12-09 to maximize throughput.

**How to apply:** On each agent-completion notification, check the remaining queue and relaunch on the freed window. Hand off roles from the END of the busy agent's list, and have the new agent re-check outputs.md/unfinished.csv before starting handed-off roles to avoid duplicates. See [[reference-parallel-browsers]].
