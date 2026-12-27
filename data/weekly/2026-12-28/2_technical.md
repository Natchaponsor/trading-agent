# Technical report, week of 2026-12-28

Source: data/technical_scan.json (created 2026-12-27, strategy version 2). Prices are the close on Thursday 2026-12-24. Research for my own decisions, not financial advice.

## Bottom line

**No pick in either sector this week.** A stock needs at least 2.0 reward to risk (dollars of possible gain for each dollar of possible loss). None of the stocks in these two sectors reaches it. The best is ISRG at 1.86.

The levels shown below for the closest names are for watching only. They are not recommendations.

**Stock list warning:** ALNY and DXCM left the Nasdaq-100 on 2026-12-21 (see the sector report). The saved stock list still includes them. Neither one should be picked.

## Telecommunications

Only 3 stocks were checked.

| Ticker | Score | Price | RSI | MACD vs signal | Trend | Reward to risk |
|---|---|---|---|---|---|---|
| CMCSA | 92.5 | 27.36 | 63.87 | above (0.59 vs 0.54), improving | up | 1.50 |
| CSCO | 54.5 | 133.23 | 76.48 (may be overheated) | above (7.76 vs 6.07), fading | up | 1.41 |
| TMUS | 48.3 | 172.89 | 62.96 | above (1.06 vs 0.04), improving | weak: below 200-day average, down on Fibonacci | 1.42 |

**Pick: none.**

**Closest: CMCSA (Comcast), watch only**
- Price: 27.36
- Buy zone: 25.99 (0.236 pullback level) to 27.36 (current price)
- Target: 29.65 (first level above the old high)
- Stop: 24.69
- Reward to risk: 1.5 (needs 2.0)

**Next: CSCO (Cisco), watch only.** Price 133.23, buy zone 123.59 to 133.23, target 145.93, stop 116.0, reward to risk 1.41.

**Why:** Comcast has the healthiest chart here: it is in an uptrend, RSI is in the strong range and momentum is improving. But its stop is far below the price compared with the room to the target. Cisco has risen 41.75% in a month and its RSI is 76.48, so it looks stretched. T-Mobile is in a downtrend on the Fibonacci measure, so the rules drop it.

## Health Care

9 stocks were checked, but 2 of them (ALNY, DXCM) are no longer in the index.

| Ticker | Score | Price | RSI | MACD vs signal | Trend | Reward to risk |
|---|---|---|---|---|---|---|
| ISRG | 87.5 | 438.28 | 58.93 | above (0.81 vs -2.99), improving | up | 1.86 |
| DXCM (removed from index) | 82.5 | 81.62 | 54.63 | above (-0.25 vs -0.82), improving | up | 1.27 |
| IDXX | 80.5 | 732.14 | 65.05 | below (13.41 vs 14.71), improving | up | 1.37 |
| REGN | 78.0 | 1049.51 | 66.53 | below (26.88 vs 30.69), improving | up | 1.56 |
| GEHC | 75.5 | 79.63 | 51.10 | below (-0.47 vs -0.25), improving | up | 1.76 |

With DXCM removed, AMGN is next by score (73.0, price 476.44, up on Fibonacci, reward to risk 1.72). It also falls short.

**Pick: none.**

**Closest: ISRG (Intuitive Surgical), watch only**
- Price: 438.28
- Buy zone: 425.77 (0.382 pullback level) to 438.28 (current price)
- Target: 485.85 (recent high)
- Stop: 403.14
- Reward to risk: 1.86 (needs 2.0)

**Next: GEHC (GE HealthCare), watch only.** Price 79.63, buy zone 77.1 to 79.63, target 87.56, stop 73.12, reward to risk 1.76.

**Why:** Intuitive Surgical has the top score, a clean uptrend and improving momentum, and it sits close to a common pullback level. It still falls just short on reward to risk. Its strength against the Nasdaq-100 is only middle of the group. GE HealthCare is the next closest, but its momentum has not crossed back above its signal line.

## Data notes

- The script measures reward to risk from the middle of the buy zone. Buying at the current price, the top of the zone, would give a lower ratio.
- I did not move any target or stop to get a stock over 2.0.
- ALNY and DXCM were still used when ranking Health Care stocks against each other, so those scores could shift a little with a fresh list. Their removal does not change any reward to risk figure.
- Stocks that joined the index on 2026-12-21 are not in the saved list and were not checked. The sector report names Medline among them, which may belong in Health Care.
- Trading around the holidays is usually thin, so these signals may be less reliable.
