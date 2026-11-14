# Job Application Tracker

A local dashboard for tracking job applications, analyzing skill gaps, and getting AI-powered career suggestions.

![Dashboard](https://img.shields.io/badge/status-active-brightgreen)

## Features

- **Application tracking** — parses a Markdown table of submitted applications and a CSV of unfinished ones
- **Skill gap analysis** — maps role titles to required skills and shows what you have vs. what you need
- **Fit scoring** — per-role and per-category (SWE, Robotics, ML/AI) fit percentages
- **Application pace chart** — daily submission volume by category
- **Posting freshness** — how old listings were when you applied
- **AI suggestions** — one-click Claude-powered career advice based on your current stats
- **Unfinished queue** — track and complete stuck applications with one checkbox

## Setup

### Prerequisites

- Python 3.8+
- [Claude CLI](https://docs.anthropic.com/en/docs/claude-code) (optional, for AI suggestions)

### Running

```bash
python server.py
```

Opens `http://localhost:8742` in your browser.

### Data format

**`outputs.md`** — Markdown table of submitted applications:

```markdown
| Date | Company | Role | Link |
|------|---------|------|------|
| 2024-11-05 | Acme Corp | Software Engineer | https://example.com/apply |
```

**`unfinished.csv`** — CSV of incomplete applications:

```csv
Link,Company,Role,Reason
https://example.com/apply,Acme Corp,Software Engineer,Account needed
```

### Configuration

Edit the top of `server.py` to customize:

- `MY_SKILLS` — your skill set (used for fit scoring)
- `SKILL_ADVICE` — per-skill improvement suggestions
- `SKILL_PATTERNS` — regex patterns mapping role titles to required skills

## Architecture

- `server.py` — Python HTTP server, parses data files, serves the dashboard, handles the AI suggestion endpoint
- `dashboard.html` — single-page dashboard with vanilla JS (no build step)

The AI suggestions endpoint calls the Claude CLI as a subprocess — no API key management needed if you're already authenticated.
