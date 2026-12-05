import math


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else 0.0


def median(xs):
    xs = sorted(xs)
    n = len(xs)
    if n == 0:
        return 0.0
    m = n // 2
    return xs[m] if n % 2 else (xs[m - 1] + xs[m]) / 2


def stdev(xs):
    xs = list(xs)
    if len(xs) < 2:
        return 0.0
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def pearson(xs, ys):
    xs, ys = list(xs), list(ys)
    sx, sy = stdev(xs), stdev(ys)
    if sx == 0 or sy == 0 or len(xs) < 2:
        return 0.0
    mx, my = mean(xs), mean(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (len(xs) - 1)
    return cov / (sx * sy)


def linreg(xs, ys):
    xs, ys = list(xs), list(ys)
    mx, my = mean(xs), mean(ys)
    den = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 0.0
    return slope, my - slope * mx


def outliers(xs, k=3.0):
    """Indices whose z-score magnitude exceeds k."""
    xs = list(xs)
    m, s = mean(xs), stdev(xs)
    if s == 0:
        return []
    return [i for i, x in enumerate(xs) if abs((x - m) / s) > k]


def groupby(rows, key, value):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r[value])
    return {k: {"n": len(v), "mean": round(mean(v), 3), "median": round(median(v), 3)}
            for k, v in sorted(out.items())}


def summary(rows, cols):
    return {c: {"mean": round(mean(r[c] for r in rows), 3),
                "median": round(median(r[c] for r in rows), 3),
                "stdev": round(stdev(r[c] for r in rows), 3),
                "min": min(r[c] for r in rows), "max": max(r[c] for r in rows)} for c in cols}
