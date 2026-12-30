"""Numbers and derivations in book/chapters/mlp.mdx."""

import numpy as np

# Rows are the inputs (0,0), (1,0), (0,1), (1,1).
X = np.array([[0, 0], [1, 0], [0, 1], [1, 1]], float)
target = np.array([0, 1, 1, 0], float)
signs = np.array([1, -1, -1, 1], float)  # mixed difference, in row order

# The ReLU network and its table.
W1, b1 = np.ones((2, 2)), np.array([0, -1.0])
W2, b2 = np.array([1, -2.0]), 0.0
pre = X @ W1 + b1
Z = np.maximum(pre, 0)
assert (pre == [[0, -1], [1, 0], [1, 0], [2, 1]]).all()
assert (Z == [[0, 0], [1, 0], [1, 0], [2, 1]]).all()
assert (Z @ W2 + b2 == target).all()
assert (pre @ W2 + b2 == 2 - X.sum(1)).all()
assert (pre @ W2 + b2 == [2, 1, 1, 0]).all()
assert (Z != pre).sum() == 1 and pre[0, 1] == -1
assert ((Z @ W2 > 0.5) == target.astype(bool)).all()

# No affine fit: mixed difference and the bound on mean squared error.
D = np.c_[np.ones(4), X]
assert (signs @ D == 0).all() and signs @ target == -2
assert signs @ signs == 4
c = np.linalg.lstsq(D, target, rcond=None)[0]
assert np.allclose(c, [0.5, 0, 0])
assert np.isclose(((D @ c - target) ** 2).mean(), 0.25)

# Composition of affine maps, and the rank limit.
rng = np.random.default_rng(0)
d, m, k = 5, 2, 4
A, a = rng.normal(size=(d, m)), rng.normal(size=m)
B, b = rng.normal(size=(m, k)), rng.normal(size=k)
x = rng.normal(size=(7, d))
assert np.allclose((x @ A + a) @ B + b, x @ (A @ B) + (a @ B + b))
assert np.linalg.matrix_rank(A @ B) == m < min(d, k)

# Parameter count and growth per hidden unit.
count = lambda d, m, k: (d + 1) * m + (m + 1) * k
assert count(2, 2, 1) == 9 == W1.size + b1.size + W2.size + 1
assert count(2, 3, 1) - count(2, 2, 1) == 4

# Square activation with one hidden unit.
assert ((X @ np.array([1, -1.0])) ** 2 == target).all()

# Prediction prompt: second readout weight -1 changes only (1,1), giving OR.
assert (Z @ np.array([1, -1.0]) == [0, 1, 1, 1]).all()
print("mlp checks passed")
