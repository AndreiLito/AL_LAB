---
name: research-models
description: >-
  Choose a research model for a forecast, a path comparison, or a backtest on
  Andrey's desk. Use when he mentions TimesFM, path shadowing, a backtest,
  Nautilus, HFT replay, or a multi-agent simulation. No order is sent.
---

# Research models

A result is research. It does not replace the fade gate in `desk-controls`, and it does not send an order.

| Question | Read |
|---|---|
| Forecast a series he already holds | [google-research/timesfm](https://github.com/google-research/timesfm). On this Mac use the Apple MLX path. TimesFM 3.0 weights downloaded from Hugging Face are non-commercial. |
| Which generated paths look like the recent path, and what volatility they imply | [RudyMorel/shadowing](https://github.com/RudyMorel/shadowing), `path_embedding.py`. Average the close paths. Do not treat the smile as a trade. |
| Replay a full order book with latency and queue position | [nkaz001/hftbacktest](https://github.com/nkaz001/hftbacktest). Replay only. Do not start its live Binance or Bybit connector. |
| One event-driven research engine across assets | [nautechsystems/nautilus_trader](https://github.com/nautechsystems/nautilus_trader). Simulation only. Do not connect a live venue. |
| Rehearse a "what if" with many agents | [666ghj/MiroFish](https://github.com/666ghj/MiroFish). It is a sandbox report, not a price. |

Say which table was used, the horizon, and that no order was sent.
