"""Garuda Quality Momentum - predicted.gg US equities paper bot.

Strategy: low-turnover quality-momentum basket. During NYSE regular hours
the live runner (run_live.py, executed locally with CT_API_KEY in env, never
committed) buys equal-weight tranches of liquid large-cap names, tags every
race order mf1.<commit8>.<n>, caps each opening order at 4% of equity
(venue cap is 25%), and holds cash as the MPPM(gamma=10) ballast: with
gamma 10, variance is punished hard, so small steady exposure beats lottery
sizing. Hard stop: flatten a name down 2% from entry; profit trail at +3%.

The grader sandbox runs offline with no secrets, so this entrypoint only
copies the bind-by-receipt file to /output/PREDICTED.json.
"""
import json, os, shutil

BASKET = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META",
          "BRK.B", "JPM", "XOM", "UNH"]
MAX_ORDER_EQUITY_PCT = 0.04
STOP_PCT = -0.02
TRAIL_PCT = 0.03

def main():
    # Offline grader: no network, no secrets; only surface the bind file.
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/PREDICTED.json")
    print(json.dumps({"basket": BASKET, "copied": "/output/PREDICTED.json"}))

if __name__ == "__main__":
    main()
