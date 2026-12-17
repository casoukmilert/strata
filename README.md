<p align="center">
  <a href="https://casoukmilert.github.io/swing-trading/">
    <img src="docs/assets/banner.svg" alt="Swing Trading" width="840">
  </a>
</p>

<a href="https://casoukmilert.github.io/swing-trading/">⬆️ Open the Swing Trading website</a>

# Swing Trading — Breakout & Pullback Scanner

> A **swing trading** scanner in plain Python: finds breakouts, pullback-to-20MA setups and momentum names from daily OHLCV data, with RSI(14) since a self-contained classifier.

## What it does
- Detects three swing-trading setups per ticker: `breakout` (close above prior 20-day high), `pullback` (within 2% of SMA20, RSI > 50) and `momentum` (RSI ≥ 55).
- Reads a simple daily OHLCV CSV — a small sample file is bundled.
- Outputs a markdown table you can paste into a watchlist.

## Quick start
```bash
python -m swing_trading scan
python -m swing_trading scan --csv my_ohlcv.csv
```

## FAQ
**What is swing trading?** — Holding stocks for days to weeks to catch short-term price swings.
**What is a breakout?** — Price closing above a prior resistance (here the 20-day high).
**Is this investment advice?** — No.

## Disclaimer
Educational and informational use only. Not investment advice.
