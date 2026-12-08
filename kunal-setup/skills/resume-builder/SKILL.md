---
name: resume-builder
description: Build or update Kunal's one-page resume for Python backend / AI intern roles (Noida startups) from his real project repos. Use when asked for a resume, CV, portfolio bullets, or tailoring to a job post.
---

# Resume builder

## Hard rule
Every number, library and claim must come from a file you read in this session (code, README, logs, git log, or `victoris_stats.py` output). If a fact is missing, ask Kunal or leave `[TODO: ...]`. Never invent metrics.

## Steps
1. Read `~/.claude/kunal-profile.md` (education, contact, links). Missing → ask once, then save it there.
2. For each project folder Kunal names, read README, dependency file (`requirements.txt` / `pyproject.toml` / `build.gradle*`) and the main entry point. Note real stack + versions.
3. Victoris Ledger metrics: `python ~/.claude/skills/resume-builder/victoris_stats.py <path-to-victoris-logs>/trips`.
4. If a job post is given, mirror its keywords only where they are true.
5. Write `resume.md`, one page:
   - Header (name, email, phone, GitHub, LinkedIn)
   - Education
   - Skills (Languages / Backend / ML / Tools), only things used in the projects
   - Projects: 3 max, 2–4 bullets each, format: action verb + what + how (stack) + measured result
   - Experience / achievements if any
6. PDF: `pandoc resume.md -o resume.pdf` (or paste into a LaTeX template if Kunal asks).
7. Show the diff of claims vs sources: a short table "bullet → file it came from".

## Bullet style
- Lead with backend/AI signal: APIs, data pipelines, models, latency, scale.
- No "passionate", "hardworking", "various". Numbers over adjectives.
