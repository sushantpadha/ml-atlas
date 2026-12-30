from math import comb, factorial, log
import random

good = [0.40, 0.20, 0.15, 0.15, 0.10]                  # index 0 is the right answer
bad = [0.30, 0.45, 0.15, 0.10]

def plurality(p, n):
    """Chance that answer 0 wins the vote. Ties are split evenly. Exact, by enumerating counts."""
    total = 0.0
    def rec(i, left, counts, weight):
        nonlocal total
        if i == len(p) - 1:
            c = counts + [left]; w = weight * p[i] ** left / factorial(left)
            top = max(c)
            if c[0] == top: total += w / c.count(top)
            return
        for k in range(left + 1): rec(i + 1, left - k, counts + [k], weight * p[i] ** k / factorial(k))
    rec(0, n, [], factorial(n))
    return total

ns = (1, 3, 5, 10, 20, 40)
table = {n: (round(plurality(good, n), 2), round(plurality(bad, n), 2)) for n in ns}
print(table)
assert table == {1: (0.40, 0.30), 3: (0.46, 0.29), 5: (0.54, 0.29), 10: (0.67, 0.27), 20: (0.82, 0.21), 40: (0.94, 0.13)}

rng = random.Random(0)
wins = 0
for _ in range(4000):
    votes = rng.choices(range(5), good, k=10); c = [votes.count(i) for i in range(5)]; top = [i for i in range(5) if c[i] == max(c)]
    wins += rng.choice(top) == 0
print("simulated at 10", wins / 4000)
assert abs(wins / 4000 - plurality(good, 10)) < 0.03
assert round(74.4 - 56.5, 1) == 17.9

xs = (1, 2, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40)
X = lambda n: 48 + 312 * log(n) / log(40)
Y = lambda v: 164 - 140 * v
curve = lambda p: "M" + "L".join(f"{X(n):.1f} {Y(plurality(p, n)):.1f}" for n in xs)
fig = {"good": curve(good), "bad": curve(bad)}
print([round(X(n), 1) for n in (1, 5, 10, 40)])
page = open("book/chapters/self-consistency.mdx").read()
assert all(p in page for p in fig.values())

# Hoeffding and union bound: exact failure stays below K exp(-n gap^2 / 2).
from math import ceil, exp
for n in (10, 40, 100):
    assert 1 - plurality(good, n) <= 4 * exp(-n * 0.2 ** 2 / 2)
assert ceil(2 * log(20) / 0.1 ** 2) == 600
assert sum(comb(600, k) * 0.55 ** k * 0.45 ** (600 - k) for k in range(301)) < 0.05
assert ceil(1 / (0.35 - 0.33) ** 2 - 1e-6) == 2500
