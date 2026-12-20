---
name: token-reduction
description: >-
  Shrinks agent prompts and tool output before they are sent to the model.
  Use on every coding task, and when the user mentions token reduction, RTK,
  Headroom, Repomix, Serena, context compression, or a smaller prompt.
---

# Token reduction

Run the filters locally. Do not send a whole repository, log, or file when a smaller view answers the question.

## Order

1. **Serena** — symbol lookup, outline, references, and symbol-body edits. Use it before reading a file end to end.
2. **Repomix** — one compressed repository map when the question is about the whole tree. Do not paste that map back into the chat.
3. **RTK** — shell output only (tests, git, builds). It does not filter Read, Grep, or Glob.
4. **Headroom** — continuous local compression of tool output, with the original kept for retrieval. Leave telemetry off.

If a binary is missing, follow the same cut without it. Install commands are in `library/token-reduction-tools.md`.

## Cuts that always apply

- Search or an outline first. Read a full file only for the range you will change.
- Shell: keep failures, the command, and one summary line. Drop banners, warnings, and repeated paths.
- Replies: state the result. Do not paste command output the user did not ask to see.
- Do not copy these tools' source into the app repo. Serena's application code is GPL-3.0-or-later.

## Local commands

```bash
# shell output, when rtk is installed
rtk pytest -q
rtk git log -n 20

# one map of this repo, written to a file, not into the chat
repomix --compress -o /tmp/repomix-pack.txt

# symbol tools, when serena is installed
serena init
```

Headroom stays on this machine: `HEADROOM_BEACON=off headroom proxy --port 8787`. Do not expose that port.
