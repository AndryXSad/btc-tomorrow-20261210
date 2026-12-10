"""BTC Tomorrow: The Sharpest One-Line Call.

Design: emit one single sentence (<=160 chars) with an exact BTC/USD
close for tomorrow (11 Dec 2026) plus one specific macro catalyst.

Thesis, built from the tape on 10 Dec 2026:
- BTC trades ~$50,000 after reclaiming $50k on a +5.7% day.
- The Fed hiked 25bp on 9 Dec; BTC spiked to a $51,100 high, then
  faded as the hawkish dots signalled two more hikes in 2027.
- The on-chain realized price sits at $51,570: the average cost basis
  of every coin, the wall bulls must reclaim to turn the bounce into
  a reversal. It is a real, named, checkable level.
- Thursday 11 Dec brings the US CPI print, the next scheduled macro
  event. A cooler-than-expected print is the one catalyst that
  reprices rate expectations and pulls spot ETF flows back in.
- Direction is unambiguous (up, to the realized price), the number is
  exact, and the sentence carries conviction with no hedge.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $51,570 as Thursday's cooler-than-expected "
    "CPI print drives spot ETF inflows back to the on-chain realized price."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars"
    assert text.count(".") == 1, "must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
