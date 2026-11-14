# Job Application Tracker

A local dashboard for tracking job applications, analyzing skill gaps, scanning Gmail for responses, and getting AI-powered career suggestions.

![Dashboard](https://img.shields.io/badge/status-active-brightgreen)

## Features

- **Application tracking** — parses a Markdown table of submitted applications and a CSV of unfinished ones
- **Skill gap analysis** — maps role titles to required skills and shows what you have vs. what you need
- **Fit scoring** — per-role and per-category (SWE, Robotics, ML/AI) fit percentages
- **Application pace chart** — daily submission volume by category
- **Posting freshness** — how old listings were when you applied
- **Gmail response tracking** — scans inbox for replies from companies you applied to, classifies as offer/reject/interview/assessment/form, extracts deadlines
- **Response checklist** — track action items with deadlines, filter by status, add manual entries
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

### Gmail integration (optional)

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a project and enable the **Gmail API**
3. Create **OAuth 2.0 credentials** (Desktop app type)
4. Download as `credentials.json` into this directory
5. Install dependencies:
   ```bash
   pip install google-auth google-auth-oauthlib google-api-python-client
   ```
6. Authenticate (one-time):
   ```bash
   python gmail_scanner.py --auth
   ```
7. Click **Scan inbox** in the Responses tab, or run manually:
   ```bash
   python gmail_scanner.py --days 30 -v
   ```

The scanner matches emails against companies from your `outputs.md` and classifies them automatically. You can also add responses manually from the dashboard.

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

- `server.py` — Python HTTP server, parses data files, serves the dashboard and API endpoints
- `dashboard.html` — single-page dashboard with vanilla JS (no build step)
- `gmail_scanner.py` — Gmail API integration, email classification, deadline extraction
- `responses.json` — auto-generated response tracking data (gitignored)

The AI suggestions endpoint calls the Claude CLI as a subprocess. The Gmail scanner uses OAuth2 with read-only scope.
