---
name: consistency-upgrades
description: >-
  Make an enforceable skill change land in every place that chat reads.
  Use when he changes a skill, an agent, or a standing rule and wants that
  change to hold in later chats.
---

# Consistency upgrades

Source row: tools backlog, Skills to add, "consistency upgrades". Enforceable skills always occur across existing and future chats.

A change is not in force until every live copy has it.

1. Update the skill body.
2. Update `~/.cursor/skills/<name>/SKILL.md` and AL_LAB `skills/<name>.md`.
3. If the skill is always on, or the agent must name it, update `.github/agents/AL_LAB.agent.md`, `AGENTS.md`, `README.md`, and `skill-arms`.
4. Read the copies back. The trigger, the steps, and the bound match.
5. A chat that started before the change does not see it until the skill is read again. Say that if he asks why an old chat still behaves the old way.

`claude-skill-guide` is how the skill is written. This skill is how the change is spread.
