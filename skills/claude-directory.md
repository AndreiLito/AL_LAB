---
name: claude-directory
description: >-
  Find where Claude Code and this desk keep instructions, skills, agents,
  and settings. Use when he asks about the .claude directory, CLAUDE.md,
  or where a skill or agent file lives.
---

# Claude directory

Source: https://code.claude.com/docs/en/claude-directory, checked 24 December 2026. The tools backlog row held that link and no skill name.

Claude Code reads project files from `.claude/` and personal files from `~/.claude`. `CLAUDE.md` is loaded every session. Skills are `skills/<name>/SKILL.md`. Subagents are `agents/*.md`.

On this desk the live copies are:

| What | Where |
|---|---|
| Cursor skills on this Mac | `~/.cursor/skills/<name>/SKILL.md` |
| AL_LAB skills | `skills/<name>.md` in `AndreiLito/AL_LAB` |
| AL_LAB agent | `.github/agents/AL_LAB.agent.md` |
| Project instructions | `AGENTS.md` and `.github/copilot-instructions.md` |

The two skill copies match, except a path that must name `library/` on AL_LAB and `book-shelf/` on this Mac. Do not write a secret into either copy. Do not treat `~/.claude` transcripts as a place to store a password.
