#!/usr/bin/env python3
"""
Historical base-rate test (chat, 2026-11-28).

Forty's question after the broad-universe scan came back with 0 hits: "isn't
it weird that from thousands of tickers we get 0 options? Maybe what we want
is impossible." This answers it empirically instead of arguing about it:
across the full set of REAL historical FVB entries in our known-good,
already-validated 170-ticker universe (the same universe backtest_33fvb.py's
regression baseline uses, 1,851+ trades), how many trades would have
satisfied ALL SIX required traits simultaneously AT THE MOMENT OF ENTRY?

  1. Fresh signal         -- true by construction (every row here IS an entry)
  2. STRONG entry close   -- close_position >= 0.4 at the entry bar
  3. Daily+Weekly BOTH BULLISH structure, as-of the entry date (no lookahead)
  4. Fundamentals PASS    -- CURRENT snapshot used as a proxy (we don't have
     point-in-time historical financials); flagged as an approximation, same
     caveat for every trade on a given ticker
  5. Risk/reward >= 1.5, computed AT ENTRY (TP target vs stop distance from
     the entry price itself -- not today's price)
  6. NOT thin-sample      -- straddle_sample_size as-of the entry date >= 75

This tells us whether "0 hits this week" is a weird fluke or the expected
outcome of ANDing several independently-rare traits together.
"""
import sys
import numpy as np
import pandas as pd
import backtest_33fvb as bt
import fundamentals_check as fc

RR_MIN = 1.5
THIN_MIN = 75


