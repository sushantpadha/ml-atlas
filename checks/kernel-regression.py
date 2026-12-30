import math
import torch

depth = torch.tensor([0.0, 0.6, 0.2, 1.0, 1.4, 0.7, 1.6, -0.6,
                      -0.1, -0.6, -0.6, -1.1, -0.4, -0.8, -0.3, 0.0])
place = 0.4 * torch.arange(16)
gaps = (place[:, None] - place).square()
hide = torch.full((16,), float("-inf")).diag().nan_to_num(0.0, neginf=float("-inf"))
log_h = torch.zeros((), requires_grad=True)
optimizer = torch.optim.Adam([log_h], lr=0.05)
for step in range(200):
    weights = (-gaps / (2 * (2 * log_h).exp()) + hide).softmax(1)
    loss = (weights @ depth - depth).square().mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print(round(log_h.exp().item(), 2), round(loss.item(), 3))
assert 0.6 < log_h.exp().item() < 0.75 and loss.item() < 0.3205

near = lambda a, b, tol=1e-3: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
km, minutes = torch.tensor([1., 2., 4.]), torch.tensor([10., 20., 60.])

def ask(q, h, x=km, y=minutes):
    w = (-(q - x) ** 2 / (2 * h * h)).softmax(0)
    return (w @ y).item(), w

bell = (-(2.5 - km) ** 2 / 2).exp()
near(bell, [0.325, 0.882, 0.325]); near(ask(2.5, 1)[1], [0.212, 0.576, 0.212])
print("answers at 2.5 km for widths 0.1, 1, 100", [round(ask(2.5, h)[0], 2) for h in (0.1, 1, 100)])
near(ask(2.5, 1)[0], 26.4, 0.05); near(ask(2.5, 0.1)[0], 20, 1e-3); near(ask(2.5, 100)[0], 30, 1e-2)

# The weighted mean minimises the weighted squared miss.
c = torch.linspace(0, 60, 60001)
cost = (bell[:, None] * (c - minutes[:, None]) ** 2).sum(0)
near(c[cost.argmin()], ask(2.5, 1)[0], 1e-2)

def misses(h):
    s = -gaps / (2 * h * h)
    seen = (s.softmax(1) @ depth - depth).square().mean().item()
    s = s.clone().fill_diagonal_(float("-inf"))
    return round(seen, 2), round((s.softmax(1) @ depth - depth).square().mean().item(), 2)
table = {h: misses(h) for h in (0.1, 0.6, 1.2, 3)}
print(table)
assert table == {0.1: (0.0, 0.47), 0.6: (0.16, 0.32), 1.2: (0.28, 0.39), 3: (0.48, 0.56)}

# Dot product scores give the same weights for keys of equal length. Shifts, limits, duplicates.
torch.manual_seed(0)
K = torch.nn.functional.normalize(torch.randn(6, 3), dim=1)
q = torch.randn(3)
near((-0.5 * (q - K).square().sum(1)).softmax(0), (K @ q).softmax(0).tolist(), 1e-6)
near(ask(2.5, 1, y=minutes + 100)[0], ask(2.5, 1)[0] + 100, 1e-3)
assert ask(8, 1)[0] < 60 and ask(-5, 1)[0] > 10 - 1e-3
near(ask(2.5, 1, torch.cat([km, km[:1]]), torch.cat([minutes, minutes[:1]]))[1][[0, 3]].sum(), (2 * bell[0] / (bell.sum() + bell[0])).item(), 1e-6)
assert 1e12 < 16**10 < 1.2e12

# Score gaps when the width grows with the distance, and when it stays fixed.
torch.manual_seed(1)
x, q = torch.rand(200, 1000, dtype=torch.double), torch.rand(1000, dtype=torch.double)
D = (x - q).square().sum(1)
assert (-D / (2 * D.mean())).softmax(0).max() < 2 / 200
assert (-D / (2 * 0.5**2)).softmax(0).max() > 0.5

# Leave-one-out shortcut for a linear smoother.
for h in (0.6, 1.2):
    a = (-gaps.double() / (2 * h * h)).softmax(1)
    hidden = a.clone().fill_diagonal_(0)
    hidden /= hidden.sum(1, keepdim=True)
    y = depth.double()
    near(y - hidden @ y, (y - a @ y) / (1 - a.diag()), 1e-9)

# Effective number of examples in the middle of the quay.
neff = [1 / (-(place[8] - place).double().square() / (2 * h * h)).softmax(0).square().sum().item() for h in (0.1, 0.6, 3)]
print("effective examples", neff)
assert [round(n, 1) for n in neff] == [1.0, 5.3, 15.6]

# Small-width bias and variance. Inputs with density f(z) = 0.5 + z on [0, 1], placed at quantiles.
n, h, x0 = 400000, 0.02, 0.5
z = (-0.5 + (0.25 + 2 * (torch.arange(n, dtype=torch.double) + 0.5) / n).sqrt())
a = (-(x0 - z) ** 2 / (2 * h * h)).softmax(0)
C = 0.5 * -math.sin(x0) + math.cos(x0) * 1.0  # m = sin, f'/f = 1 at x0
near((a @ z.sin()).item() - math.sin(x0), C * h * h, 0.01 * C * h * h)
near(a.square().sum().item(), 1 / (2 * math.sqrt(math.pi) * n * h * 1.0), 1e-3 * a.square().sum().item())
V, B = 0.3, 1000
hs = (V / (4 * C * C * B)) ** 0.2
assert all(C**2 * hs**4 + V / (B * hs) < C**2 * t**4 + V / (B * t) for t in (0.9 * hs, 1.1 * hs))
assert math.isclose(32 ** -0.2, 0.5) and math.isclose(32 ** -0.8, 1 / 16)

# Left edge: mean displacement of uniform inputs on [0, inf) under Gaussian weights.
u = torch.linspace(0, 12, 120001, dtype=torch.double)
w = (-u * u / 2).exp()
near(torch.trapezoid(u * w, u) / torch.trapezoid(w, u), math.sqrt(2 / math.pi), 1e-6)

def local_line(q):
    w = (-(q - km.double()) ** 2 / 2).softmax(0)
    X = torch.stack([torch.ones(3, dtype=torch.double), km.double() - q], 1)
    return torch.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * minutes.double()))[0].item()
print("local linear", local_line(2.5), local_line(8))
near(local_line(2.5), 31.4, 0.05); near(local_line(8), 140.0, 0.05); near(ask(8, 1)[0], 60.0, 0.05)

# Prediction prompt: ask exactly at the mooring at 2 km.
print("at 2 km", ask(2., 1)[0])
near(ask(2., 1)[0], 19.6, 0.05)

# Distances even out as coordinates are added.
for d in (1, 10, 1000):
    D = torch.cdist(torch.rand(1, d), torch.rand(2000, d))
    print(d, "closest over farthest", round((D.min() / D.max()).item(), 3))
assert (D.min() / D.max()) > 0.85

PX, PY = lambda x: 44 + 54 * x, lambda v: 110 - 60 * v
line = [i / 20 for i in range(121)]
path = lambda h: "M" + "L".join(f"{PX(x):.1f} {PY(ask(x, h, place, depth)[0]):.1f}" for x in line)
fig = {"narrow": path(0.1), "good": path(0.6), "wide": path(3),
       "dots": "[" + ",".join(f"[{PX(x):.1f},{PY(v):.0f}]" for x, v in zip(place.tolist(), depth.tolist())) + "]"}
page = open("book/chapters/kernel-regression.mdx").read()
assert all(p in page for p in fig.values())
