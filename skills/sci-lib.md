---
name: sci-lib
description: >-
  Use NumPy, pandas, SciPy, and the other scientific Python libraries already
  on this Mac. Use when the task is an array, a table, a regression, a
  statistic, or a numeric check.
---

# Scientific libraries

On this Mac, `/usr/local/bin/python3` already imports NumPy, pandas, SciPy, Matplotlib, scikit-learn, and statsmodels. Checked 20 December 2026. Do not install a second copy to answer a question.

Sources: [Scientific Python lectures, optimizing](https://lectures.scientific-python.org/advanced/optimizing/index.html), [NumPy and pandas vectorization](https://rse.shef.ac.uk/pando-python/optimisation-numpy).

## Use

1. NumPy for arrays and vectorized arithmetic.
2. pandas for a table. Operate on columns. Do not loop rows with `iterrows` when a column operation exists.
3. SciPy for a named statistical or numerical method.
4. statsmodels when the desk already uses a regression or a residual check.
5. Matplotlib only when he asked for a chart.

## Rules

- Make it work, then check it, then speed it up. Profile before rewriting.
- Prefer a vectorized column operation over a Python loop.
- A missing value stays missing. Do not fill it with zero unless the method says so.
- Name the library, the input, and the result. Do not invent a figure.
- A research result does not send an order. `desk-controls` still applies.
- Pin nothing new unless he asked to install it.
