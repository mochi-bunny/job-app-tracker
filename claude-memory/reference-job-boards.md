---
name: reference-job-boards
description: Aggregator sites and trackers for finding 2027 new grad tech roles — use at session start to find apply targets
metadata:
  node_type: memory
  type: reference
  originSessionId: e8d328fa-dcf5-4471-b5b7-845bc15cf143
  modified: 2026-11-06T00:17:33.278Z
---

## GitHub New Grad Trackers

- **aplyr/New-Grad-2027**: https://github.com/aplyr/New-Grad-2027
  - 154 open roles at 62 companies (as of Nov 5, 2026). Verified daily.
  - Sections: Software Engineering (72), Data/AI/ML (17), Product Management (4), Quant (1), Hardware (60).
  - Flags H-1B sponsorship status per role ("Sponsors visas" / "No sponsorship" / "Not stated").
  - Apply links go through aplyr.ai then redirect to employer careers site.
  - Notable companies with sponsorship: DoorDash, Stripe, Palantir, Scale AI, Cursor, SeatGeek, Domino Data Lab, SingleStore, SpaceX, Blue Origin, C3 AI, IXL Learning, ZipRecruiter, Ciena, Applied Materials, GlobalFoundries, SambaNova (multiple roles).
  - Most of these do NOT use LinkedIn Easy Apply — they have their own portals.

## Other Aggregators

- **vansh.nyc/newgrad**: Another new grad positions tracker.
- **Indeed**: Search "machine learning engineer new grad" or "robotics engineer new graduate".
- **Glassdoor**: TikTok, Atlassian listed for 2027 ML grad roles.
- **Jobright.ai**: Shows Harvey AI SWE New Grad 2027 ($165K-$182K).

## LinkedIn Easy Apply Notes

- Most major companies (DoorDash, Palantir, Stripe, Cursor, Sierra AI, Scale AI) do NOT use LinkedIn Easy Apply.
- LinkedIn Easy Apply results for "new grad 2027" are dominated by small startups.
- Better LinkedIn Easy Apply results come from searching specific role types: "robotics software engineer", "computer vision engineer", "perception engineer", "autonomy engineer", "machine learning engineer".
- Use `f_TPR=r1209600` for 14-day filter, `f_AL=true` for Easy Apply, `sortBy=DD` for most recent, `geoId=103644278` for US.
- The `<div id="interop-outlet">` overlay often blocks clicks after submitting an application — navigate to a fresh search URL to fix.

## Companies Already Applied To (check outputs.md for full list)

As of Nov 5, 2026: Bot Auto, Applied Intuition, Humble Robotics, Kargo, Wing, Merlin, Nimble, Skild AI, Simbe, Path Robotics, Viabot, ALTEN Technology USA (x2), FieldAI (x3), Pickle Robot Company, SambaNova, Alpaca Research, 3LC.AI, Freefly Systems.

## Companies to Target Next (from GitHub tracker, sponsor visas, relevant roles)

- DoorDash — SWE I Entry-Level (Fall 2026-Summer 2027), multiple locations
- Palantir — FDSE New Grad (Warp Speed), SWE New Grad (Query Engines)
- Stripe — SWE New Grad
- Scale AI — SWE New Grad, SWE Public Sector New Grad
- Cursor — SWE New Grad 2027
- Sierra AI — SWE Agent New Grad 2027
- SpaceX — multiple New Grad Engineer Software roles (sponsors visas)
- Blue Origin — Test Engineer I rotation 2027
- SingleStore — SWE Engine/Helios New Grad 2027
- C3 AI — Platform Full-Stack Engineer New Grad 2027
- Domino Data Lab — SWE New Grad 2027
- GlobalFoundries — SWE 2027 New College Graduate
- Applied Materials — 2027 SWE New College Grad (Gloucester, MA - local!)
- Formlabs — R&D Reliability/Test Engineer Entry Level (Boston, MA - local!)
- IXL Learning — SWE New Grad
- Lockheed Martin — A/AI ML Engineer Early Career (sponsors visas, but defense — SKIP per user preference)
- WeRide — New Grads 2027 Perception/CV, Algorithm (blocked by hCaptcha previously)

## Unfinished / Blocked

- WeRide — 2 roles blocked by hCaptcha (in unfinished.csv)
- Applied Intuition — tab still open, application started on Ashby portal
