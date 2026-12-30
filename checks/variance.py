"""Numbers and derivations in book/chapters/variance.mdx."""

from fractions import Fraction as F
from itertools import permutations, product
from math import comb, exp, isclose, log, prod

import numpy as np


def moments(dist):
    m = sum(p * v for p, v in dist)
    return m, sum(p * (v - m) ** 2 for p, v in dist)


assert moments([(F(1, 2), -1), (F(1, 2), 1)]) == (0, 1)
assert moments([(F(2, 100), -5), (F(96, 100), 0), (F(2, 100), 5)]) == (0, 1)
assert moments([(F(1, 6), k) for k in range(1, 7)]) == (F(7, 2), F(35, 12))
assert round((35 / 12) ** 0.5, 2) == 1.71
assert [round((35 / 12 / n) ** 0.5, 3) for n in (10, 100)] == [0.54, 0.171]
assert sum(F(v**3, 3) for v in (-1, 0, 1)) == 0  # X and X^2 are uncorrelated

pop = [1, 3, 5, 11]
for samples, var in ((product(pop, repeat=2), F(7)), (permutations(pop, 2), F(14, 3))):
    means = [F(a + b, 2) for a, b in samples]
    assert moments([(F(1, len(means)), v) for v in means]) == (5, var)
assert moments([(F(1, 4), v) for v in pop]) == (5, 14)

# Equicorrelated table and effective sizes.
rows = {0: (1, .5, .25, .0625, .0039), .1: (1, .55, .325, .1563, .1035),
        .5: (1, .75, .625, .5313, .502), 1: (1, 1, 1, 1, 1)}
for rho, expected in rows.items():
    for B, v in zip((1, 2, 4, 16, 256), expected):
        assert abs(rho + (1 - rho) / B - v) < 6e-4
assert round(32768 / (1 + 32767 * 0.001)) == 970
assert round(32768 / (1 + 32767 * 0.01), 1) == 99.7

# Chebyshev example: P(|S - 30| >= 10) for S ~ Bin(100, 0.3).
tail = sum(comb(100, k) * 0.3**k * 0.7 ** (100 - k) for k in range(101) if abs(k - 30) >= 10)
assert round(tail, 3) == 0.037 and isclose(0.3 * 0.7 / (100 * 0.1**2), 0.21)
assert round((0.8 * 0.2 / 1000) ** 0.5, 4) == 0.0126

# Passages.
per = 0.25 * (0.3 + 0.7 / 10)
assert isclose(per, 0.0925) and round((per / 100) ** 0.5, 4) == 0.0304
assert round((0.25 / 1000) ** 0.5, 4) == 0.0158


def soft(row):
    total = sum(map(exp, row))
    return [exp(v) / total for v in row]


def enumerate_batch(B, hard):
    for b in product((0, 1), repeat=B):
        pr = prod(0.75 if t == 0 else 0.25 for t in b)
        losses = []
        for i in range(B):
            s = soft([log(3) if b[i] == c else 0 for c in b])
            t = ([float(j == i) for j in range(B)] if hard
                 else soft([log(9) if b[i] == c else 0 for c in b]))
            losses.append(-sum(x * log(y) for x, y in zip(t, s)))
        yield pr, b, losses


def stats(B, hard=False):
    out = list(enumerate_batch(B, hard))
    m = sum(pr * l[0] for pr, _, l in out)
    v = sum(pr * (l[0] - m) ** 2 for pr, _, l in out)
    c = sum(pr * (l[0] - m) * (l[1] - m) for pr, _, l in out)
    vm = sum(pr * (sum(l) / B - m) ** 2 for pr, _, l in out)
    assert isclose(vm, v / B + (B - 1) / B * c)
    return m, v, c / v, vm


table = {2: (0.020480, 1.000, 0.020480, 0.010240, 2.00),
         3: (0.021155, 0.665, 0.016424, 0.007052, 2.33),
         4: (0.020007, 0.556, 0.013340, 0.005002, 2.67),
         8: (0.016815, 0.404, 0.008053, 0.002102, 3.83)}
for B, expected in table.items():
    _, v, rho, vm = stats(B)
    got = (round(v, 6), round(rho, 3), round(vm, 6), round(v / B, 6), round(vm / (v / B), 2))
    assert got == expected, (B, got)
assert [round(stats(B, True)[3] / (stats(B, True)[1] / B), 2) for B in table] == [2.00, 2.09, 2.14, 2.22]
assert round(stats(2, True)[3], 6) == 0.038532
assert round(stats(2, True)[1] / 2, 6) == 0.019266
assert round(stats(2)[0], 6) == 0.582296

# Total variance at B = 2.
m = stats(2)[0]
within = between = 0
for concept, pc, mean_c in ((0, 0.75, 0.619246), (1, 0.25, 0.471444)):
    dist = [(pr / pc, l[0]) for pr, b, l in enumerate_batch(2, False) if b[0] == concept]
    mc, vc = moments(dist)
    assert round(mc, 6) == mean_c and round(vc, 6) == 0.016384
    within += pc * vc
    between += pc * (mc - m) ** 2
assert round(between, 6) == 0.004096 and round(within + between, 6) == 0.020480

# Sample variance under equicorrelation: shared effect model, exact enumeration.
n = 3
outs = [[s + e for e in es] for s in (-1, 1) for es in product((-1, 1), repeat=n)]
es2 = np.mean([np.var(x, ddof=1) for x in outs])
assert isclose(es2, (1 - 0.5) * 2)

# Single precision.
xs = np.float32([10000, 10001, 10002])
total = square = np.float32(0)
for x in xs:
    total += x
    square += x * x
naive = square / np.float32(3) - (total / np.float32(3)) ** 2
assert naive == 0
mean = M = np.float32(0)
for k, x in enumerate(xs, 1):
    d = x - mean
    mean += d / np.float32(k)
    M += d * (x - mean)
assert abs(M / np.float32(3) - 2 / 3) < 1e-7
# Decaying correlations: Var(mean) <= (1 + 2R) / B for corr a^|i-j|, R = a / (1 - a).
for a in (-0.7, 0.3, 0.9):
    for B in (2, 10, 200):
        lag = np.abs(np.subtract.outer(np.arange(B), np.arange(B)))
        assert (a**lag).sum() / B**2 <= (1 + 2 * abs(a) / (1 - abs(a))) / B
print("variance ok")
