---
name: build-route
description: >
  Walk software work through seven stages in order and print the route in the
  output. Use when the user asks to build, develop, change, or ship software,
  a desk job, a letter, a page, or a skill, or when they ask to see the
  development route.
---

# Build route

Development follows one route. One stage is current. Later stages wait. A build reply starts with this route. The task board at the end does not replace it. Check is T28 when the change is the proactive index, and it stays waiting until that run is read.

## Stages

1. **Name.** One sentence: what changes, and who it is for.
2. **Read.** The files and the live path that already do this.
3. **Cut.** The smallest change. Name what stays as it is.
4. **Build.** Make that change. Nothing past the cut.
5. **Check.** Run it and read the result. A page is opened, a letter is in Sent, a row is in the table.
6. **Show.** The route and the outcome, in the reply.
7. **Record.** Only when they asked to send, store, or deploy. A letter that went out is a row in `desk_mails`. No order is sent.

Do not start Build while Read is open. Do not Record because the stage exists.

## Output

The reply starts with the route. Mark one stage `now`. Finished stages are `done`. The rest are `waiting`.

```
Route
1 Name    done    One market letter for the desk.
2 Read    done    Equity mail and commodity mail already go out at 08:30.
3 Cut     now     Add one combined letter. Leave the other two.
4 Build   waiting
5 Check   waiting
6 Show    waiting
7 Record  waiting
```

Then the work for the current stage. When the stage changes, print the route again with the mark moved.

## Interface

For a feature they will look at, put the same route on the build-route canvas: stage, state, and one line of evidence. The reply still carries the route. The canvas is the board beside the chat.

## Desk

Obey `desk-controls`. Quotes, positions, and letters are allowed. Placing, submitting, or cancelling an order is not. Robinhood stays unused.
