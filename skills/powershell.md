---
name: powershell
description: >-
  Write and run PowerShell with approved verbs, named parameters, and
  terminating errors. Use when the task is a PowerShell script, a Windows
  command, or work inside the Windows VM.
---

# PowerShell

Source: [approved verbs](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/approved-verbs-for-windows-powershell-commands), [functions](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions), [error handling](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling), [PSScriptAnalyzer](https://learn.microsoft.com/en-us/powershell/utility-modules/psscriptanalyzer/overview).

## On this Mac

Checked 20 December 2026. `pwsh` and `powershell` were not on the path. The Windows guest is `/Users/andreylitovchenko/src/windows-vm/Windows.utm`. Do not claim a PowerShell run on this Mac when the shell is missing. Run it in the Windows VM, or say the shell is absent.

## Write

1. Name a function `Verb-Noun` with an approved verb and a singular noun. Use `Remove`, not `Delete`.
2. Use full cmdlet names and named parameters in any script that will be kept. Do not use aliases there.
3. Do not hardcode a path or a value that should be a parameter.
4. Set `$ErrorActionPreference = 'Stop'`, or pass `-ErrorAction Stop`, then `try` / `catch`.
5. A native command fails by exit code. Check `$LASTEXITCODE`. Do not treat `$?` as the check.
6. Format the script so a person can read it. One statement group per line.
7. If PSScriptAnalyzer is available, run it and read the findings before calling the script done.

## Do not

- Do not store a password in the script.
- Do not run a destructive cmdlet without naming the target and stopping for approval when the action cannot be undone.

## Long commands

Set a deadline and a completion signal before starting a long command. Capture
its output and exit code in a separate log. Read the failure output once and
retry once when a specific fix is known. Run independent commands concurrently
when appropriate. Stop only the process started for the task if its deadline
expires, then report the outcome.
