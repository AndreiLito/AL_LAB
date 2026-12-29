---
name: borrowed-sync
description: >-
  Track upstream changes to borrowed skills using a reviewed source and recorded digest.
---

# Borrowed Sync

1. Record each skill's local path, upstream raw file URL and last reviewed SHA-256 in library/borrowed-skills.json.
2. Run python3 scripts/check_borrowed_skills.py from the repository root. Review rows marked CHANGED or UNRECORDED.
3. Compare the upstream change with the local instructions and adapt only the borrowed portion when appropriate.
4. After review, run the script with --record to save the current upstream digests. Run it again to confirm the recorded state.
5. Report unavailable sources and retain the prior record when a fetch fails. The initial registry is empty until sources are identified.
