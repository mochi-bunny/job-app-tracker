---
name: feedback-new-tabs
description: Always open each job application in a separate browser tab so the user can review completed ones
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4385dd23-7c51-41b2-85d9-90fd57be70f0
  modified: 2026-11-15T20:25:30.989Z
---

Each job application must be opened in a new/separate browser tab. Never navigate away from a completed application in the same tab.

**Why:** When navigating to a new application URL in the same tab, the previous application's review page is lost and the user can no longer see or submit it. This happened with the Adobe application — it was on the Review page ready for the user to Submit, but navigating to HPE in the same tab made it inaccessible.

**How to apply:** Before starting a new application, use Playwright to open a new tab (`browser_tabs action=new`) rather than navigating the current tab. This applies from the very first application of a session — even if there's an existing tab open, open a NEW tab for the application. Keep each application's tab open until the user confirms they've submitted it. Never use `browser_navigate` on a tab that has another application.
