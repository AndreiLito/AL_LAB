---
name: stack-pass
description: >
  Review the whole fund desk the same way every time and fix one named gap.
  Use when the user asks to improve, review, or complete the stack, the desk,
  the instructions, or the agent skills, or to make a pass repeatable.
---

# Stack pass

One pass, the whole desk, the same order. A change inside the pass follows the `build-route` skill. Print that route in the reply.

## Sources

When two notes disagree, use the source in this list.

| Question | Source |
|---|---|
| Which tabs exist | `src/nav.py` in `~/src/security-tracker` |
| When a job runs | `scripts/vix_cycle_gate.sh` |
| What the screen reads | `data/tracker.db` through `src/read_cache.py` |
| What mail and research read | Postgres database `desk` |
| How a change is built | skill `build-route` |
| How a review is run | this skill |
| What the desk is allowed to do | `data/desk_controls.json`, mirrored in `public.desk_control` |
| What is done | skill `desk-tasks`. Status is done, not done, or partially done. |

`DESK_LOOP.md` is the screen loop. `README.md` still shows the old Windows paths. Do not follow those paths on this Mac. The interpreter for the jobs is `/usr/local/bin/python3`.

## The pass

Walk every row. Record `ok` or `gap` and one line of evidence. Do not fix during the walk.

1. **Screen.** Every file in `views/*.py` is in `src/nav.py`, and every nav path compiles. Run the four functions in `tests/test_tabs_smoke.py`. `pytest` is not installed for this interpreter.
2. **Clock.** LaunchAgent `com.desk.vix-cycle`. Last exit code. The gate script names every job.
3. **Store.** Screen on SQLite. Mail and research on Postgres `desk`. `listen_addresses` is `localhost`. Share counts are whatever `securities.quantity` holds.
4. **Letters.** 08:30 GMT: buys, commodities, and the combined market overview. Monday 07:00: research, to Gmail. Thursday from 15:00 London: architecture, research critique, weights, to Yahoo and Schroders. A sent letter is a row in `desk_mails`.
5. **Controls.** `data/desk_controls.json` matches `public.desk_control`. Run `scripts/sync_controls.py` when the file is the one you intend. `build-route` for a change. `stack-pass` for a review. `desk-controls` for what is allowed. `desk-tasks` for done, not done, and partially done. `vix-options-search` only for a listed option.
6. **Instructions.** `src/nav.py` matches the tab list in `DESK_LOOP.md`. The screen stays on SQLite until a pass is named "screen on Postgres".

## After the walk

Fix the first gap only. Leave the other gaps on the list. Check the thing that changed. Do not deploy. Do not send a letter unless they asked. No order is sent.

## Output

```
Stack pass
Screen     ok      14 tabs compile and match the nav.
Clock      ok      com.desk.vix-cycle last exit 0.
Store      ok      SQLite for the screen. Postgres desk for mail. Listen localhost.
Letters    ok      Three at 08:30, research Monday, Thursday letter.
Controls   ok      desk_controls.json matches public.desk_control.
Instructions gap   DESK_LOOP tab list was stale. Fixed the list. Screen stays on SQLite.
```

Put the same rows on the stack-pass canvas.
