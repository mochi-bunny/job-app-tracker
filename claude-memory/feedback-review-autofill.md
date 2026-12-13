---
name: feedback-review-autofill
description: "Always review resume autofill for errors — merged sections, skills dropdown workarounds, don't accept broken fields"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4385dd23-7c51-41b2-85d9-90fd57be70f0
  modified: 2026-11-19T17:36:34.431Z
---

After resume autofill on Workday or Eightfold, carefully review every field before proceeding:

1. **Work experience descriptions**: The resume parser often merges adjacent sections (e.g. appending Projects text into the last work experience's Role Description). Always check that each description only contains content for that specific role and trim any spillover.

2. **Skills section**: Don't give up on skills if the dropdown search isn't working. Try alternative approaches — different search terms, shorter queries, waiting longer for API responses, reloading the page section. Skills matter and should be filled even if it takes extra effort.

3. **Eightfold AI platforms (Micron, Qualcomm, etc.)**: When a resume is uploaded, the platform may auto-fill contact info and other fields from the resume or a saved profile. Instead of re-typing everything, verify the auto-filled values are correct and only fix what's wrong. This saves time and avoids overwriting correct data.

**Why:** Submitting an application with incorrect role descriptions or empty skills sections weakens the application. The user expects these to be caught and corrected during the review pass after autofill. Re-filling already-correct fields wastes time.

**How to apply:** After autofill, do a full review of every field before clicking Save and Continue on each step. Fix any parser errors immediately rather than moving forward with known issues. On Eightfold platforms, check if resume upload auto-populated fields before manually entering data.
