import math
import random

cover = lambda p, n: 1 - (1 - p) ** n
print([round(cover(0.1, n), 2) for n in (1, 10, 50, 100)])
assert [round(cover(0.1, n), 2) for n in (1, 10, 50)] == [0.10, 0.65, 0.99]

def precision(p, hit, false):
    return p * hit / (p * hit + (1 - p) * false)
rows = {p: round(precision(p, 0.9, 0.05), 2) for p in (0.5, 0.1, 0.01)}
print("share of accepted answers that are right", rows)
assert rows == {0.5: 0.95, 0.1: 0.67, 0.01: 0.15}

# A judge that is fooled by one answer in a thousand. Such an answer outranks everything.
p, fool = 0.1, 0.001
def pick_right(n, fool=fool):
    clean = (1 - fool) ** n                              # no trap among the samples
    return clean * (1 - (1 - p / (1 - fool)) ** n)       # and at least one right answer
best = max(range(1, 2001), key=pick_right)
print("best number of samples", best, [round(pick_right(n), 2) for n in (1, 10, 100, 400, 1000)])
assert [round(pick_right(n), 2) for n in (1, 10, 100, 400, 1000)] == [0.10, 0.65, 0.90, 0.67, 0.37]
rng = random.Random(1); hits = 0
for _ in range(20000):
    kinds = rng.choices(("right", "trap", "wrong"), (p, fool, 1 - p - fool), k=100)
    hits += "trap" not in kinds and "right" in kinds
print("simulated at 100", hits / 20000)
assert abs(hits / 20000 - pick_right(100)) < 0.01 and best == 44
assert round(175 / 6) == 29

from math import log10
xs = [round(10 ** (i / 12)) for i in range(37)]; xs = sorted(set(xs))
X = lambda n: 48 + 312 * log10(n) / 3
Y = lambda v: 164 - 140 * v
curve = lambda f: "M" + "L".join(f"{X(n):.1f} {Y(f(n)):.1f}" for n in xs)
fig = {"cover": curve(lambda n: cover(p, n)), "pick": curve(pick_right)}
print(round(X(44), 1), round(Y(pick_right(44)), 1), round(pick_right(44), 2))
page = open("book/chapters/verifiers.mdx").read()
assert all(s in page for s in fig.values())

# Closed form of the trap model, its maximum, and the effect of halving the fooling rate.
assert all(math.isclose(pick_right(n), (1 - fool) ** n - (1 - fool - p) ** n) for n in (1, 10, 44, 400))
assert max(range(1, 2001), key=lambda n: pick_right(n, 0.0005)) > best
