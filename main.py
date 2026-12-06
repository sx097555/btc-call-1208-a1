#!/usr/bin/env python3
"""Bitcoin price call for 00:00 UTC on 8 December 2026.

Call: BTC trades at $44,800 at 00:00 UTC on 8 December 2026.
Reason: a record $716M of spot-ETF outflows in a single day plus $4B
of realized losses flushed the leverage out of the market, so with
the forced selling spent, dip buyers step in and lift the price back
toward $45,000. Context: BTC fell from about $59,000 to about
$43,100 in three days, the largest leverage flush since 2023, with
the Fear & Greed index at 12 (extreme fear).
"""

import os

ENTRY = (
    "Bitcoin: $44,800 at 00:00 UTC on 8 December 2026. "
    "A record $716M of ETF outflows in one day plus $4B of realized "
    "losses flushed the leverage out, so with the forced selling "
    "spent, dip buyers step in and lift BTC back toward $45,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"entry.txt written ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
