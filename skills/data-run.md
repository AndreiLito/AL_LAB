---
name: data-run
description: >-
  Plan large data jobs and backtests with a measured estimate, resumable batches and reconciled totals.
---

# Data Run

1. Confirm which decision the data can support and the required outputs.
2. Check available memory and compute. Measure a representative sample to estimate the full run as a range.
3. Follow the user's time and cost limits. For a run expected to exceed 20 minutes, ask before starting.
4. Use an isolated environment when dependencies could affect the main environment. Record relevant versions.
5. Filter and aggregate near the data source. Stream large inputs and retain only needed rows.
6. Write resumable batches to distinct outputs. Reconcile counts and totals to a control.
7. Report the estimate, actual elapsed time and any incomplete batches.
