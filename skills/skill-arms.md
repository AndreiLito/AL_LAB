---
name: skill-arms
description: >-
  Pick the matching source skill for the task. Use on every task. These
  sources stay available as the working set of this agent.
---

# Skill arms

Always on. Read this after `plain-reply`, `output-clarity`, `output-quality`, `consistency-of-outputs`, and `operating-profile`. Then open every skill whose words match the task. There is no limit.

Do not clone a repo, install a package, or run a tool unless he asked for that install or that run. A skill is the method. The repo is the source.

| When the task is | Read |
|---|---|
| A short reply | `i-have-adhd`, `plain-reply` |
| Who he is, how he learns, or how to work with him | `operating-profile` |
| What he can already do | `skills-matrix` |
| What to learn, or which project to build next | `development-roadmap`, `skills-matrix` |
| Writing or changing a skill | `claude-skill-guide`, `awesome-copilot-skills`, `davidondrej-skills` |
| A folder, a vault, or a process | `icm-architect`, `claude-obsidian` |
| The smallest code change | `ponytail`, `ecc`, `small-change` |
| A Rust port | `rust-anything` |
| A PDF, book, or long document | `markitdown`, `book-to-skill`, `read-a-source` |
| How files connect | `graphify` |
| A smaller prompt or tool dump | `headroom`, `token-reduction` |
| A forecast, a path, a replay, a simulation | `timesfm`, `path-shadowing`, `hftbacktest`, `nautilus-trader`, `mirofish`, `research-models` |
| A survey or Likert rating from a model | `ssr-ratings` |
| A video, a recording, or "did that work" | `watch-skill` |
| Driving a browser he asked to drive | `free-computer-use` |
| A public page he can already open | `ultimate-web-scraper` |
| Cloud layout, zero trust, a homelab | `clouds-against-humanity` |
| How a public library works | `rea`, `reverse-engineer-anything` |
| A security question about code he owns | `strix`, `cybersecurity`, `small-change` |
| A multi-agent workflow | `orchestration` |
| A designed page or a site | `designed`, `html-page` |
| Update a knowledge file from data he passed | `update-knowledge`, `knowledge-ready` |
| Reuse a tool, code, or a connection | `reuse`, `tool-shelf` |
| Read a site he can open | `read-the-site`, `ultimate-web-scraper` |
| How a warehouse table is executed | `navigate-warehouse`, `core-books` |
| Where a Claude or desk skill file lives | `claude-directory` |
| A view from an investor on his list | `industry-voice`, `his-book` |
| A view from a named tech operator | `tech-industry-voice` |
| Track a request to its files | `request-tracker`, `consistency-of-outputs` |
| Spread a skill change to every copy | `consistency-upgrades`, `feeds-back-to-source` |
| Tailor the CV to a posting | `cv-edits`, `interview-answers` |
| Spending, saving, or the finance app | `personal-finance`, `cost-of-living` |

## Bounds that stay on

- No order is sent. Replay and simulation stay off a live venue.
- Do not harvest emails, phones, or profiles. Do not pass a login wall.
- Do not run a pentest, write an exploit, or reverse a binary he does not own.
- Do not capture a screen or a recording he did not ask to capture.
- A check that could not run is named. It is not called a pass.

## Always-on visual presentation

Route every response through `skills/output-clarity.md`, including short replies. Apply its status labels, visual hierarchy and tracker guidance. Preserve the workspace's configured tracker and report unresolved items.

## Reuse and computer tasks

| When the task is | Read |
|---|---|
| Computer or graphics workload efficiency | `efficeni-comptue-use` |
| Reducing unnecessary browser use | `reduce-chrome-reliance` |
| Reusing code or shared functions | `reusable-core-code` |

## Skill availability

Read [Skill availability](../SKILL-STATUS.md) before running a listed external tool. If its prerequisite is unavailable in the target environment, report the blocker and use the skill as reference only. Update the register after a focused successful run.

| When the task is | Read |
|---|---|
| optimizerDuck | `optimizer-duck` |

## Completion and results

| When the task is | Read |
|---|---|
| Work with steps remaining | finish-loop, close-limits |
| Compare figures | numbers-agree |
| Large data run or backtest | data-run |
| Authorized delegation | ask-another-agent |
| Review agent or skill changes | agent-review |
| Check borrowed skills | borrowed-sync |
| Write a results record | results-structure |
| Track progress | request-tracker |
