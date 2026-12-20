---
name: watch-skill
description: >-
  Turn a recording or a screen he asked about into timestamped evidence, and
  check a result with a contract. Use when he asks whether a run actually
  worked, or asks about a video or audio file he already has.
---

# Watch skill

Source: [oxbshw/watch-skill](https://github.com/oxbshw/watch-skill).

Two parts:

1. Perception. A recording becomes frames, transcript, and on-screen text, each with a timestamp. An answer cites the moment.
2. Verification. A contract checks a file digest, a JSON value, a query result, an HTTP response, or page state. The verdict is verified, failed, unverified, or inconclusive. A model opinion is not the verdict.

## Bounds

- Use a recording or a screen he already has, or one he asked to capture of his own work.
- Do not capture a screen, a call, or a room he did not ask to capture.
- Do not install the package unless he asks.
- If the tool is absent, say the check did not run.
