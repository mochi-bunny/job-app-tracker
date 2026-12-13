---
name: feedback-login-lockout
description: Stop after a failed ATS login instead of retrying passwords or creating accounts; for NVIDIA, Megha logs in manually
metadata:
  node_type: memory
  type: feedback
  originSessionId: ab64e3e9-c319-4951-a058-7d70077d25f9
  modified: 2026-12-10T13:49:47.210Z
---

If both auth.txt passwords fail on an employer portal (Workday etc.), stop right away. Don't keep retrying, don't try to create a new account, and don't use password reset. Log the role to unfinished.csv and move on.

**Why:** Megha doesn't want any account locked out. On Dec 1 2026, 4 failed sign-ins on NVIDIA's Workday made her put NVIDIA applications on hold. She has an existing NVIDIA account, and neither auth.txt password works for it.

**How to apply:** Make at most one attempt per password in auth.txt. As of 2026-12-10 auth.txt is a Python-style dict (password / fallback_password per account); use the quoted strings exactly as written. On failure, tell her and skip. As of Dec 9 2026 the NVIDIA hold is lifted. Megha logs in to NVIDIA Workday manually in a browser tab, and Claude then applies in that session. Never type NVIDIA credentials. On Dec 9, Candidate Home showed TensorRT Perf, Compiler Agentic, Robotics Sim TPM, SoC SWE NCG2026, and 2 intern apps as active, with DL Kernel Libraries and High-Perf LLM Training declined. Check Candidate Home → My Applications first to avoid duplicates. Related: [[feedback-application-process]]
