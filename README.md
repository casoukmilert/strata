<p align="center">
  <a href="https://casoukmilert.github.io/swing-trading/">
    <img src="docs/assets/banner.svg" alt="Swing Trading" width="840">
  </a>
</p>

<a href="https://casoukmilert.github.io/swing-trading/">⬆️ Open the Swing Trading website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Swing Trading</h1>

<p align="center"><em>Swing trading — breakout, pullback and momentum scanner from daily OHLCV.</em></p>

---

## What it does

- Classifies each ticker: breakout / pullback / momentum / none
- Reads a simple daily OHLCV CSV — a sample is bundled
- RSI(14) + SMA20, markdown watchlist output

## Quick start

```bash
git clone https://github.com/casoukmilert/swing-trading
cd swing-trading
python -m swing_trading scan
```

Sample output:

```text
→ | NVDA | 134.13 | 50.1 | pullback |
```

## Commands

| Command | What it does |
|---|---|
| `scan [--csv file]` | scan a daily OHLCV csv for swing setups |

## FAQ

**What is swing trading?** — Holding stocks for days to weeks to catch short-term price swings.

**What is a breakout?** — Price closing above a prior resistance level (here the 20-day high).

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{swing-trading,
  title = {Swing Trading},
  author = {casoukmilert},
  year = {2026},
  url = {https://github.com/casoukmilert/swing-trading}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/casoukmilert/swing-trading

## Markets & indices

Works on any daily OHLCV series: Nasdaq, NYSE, S&P 500, Dow Jones Industrial Average, Russell 2000, or indices such as the Hang Seng Index and Nikkei 225.

<!-- Last updated: 2026-12-18 -->
