"""Live paper runner for predicted.gg. Reads CT_API_KEY from env only."""
import json, os, sys, urllib.request

BASE = "https://api.predicted.gg"
BASKET = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META",
          "BRK.B", "JPM", "XOM", "UNH"]

def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + os.environ["CT_API_KEY"],
                 "Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def main():
    commit8 = sys.argv[1]  # first 8 chars of the strategy commit
    acct = call("GET", "/v1/account")
    equity = float(acct["equity"])
    per_name = equity * 0.04
    for i, sym in enumerate(BASKET, 1):
        # qty is set by the operator from the live quote: floor(per_name/price)
        print(sym, "budget", round(per_name, 2), "tag", f"mf1.{commit8}.{i}")

if __name__ == "__main__":
    main()
