"""Numbers and derivations in book/chapters/random-variables.mdx."""

from fractions import Fraction as F
from itertools import product

import numpy as np

# Three fair coins.
pmf = {}
for w in product("HT", repeat=3):
    pmf[w.count("H")] = pmf.get(w.count("H"), 0) + F(1, 8)
assert pmf == {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)}

# Midpoint grids stand in for uniform inputs.
n = 400_000
mid = (np.arange(n) + 0.5) / n
x = 2 * mid - 1  # uniform on [-1, 1]

# ReLU: atom of 1/2 at zero, CDF (1+y)/2.
y = np.maximum(0, x)
assert np.isclose((y == 0).mean(), 0.5)
for t in (0, 0.25, 0.5, 1):
    assert np.isclose((y <= t).mean(), (1 + t) / 2, atol=1e-5)
assert np.isclose((y <= 0.5).mean(), 0.75, atol=1e-5)
assert np.isclose(((y > 0) & (y <= 0.5)).mean(), 0.25, atol=1e-5)

# Shifted ReLU and clipping.
s = np.maximum(0, x - 0.5)
assert np.isclose((s == 0).mean(), 0.75, atol=1e-5)
assert np.isclose(((s > 0) & (s <= 0.2)).mean(), 0.1, atol=1e-5)
g = np.clip(2 * x, -1, 1)
assert np.isclose((g == 1).mean(), 0.25, atol=1e-5)
assert np.isclose((g == -1).mean(), 0.25, atol=1e-5)
assert np.isclose(((g > 0) & (g <= 0.5)).mean(), 0.5 / 4, atol=1e-5)

# X = U^2 and the dart distance f(r) = 2r.
for t in (0.04, 0.25, 0.81):
    assert np.isclose((mid**2 <= t).mean(), t**0.5, atol=1e-5)
assert 2 * 0.75 == 1.5

# The two joint tables share marginals; only the second factors.
for table, independent in (([[0.2, 0.3], [0.3, 0.2]], False), ([[0.25] * 2] * 2, True)):
    p = np.array(table)
    a, b = p.sum(1), p.sum(0)
    assert np.allclose(a, 0.5) and np.allclose(b, 0.5)
    assert np.allclose(p, np.outer(a, b)) == independent
print("random-variables ok")
