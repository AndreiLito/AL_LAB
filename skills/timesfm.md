---
name: timesfm
description: >-
  Forecast a time series he already holds. Use when he asks for TimesFM or a
  zero-shot forecast. No order is sent.
---

# TimesFM

## Availability

🔴 Blocked locally as of 29 December 2026. The `timesfm` package is absent
from the current Mac Python environment. The skill instructions are available.
Check the target environment before running the tool. See [Skill availability](../SKILL-STATUS.md).


Source: [google-research/timesfm](https://github.com/google-research/timesfm). TimesFM 3.0 forecasts univariate and multivariate series.

Checked 20 December 2026. `timesfm` was not importable on the desk Python. Do not claim a forecast that was not run.

1. Use a series he already holds. Name the series, the horizon, and the result.
2. On this Mac the local path is Apple MLX, when the package is installed.
3. TimesFM 3.0 weights downloaded from Hugging Face are non-commercial. Do not use those weights for a production letter.
4. A forecast does not replace the fade gate in `desk-controls`. No order is sent.
