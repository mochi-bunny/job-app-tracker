---
name: feedback-gmail-verification
description: For ATS email-verification blocks, use read-only Gmail (gmail_scanner.get_gmail_service) to fetch the verification link/code and finish
metadata:
  type: feedback
---

When an ATS (e.g., Workday "Please verify your account") needs an email verification link or code, read it from Gmail via `gmail_scanner.get_gmail_service()` (read-only scope) and complete the verification in the same browser window whose tab is waiting.

**Why:** User authorized on 2026-12-09.

**How to apply:** Query narrowly (company/Workday sender, newer_than:2d), read only the needed email. If token.json is missing/revoked, the user must re-auth: `! .venv/bin/python -c "from gmail_scanner import get_gmail_service; get_gmail_service()"`.
