# Kunal's Claude Code setup

Claude Code skills to install the day the laptop is back.

## Install (Git Bash on Windows, or any shell)
    git clone https://github.com/kunalgaurgit/victoris-logs && cd victoris-logs
    git checkout ccr-a3e52a12-m2cba8
    mkdir -p ~/.claude/skills && cp -r kunal-setup/skills/* ~/.claude/skills/
    python ~/.claude/skills/resume-builder/victoris_stats.py --selftest

Then create `~/.claude/kunal-profile.md` (name, email, phone, college, grad year, GitHub, LinkedIn).
Keep it local, not in a public repo.

## Use (inside `claude`)
- "build my resume from ~/projects/a ~/projects/b": resume-builder
- "cold DM for <name>, founder of <company>, they build <x>": cold-dm
- "ask Gemini to review this resume": gemini-sync (needs `npm i -g @google/gemini-cli`)
