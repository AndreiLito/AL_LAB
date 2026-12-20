---
name: vix-options-search
description: >-
  Judge a VIX call or put from its own price, not from the cash VIX zone.
  Use when the user asks whether an option is at a tipping point to buy,
  why the option price is falling while the VIX trend is right, or for a
  mass-market search of VIX calls and puts.
---

# VIX options search

Search the listed chain and judge each call and put from its own price. Do not send an order.

A right direction, a fair entry, and a correct VIX trend can still come with a falling option price. That drop is not the calendar clock. Do not replace it with delta times the VIX move, plus vega, plus theta. Those are labels for a small move. They are not the drift.

## Data

Use Yahoo `^VIX` through `yfinance` first. It returns the listed expiries. Read `library/vix-options-search.md` before treating implied volatility as real: Yahoo's implied vol on this chain is not usable.

If Yahoo returns no chain, use the CBOE chain the desk already stores. Do not log into a broker.

## Search

Keep the mass of the market, not every far strike.

1. Spot is the latest `^VIX` print. Also note the desk cash levels if `src/vix_model.py` is on the machine: buy = mean − 1 standard deviation, sell = mean + 1 standard deviation.
2. Keep the front expiry, the next weekly, and the first expiry at least 30 days out.
3. Keep strikes from 0.8× spot to 1.2× spot.
4. Drop a row with no bid, or with ask/bid above 1.5.
5. Price is the mid, `(bid + ask) / 2`. Do not use last sale when the bid is empty.
6. Split calls and puts. Sort by open interest, then volume.

## What the option price is doing

Read `library/vix-options-search.md`. The option is priced off its own future, not off the spot print you are watching. Two drifts sit in that price, and neither is the clock.

1. **Basis.** Build the future from the chain at one strike: call mid minus put mid, plus the strike. Basis is that future minus spot. Spot can trend the right way while this future drifts the other way, because the gap has to close by expiry. The option follows the future.
2. **Premium leaving while the future is unchanged.** On a day the future does not move, a lower mid is not direction and not a day of theta you can name in advance. It is the market taking back the extra it charged for how violent VIX can be. The same strike also slides along the smile as the future moves, so a correct trend can walk it into a cheaper part of the smile.

Do not add these into one equation. Track them as two series next to the mid.

## Tipping point

A contract is not at a tipping point to buy while either of these is still true:

- The mid keeps falling on days the future did not move against the position.
- The basis still has to roll through the option before expiry, and that roll is large next to the move the trend has left.

A tipping point is the other state: the future is moving with the trend, and the mid has stopped falling on days the future is flat. Direction being right is not that state. The cash buy line and sell line are not that state either. They do not price the option.

## Output

```
Contract: expiry, call or put, strike, mid
Future and basis: from the same expiry, versus spot
Flat-future days: mid still falling, or it has stopped
Tipping point: no or yes, and which of the two drifts is still in the price
Not claimed: no order, no single equation, Yahoo implied vol unused
```
