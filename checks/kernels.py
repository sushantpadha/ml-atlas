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

# Feature counts for 768 inputs and for degree-5 monomials of 16 x 16 images.
assert round(math.comb(770, 3), -6) == 76e6
assert round(math.comb(260, 5), -8) == 9.5e9

# The negative squared length of the three-item table.
c = torch.tensor([1.0, -(2**0.5), 1.0])
near(c @ T @ c, 4 - 3.6 * 2**0.5, 1e-5); assert round(4 - 3.6 * 2**0.5, 2) == -1.09

# The quadratic kernel on XOR gives 8 x1 x2 / (8 + lambda) everywhere.
D2 = torch.double
corners = torch.tensor([[1, 1], [1, -1], [-1, 1], [-1, -1]], dtype=D2)
product = corners.prod(1)
quad = lambda a, b: (1 + a @ b.T) ** 2
near(quad(corners, corners), 8 * torch.eye(4, dtype=D2) + 1, 1e-12)
new = torch.randn(6, 2, dtype=D2)
for lam in (0.1, 2.0):
    a = torch.linalg.solve(quad(corners, corners) + lam * torch.eye(4, dtype=D2), product)
    near(quad(new, corners) @ a, 8 * new.prod(1) / (8 + lam), 1e-12)

# The five points: every number quoted for kernel ridge with lambda = 0.1.
x5, y5 = wind.double(), sailed.double()
K5 = kernel(x5, x5)
a5 = torch.linalg.solve(K5 + 0.1 * torch.eye(5, dtype=D2), y5)
# The chapter prints 2.762; the value is 2.7615, which rounds to 2.761.
near(a5, [-0.759, 2.761, -2.732, 2.761, -0.759], 5e-4)
near(K5 @ a5, [-0.924, 0.724, 1.273, 0.724, -0.924], 5e-4)
near(a5, (y5 - K5 @ a5) / 0.1, 1e-10)
poly = torch.stack([(a5 * x5**p).sum() * s for p, s in ((0, 1), (1, 2), (2, 1))])
near(poly, [1.273, 0, -0.549], 5e-4)
near((-poly[0] / poly[2]).sqrt(), 1.52, 5e-3)
at = torch.tensor([-1.8, 0.5, 3.0], dtype=D2)
near(kernel(at, x5) @ a5, [-0.507, 1.136, -3.671], 5e-4)

# Gaussian process error bars at noise variance 0.1.
u = torch.tensor([0.0, 3.0], dtype=D2)
ku = kernel(u, x5)
var = kernel(u, u).diag() - (ku * torch.linalg.solve(K5 + 0.1 * torch.eye(5, dtype=D2), ku.T).T).sum(1)
near(var.sqrt(), [0.21, 0.67], 5e-3)

# Logistic loss with a free intercept: the coefficients at the fitted optimum, by Newton.
G5, lam = (-0.5 * (x5[:, None] - x5) ** 2).exp(), 0.3
def logistic_loss(p):
    a, b = p[:5], p[5]
    return torch.nn.functional.softplus(-y5 * (G5 @ a + b)).sum() + lam / 2 * a @ G5 @ a
p = torch.zeros(6, dtype=D2)
for _ in range(30):
    g = torch.autograd.functional.jacobian(logistic_loss, p)
    p = p - torch.linalg.solve(torch.autograd.functional.hessian(logistic_loss, p), g)
score = G5 @ p[:5] + p[5]
near(p[:5], y5 / (lam * (1 + (y5 * score).exp())), 1e-8)
assert (p[:5] != 0).all()

# The one-norm answer is shorter in the one-norm and leaves the span of the data.
feature = torch.tensor([2.0, 1.0], dtype=D2)
short, sparse = feature / (feature @ feature), torch.tensor([0.5, 0.0], dtype=D2)
near(short, [0.4, 0.2], 1e-12); near(sparse @ feature, 1, 1e-12)
grid = torch.linspace(-2, 2, 401, dtype=D2)  # w2 on the line 2 w1 + w2 = 1
one_norm = ((1 - grid) / 2).abs() + grid.abs()
assert one_norm.argmin() == 200 and sparse.abs().sum() < short.abs().sum()
assert abs(sparse[0] * feature[1] - sparse[1] * feature[0]) > 0.4

# Formula (13), and the variance of one random feature product.
n = 2_000_000
left, right = torch.tensor([0.3, -0.2], dtype=D2), torch.tensor([-0.5, 0.6], dtype=D2)
gauss = lambda d: math.exp(-float(d @ d) / 2)
W, b = torch.randn(n, 2, dtype=D2), 2 * math.pi * torch.rand(n, dtype=D2)
za, zb = 2**0.5 * (W @ left + b).cos(), 2**0.5 * (W @ right + b).cos()
near(za * zb, (W @ (left - right)).cos() + (W @ (left + right) + 2 * b).cos(), 1e-10)
near((za * zb).mean(), gauss(left - right), 3e-3)
near((za * zb).var(), 1 + gauss(2 * (left - right)) / 2 - gauss(left - right) ** 2, 5e-3)
assert round(math.sqrt(1 / 500), 3) == 0.045

# Kernel PCA: centring the table equals centring the features.
F = torch.randn(7, 3, dtype=D2)
ones = torch.full((7, 7), 1 / 7, dtype=D2)
raw, mid = F @ F.T, F - F.mean(0)
near(mid @ mid.T, raw - ones @ raw - raw @ ones + ones @ raw @ ones, 1e-12)

# The rate examples: n^(-4/(4+d)) = 0.1.
for d, need in ((4, 100), (36, 1e10)):
    near(need ** (-4 / (4 + d)), 0.1, 1e-12)

# Gaussian kernel: a move shorter than sigma * gamma stays within gamma in feature space.
for sigma in (0.5, 2.0):
    for r in (1e-3, 0.3, 1.0, 5.0, 50.0):
        assert math.sqrt(2 - 2 * math.exp(-r * r / (2 * sigma**2))) <= r / sigma + 1e-12

# Formula (14) against gradient flow, integrated by Runge-Kutta on a linear model.
Phi, phi_new = torch.randn(4, 9, dtype=D2) / 3, torch.randn(3, 9, dtype=D2) / 3
theta0, goal = torch.randn(9, dtype=D2), torch.randn(4, dtype=D2)
Kt, kn = Phi @ Phi.T, phi_new @ Phi.T
flow = lambda th: -Phi.T @ (Phi @ th - goal)
th, h = theta0.clone(), 1 / torch.linalg.eigvalsh(Kt)[-1].item()
for _ in range(int(30 / (h * torch.linalg.eigvalsh(Kt)[0].item())) + 1):
    k1 = flow(th); k2 = flow(th + h / 2 * k1); k3 = flow(th + h / 2 * k2); k4 = flow(th + h * k3)
    th = th + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
formula = kn @ torch.linalg.solve(Kt, goal) + phi_new @ theta0 - kn @ torch.linalg.solve(Kt, Phi @ theta0)
near(phi_new @ th, formula, 1e-8)
