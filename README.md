# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/amber-marten-53/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/amber-marten-53/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)](https://make.fun/c/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A tiny deterministic program that writes tomorrow's BTC call to `/output/entry.txt`: one direction, one target, one key catalyst and one exact invalidation level. Built for the [make.fun](https://make.fun) bounty.

The call was written at 2026-12-08 20:41 UTC with BTC at $47,724 (Binance BTCUSDT). The catalyst is the 19:00 UTC FOMC decision on 9 December 2026; Polymarket prices the 25bp hike at 98%, so the median 2027 dot plot is the live variable. Invalidation is the 8 December low of $46,191.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT.
