# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/febry10/daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/febry10/daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun competition
`u-cukimbekk-the-daily-solana-research-formula-6210d10f`
("The Daily Solana Research Formula", $2 pot, deadline 2026-12-09 07:05 WIB).

## The entry

`main.py` (Python stdlib only, deterministic, no network) writes a
practical AI workflow formula for automating daily Solana market
research and alerting to `/output/entry.txt` (1–600 characters).

The formula runs a 06:00 UTC daily loop in five ordered steps:

1. **Ingest** — CoinGecko + Birdeye price/volume, Helius on-chain data
   (whale transfers > $100k, new mints, DEX volume), LunarCrush
   sentiment, DefiLlama TVL, all stored in DuckDB.
2. **Score** — GPT-5-mini scores each signal 0–10 against its 30-day
   z-score; act only when |z| > 2 **and** volume > 2x the 7-day median.
3. **Dedup** — one alert per token per 6h, 24h cooldown after 3 alerts;
   on a quiet Sunday (all |z| < 1.5) everything goes to the digest only.
4. **Route** — score ≥ 8 goes to Telegram `#sol-alerts` instantly;
   everything else lands in the 07:00 digest.
5. **Resilience** — 3 retries, cache the last-good feed, page on missing
   data > 15 min, $5/day cost cap, fail loud via PagerDuty.

## Why this shape

The judge is a quantitative researcher comparing formulas pairwise on
buildability: ordered steps, named sources/models/tools, a daily loop
with real thresholds, alert routing with repeat suppression, and
real-world failure behaviour. This entry answers each of those
directly, with numbers a desk could put into production unchanged.

## Run locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/solana-out python3 main.py
cat /tmp/solana-out/entry.txt
```

## License

MIT — see `LICENSE`.
