---
name: core-books
description: >-
  Callback for the four core data books. Use only when Andrey asks how to
  shape a pipeline, a data system, a service split, or a warehouse table.
  Do not use these four books as the search index for a build.
---

# Core books

These four rules are a callback. Use them when he asks how to shape a pipeline, a store, a split, or a warehouse table. They are not the way to retrieve notes before a build. That search is `library/INDEX.md`.

The files are in Drive folder `Core Books`, also on this Mac under `----Books/Core Books`. Open the book only for the section the outline names. Do not copy a chapter into a note or a skill.

| Decision | Book | Rule |
|---|---|---|
| What a data pipeline is for | Reis and Housley, *Fundamentals of Data Engineering* | Walk the lifecycle in order: source, store, ingest, transform, serve. Security, quality, and orchestration sit under every stage. |
| Which data system | Kleppmann, *Designing Data-Intensive Applications* | Name reliability, scalability, and maintainability before picking a store. The access pattern picks the model. |
| How to split a system | Ford and others, *Software Architecture: The Hard Parts* | There is no best practice. Write the decision, name the coupling, and add one check that the split still works. |
| How a reporting table is shaped | Kimball, *The Data Warehouse Toolkit* | Four steps: business process, grain, dimensions, facts. A fact is a measurement. A dimension is the context. |

A desk letter still follows `desk-controls`. These books do not send an order.
