---
name: feedback-linkedin-sso
description: Use "Sign in with LinkedIn" (creds in auth.txt) when an ATS offers it and normal sign-up isn't available / no account exists
metadata:
  type: feedback
---

If an application portal offers "Sign in / Apply with LinkedIn" and either there is no sign-up option or no account was created for that site, log in with the LinkedIn credentials from auth.txt (the "Linkedin" entry).

**Why:** User authorized this on 2026-12-09 to get past portals that only allow login.

**How to apply:** Read auth.txt at point of use; never echo the password into logs, reports, or CSVs. One LinkedIn login attempt only — if it fails or triggers a LinkedIn security challenge/2FA, stop and log to unfinished.csv per [[feedback-login-lockout]]. Don't use LinkedIn SSO when a site account already exists (use that account instead).
