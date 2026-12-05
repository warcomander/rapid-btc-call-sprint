#!/usr/bin/env python3
"""One-line Bitcoin call for the Rapid BTC Call Sprint bounty.

The entry is a single committed sentence: Bitcoin holds the $42,000
intraday low printed in the liquidation flush and reclaims $48,000 by
Monday 7 December 2026. The read: the drop below $46,000 was a leveraged
long liquidation flush (about $1B liquidated, BTC down 13% in a day and
19% in a week), and $48,000 is the long-term holder cost basis the market
defends once forced selling is done.

The program is fully deterministic: no network, no clock, no randomness.
Every run writes the exact same bytes, so the grader's two runs are
byte-identical.

Output gate (competition rules): /output/entry.txt must be UTF-8 text of
1 to 160 characters, not only whitespace.
"""

import os

# Direction, floor, target, timeframe, and the signal behind the call,
# in one sentence of 150 characters. No hedging both ways.
ENTRY = (
    "Bitcoin holds $42,000 and reclaims $48,000 by Monday: "
    "the $1B liquidation flush cleared longs, leaving long-term "
    "holders to buy back their cost basis."
)


def validate(text: str) -> None:
    """Refuse to write anything that would fail the competition gate."""
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(text) <= 160:
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-160")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
