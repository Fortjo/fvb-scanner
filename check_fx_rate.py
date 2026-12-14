#!/usr/bin/env python3
"""Temp ad-hoc script (chat, 2026-12-14): get live EUR/USD fx rate to convert
the BOH sale proceeds (USD) back into account cash (EUR). Delete after use."""
import my_positions as mp

rate, live = mp._eur_usd_rate()
print(f"fx_rate (USD per EUR): {rate}  live={live}")

proceeds_usd = 0.79024341 * 59.09
proceeds_eur = proceeds_usd / rate
print(f"BOH sale: {proceeds_usd:.2f} USD -> {proceeds_eur:.2f} EUR")
