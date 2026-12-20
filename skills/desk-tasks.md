---
name: desk-tasks
description: >
  The numbered desk tasks, each with a stable id and a status of done, not done,
  or partially done. Use when the user asks what is finished, what is left, or
  to continue the desk work, or when a note calls something done that this list
  does not.
---

# Desk tasks

This list is the status. A note that only says "in place" or "still ahead" is the older form. An id does not change. A finished task stays on the list. The next id is T29.

Do not print this list, its groups, or its ids in a reply. Open it only when he asks what is finished or what is left.

- Implemented now: status `done`, or the part of a `partially done` row that the evidence says already runs.
- Will be implemented: the part still to build. Today that is T26, then T28. T28 runs only after T26's search exists.

Status is one of three words: `done`, `not done`, `partially done`. Do not mark a row `done` until the check named in the evidence has been run. Do not start a row whose note says to wait.

`desk-controls` says what is allowed. `build-route` is how a change is made. `stack-pass` is the review. This skill is the board.

## Now

These are the items being built. The four core books are a callback, not a row here.

| Id | Task | Status | When | Evidence |
|---|---|---|---|---|
| T26 | Proactive index | partially done | The word list is implemented now. The search that prints hits before a change will be implemented. | `INDEX.md` exists. A change does not yet search it and print the hits. `core-books` stays the callback. |
| T27 | Recollection on every reply | done | Implemented now. | This split is printed at the end of every reply. |
| T28 | Test the change | not done | Will be implemented after T26. | The check is a real run: the index is searched and the hits are printed. Do not mark this done from a reading of the file. |

Not unless you ask: T02 Robinhood, T05 separate logins, T06 screen on Postgres, T18 share counts, T19 Notion. The market page for T19 is already a file. Notion itself is not connected.

## Board

| Id | Task | Status | Evidence |
|---|---|---|---|
| T01 | No order is sent | done | The jobs mail and store. None of them place an order. |
| T02 | Robinhood positions | not done | Declined. Do not connect it unless they ask in this conversation. |
| T03 | Asset id on the book | done | `asset` and `listing` exist. GLD and GC=F share `gold`. 593 assets, 601 listings. |
| T04 | Postgres listens on localhost | done | `SHOW listen_addresses` is `localhost`. |
| T05 | Reader and writer logins | not done | The owner login still browses and writes. |
| T06 | Screen reads Postgres | not done | Streamlit reads the cache. Do not start this unless the pass is named "screen on Postgres". |
| T07 | 13F download | done | Weekdays 20:00–20:30. A filing already stored is skipped. |
| T08 | 13F joined on asset id | done | `fund_holding` has `asset_id`. 2,424 holdings match a book name. 50,220 issuers are not on this book. |
| T09 | Clean layer for the book | done | `clean.company` 418, `clean.daily_price`, `clean.holding` 52,644, `rep.book` 418. Public tables stay. The screen stays on the cache. |
| T10 | Share against the future | done | The commodity letter. |
| T11 | Markov and support | done | The Monday research letter. |
| T12 | One buy letter a day | done | `DAILY` is true. The three US windows are paused. |
| T13 | Thursday letter | done | From 15:00 London, to Yahoo and Schroders, one row in `desk_mails`. |
| T14 | Combined market overview | done | 08:30 GMT, to Gmail and Yahoo. It does not replace the other two letters. |
| T15 | Weekly extract is mailed | done | Monday 07:00 London, to Yahoo. |
| T16 | VIX direction is the fade | done | `vix_cycle.py` reads `vix_direction`. At z 1.5 the letter says fade and stands aside 20 weekdays. The collar letter is not used. |
| T17 | Sector weight on an add | done | Under and In line stay adds. Over and Missing are not adds. |
| T18 | Share counts | not done | `securities.quantity` is empty. A count appears only when it is entered. |
| T19 | Notion market page | partially done | `Market overview.html` is the import. Notion is not connected. |
| T20 | Coffee share on the letter | done | JO last is 54 from `price_daily`, 18 bars. The letter says the history is too short to judge. It does not say the price is missing. |
| T21 | Cloud notes match the clock | done | `Desk.html` in the AI Server folder, 10 December 2026. |
| T22 | Holds the model reads | done | Binding sheet: equity 60, bond 60, fund, commodity, future, and other 0. |
| T23 | README for this Mac | done | `README.md` starts Streamlit with `/usr/local/bin/python3` on this Mac. `serve.ps1` is named as the old Windows script. |
| T24 | Passwords stay off the notes | done | They sit in `.env` on this Mac. The notes do not contain them. |
| T25 | 4SE-AL accepts ticker and intent | done | `seat_rules` no longer requires a name. HESAY is Buy, ENPH is No trade, both from the book, and `sendOrder` is false. |

## When they say to continue

The rows that remain wait on a named pass or on something only the person can connect. T19 needs Notion. T06 needs a pass named "screen on Postgres". T02 stays unused. Leave T05 and T18 until they name that id. One id in a pass. A change inside it follows `build-route`.
