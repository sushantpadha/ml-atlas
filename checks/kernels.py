import torch

wind = torch.tensor([-2., -1., 0., 1., 2.])
sailed = torch.tensor([-1., 1., 1., 1., -1.])
kernel = lambda a, b: (1 + a[:, None] * b) ** 2
weights = torch.linalg.solve(kernel(wind, wind) + 0.1 * torch.eye(5), sailed)
print(kernel(wind, wind) @ weights)
print(kernel(torch.tensor([-1.8, 0.5, 3.]), wind) @ weights)

import math
near = lambda a, b, tol=1e-4: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
fitted = kernel(wind, wind) @ weights
assert (fitted.sign() == sailed).all()
assert ((wind**2 < 2.5) == (sailed > 0)).all() and round(2.5**0.5, 2) == 1.58
for cut in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
    assert not ((wind > cut) == (sailed > 0)).all() and not ((wind < cut) == (sailed > 0)).all()
assert 768 * 769 // 2 == 295296 and 768 * 769 * 770 // 6 > 7e7

# Pair features and the square.
phi = lambda v: torch.tensor([v[0] ** 2, 2**0.5 * v[0] * v[1], v[1] ** 2])
x, z = (1., 2.), (3., 1.)
print(phi(x), phi(z), phi(x) @ phi(z))
near(phi(x), [1, 2.83, 4], 2e-3); near(phi(z), [9, 4.24, 1], 3e-3); near(phi(x) @ phi(z), 25)
assert (x[0] * z[0] + x[1] * z[1]) ** 2 == 25

# The Gaussian kernel as a series of power features.
f = lambda v: [math.exp(-v * v / 2) * v**n / math.sqrt(math.factorial(n)) for n in range(40)]
near(sum(p * q for p, q in zip(f(1.3), f(-0.4))), math.exp(-((1.3 + 0.4) ** 2) / 2), 1e-12)

# Kernel ridge equals ridge on explicit features (1, sqrt2 x, x^2).
P = torch.stack([torch.ones(5), 2**0.5 * wind, wind**2], 1)
w = torch.linalg.solve(P.T @ P + 0.1 * torch.eye(3), P.T @ sailed)
near(P @ w, fitted.tolist(), 1e-4); near(P.T @ weights, w.tolist(), 1e-4)

# An impossible table of likeness, and a possible one.
T = torch.tensor([[1., 0.9, 0.], [0.9, 1., 0.9], [0., 0.9, 1.]])
print("eigenvalues", torch.linalg.eigvalsh(T))
near(torch.linalg.eigvalsh(T), [-0.27, 1, 2.27], 5e-3)
assert round(math.degrees(math.acos(0.9))) == 26 and round(2 * math.degrees(math.acos(0.9))) == 52
torch.manual_seed(0)
X = torch.randn(30, 4, dtype=torch.double)
G = (-0.5 * torch.cdist(X, X) ** 2).exp()
assert torch.linalg.eigvalsh(G).min() > -1e-10 and torch.linalg.eigvalsh((X @ X.T).exp()).min() > -1e-6
Q, K = X @ torch.randn(4, 4, dtype=torch.double), X @ torch.randn(4, 4, dtype=torch.double)
assert not torch.allclose((Q @ K.T).exp(), (Q @ K.T).exp().T)
assert 1e12 * 4 == 4e12

# Random features approach the kernel, with error falling like one over the root of their number.
def rough(D):
    W, b = torch.randn(D, 4, dtype=torch.double), 2 * math.pi * torch.rand(D, dtype=torch.double)
    F = (2 / D) ** 0.5 * (X @ W.T + b).cos()
    return (F @ F.T - G).square().mean().sqrt().item()
e1, e2 = (sum(rough(D) for _ in range(30)) / 30 for D in (100, 1600))
print("random feature error", e1, e2)
assert 3.5 < e1 / e2 < 4.5

# Prediction prompt: x is doubled.
assert (2 * 5) ** 2 == 100

pts = [-2 + i / 10 for i in range(41)]
PX, PY = lambda u: 295 + 34 * u, lambda v: 166 - 31 * v
assert PX(2) == 363 and PY(4) == 42 and PY(1) == 135 and PY(2.5) == 88.5
fig = {"fold": "M" + "L".join(f"{PX(u):.1f} {PY(u * u):.1f}" for u in pts)}
page = open("src/chapters/kernels.mdx").read()
assert all(p in page for p in fig.values())
