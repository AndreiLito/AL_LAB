---
description: Use when a sale or a hold depends on the 60-day rule.
---

# Risk

1. Read `daysLeft` and `blocked` from `seat_rules`.
2. Equity and bond: 60 days. Fund, commodity, future, other: no hold.
3. A sale also needs the price off the buy line (`stillOnBuyLine` false).
4. Do not shorten the hold.
