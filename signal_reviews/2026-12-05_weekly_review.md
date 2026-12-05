# Weekly scan review — 2026-12-05

Source: weekly scan email, 160 tickers checked, 13 fresh buy signals.
Account at time of review: equity €1404.42, cash €387.41, 21/25 slots used, per-slot €56.18.

## Method (same as the 2026-11-28/29 deep-dive)

Score each fresh signal against the 4 validated traits (fundamentals is informational
only, not a gate — see test_historical_all_traits_rate.py results from 11/28):
1. strong_close  — entry_strength == STRONG (close_position >= 0.4)
2. structure_confirmed — Daily AND Weekly both BULLISH
3. good_rr — risk/reward >= 1.5
4. not_thin — NOT flagged "THIN BAND SAMPLE"

Validated full-universe backtest: >=3-of-4 gives ~77.6% win / +21.3% expectancy at a
~16.9% hit rate. <3-of-4 is below our bar — informational, not an entry signal.

## Scoring table

| Ticker | strong_close | structure_confirmed | good_rr | not_thin | n/4 | Notes |
|---|---|---|---|---|---|---|
| AMZN | ✓ (0.42) | ✗ (MIXED/MIXED) | ✗ (0.6) | ✓ | 2 | Best track record of the batch (87.5% win/8 trades), but RR weak |
| AXP  | ✓ (0.53) | ✗ (BEARISH/MIXED) | ✓ (2.1) | ✓ | 2 | Fundamentals MIXED (declining rev) |
| CAT  | ✓ (0.58) | ✗ (BEARISH/MIXED) | ✓ (4.6) | ✓ | 2 | Big sample (21 trades) but only 57% win baseline |
| PCAR | ✗ (0.29) | ✗ (MIXED/MIXED) | ✓ (1.6) | ✓ | 2 | ⚠ Already whipsawed: a DIFFERENT PCAR entry (10/05→11/04) just stopped out -6.7% while THIS entry (09/28) was still open — same ticker, back-to-back signals |
| VRTX | ✓ (0.46) | ✓ (BULLISH/BULLISH) | ✗ (0.2) | ✗ (thin) | 2 | Only one with structure confirmed, but RR is the worst in the whole batch (0.2) |
| DDOG | ✗ (0.05) | ✗ (BEARISH/BULLISH) | ✓ (2.0) | ✗ (thin) | 1 | Only 2 historical trades — not reliable |
| BAC  | ✗ (0.04) | ✗ (BEARISH/MIXED) | ✓ (4.4) | ✓ | 1 | Already -2.7% open, very weak close |
| MSFT | ✗ (0.08) | ✗ (BULLISH/BEARISH) | ✓ (3.5) | ✗ (thin) | 1 | Already -4.3% open day 0, very weak close |
| BKR  | ✗ (0.19) | ✗ (BEARISH/BEARISH) | ✓ (2.7) | ✓ | 1 | Weak 45.5% win baseline too |
| SBUX | ✗ (0.15) | ✗ (MIXED/MIXED) | ✗ (0.1) | ✗ (thin) | 0 | |
| FER  | ✗ (0.26) | ✗ (BEARISH/BEARISH) | ✗ (0.9) | ✗ (thin) | 0 | |
| NEE  | ✗ (0.14) | ✗ (MIXED/BEARISH) | ✗ (0.6) | ✓ | 0 | |
| EXC  | ✗ (0.24) | ✗ (BULLISH/BEARISH) | ✗ (0.4) | ✓ | 0 | |

## Verdict

**Nobody clears the >=3-of-4 bar this week.** Best is 2/4, five-way tie (AMZN, AXP,
CAT, PCAR, VRTX). This is the same "filter working as designed, most weeks won't
produce a real hit" pattern we proved out on 11/28 — not a bug, not a reason to lower
the bar again.

If forced to rank the 2/4s on quality of what they DO have:
- **AMZN** — strongest historical record (87.5%/8 trades), fails only on RR/structure.
- **CAT** — huge sample (21 trades) but mediocre win rate, so the sample size doesn't
  buy much confidence.
- **AXP** — same shape as CAT, smaller sample, fundamentals weaker.
- **PCAR** — skip; actively whipsawing right now, bad look even with RR/sample passing.
- **VRTX** — tempting because it's the only one with real structure confirmation, but
  RR of 0.2 is a genuine red flag (tiny reward for the risk) and fundamentals are weak.
  Structure alone isn't enough when R:R is this bad.

**Recommendation: no new entries from this batch.** None of them show the kind of
multi-trait convergence that ZBRA had two weeks ago. Worth re-checking AMZN next week
if its RR/structure improves.

## Side note — existing position alert
SAH (open since 25.09, FVB+SMZ): email flags it's trading below the stop level on a
closing basis but state hasn't flipped to RED yet — worth a chart check, independent
of this week's new-signal review.
