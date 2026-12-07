#!/usr/bin/env python3
"""Temp ad-hoc script (chat, 2026-12-07): get live EUR/USD fx rate to convert
the SO sale proceeds (USD) back into account cash (EUR). Delete after use."""
import my_positions as mp

rate, live = mp._eur_usd_rate()
print(f"fx_rate (USD per EUR): {rate}  live={live}")

proceeds_usd = 0.68956159 * 94.73
proceeds_eur = proceeds_usd / rate
print(f"SO sale: {proceeds_usd:.2f} USD -> {proceeds_eur:.2f} EUR")
