---
name: feedback-workday-skills-enter
description: "Workday skills dropdown requires pressing Enter after typing to trigger search API — without it, results stay cached"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4385dd23-7c51-41b2-85d9-90fd57be70f0
  modified: 2026-11-15T15:52:23.474Z
---

On Workday skills dropdowns, after typing a search term you MUST press Enter to trigger the search API call. Without Enter, the dropdown shows cached results from the previous search or "No Items".

Also, after a skill chip is selected, clicking the input field may be intercepted by the chip's pointer-events overlay. Use JS evaluate (`el.focus(); el.click()`) to reliably re-focus the input for the next skill entry.

**Why:** The user pointed this out after repeated failed attempts to add skills. Workday's React-controlled search input doesn't fire the API on input alone — Enter is the explicit trigger.

**How to apply:** For every Workday skills search: (1) clear/focus input, (2) type search term, (3) press Enter, (4) wait for results, (5) click the matching option. Use Playwright's native `type` and `press` rather than `page.evaluate` for clicks on options — JS `.click()` doesn't reliably update React state. Use Playwright's `click` with force:true if needed.

Related: [[feedback-review-autofill]]
