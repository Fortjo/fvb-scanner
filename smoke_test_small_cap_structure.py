import send_small_cap_email as ssce
import market_regime

regime_info = market_regime.get_market_regime()
body, fresh, total_checked, acct, regime_info = ssce.build_email_body(regime_info=regime_info)
print(body)
print("\n\n--- weekly_structure present on all fresh rows:",
      "weekly_structure" in fresh.columns, "structure_confirmed" in fresh.columns)
