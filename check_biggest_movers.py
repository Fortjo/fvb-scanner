#!/usr/bin/env python3
"""Temp ad-hoc script (chat, 2026-12-15): compute %-move since entry for every
currently OPEN position (no exit_date) in my_positions.csv + small_cap_positions.csv,
using live prices, to find the biggest movers of the last few months. Delete after use."""
import pandas as pd
import yfinance as yf

def load_open(path):
    df = pd.read_csv(path)
    df = df[df["exit_date"].isna() | (df["exit_date"] == "")]
    return df

rows = []
for path in ["my_positions.csv", "small_cap_positions.csv"]:
    df = load_open(path)
    for _, r in df.iterrows():
        tk = r["ticker"]
        try:
            hist = yf.Ticker(tk).history(period="1d")
            last = float(hist["Close"].iloc[-1])
        except Exception as e:
            print(f"{tk}: price fetch failed ({e})")
            continue
        entry = float(r["entry_price"])
        pct = 100 * (last / entry - 1)
        rows.append({"ticker": tk, "entry_date": r["entry_date"], "entry": entry,
                      "last": last, "pct": pct})

out = pd.DataFrame(rows).sort_values("pct")
print(out.to_string(index=False))
