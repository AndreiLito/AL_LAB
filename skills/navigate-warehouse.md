---
name: navigate-warehouse
description: >-
  Walk warehouse logic in the order the data is used. Use when he asks how
  a warehouse, a mart, a fact, a dimension, or a desk table is executed.
---

# Navigate data warehouse

Source row: tools backlog, Skills to add, "navigate data warehouse".

Walk it in this order:

1. Business process. What happened.
2. Grain. One row means one thing. Name it before naming a table.
3. Dimensions. The context of that row.
4. Facts. The measurements. Mark a fact that cannot be added.
5. Execution. Where the row is read: the file, the SQLite cache, or Postgres `desk`.

The four-step rule is in `core-books`. The chapter pointers are in `book-shelf/knowledge/kimball-warehouse.md`. The desk screen reads SQLite `data/tracker.db`. Mail and research read Postgres `desk`. Do not move the screen onto Postgres unless that pass is named.

No order is sent.
