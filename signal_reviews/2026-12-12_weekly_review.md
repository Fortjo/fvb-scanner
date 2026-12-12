# Weekly scan review — 2026-12-12

Source: weekly scan email (manually triggered after the missed scheduled run), 160
tickers checked, 15 fresh buy signals.
Account: equity €1387.52, cash €447.75, 20/25 slots used, per-slot €55.50.

Same method as prior weeks: score strong_close / structure_confirmed (Daily+Weekly
both BULLISH) / good_rr (>=1.5) / not_thin, need >=3-of-4.

Note: every row shows "Fundamentals: N/A — insufficient income-statement history from
yfinance" this week — a data-source hiccup affecting the whole scan, not these
specific tickers. Fundamentals is informational-only anyway so this doesn't change
any verdicts.

## Scoring table

| Ticker | strong_close | structure_confirmed | good_rr | not_thin | n/4 |
|---|---|---|---|---|---|
| **AXP**  | ✓ (0.53) | ✗ (MIXED/BEARISH) | ✓ (3.1)  | ✓ | **3** |
| **CAT**  | ✓ (0.58) | ✗ (BEARISH/MIXED) | ✓ (11.3) | ✓ | **3** |
| PCAR | ✗ (0.29) | ✗ (MIXED/MIXED)   | ✓ (3.4)  | ✓ | 2 |
| WFC  | ✗ (0.01) | ✗ (BULLISH/MIXED) | ✓ (2.6)  | ✓ | 2 |
| NEE  | ✗ (0.14) | ✗ (BULLISH/BEARISH)| ✓ (2.1) | ✓ | 2 |
| BAC  | ✗ (0.04) | ✗ (BEARISH/MIXED) | ✓ (7.6)  | ✓ | 2 |
| VRTX | ✓ (0.46) | ✓ (BULLISH/BULLISH)| ✗ (0.5) | ✗ (thin) | 2 |
| BKR  | ✗ (0.19) | ✗ (BEARISH/BEARISH)| ✓ (4.6) | ✓ | 2 |
| DDOG | ✗ | ✗ | ✓ (3.6) | ✗ (thin) | 1 |
| AMZN | ✓ (0.42) | ✗ | ✗ (0.7) | ✗ (thin) | 1 |
| MSFT | ✗ | ✗ | ✓ (5.7) | ✗ (thin) | 1 |
| EXC  | ✗ | ✗ | ✗ (1.0) | ✓ | 1 |
| SBUX | ✗ | ✗ | ✗ (0.6) | ✗ (thin) | 0 |
| SO   | ✗ | ✗ | ✗ (0.4) | ✗ (thin) | 0 |
| FER  | ✗ | ✗ | ✗ (1.0) | ✗ (thin) | 0 |

## Verdict: AXP and CAT clear the >=3-of-4 bar

First time in 3 weeks anything has. Both miss only structure_confirmed, same pattern
we've seen before (good RR + strong close + real sample size, but daily/weekly
structure not in agreement).

**But read the fine print before treating these like ZBRA:**
- Both sit at only **57.1% win rate** historically (AXP: 14 trades, CAT: 21 trades) —
  barely above a coinflip, just with a positive-skew payoff (CAT's RR of 11.3 is huge,
  AXP's 3.1 solid). That's a materially weaker track record than ZBRA had (75%/16
  trades) when we entered it.
- "Mixed track record" label on both, not "Strong."
- CAT's bigger sample (21 trades) is some comfort that the 57% isn't noise; AXP's is
  smaller.

Net: these are the best of the week by our mechanical filter, but they're more
"acceptable, not exciting" than a high-conviction entry. If taking either, CAT is the
slightly better of the two (bigger sample, far better RR skew) — not a strong push
either way, just the more defensible one if you're testing the 3-of-4 signal again.

## Open-position alerts — worth checking charts

Three positions now flagged "trading below the stop level on a closing basis, state
hasn't flipped yet": **SAH** (-4.6%, same alert as two weeks running), **BOH**
(-16.4%, 4wks held), **NVDA** (-10.6%, only 3wks held). This is the known
pivot-confirmation-lag pattern (tag lags ~10 daily bars behind price), not a bug — but
worth an actual TradingView look, especially NVDA given the size of the move this
quickly.
