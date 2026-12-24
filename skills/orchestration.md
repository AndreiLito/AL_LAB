---
name: orchestration
description: >-
  Run a multi-agent workflow with named handoffs and a check. Use when he
  asks for orchestration, concurrent agents, or a workflow that more than
  one agent must finish.
---

# Orchestration

Source row: tools backlog, Skills to add, "orchestration". Multi-agent workflows, automation, and concurrence.

1. Name the job, the agents, and the one result.
2. Give each agent one part. Write the handoff: the file or the fact the next agent needs.
3. Run independent parts together. A part that needs another part waits.
4. One agent writes the combined result. Do not let two agents edit the same file.
5. Check the result against the named job. A missing handoff is a failed run.

`mirofish` is a what-if sandbox. It is not this skill. Do not start a second agent unless the job needs it. No order is sent.
