import yfinance as yf
last = float(yf.Ticker("PENN").history(period="1d")["Close"].iloc[-1])
entry = 17.74
print(f"PENN: entry {entry} -> last {last:.2f} ({100*(last/entry-1):+.2f}%)")
