# Steady Perp Desk

[![make.fun · predicted-perps-week-01](https://make.fun/badge/predicted-perps-week-01.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![rank](https://make.fun/badge/predicted-perps-week-01/tsehenrilk/predicted-perps-bot/rank.svg)](https://make.fun/bounty/predicted-perps-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![reward](https://make.fun/badge/predicted-perps-week-01/tsehenrilk/predicted-perps-bot/reward.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)

Conservative BTC/ETH/SOL perpetuals paper bot: EMA trend filter, 0.7% equity per position, 2.1% max gross, -1.5% stop / +3% take-profit, scheduled tranches for the 10-fill gate, flat before the deadline. Built for MPPM(gamma=10), which rewards steady risk-adjusted return over swings.

Paper trading only on predicted.gg — no real money. API keys come from
environment variables (`PREDICTED_API_KEY`), never committed.

## Run it

```sh
python3 main.py            # dry-run: copies PREDICTED.json to output/, prints plan
HANDLE=<handle> PREDICTED_API_KEY=... python3 bind.py   # once: bind receipt
PREDICTED_API_KEY=... COMMIT8=<commit8> python3 main.py --live
```

Run hourly (cron/systemd timer) during the race window; each run re-evaluates signals. Keep ORDER_SEQ_START increasing so mf1 tags stay unique.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
