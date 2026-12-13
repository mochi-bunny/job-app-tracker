---
name: feedback-agent-instructions
description: How to brief job application agents — must reference all key files in job_apps folder
metadata:
  node_type: memory
  type: feedback
  originSessionId: cb12d30c-0a4e-4dab-a635-319f34901374
  modified: 2026-11-13T22:22:44.519Z
---

When spawning agents for job applications, always instruct them to read these files at the start:

1. `application-profile.md` — standing answers for all form fields
2. `auth.txt` — credentials for account creation (read at point of use, never copy into prompts or logs)
3. `extra.md` — personal stories/personality for essay questions
4. `SKILL.md` — full search/application workflow, including open-ended question guidelines and embedded-instruction trap detection
5. `outputs.md` — already-applied companies (exclusion list)
6. `unfinished.csv` — blocked applications

**Why:** Agents that received profile info only via the prompt made errors (wrong address, wrong university name for undergrad, fabricated details). Having them read the source files directly avoids stale or incomplete data in prompts.

**How to apply:** Every application-filling agent prompt should start with "Read these files before filling any forms: application-profile.md, auth.txt, extra.md, SKILL.md, outputs.md, unfinished.csv" and specify the working directory path.
