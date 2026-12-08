---
name: cold-dm
description: Write a short LinkedIn DM or cold email from Kunal to a founder/HR at a startup for a Python backend or AI intern role. Use when Kunal gives a person's name and a company description or link.
---

# Cold DM

## Input
Person name + role, company name, what the company builds (description, link or job post). Optional: specific role.

## Steps
1. Read `~/.claude/kunal-profile.md` and the latest `resume.md` if present. Use only facts from them.
2. Pick the ONE project of Kunal's closest to what the company builds.
3. Write two versions:
   - **LinkedIn DM** (connection note ≤ 300 chars, or DM ≤ 80 words)
   - **Email** (subject ≤ 8 words, body ≤ 120 words)

## Shape
1. One line showing you know what they build (specific, not "I love your mission").
2. One line: the matching project + one hard number or stack detail.
3. One line: the ask: "Open to a Python backend/AI intern? Can start <date>, Noida, on-site."
4. Links: GitHub + resume. Sign off with name.

## Don'ts
No "I hope this finds you well", no "passionate", no buzzword lists, no flattery, no claims not in the profile/resume. Never send. Kunal sends it himself.
