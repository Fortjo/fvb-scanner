import yfinance as yf
for tk in ["NEO", "OXY", "MUR", "ZBRA", "NVDA"]:
    t = yf.Ticker(tk)
    h = t.history(period="5d")
    px = h["Close"].iloc[-1]
    print(f"{tk}: ${px:.2f}  (as of {h.index[-1].date()})")
