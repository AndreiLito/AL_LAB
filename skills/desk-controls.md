---
name: desk-controls
description: >
  Apply the standing controls of the fund desk, taken from the chat and stored
  with the data. Use when a job, a letter, a screen, or a skill might drift
  from those controls, or when the user asks what the desk is allowed to do.
---

# Desk controls

The document is `data/desk_controls.json` in `~/src/security-tracker`. The same document is `public.desk_control` in Postgres database `desk`, one row, id 1. If they differ, the file wins and `scripts/sync_controls.py` writes it back. Do not invent a second list.

## Controls

- No order is sent. Robinhood stays unused.
- Popups stay closed unless the person asked for that window.
- The screen reads SQLite `data/tracker.db`. Mail and research read Postgres `desk`. Do not move the screen onto Postgres unless the pass is named for that.
- Postgres listens on localhost.
- A share count appears only when it is entered on the book.
- The VIX direction is the fade: 252-day z-score at or above 1.5, then stand aside for 20 sessions. The cash close is not the future. Stocks are not a second edge. A learner has to beat that gate on the same episodes.
- Sector weight: Under and In line stay adds. Over and Missing are not adds.
- Letters: buys and commodities at 08:30 GMT to Gmail. The combined market overview at the same time to Gmail and Yahoo. Research on Monday at 07:00 London to Gmail. Thursday from 15:00 London to Yahoo and Schroders. A letter that went out is a row in `desk_mails`.
- Notion is not connected. The market page is `desk/market.html`.

## Skills

`build-route` builds. `stack-pass` reviews. This skill is the controls. `desk-tasks` is the board: done, not done, or partially done. `vix-options-search` judges a listed option and does not replace the fade gate.
