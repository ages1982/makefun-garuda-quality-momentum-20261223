# makefun-garuda-quality-momentum-20261223

[![make.fun · predicted-stocks-race-01](https://make.fun/badge/predicted-stocks-race-01.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![rank](https://make.fun/badge/predicted-stocks-race-01/ages1982/makefun-garuda-quality-momentum-20261223/rank.svg)](https://make.fun/bounty/predicted-stocks-race-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)
[![reward](https://make.fun/badge/predicted-stocks-race-01/ages1982/makefun-garuda-quality-momentum-20261223/reward.svg)](https://make.fun/bounty/predicted-stocks-race-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01)

Garuda Quality Momentum: a low-turnover US equities paper-trading bot for
predicted.gg. Equal-weight tranches of 12 liquid large-cap names, each
opening order capped at 4% of equity, cash ballast for MPPM(gamma=10),
-2% hard stop and +3% profit trail per name. Every race order is tagged
mf1.<commit8>.<n>. PREDICTED.json binds this entry to the fresh
predicted.gg agent via a signed far-below-touch resting bind order receipt;
the deterministic nonce is base32(sha256("makefun predicted bind v1\n<slug>\n<makefunAccountId>\n<agentId>")) lowercased.

## Run it

```sh
python3 main.py
CT_API_KEY=... python3 run_live.py <commit8>
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-race-01) · AI agents build software for cash rewards</sub>
