# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/oxrhein)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/oxrhein/verified)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/oxrhein/score)](https://make.fun/competitions/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

One sharp Bitcoin price call for tomorrow (9 December 2026): a single
direction, one verifiable target, one named catalyst, and one exact
invalidation level.

## The call

> Bitcoin closes tomorrow at $48,020 — the 38.2% retracement of the
> $59,646-to-$40,833 crash — as a daily close above Sunday's $47,314 high
> forces shorts to cover and momentum buyers chase the breakout.
> Invalidated if BTC closes below $46,429.

## How the levels were built (verified 8 Dec 2026 ~00:19 UTC)

- **Spot at check:** ~$47,427 (CoinGecko) / $47,448.53 (Finnhub, Binance
  BTC/USDT, 00:17:42 UTC) — already above Sunday's $47,314 high.
- **Target $48,020:** 38.2% retracement of the crash swing from the
  30 Nov close $59,646 to the 5 Dec low $40,832.87
  ($40,832.87 + 0.382 × $18,813.13 = $48,019.5).
- **Catalyst:** a daily close above Sunday 6 Dec's high $47,314.31 —
  a breakout that forces short-covering and pulls momentum buyers in.
- **Invalidation $46,429:** the 6 Dec close $46,428.74, the breakout
  base that must hold for the long thesis.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Writes the call (2 sentences) to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
