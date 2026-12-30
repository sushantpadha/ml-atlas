import math
import torch

N = lambda x, m, s=1.0: math.exp(-((x - m) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))
score = lambda x, prior=1.0: 2 * x - 8 + math.log(prior)
for x in (1.0, 3.7, 5.0, 8.2):
    assert math.isclose(math.log(N(x, 5) / N(x, 3)), score(x), abs_tol=1e-9)
assert score(4) == 0 and score(5) == 2 and round(1 / (1 + math.exp(-2)), 2) == 0.88
border = (8 + math.log(3)) / 2
print("border with three terns per gull", border)
assert round(border, 2) == 4.55 and round(-math.log(3), 2) == -1.10 and math.isclose(3 * N(border, 3), N(border, 5))

# Several measurements with a shared covariance give a linear score.
torch.manual_seed(0)
A = torch.randn(3, 3, dtype=torch.double)
S = A @ A.T + torch.eye(3, dtype=torch.double)
m1, m0 = torch.randn(2, 3, dtype=torch.double)
P = torch.linalg.inv(S)
d1, d0 = (torch.distributions.MultivariateNormal(m, S) for m in (m1, m0))
w, c = P @ (m1 - m0), -(m1 @ P @ m1 - m0 @ P @ m0) / 2
X = torch.randn(50, 3, dtype=torch.double)
torch.testing.assert_close(d1.log_prob(X) - d0.log_prob(X), X @ w + c)
# Equal lengths and a round spread: the best average is the one with the largest dot product.
M = torch.nn.functional.normalize(torch.randn(6, 3, dtype=torch.double), dim=1)
assert (torch.cdist(X, M).argmin(1) == (X @ M.T).argmax(1)).all()

# A wider gull curve wins at both ends.
wide = lambda x: N(x, 5, 2) > N(x, 3)
assert wide(-1) and not wide(3) and wide(6)
# One far point moves the averages and barely moves a logistic fit.
x = torch.tensor([2., 3., 4., 3.5, 4.5, 5., 6.], dtype=torch.double)
y = torch.tensor([0., 0., 0., 1., 1., 1., 1.], dtype=torch.double)

def logistic(x, y):
    X = torch.stack([torch.ones_like(x), x], 1)
    w = torch.zeros(2, dtype=torch.double)
    for _ in range(30):
        p = torch.sigmoid(X @ w)
        w = w - torch.linalg.solve(X.T @ (X * (p * (1 - p))[:, None]) + 1e-9 * torch.eye(2, dtype=torch.double), X.T @ (p - y))
    return (-w[0] / w[1]).item()

def shared(x, y):
    a, b = x[y == 1], x[y == 0]
    v = torch.cat([a - a.mean(), b - b.mean()]).square().mean()
    return ((a.mean() + b.mean()) / 2 - v / (a.mean() - b.mean()) * math.log(len(a) / len(b))).item()

x2, y2 = torch.cat([x, torch.tensor([14.], dtype=torch.double)]), torch.cat([y, torch.ones(1, dtype=torch.double)])
print("borders", shared(x, y), shared(x2, y2), logistic(x, y), logistic(x2, y2))
assert abs(shared(x2, y2) - shared(x, y)) > 5 * abs(logistic(x2, y2) - logistic(x, y))

# Prediction prompt: both spreads double.
s2 = lambda x: (5 - 3) / 4 * x - (25 - 9) / 8
assert s2(4) == 0 and round(1 / (1 + math.exp(-s2(5))), 2) == 0.62

# Terns per gull that put the boundary at 5, the parameter count and the rank of the pooled scatter.
assert math.isclose(score(5, math.exp(-2)), 0, abs_tol=1e-12) and round(math.exp(2), 1) == 7.4
assert 100 * 101 // 2 == 5050
Z = torch.randn(6, 10, dtype=torch.double)
k = torch.tensor([0, 0, 0, 1, 1, 1])
D = Z - torch.stack([Z[k == c].mean(0) for c in (0, 1)])[k]
assert torch.linalg.matrix_rank(D.T @ D).item() == 6 - 2

PX = lambda u: 195 + 55 * (u - 4)
pts = [0.7 + 0.1 * i for i in range(67)]
path = lambda m: "M" + "L".join(f"{PX(u):.1f} {160 - 310 * N(u, m):.1f}" for u in pts)
fig = {"tern": path(3), "gull": path(5), "bx": f"{PX(border):.1f}"}
page = open("book/chapters/gda.mdx").read()
assert all(p in page for p in fig.values())
