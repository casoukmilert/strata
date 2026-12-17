import argparse, csv
from collections import defaultdict
from pathlib import Path
from .core import detect, rsi

DATA = Path(__file__).resolve().parent.parent / "data" / "ohlcv.csv"

def main(argv=None):
    p = argparse.ArgumentParser(prog="swing-trading")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("scan", help="scan the bundled daily OHLCV csv")
    s.add_argument("--csv", type=str, default=None)
    a = p.parse_args(argv)
    if a.cmd != "scan":
        p.print_help(); return 0
    path = Path(a.csv) if a.csv else DATA
    rows = defaultdict(list)
    with path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            rows[row["ticker"]].append(row)
    print("| Ticker | Close | RSI14 | Setup |")
    print("|---|---|---|---|")
    for t, rs in rows.items():
        closes = [float(x["close"]) for x in rs]
        highs = [float(x["high"]) for x in rs]
        print("| %s | %.2f | %.1f | %s |" % (t, closes[-1], rsi(closes), detect(closes, highs)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
