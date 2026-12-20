---
name: icm-architect
description: >-
  Structure a folder so an agent can work from the files. Use when building
  or tidying a workspace, a process folder, or a vault.
---

# ICM architect

Source: [RinDig/icm-architect](https://github.com/RinDig/icm-architect). Paper: Interpretable Context Methodology, folder structure as agent architecture.

Three primitives:

1. A sequence. Numbered steps. Each output is the next input.
2. A shelf. One folder of same-shaped files.
3. A catalog. A short file that points down.

## Build or tidy

1. Name the stages, the checks, and what stays stable between runs.
2. Scaffold the smallest folder that carries that.
3. Each step ends at a check.
4. Walk test: an agent with no memory can orient, act, and report status from the files alone.

`AGENTS.md` is the entry file. Do not restructure a folder he did not ask to restructure.
