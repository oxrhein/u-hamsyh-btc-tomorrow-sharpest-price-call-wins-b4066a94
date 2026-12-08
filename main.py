"""BTC Tomorrow price call for make.fun.

Writes a single sharp price call (1-2 sentences, <=400 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Call logic (verified 8 Dec 2026 ~00:19 UTC, spot ~$47,427 CoinGecko /
$47,448.53 Finnhub):
- Crash swing: 30 Nov close $59,646 -> 5 Dec low $40,832.87.
- 38.2% retracement of that swing = $40,832.87 + 0.382 * $18,813.13
  = $48,019.5, rounded to $48,020.
- Sunday 6 Dec high $47,314.31 already broken intraday by spot; a daily
  close above it forces shorts to cover and pulls momentum buyers in.
  (Finnhub daily candles: 5 Dec low $40,832.87, 6 Dec high $47,314.31 and
  close $46,428.74, 7 Dec high $48,766.96 and close $47,185.30.)
- Invalidation: a daily close below $46,429 (6 Dec close $46,428.74),
  the breakout base that must hold for the long thesis.
"""

import os

CALL = (
    "Bitcoin closes tomorrow at $48,020 \u2014 the 38.2% retracement of the "
    "$59,646-to-$40,833 crash \u2014 as a daily close above Sunday's $47,314 high "
    "forces shorts to cover and momentum buyers chase the breakout. "
    "Invalidated if BTC closes below $46,429."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
