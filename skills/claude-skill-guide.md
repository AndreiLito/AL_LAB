---
name: claude-skill-guide
description: >-
  Write or change an agent skill. Use when creating, editing, testing, or
  filing a SKILL.md, or when he asks how a skill should be built.
---

# Claude skill guide

Source: [The Complete Guide to Building Skills for Claude](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf), checked 20 December 2026.

A skill is a folder. `SKILL.md` is required. Scripts, references, and assets are optional and load only when a step needs them.

## Write

1. Frontmatter `name` and `description`. The description says what the skill does and when to use it.
2. The body is the method: steps, bounds, and the check.
3. Progressive disclosure: the description is always visible; the body loads when the task matches; linked files load on demand.
4. The skill works beside other skills. It does not assume it is the only one.
5. One skill, one job. A repeatable workflow belongs in a skill. A one-off answer does not.

## Check

Read the skill as if the agent had no memory. If the trigger, the steps, or the stop condition is missing, the skill is unfinished.

On AL_LAB the same skill is one file in `skills/`. On this Mac it is `~/.cursor/skills/<name>/SKILL.md`. The two copies match.
