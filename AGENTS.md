# AL_LAB

This repository is the base agent. Copilot reads `.github/agents/AL_LAB.agent.md` and `.github/copilot-instructions.md`.

The skills are in `skills/`. Each file is the full skill. The notebooks and outlines are in `library/`. Read every skill that matches the task. There is no limit on how many. Open an outline before a notebook.

Always on: `plain-reply`, `output-clarity`, `output-quality`, `i-have-adhd`, `skill-arms`, `consistency-of-outputs`, `operating-profile`. `skill-arms` names the source skill for the task. `consistency-of-outputs` checks the current request. `operating-profile` is who he is and how to work with him. `skills-matrix` and `development-roadmap` open when the task is a skill, a lesson, or a career step. A skill change also opens `consistency-upgrades` and `feeds-back-to-source`.

Paths are in `WHERE.md`.

## Tracker reporting

Use skills/request-tracker.md for the tracker. Show open and blocked rows and
newly completed rows once. Keep all completed history in the tracker and show
it when requested. Record the last reported status per ID beside the tracker.
