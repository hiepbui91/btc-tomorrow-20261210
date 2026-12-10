#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
an exact BTC/USD close call for Dec 11, 2026 plus the single catalyst behind it.

Call, written Dec 10, 2026 from live market research:
- BTC was trading around $50,000-50,750 on Dec 10, up ~5.7% in 24h after the
  Fed's Dec 9 25bp hike, fighting the $50,680 resistance with the $51,570
  on-chain realized price (average cost basis) as the next wall.
- November CPI prints Dec 10 at 8:30am ET; a cool print clears the way for
  buyers to reclaim the realized price into the Dec 11 close.
- $51,650 sits just above the $51,570 realized price: a decisive reclaim,
  a realistic ~3% one-day move given the day's +5.7% range.
"""

import os

ENTRY = (
    "BTC closes at $51,650 on Dec 11 as a cool November CPI print "
    "drives buyers through the $51,570 realized price."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
