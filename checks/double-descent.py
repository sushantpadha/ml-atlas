import math
import torch

torch.set_default_dtype(torch.double)
torch.manual_seed(0)
n, d, reps, noise = 40, 10, 60, 0.1
truth = lambda x: x[..., 0] + 0.5 * x[..., 1] * x[..., 2]
counts = [1, 2, 4, 8, 12, 16, 20, 25, 30, 35, 40, 45, 50, 60, 80, 120, 200, 400, 1000]

def study(p, lam):
    x, new = torch.randn(reps, n, d), torch.randn(reps, 200, d)
    y = (truth(x) + noise * torch.randn(reps, n))[..., None]
    W, b = 0.2 * torch.randn(reps, p, d), 2 * math.pi * torch.rand(reps, 1, p)
    F = lambda u: (2 / p) ** 0.5 * (u @ W.transpose(1, 2) + b).cos()
    A = F(x)
    At = A.transpose(1, 2)
    if p < n:
        w = torch.linalg.solve(At @ A + (lam + 1e-10) * torch.eye(p), At @ y)
    else:
        w = At @ torch.linalg.solve(A @ At + (lam + 1e-10) * torch.eye(n), y)
    error = ((F(new) @ w)[..., 0] - truth(new)).square().mean().item()
    return error, (A @ w - y).square().mean().item(), w.norm(dim=1).mean().item()

plain = {p: study(p, 0.0) for p in counts}
ridge = {p: study(p, 0.1) for p in counts}
print("no penalty", {p: tuple(round(v, 2) for v in r) for p, r in plain.items()})
print("penalty", {p: round(r[0], 2) for p, r in ridge.items()})
dip = min((r[0], p) for p, r in plain.items() if p < 40)
assert dip[1] in (16, 20, 25) and 0.7 < dip[0] < 0.9
assert 300 < plain[40][0] < 3000 and round(plain[1000][0], 1) == 0.2 and plain[1000][0] < dip[0] / 3
assert all(plain[p][1] < 1e-6 for p in counts if p > 45)
assert plain[45][2] > plain[80][2] > plain[1000][2]
assert max(r[0] for r in ridge.values()) < 1.4 and round(ridge[1000][0], 1) == 0.3

assert round(plain[40][2]) == 735 and round(plain[45][2]) == 53 and round(plain[1000][2]) == 13

# The formula gives the smallest perfect fit.
X, y = torch.randn(5, 12), torch.randn(5)
w = X.T @ torch.linalg.solve(X @ X.T, y)
torch.testing.assert_close(X @ w, y)
torch.testing.assert_close(w, torch.linalg.pinv(X) @ y)
other = w + (torch.eye(12) - torch.linalg.pinv(X) @ X) @ torch.randn(12)
torch.testing.assert_close(X @ other, y)
assert other.norm() > w.norm()

# Prediction prompt: 80 examples move the wall to 80 features.
n = 80
wall = {p: round(study(p, 0.0)[0], 2) for p in (40, 80, 200)}
print("eighty examples", wall)
assert wall[80] > 20 * wall[40] and wall[80] > 20 * wall[200]
assert wall[80] > 1000 and wall[40] == 0.46 and wall[200] == 0.17
n = 40

PX = lambda p: 52 + 105 * math.log10(p)
PY = lambda e: 176 - 52 * (math.log10(e) + 1)
def path(points):
    return "M" + "L".join(f"{PX(p):.1f} {PY(e):.1f}" for p, e in points)
left = [(p, plain[p][0]) for p in counts if p < 40] + [(39, 100)]
right = [(41, 100)] + [(p, plain[p][0]) for p in counts if p > 40]
fig = {"left": path(left), "right": path(right), "ridge": path([(p, ridge[p][0]) for p in counts]), "edge": f"{PX(40):.0f}"}
page = open("book/chapters/double-descent.mdx").read()
assert all(p in page for p in fig.values())
torch.set_default_dtype(torch.float)
