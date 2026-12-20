---
name: rust-anything
description: >-
  Port a program to Rust one piece at a time and check it against the
  original. Use when he asks for a Rust port or a replay against the original.
---

# Rust anything

Source: [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything).

1. Record what the original does on named inputs.
2. Port one piece.
3. Replay the same inputs against the Rust piece.
4. Keep the original callers until the replay matches.

Do not switch callers over on a partial match. Do not install the CLI unless he asks.
