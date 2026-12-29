---
name: reusable-core-code
description: >-
  Find and reuse existing code snippets or shared functions for a requested
  task. Use when the user asks to reuse code or build a reusable component.
---

# Reusable core code

1. Name the input, output and behavior the caller needs.
2. Search the owning project for existing functions and examples. Prefer an
   existing function with the same contract.
3. If several callers need identical logic, extract the smallest shared
   function into the project's existing shared module. Keep caller-specific
   behavior with the caller.
4. Update the requested caller and record the shared path and import.
5. When verification is requested, check a normal case and a boundary case.
   Report the command and result or the blocker.
