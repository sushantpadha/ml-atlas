import math
import torch

torch.set_default_dtype(torch.double)
soft = lambda z, lam: z.sign() * (z.abs() - lam).clamp(min=0)
near = lambda a, b, tol=1e-6: torch.testing.assert_close(torch.as_tensor(a), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
fit = torch.tensor([2., 0.5])
print("lasso", soft(fit, 1), "ridge", fit / 2)
near(soft(fit, 1), [1, 0]); near(fit / 2, [1, 0.25])

# A fine grid confirms the closest points inside the disc and the diamond.
g = torch.linspace(-1, 1, 1001)
A, B = torch.meshgrid(g, g, indexing="ij")
P = torch.stack([A.flatten(), B.flatten()], 1)
best = lambda keep: P[keep][(P[keep] - fit).square().sum(1).argmin()]
disc, diamond = best(P.square().sum(1) <= 1 + 1e-9), best(P.abs().sum(1) <= 1 + 1e-9)
print("disc", disc, "diamond", diamond)
near(diamond, [1, 0]); near(disc, fit / fit.norm(), 5e-3)
assert [round(x, 2) for x in (fit / fit.norm()).tolist()] == [0.97, 0.24]

# Descent with a threshold on overlapping columns satisfies the optimality conditions.
torch.manual_seed(1)
X = torch.randn(60, 8)
truth = torch.tensor([3., 0, 0, -2, 0, 0, 0, 1.])
y = X @ truth + 0.5 * torch.randn(60)
eta, lam = 1 / torch.linalg.eigvalsh(X.T @ X)[-1], 20.0
w = torch.zeros(8)
for _ in range(5000):
    w = soft(w - eta * X.T @ (X @ w - y), eta * lam)
pull = X.T @ (y - X @ w)
print("weights", w.round(decimals=2))
on = w != 0
near(pull[on], lam * w[on].sign(), 1e-6)
assert (pull[~on].abs() < lam).all() and (~on).sum() >= 4
ridge = torch.linalg.solve(X.T @ X + lam * torch.eye(8), X.T @ y)
assert (ridge != 0).all()
near(soft(X.T @ y * 0, 0), torch.zeros(8))
top = (X.T @ y).abs().max()
near(soft(eta * X.T @ y, eta * top * 1.000001), torch.zeros(8), 1e-12)

# Any split between copies costs the same in sizes. Squares prefer an even split.
assert abs(0.3) + abs(0.7) == 1.0 and 0.5**2 + 0.5**2 < 0.3**2 + 0.7**2

# Prediction prompt: least squares wants (2, 1.5) and the penalty stays 1.
near(soft(torch.tensor([2., 1.5]), 1), [1, 0.5])

unit = fit / fit.norm()
fig = {"r2": f"{54 * (fit.norm() - 1):.1f}", "r1": f"{54 * math.sqrt(1.25):.1f}",
       "px": f"{62 + 54 * unit[0]:.1f}", "py": f"{110 - 54 * unit[1]:.1f}"}
page = open("src/chapters/lasso.mdx").read()
assert all(p in page for p in fig.values())
# Any split between copies of one sign costs the same, a split of mixed signs costs more.
assert abs(-0.3) + abs(1.3) > 1.0
torch.set_default_dtype(torch.float)
