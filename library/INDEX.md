# Development index

Search this file before a build, a review, or a change. A row is a hit when the task uses that word. Read the hit, then build. This is the preventative pass.

`library/CATALOG.md` is the callback for when he asks a question. `core-books` is the callback for when he asks how to shape a pipeline. Neither one is this search.

| Term | Open | Before you build |
|---|---|---|
| order, broker, Robinhood, buy, sell | `desk-controls` | Stop. No order is sent. |
| fade, VIX, z-score, letter, mail, sector | `desk-controls` | The fade, the sector rule, and the letter clock stay. |
| spend, rent, food, Amex, Chase, saving | `cost-of-living` | Use the stored categories. A month is never negative. |
| tool, repo, install, Prefect, Vercel, n8n, PyTorch, Colab, Vertex, Foundry, SKfolio | `tool-shelf` | A row tested on 13 Dec 2026 may still be unwired. Jev’s sheet link is an advert. Do not call it. |
| forecast, backtest, TimesFM, Nautilus, shadowing | `research-models` | Research only, after `desk-controls`. |
| allocation, 13F, overnight, FX, dividend | `library/sources/pa-al-trade-notes.md` line 878 | His notes. They do not replace the fade. |
| Greek, option, factor, regression | `library/sources/financial-knowledge.outline.txt` | Open that heading only. |
| interview, salary, CV | `library/sources/scenarios.outline.txt` | His words. Do not invent a figure. |
| tenancy, pension, address, HMRC, tax | do not open | Only when he names that item. |
| pipeline, warehouse, service split | `core-books` | Callback only. Do not use the four books as the index. |
| book, author | `book-shelf` | One file. Nested folders stay closed. |

A miss means the index has no rule for that word. Say so, then use `small-change`. Do not invent a fifth core to fill the gap.
