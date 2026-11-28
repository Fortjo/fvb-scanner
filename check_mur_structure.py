import sys

import backtest_33fvb as bt
import numpy as np

daily = bt.fetch_daily("MUR")
print(f"Daily bars: {len(daily)}  from {daily.index[0].date()} to {daily.index[-1].date()}")

piv_l, piv_r = 10, 10
conf_high = bt._confirmed_pivots(daily["High"].values, piv_l, piv_r, "high")
conf_low = bt._confirmed_pivots(daily["Low"].values, piv_l, piv_r, "low")
hi_idx = np.where(~np.isnan(conf_high))[0]
lo_idx = np.where(~np.isnan(conf_low))[0]

print("\nLast 5 CONFIRMED daily swing HIGHS:")
for i in hi_idx[-5:]:
    print(f"  {daily.index[i].date()}  high={conf_high[i]:.2f}")

print("\nLast 5 CONFIRMED daily swing LOWS:")
for i in lo_idx[-5:]:
    print(f"  {daily.index[i].date()}  low={conf_low[i]:.2f}")

print(f"\nTag result: {bt.daily_structure_tag(daily)}")
print(f"Most recent raw daily bar: {daily.index[-1].date()}  close={daily['Close'].iloc[-1]:.2f}")
print(f"Today's date vs last confirmable pivot: a pivot needs {piv_r} bars AFTER it to confirm,")
print(f"so the most recent ~{piv_r} trading days can never show up as a confirmed pivot yet.")
