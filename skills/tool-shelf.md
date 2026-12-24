---
name: tool-shelf
description: >-
  Read Andrey's tool backlog in Google Drive before recommending a library,
  a repo, or a new install. Use when he mentions a tool, a GitHub link, the
  tools sheet, or whether something is tested.
---

# Tool shelf

The live list is the Google Sheet `tools backlog ` on My Drive.

https://docs.google.com/spreadsheets/d/18wmCsSzYGxOd45ldeYf37tOTRh0ACkTcqayZvjuV6Ww/edit

Read that sheet before naming a tool. The sheet wins if this skill is older.

## Tabs

| Tab | Columns | What it is |
|---|---|---|
| Sheet1 | name, link, summary, tested?, applicability | Tools and sites |
| github repos | link, name, what it does | Repos already turned into skills |
| Skills to add | name, what it shall do | Skills to create and install |
| current skills | skill name, short description, on github? | Header only as of 24 Dec 2026 |

`tested?` of `not` means it is not wired in. The sheet cells were not changed on 13 Dec 2026. A comment on the sheet holds the test. Do not install a row marked not unless he names it.

## Tested on 13 Dec 2026

| Row | Result |
|---|---|
| SKfolio 1.15.10 | Ran. Fake returns, weights summed to 1. Not pointed at the book. |
| Buffett indicator | Page opened. 244% as of 30 Jun 2026, labeled strongly overvalued. Weekly figures are members-only. |
| Earnings whisper | The subreddit opened. It had a post for the week of 14 Dec 2026. It is not a data feed. |
| argparse | Ran. |
| PyTorch 2.15.0 | Ran one tensor in a temp env. Not installed for the desk Python. |
| Prefect 3.9.8 | Ran `prefect version` in a temp env. Not on the path. The desk clock stays `com.desk.vix-cycle`. |
| Vercel CLI 69.1.0 | The version command ran. Not logged in. |
| n8n 2.50.9 | The package exists. It is not installed and was not started. |
| Colab | The notebook link asks for sign-in. |
| Google Cloud, Vertex, Microsoft Foundry | No `gcloud` or `az` on this Mac. Not logged in. |
| Jev | Still the LangChain advert. Official page is https://typesafe.ai/. Not called. |

## When a high row is the question

| Row | Use it for |
|---|---|
| SKfolio | Factor weights on names already in the book |
| Buffett indicator | One market-level valuation check |
| Earnings whisper | Upcoming earnings dates |
| PyTorch, Vertex AI, Colab, Google Cloud, Microsoft Foundry | A model experiment, not the daily letter |
| argparse | Command-line flags |
| Prefect | A flow he asks to schedule. The desk clock stays `com.desk.vix-cycle` until he says to move it |
| Vercel | A page he asks to host |
| n8n | A workflow he asks to wire |

Oscar marked Prefect, Jev, and Vercel. The Jev link in the sheet is a LangChain advert. The summary describes a TypeSafe decision model. Do not open that advert URL. Ask him for the real link before using it.

## GitHub tab

Those repos are skills. Read `skill-arms`, then the matching skill. Do not clone the repo to answer a question.

No order is sent. A market tool does not replace the fade gate in `desk-controls`.
