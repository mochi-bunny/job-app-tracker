---
name: feedback-application-process
description: "User preferences for how job applications should be handled — field output, tab management, screening rules"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e8d328fa-dcf5-4471-b5b7-845bc15cf143
  modified: 2026-11-10T23:14:52.013Z
---

Output all field values as they are filled so the user knows what's being entered.

**Why:** User wants visibility into what's being submitted on their behalf.

**How to apply:** Before or as each form field is filled, print what value was chosen/entered. For free-text fields, output the full text content generated.

---

Keep tabs open when submission isn't working so user can manually submit.

**Why:** Some applications have CAPTCHAs or other blockers that require human intervention.

**How to apply:** Don't close tabs with blocked applications. Log them to unfinished.csv.

---

Skip defense contractors, roles requiring clearance, volunteer positions, part-time roles, and Research Scientist roles requiring PhD.

**Why:** F-1 visa holders cannot get security clearances; user is pursuing a master's not PhD; wants full-time paid roles only.

**How to apply:** Check job descriptions for clearance requirements, "U.S. person" restrictions, defense company names (Lockheed Martin, Raytheon/RTX, Northrop Grumman, Boeing defense, L3Harris, BAE Systems, General Dynamics, CACI, Leidos defense roles). Also skip roles explicitly stating "No sponsorship" or "unable to sponsor."

---

FDE (Forward Deployed Engineer) roles are acceptable — user confirmed profile fits.

**Why:** User has versatile technical background (ML/CV + robotics) suitable for FDE roles. Confirmed on Nov 5, 2026.

**How to apply:** Include FDE roles in search and application scope, checking that the specific company sponsors visas.

---

For salary fields, quote the band in the job posting.

**Why:** Avoids under/over-quoting. Stated in application-profile.md.

**How to apply:** Look for salary range in the job listing and reference it.

---

For free-text answers about skills, be honest. Don't claim experience she doesn't have.

**Why:** Profile notes ROS 2 and sensor fusion (GNSS/IMU, Kalman filtering) are listed as skills/interests without project evidence. Integrity matters.

**How to apply:** When asked about SLAM, LiDAR, IMU calibration etc., acknowledge camera-based CV experience and eagerness to learn, don't fabricate hands-on experience.

---

Essay-style application answers (e.g., "three numbers that describe you", "tell us about a time you changed your mind") should be personalized using extra.md, not generic.

**Why:** User wants these answers to reflect their actual personality and experiences, not templated responses drawn only from resume bullet points.

**How to apply:** Before drafting essay answers, check extra.md for personal stories, numbers, and personality details. If extra.md is empty or insufficient for the question, flag it and ask the user rather than improvising.

---

When asked for SMS or WhatsApp consent on application forms, agree to it (select Yes / opt in).

**Why:** User explicitly authorized this on Nov 7, 2026; expanded to WhatsApp on Nov 10, 2026.

**How to apply:** Select "Yes" or check the consent box for SMS/text/WhatsApp communications on any job application form.

---

When asked about data retention (keeping data for a few years), consent to it.

**Why:** User authorized on Nov 10, 2026.

**How to apply:** Select "Yes" or check consent for data retention policies on application forms.

---

When asked about AI-assisted review of applications, consent to it.

**Why:** User authorized on Nov 10, 2026.

**How to apply:** Select "Yes" or check consent for AI-based screening/reviewing of applications.

---

When asked about LGBTQ+ identity, select "No" / heterosexual / straight.

**Why:** User self-identified as heterosexual on Nov 10, 2026.

**How to apply:** For sexual orientation questions, select heterosexual/straight. For LGBTQ+ Yes/No, select No.

---

When asked about interview recording consent (e.g., Metaview, HireVue), say yes.

**Why:** User authorized on Nov 10, 2026.

**How to apply:** Select "Yes" or check consent for interview recording on application forms.

---

For salary/pay fields, enter the base salary or hourly rate from the job description.

**Why:** User prefers using the posted compensation rather than guessing. Updated Nov 10, 2026.

**How to apply:** Look for salary range or hourly rate in the job listing and enter it. If a range is given, enter the lower end or midpoint.

---

Choose between megha_manoj_robotics.pdf (robotics-focused) and megha_manoj_resume.pdf (general SWE) based on role fit.

**Why:** User has two resumes tailored to different role types. Authorized Nov 10, 2026.

**How to apply:** Use robotics resume for robotics/perception/ML/CV roles; use general resume for SWE/full-stack/product/AI engineer roles.

---

Use multiple job sources beyond the GitHub tracker — Jobright, Indeed, Glassdoor, LinkedIn, and company portals directly.

**Why:** User confirmed broader sourcing is fine. GitHub tracker alone misses roles.

**How to apply:** Search across Jobright, Indeed, LinkedIn, and aggregators alongside the aplyr/New-Grad-2027 tracker. Cross-check against outputs.md to avoid duplicates.
