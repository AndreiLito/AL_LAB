---
name: feeds-back-to-source
description: >-
  Write a finished change back to the GitHub repo and the Drive knowledge
  file it came from. Use when a skill, a note, or a desk file was updated
  and the source copies must match.
---

# Feeds back to source

Source row: tools backlog, Skills to add, "feeds back to source".

1. Name the file that changed and the source it belongs to.
2. Update the working copy.
3. Update the matching copy: AL_LAB for a skill or the agent, Drive for a knowledge file whose original lives there, the desk repo when the path is a desk path.
4. Read both copies. The path, the link, and the rule match.
5. Commit and push only when he asked to update that GitHub repo.

Do not copy a spending figure into GitHub. Do not move a Drive original off Drive. `drive-home` names the folder.

## Remote state

Read the current remote head and the files to be changed before writing.
Compare them with the last confirmed state. If a file changed, reconcile the
changes before writing and preserve unrelated work. Use the current file SHA
when the interface supports it. Read changed files back from the remote and
compare them with the intended content. Record the resulting commit.
