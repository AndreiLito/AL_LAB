---
name: hftbacktest
description: >-
  Replay a limit-order book with queue position and latency. Use when he asks
  for an HFT or market-making backtest. Replay only. No order is sent.
---

# HFT backtest

## Availability

🔴 Blocked locally as of 29 December 2026. The `hftbacktest` package is absent
from the current Mac Python environment. The skill instructions are available.
Check the target environment before running the tool. See [Skill availability](../SKILL-STATUS.md).


Source: [nkaz001/hftbacktest](https://github.com/nkaz001/hftbacktest). It backtests with tick data, Level-2 and Level-3 books, queue position, and latency.

1. Replay only.
2. Do not start a live Binance or Bybit connector.
3. Name the data, the latency assumption, and the result.
4. No order is sent.

Do not install it unless he asks.
