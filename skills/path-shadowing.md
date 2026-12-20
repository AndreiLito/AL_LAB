---
name: path-shadowing
description: >-
  Compare the recent path with generated paths that shadow it. Use when he
  asks about path shadowing, path_embedding.py, or a volatility read from
  close paths. No order is sent.
---

# Path shadowing

Source: [RudyMorel/shadowing](https://github.com/RudyMorel/shadowing), file `shadowing/path_shadowing/path_embedding.py`.

The file splits a path into the past in context and the future out of context. `Identity` keeps the raw window. `Foveal` keeps recent steps at higher resolution than older steps.

1. Shadow means generated paths whose past matches the observed past.
2. A volatility read is an average over those close paths.
3. Do not treat a smile or a volatility read as a trade.
4. Name the window, the horizon, and that no order was sent.

Do not install the package unless he asks. `desk-controls` still applies.
