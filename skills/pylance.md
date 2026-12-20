---
name: pylance
description: >-
  Check Python with Pylance or Pyright before calling a change done. Use when
  writing, editing, or reviewing Python, or when an import, a type, or a
  diagnostic is in question.
---

# Pylance

Pylance is the Python language server. It uses Pyright for types. Source: [Pylance type checking](https://github.com/microsoft/pylance-release/blob/main/docs/settings/python_analysis_typeCheckingMode.md), [Copilot and Pylance](https://github.com/microsoft/pylance-release/blob/main/docs/howto/copilot-pylance-workflow.md).

## On this Mac

Checked 20 December 2026. The desk Python is `/usr/local/bin/python3`. Pylance and `pyright` were not on the path. Do not claim a Pylance pass that was not run.

## Check

1. Name the interpreter the file actually uses.
2. If Pylance or `pyright` is available, read the diagnostics for the file you changed.
3. If neither is available, run `python3 -m py_compile` on that file and say that types were not checked.
4. Fix the code so the types line up. Narrow with `isinstance`, `is None`, or `assert` before changing an annotation.
5. Prefer `# pyright: ignore[ruleName]` over a blanket `# type: ignore`, and only when the line is correct and the checker cannot prove it.
6. An unresolved import is a missing package or a wrong interpreter. Do not silence it.

## Write

- Annotate a public function's inputs and return when the file already uses types.
- Return a JSON-shaped value from an Agent SDK tool: a dict or a `type` alias, not an `interface`.
- Do not add a type ignore to hide a real mismatch.
