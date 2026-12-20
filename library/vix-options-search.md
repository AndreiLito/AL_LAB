# Models and the chain

## Yahoo chain

```python
import yfinance as yf
t = yf.Ticker("^VIX")
expiries = t.options
chain = t.option_chain(expiries[0])
```

`impliedVolatility` on these rows is not a VIX implied vol. Prints such as 5 or 16 are solver noise. Ignore the column. Recompute only from the mid and a VIX future, and only if that pricer is in the repo. Otherwise report the mid and stop.

## Do not use the three-term split as the model

Delta, vega, and theta are names for pieces of a small move. They are not the drift that cuts the option down while the VIX trend is right. Do not report that sum as the reason the mid fell.

## How to see the drift in prices

At one expiry and one strike, with both a call mid and a put mid:

```
future = strike + call mid − put mid
basis = future − spot
```

That future is the underlying the option actually has. Spot is only the reference.

Then compare the same contract across sessions:

- If the future moved against the option, the mid change is direction. Say so and stop.
- If the future did not move and the mid is lower, the drop is the other drift: the premium for violent VIX moves is leaving, and the strike may have become a cheaper point on the smile. That is not a day-count.
- Basis shrinking toward zero while spot is flat is the future drifting into the option. A call feels that as a falling price even when the VIX story is unchanged.

A tipping point needs both: the future moving with the trend you already have, and the mid no longer falling on flat-future sessions. One chain is not enough to see the second. Keep the prior session's mid and future for that contract.

## What the desk already does

`src/vix_model.py` sets the cash buy line at the mean minus one standard deviation and the sell line at the mean plus one standard deviation. That is a spot regime. It is not an option price.
