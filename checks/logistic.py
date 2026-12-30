import torch
import torch.nn.functional as F

force = torch.arange(1., 7.)
off = torch.tensor([0., 0., 1., 0., 1., 1.])
X = torch.stack([torch.ones(6), force], dim=1)
w = torch.zeros(2)
for step in range(20000):
    p = torch.sigmoid(X @ w)
    w -= 0.1 * X.T @ (p - off) / 6
print(w, p.mean())

score = torch.tensor([-1000.])
print(F.binary_cross_entropy_with_logits(score, torch.ones(1)))
print(-torch.sigmoid(score).log())

import math
near = lambda a, b, tol=1e-3: torch.testing.assert_close(torch.as_tensor(a, dtype=torch.double), torch.as_tensor(b, dtype=torch.double), atol=tol, rtol=0)
near(w, [-4.249, 1.214], 2e-3); near(p.mean(), 0.5, 1e-5)
near(-w[0] / w[1], 3.5, 1e-3)
assert round(math.exp(w[1]), 1) == 3.4
line = torch.linalg.lstsq(X, off[:, None]).solution[:, 0]
near(line, [-0.2, 0.2], 1e-5)
at = lambda f: (line[0] + line[1] * f).item()
near([at(0), at(4), at(8), at(12)], [-0.2, 0.6, 1.4, 2.2], 1e-5)
chance = lambda f: torch.sigmoid(w[0] + w[1] * f).item()
print("chance at 3, 4, 8, 9", [round(chance(f), 4) for f in (3, 4, 8, 9)])
assert 0.28 < chance(4) - chance(3) < 0.3 and chance(9) - chance(8) < 0.005
assert round(math.log(4), 2) == 1.39

# Slopes of the two losses for a true answer of one.
rows = []
for s in (-6., -2., 0., 2.):
    a = torch.tensor(s, requires_grad=True)
    q = torch.sigmoid(a)
    g1, = torch.autograd.grad(-q.log(), a, retain_graph=True)
    g2, = torch.autograd.grad((1 - q) ** 2, a)
    near(g1, q.item() - 1, 1e-6)
    rows.append([round(v, 3) for v in (q.item(), -math.log(q.item()), g1.item(), g2.item())])
print(rows)
assert rows == [[0.002, 6.002, -0.998, -0.005], [0.119, 2.127, -0.881, -0.185], [0.5, 0.693, -0.5, -0.25], [0.881, 0.127, -0.119, -0.025]]

# Second derivative, stable loss, and separable data.
h = 1e-3
l = lambda s: math.log(1 + math.exp(-s))
sg = lambda s: 1 / (1 + math.exp(-s))
assert abs((l(0.7 + h) - 2 * l(0.7) + l(0.7 - h)) / h**2 - sg(0.7) * (1 - sg(0.7))) < 1e-5
assert F.binary_cross_entropy_with_logits(score, torch.ones(1)).item() == 1000 and (-torch.sigmoid(score).log()).isinf().all()
clean = torch.tensor([0., 0., 0., 1., 1., 1.])
sep = lambda k: F.binary_cross_entropy_with_logits(k * (force - 3.5), clean).item()
assert sep(1) > sep(2) > sep(4) > sep(8) > 0

# Prediction prompt: a storm at force 12 with a cancellation.
X2, y2 = torch.cat([X, torch.tensor([[1., 12.]])]), torch.cat([off, torch.ones(1)])
line2 = torch.linalg.lstsq(X2, y2[:, None]).solution[:, 0]
v = w.clone()
for _ in range(20000):
    v -= 0.02 * X2.T @ (torch.sigmoid(X2 @ v) - y2) / 7
print("with the storm", line2, (0.5 - line2[0]) / line2[1], v, -v[0] / v[1])
near(line2[1], 0.09, 0.01); near(-v[0] / v[1], 3.5, 0.02)

PX, PY = lambda f: 42 + 40 * f, lambda q: 156 - 90 * q
pts = [i / 5 for i in range(42)]
fig = {"curve": "M" + "L".join(f"{PX(f):.1f} {PY(chance(f)):.1f}" for f in pts),
       "line": f"M{PX(0):.1f} {PY(at(0)):.1f}L{PX(7.4):.1f} {PY(at(7.4)):.1f}"}
page = open("src/chapters/logistic.mdx").read()
assert all(p in page for p in fig.values())

# The push on the score is bounded by 1, the push on a weight grows with the feature.
a = torch.tensor([0.0, 1.0])
for x in (10.0, 1000.0):
    u = a.clone().requires_grad_()
    F.binary_cross_entropy_with_logits(u[0] + u[1] * x, torch.tensor(0.0)).backward()
    assert abs(u.grad[0]) <= 1 and u.grad[1].item() > 0.99 * x
