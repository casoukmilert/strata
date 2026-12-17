"""Simple swing-trading setup detector."""
def sma(vals, n):
    return sum(vals[-n:]) / min(n, len(vals)) if vals else 0.0

def rsi(closes, n=14):
    if len(closes) < n + 1:
        return 50.0
    gains = losses = 0.0
    for i in range(-n, 0):
        d = closes[i] - closes[i-1]
        gains += max(d, 0.0); losses += max(-d, 0.0)
    if losses == 0:
        return 100.0
    rs = (gains / n) / (losses / n)
    return 100.0 - 100.0 / (1.0 + rs)

def detect(closes, highs):
    last = closes[-1]
    prior_high = max(highs[-21:-1]) if len(highs) >= 21 else max(highs[:-1] or [last])
    s20 = sma(closes, 20)
    r = rsi(closes)
    if last > prior_high:
        return "breakout"
    if s20 and abs(last - s20) / s20 < 0.02 and r > 50:
        return "pullback"
    if r >= 55:
        return "momentum"
    return "none"
