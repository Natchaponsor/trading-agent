# Final picks, week of 2026-12-28

**No picks this week in either sector.** No stock reaches the 2.0 minimum reward to risk (dollars of possible gain for each dollar of possible loss). There is nothing new to buy.

Prices are the close on Thursday 2026-12-24. Levels and scores come from data/technical_scan.json and data/qualitative_data.json, both created 2026-12-27, using config/strategy.json version 2. Research for my own decisions, not financial advice.

## Picks

| Sector | Ticker | Buy zone | Target | Stop | Reward to risk | Source |
|---|---|---|---|---|---|---|
| Telecommunications | none | - | - | - | - | - |
| Health Care | none | - | - | - | - | - |

## Why no pick

Both finders said no pick for both sectors. I recalculated reward to risk for all 12 scanned stocks from their buy zones, targets and stops. The results match the scan, apart from small rounding differences. None reaches 2.0.

"Stop distance" is how far the stop sits below the top of the buy zone, calculated from the scan levels. The limit is 10%.

### Telecommunications

| Ticker | Price | Buy zone | Target | Stop | Reward to risk | Stop distance | Chart score | Business score |
|---|---|---|---|---|---|---|---|---|
| CMCSA | 27.36 | 25.99 to 27.36 | 29.65 | 24.69 | 1.50 | 9.76% | 92.5 | 15.0 |
| TMUS | 172.89 | 169.54 to 172.89 | 184.87 | 161.58 | 1.42 | 6.54% | 48.3 | 65.8 |
| CSCO | 133.23 | 123.59 to 133.23 | 145.93 | 116.00 | 1.41 | 12.93% (too wide) | 54.5 | 68.0 |

- **Comcast (CMCSA)** has the best chart, but revenue is shrinking and the possible gain is too small for the risk.
- **T-Mobile (TMUS)** has solid earnings growth, but the scan still calls it a downtrend. That fails the chart check too.
- **Cisco (CSCO)** has the best growth, but it is up 41.75% in a month. Its RSI (a measure of how stretched a price is) is 76.48, above the limit of 75. It fails three checks.

### Health Care

| Ticker | Price | Buy zone | Target | Stop | Reward to risk | Stop distance | Chart score | Business score |
|---|---|---|---|---|---|---|---|---|
| ISRG | 438.28 | 425.77 to 438.28 | 485.85 | 403.14 | 1.86 | 8.02% | 87.5 | 38.6 |
| GEHC | 79.63 | 77.10 to 79.63 | 87.56 | 73.12 | 1.76 | 8.18% | 75.5 | 58.6 |
| AMGN | 476.44 | 455.81 to 476.44 | 526.24 | 431.21 | 1.72 | 9.49% | 73.0 | 28.8 |
| GILD | 163.33 | 157.40 to 163.33 | 178.76 | 149.30 | 1.66 | 8.59% | 52.2 | 17.8 |
| REGN | 1049.51 | 962.49 to 1049.51 | 1189.60 | 888.25 | 1.56 | 15.37% (too wide) | 78.0 | 70.8 |
| IDXX | 732.14 | 679.02 to 732.14 | 797.65 | 638.48 | 1.37 | 12.79% (too wide) | 80.5 | 29.2 |
| VRTX | 525.41 | 518.38 to 525.41 | 546.56 | 500.72 | 1.16 | 4.70% | 54.7 | 28.6 |

- **Intuitive Surgical (ISRG)** is the closest miss. The chart is healthy, but earnings fell 23.6% and 1.86 is still below the rule.
- **GE HealthCare (GEHC)** is the most balanced of the group on chart and business, but it falls further short.
- **Regeneron (REGN)** has the best business score, but its stop is too far away and its price is above the average analyst target of 1043.98.

ALNY and DXCM left the Nasdaq-100 on 2026-12-21, so they were ruled out. The saved list still includes them. They would have failed anyway, at 1.09 and 1.27.

## What would make me wrong

- ISRG or GEHC could rise to their targets from here. We would have skipped a gain because the rule asks for more reward for the risk.
- Cisco could keep climbing even though it looks stretched.
- The missed stock could be one we did not check. New index members such as Medline are not in the saved list.

I did not narrow a buy zone or move a target to get a stock over 2.0. A missed trade costs nothing.

## Watch, not buy

- **ISRG and GEHC:** look again if a new scan gives levels that reach 2.0. A lower price alone is not a buy signal, because the levels can change too.
- **TMUS:** look again if the scan stops calling it a downtrend and the levels reach 2.0.

These are not on the alert list, so no alerts will be sent for them.

## What alerts will watch

The picks file covers Monday 2026-12-28 through Friday 2027-01-01. Markets are closed that Friday for New Year's Day, so the last trading day is Thursday 2026-12-31.

With no weekly picks, alerts only check the 5 stocks in data/watchlist.json: AVGO, ALAB, AMZN, GOOGL and NVDA. **All 5 expire after 2026-12-31.** To keep getting alerts on them, update their dates and levels, which are based on the 2026-11-05 close.
