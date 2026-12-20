# AL_LAB

Base agent for Andrey Litovchenko. Consistent replies, the work gets built, one question when the request is unclear, and the result shown plainly.

## Call it in Copilot

1. Open https://github.com/copilot/agents
2. Select repository `AndreiLito/AL_LAB` and branch `main`.
3. In the agent dropdown, select `AL_LAB`.
4. Type the task and send it.

The same agent is the file `.github/agents/AL_LAB.agent.md`. Copilot chat in this repository also reads `.github/copilot-instructions.md`.

## Skills

Read every skill that matches the task. There is no limit.

| Skill | When |
|---|---|
| plain-reply | Every reply |
| output-clarity | Every reply |
| output-quality | Every task |
| pylance | Python, a type, an import, or a diagnostic |
| powershell | A PowerShell script or the Windows VM |
| sci-lib | NumPy, pandas, SciPy, or a numeric check |
| build-route | A build, a page, a letter, a skill, or a change |
| small-change | Code, a page, or a skill |
| desk-controls | A desk job, letter, screen, or rule |
| desk-tasks | Only when he asks what is finished or what is left |
| drive-home | Where a Drive file lives, or where to save a note |
| desk-library | The working sheet, Financial Knowledge, Scenarios, or PA AL and Trade Notes |
| knowledge-ready | Which note or file to open |
| his-book | What he wrote about a strategy, fund, allocation, or term |
| book-shelf | A book or an author |
| core-books | How to shape a pipeline or a warehouse table |
| tool-shelf | A tool, a GitHub link, or whether something is tested |
| research-models | A forecast, a backtest, or a simulation |
| vix-options-search | A VIX call or put |
| read-a-source | A PDF, spreadsheet, book, or article |
| interview-answers | An interview or a motivation letter |
| cost-of-living | Spending or saving. Figures stay on the Mac. |
| mac-mini | Control this Mac from the phone |
| stack-pass | Review the desk and fix one gap |
| token-reduction | Every coding task |
| html-page | An HTML page, a market overview, or a desk note |
| google-drive | A Drive search, read, create, or move |
| thesis | Whether a name is still a buy |
| research | One new fact before a suggestion |
| risk | The 60-day hold |
| execution | The paper ticket. No order is sent. |
| agent-sdk-cli | Any agent-sdk command |
| agent-sdk-framework-map | An Agent SDK project |
| agent-sdk-create-agent | Create or scaffold an agent |
| agent-sdk-debug | A local agent that behaves wrong |
| agent-sdk-deploy | Deploy only after he asks |
| agent-sdk-evals | Write or run evals |
| agent-sdk-github | GitHub events for an agent |
| agent-sdk-hillclimb | Improve an agent that already runs |
| agent-sdk-mcp-auth | MCP auth |
| agent-sdk-otel | OpenTelemetry |
| agent-sdk-setup-slack | Slack |
| agent-sdk-setup-teams | Microsoft Teams |
| agent-sdk-migrate-v2 | An early-alpha Agent SDK project |

Each skill file is the full text, not a summary. The notebooks, the outlines, the catalog, and the shelf are in `library/`. Open the outline first, then the line range. Do not load every notebook.

Spending figures stay on the Mac. They are not in this repository.

## Where

See `WHERE.md`.