def main():
    rows = []
    fund_cache = {}
    universe = bt.UNIVERSE
    print(f"Universe: {len(universe)} tickers", file=sys.stderr)

    for n, tk in enumerate(universe, 1):
        try:
            raw = bt.fetch(tk)
        except Exception as e:
            print(f"{tk}: fetch error ({e})", file=sys.stderr)
            continue
        if raw is None:
            continue
        df = bt.prep(raw)
        if len(df) < bt.NBAR_LEN + 20:
            continue
        trades = bt.run(df, band="High", exit_mode="NBarHigh")
        if not trades:
            continue

        daily = bt.fetch_daily(tk)
        m_monthly = raw.resample("ME").agg(
            {"Open": "first", "High": "max", "Low": "min", "Close": "last"}
        ).dropna()

        if tk not in fund_cache:
            try:
                fund_cache[tk] = fc.fundamentals_tag(tk)
            except Exception as e:
                fund_cache[tk] = {"rating": "N/A", "reason": str(e)}
        fund_pass = fund_cache[tk]["rating"] == "PASS"

        hgh, lw, cl = df["High"].values, df["Low"].values, df["Close"].values
        prev_hh, lowerB = df["prev_hh"].values, df["lowerB"].values
        idx = df.index

        for t in trades:
            entry_date = t["entry_date"]
            entry_px = t["entry_px"]
            try:
                entry_i = idx.get_loc(entry_date)
            except KeyError:
                continue

            bar_range = hgh[entry_i] - lw[entry_i]
            close_position = (cl[entry_i] - lw[entry_i]) / bar_range if bar_range > 0 else np.nan
            strong_close = (not np.isnan(close_position)) and close_position >= bt.CLOSE_POSITION_MIN_THRESHOLD

            tp, stop = prev_hh[entry_i], lowerB[entry_i]
            pct_to_tp = 100 * (tp / entry_px - 1) if not np.isnan(tp) else np.nan
            pct_to_risk = 100 * (1 - stop / entry_px) if not np.isnan(stop) else np.nan
            rr = (pct_to_tp / pct_to_risk
                  if pd.notna(pct_to_tp) and pd.notna(pct_to_risk) and pct_to_risk > 0
                  else np.nan)
            good_rr = pd.notna(rr) and rr >= RR_MIN

            daily_asof = daily[daily.index <= entry_date] if daily is not None else None
            daily_structure = bt.daily_structure_tag(daily_asof) if daily_asof is not None else "NO_DATA"
            weekly_structure = bt.weekly_structure_tag(df, asof_i=entry_i)
            structure_confirmed = daily_structure == "BULLISH" and weekly_structure == "BULLISH"

            m_asof = m_monthly[m_monthly.index <= entry_date]
            straddle_n = bt.straddle_sample_size(m_asof, bt.FVB_LEN)
            not_thin = straddle_n >= THIN_MIN

            checks = {
                "strong_close": strong_close,
                "structure_confirmed": structure_confirmed,
                "fundamentals_pass": fund_pass,
                "good_rr": good_rr,
                "not_thin": not_thin,
            }
            rows.append({"ticker": tk, "entry_date": str(entry_date.date()),
                         "ret": t["ret"], **checks, "all": all(checks.values())})

        if n % 25 == 0:
            print(f"  ...{n}/{len(universe)} tickers processed, {len(rows)} trades so far",
                  file=sys.stderr)

    out = pd.DataFrame(rows)
    print(f"\n{'='*70}\nTotal historical trades examined: {len(out)}\n{'='*70}")
    if out.empty:
        print("No trades -- something went wrong.")
        return

    for col in ["strong_close", "structure_confirmed", "fundamentals_pass", "good_rr", "not_thin"]:
        rate = 100 * out[col].mean()
        print(f"  {col:22s}: {out[col].sum():5d}/{len(out)} pass  ({rate:5.1f}%)")

    n_all = int(out["all"].sum())
    print(f"\nALL FIVE traits at once (fresh-at-entry is trade #1 by construction): "
          f"{n_all}/{len(out)} ({100*n_all/len(out):.2f}%)")

    if n_all > 0:
        hits = out[out["all"]]
        print(f"\nWin rate on these {n_all} 'all traits aligned' entries: "
              f"{100*(hits['ret']>0).mean():.1f}%  mean return {100*hits['ret'].mean():+.2f}%")
        print(hits[["ticker", "entry_date", "ret"]].to_string(index=False))

    # expected count under independence, for comparison to the observed count
    rates = [out[c].mean() for c in
             ["strong_close", "structure_confirmed", "fundamentals_pass", "good_rr", "not_thin"]]
    expected_indep = len(out) * np.prod(rates)
    print(f"\n(If these 5 traits were independent, expected count of 'all pass' "
          f"across {len(out)} trades would be ~{expected_indep:.2f} -- compare to the "
          f"actual {n_all}.)")

    # near misses: trades missing exactly one trait
    trait_cols = ["strong_close", "structure_confirmed", "fundamentals_pass", "good_rr", "not_thin"]
    out["n_missed"] = (~out[trait_cols]).sum(axis=1)
    near = out[out["n_missed"] == 1]
    print(f"\nTrades missing exactly ONE trait: {len(near)}/{len(out)} "
          f"({100*len(near)/len(out):.1f}%)")

    out.to_csv("historical_all_traits_rate.csv", index=False)
    print("\nSaved per-trade detail to historical_all_traits_rate.csv")

    # --- Does each trait actually predict a better outcome on its own? ---
    print(f"\n{'='*70}\nDOES EACH TRAIT ACTUALLY PREDICT A BETTER OUTCOME?\n{'='*70}")
    baseline_wr = 100 * (out["ret"] > 0).mean()
    baseline_exp = 100 * out["ret"].mean()
    print(f"Baseline (all {len(out)} trades, no filter): "
          f"{baseline_wr:.1f}% win, {baseline_exp:+.2f}% expectancy\n")
    for col in trait_cols:
        yes, no = out[out[col]], out[~out[col]]
        wr_y = 100 * (yes["ret"] > 0).mean() if len(yes) else float("nan")
        exp_y = 100 * yes["ret"].mean() if len(yes) else float("nan")
        wr_n = 100 * (no["ret"] > 0).mean() if len(no) else float("nan")
        exp_n = 100 * no["ret"].mean() if len(no) else float("nan")
        print(f"  {col:22s} PASS (n={len(yes):4d}): {wr_y:5.1f}% win, {exp_y:+6.2f}% exp   |  "
              f"FAIL (n={len(no):4d}): {wr_n:5.1f}% win, {exp_n:+6.2f}% exp")

    # --- Relaxed rule: "at least N of 5" instead of "all 5" ---
    print(f"\n{'='*70}\n\"AT LEAST N OF 5\" -- HIT RATE vs EDGE TRADE-OFF\n{'='*70}")
    out["n_pass"] = out[trait_cols].sum(axis=1)
    for N in [5, 4, 3, 2, 1, 0]:
        sub = out[out["n_pass"] >= N]
        if len(sub) == 0:
            print(f"  >= {N} traits: 0 trades")
            continue
        wr = 100 * (sub["ret"] > 0).mean()
        exp = 100 * sub["ret"].mean()
        print(f"  >= {N} traits: {len(sub):4d}/{len(out)} trades ({100*len(sub)/len(out):5.1f}%)  "
              f"-- {wr:5.1f}% win, {exp:+6.2f}% expectancy")


if __name__ == "__main__":
    main()
