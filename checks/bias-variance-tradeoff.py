import torch

torch.set_default_dtype(torch.double)
torch.manual_seed(0)
B, R, noise = 15, 20000, 0.4
places, grid = torch.linspace(0, 6, B), torch.linspace(0, 6, 121)
floor = torch.sin
Y = floor(places) + noise * torch.randn(R, B)
powers = lambda x, k: torch.stack([((x - 3) / 3) ** j for j in range(k + 1)], 1)

rows = {}
for k in range(11):
    Q, T = torch.linalg.qr(powers(places, k))
    c = torch.linalg.solve(T, Q.T @ Y.T)
    curves = powers(grid, k) @ c
    m = curves.mean(1)
    bias, var = (m - floor(grid)).square().mean().item(), curves.var(1).mean().item()
    train = (powers(places, k) @ c - Y.T).square().mean().item()
    rows[k] = (bias, var, train)
    # The variance at the measured places is sigma^2 (k + 1) / B.
    at = (powers(places, k) @ c).var(1).mean().item()
    assert abs(at - noise**2 * (k + 1) / B) < 2e-3
print({k: tuple(round(v, 3) for v in r) for k, r in rows.items()})
assert round(rows[1][0], 3) == 0.184 and round(rows[1][1], 3) == 0.020
assert rows[3][0] < 0.005 and round(rows[3][1], 3) == 0.038 and 0.15 <= rows[10][1] < 0.16
total = {k: r[0] + r[1] for k, r in rows.items()}
assert min(total, key=total.get) == 3
assert [round(rows[k][2], 2) for k in (1, 3, 10)] == [0.35, 0.12, 0.04]
assert all(rows[k + 1][2] < rows[k][2] for k in range(10))
assert round(0.16 * 2 / 15, 3) == 0.021

# Noise, squared bias and variance add up to the error on new soundings.
k = 1
Q, T = torch.linalg.qr(powers(places, k))
curves = powers(grid, k) @ torch.linalg.solve(T, Q.T @ Y.T)
new = floor(grid)[:, None] + noise * torch.randn(121, R)
error = (new - curves).square().mean().item()
print("error", error, "sum", noise**2 + total[1])
assert abs(error - noise**2 - total[1]) < 2e-3

# Averaging independent models divides the variance and keeps the bias.
group = curves[:, :20000].reshape(121, 2000, 10).mean(2)
assert abs(group.var(1).mean().item() - rows[1][1] / 10) < 3e-4
assert abs((group.mean(1) - floor(grid)).square().mean().item() - rows[1][0]) < 1e-3

# Prediction prompt: four times as many soundings.
many = torch.linspace(0, 6, 60)
def study(k):
    Q, T = torch.linalg.qr(powers(many, k))
    c = powers(grid, k) @ torch.linalg.solve(T, Q.T @ (floor(many)[:, None] + noise * torch.randn(60, 4000)))
    return (c.mean(1) - floor(grid)).square().mean().item(), c.var(1).mean().item()
print("sixty soundings, degree 1 and 3", study(1), study(3))
assert study(1)[0] > 0.17 and study(1)[1] < 0.007 and study(3)[1] < 0.012

PX = lambda k: 50 + 30 * k
PY = lambda e: 176 - 520 * e
def path(v):
    keep = [(k, e) for k, e in v.items() if e <= 0.3]
    return "M" + "L".join(f"{PX(k)} {PY(e):.0f}" for k, e in keep)
b = {k: r[0] for k, r in rows.items()}
# Lines enter from the top edge where they leave the plotted range.
def clipped(v):
    first = next(k for k in range(11) if v[k] <= 0.3 and k > 0)
    f = (v[first - 1] - 0.3) / (v[first - 1] - v[first])
    return f"M{PX(first - 1 + f):.0f} {PY(0.3):.0f}L" + path({k: e for k, e in v.items() if k >= first})[1:]
fig = {"bias": clipped(b), "variance": path({k: r[1] for k, r in rows.items()}), "total": clipped(total)}
page = open("book/chapters/bias-variance-tradeoff.mdx").read()
assert all(p in page for p in fig.values())
# Equicorrelated errors: the variance of an average stops at rho times one variance.
M, rho = 10, 0.3
shared = torch.randn(200000, 1)
errors = rho**0.5 * shared + (1 - rho) ** 0.5 * torch.randn(200000, M)
assert abs(errors.mean(1).var().item() - (rho + (1 - rho) / M)) < 5e-3

# Ridge along one singular direction: variance and bias of the weight.
s, lam, w, sig = 0.2, 0.04, 1.0, 1.0
fits = s * (s * w + sig * torch.randn(400000)) / (s * s + lam)
assert abs(fits.var().item() - sig**2 * s**2 / (s**2 + lam) ** 2) < 0.05
assert abs(fits.mean().item() - w + lam * w / (s**2 + lam)) < 0.02
assert round(sig**2 * s**2 / (s**2 + lam) ** 2, 2) == 6.25 and round(sig**2 / s**2, 2) == 25
torch.set_default_dtype(torch.float)
