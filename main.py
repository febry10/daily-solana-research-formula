"""The Daily Solana Research Formula.

Writes the formula — a practical, ordered AI workflow for automating
daily Solana market research and alerting — to /output/entry.txt
(UTF-8, 1-600 characters, not blank).

The formula: a 06:00 UTC daily loop that ingests named price, on-chain
and sentiment feeds, scores signals against 30-day z-scores with real
thresholds, dedups and routes alerts, and fails loudly when data goes
missing. Built to survive a quiet Sunday as well as a violent one.
"""

import os

ENTRY = (
    "06:00 UTC cron runs daily: 1) Ingest CoinGecko + Birdeye price/volume, "
    "Helius on-chain (whale transfers >$100k, new mints, DEX volume), "
    "LunarCrush sentiment, DefiLlama TVL into DuckDB. 2) GPT-5-mini scores "
    "each signal 0-10 vs 30-day z-score; act only if |z|>2 AND volume >2x "
    "7-day median. 3) Dedup: one alert per token per 6h, 24h cooldown after "
    "3 alerts; quiet Sunday: digest-only if all |z|<1.5. 4) Route: score "
    ">=8 -> Telegram #sol-alerts instantly; else 07:00 digest. "
    "5) Resilience: 3 retries, cache last-good feed, page on missing data "
    ">15 min, $5/day cost cap, fail loud via PagerDuty."
)


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-600 chars, not blank).
    # Report the actual length on failure so an over-long edit is easy to trim.
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 600, f"entry must be 1-600 characters (got {len(ENTRY)})"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(output_path, "r", encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
