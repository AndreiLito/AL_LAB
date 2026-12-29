---
name: request-tracker
description: >-
  Keep a file record of a project or a task so every piece of work maps to
  a request id and the code it changed. Use when he asks to track a request,
  a project, or what was done for an ask.
---

# Request tracker

Source row: tools backlog, Skills to add, "request tracker".

Keep the record in the project he is working in, under `requests/`.

1. Give the request an id: the date and a short name, `YYYY-MM-DD-short-name`.
2. Write `requests/<id>.md` with his words, the parts, the files changed, and the check.
3. Point `requests/INDEX.md` at that file.
4. A later change to the same ask updates that file. It does not start a second id.
5. The Done list in the reply matches the parts in the file.

Do not put a secret, a spending figure, or a password in the tracker. `consistency-of-outputs` is the reply check. This skill is the file.

## Reporting completed work

Keep stable numeric IDs and a status of Done, Open or Blocked. Record each ask,
including a question, and link its evidence. Show open and blocked items and
new or changed Done items. Once a Done status has appeared in a reply, omit
that unchanged row from later replies. Keep it in the full tracker and show it
again if reopened or explicitly requested. Record the last reported status per
ID in a companion JSON file beside the tracker. Update it for rows included in
the reply. A status change makes the row eligible for reporting again.

Give a progress line with the total and counts of Done, Open and Blocked.
Calculate counts from the full tracker. If the user requests the full history,
show all rows.

## Reporting helper

When available, run `python3 scripts/report_tracker.py --tracker PATH` to
select rows. Add `--record` immediately before replying to save the statuses
included in the reply beside the tracker. Use `--full` when the user asks for
the full history. If a completed item reopens, record its new status so a later
completion can be reported again. Use the same selection rules manually when
the helper is unavailable.
