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
page = open("book/chapters/logistic.mdx").read()
assert all(p in page for p in fig.values())
fig_paths = dict(fig)

# The push on the score is bounded by 1, the push on a weight grows with the feature.
a = torch.tensor([0.0, 1.0])
for x in (10.0, 1000.0):
    u = a.clone().requires_grad_()
    F.binary_cross_entropy_with_logits(u[0] + u[1] * x, torch.tensor(0.0)).backward()
    assert abs(u.grad[0]) <= 1 and u.grad[1].item() > 0.99 * x

# Numbers added by the rewrite.
torch.set_default_dtype(torch.double)
f, t = torch.arange(1., 7.), off.double()
A = torch.stack([torch.ones(6), f], 1)
loss = lambda u: F.binary_cross_entropy_with_logits(A @ u, t, reduction="sum").item()
u, path = torch.zeros(2), []
for _ in range(8):
    q = torch.sigmoid(A @ u)
    H = A.T @ ((q * (1 - q))[:, None] * A)
    u = u - torch.linalg.solve(H, A.T @ (q - t))
    path.append(u.clone())
for got, want in zip(path, ([-2.8, 0.8], [-3.884, 1.110], [-4.221, 1.206], [-4.249, 1.214])):
    near(got, want)
near(loss(torch.zeros(2)), 4.159); near(loss(u), 2.478)
q = torch.sigmoid(A @ u)
near(q, [0.046, 0.139, 0.353, 0.647, 0.861, 0.954]); near(q.sum(), 3, 1e-9); near(f @ q, 14, 1e-9)
H = A.T @ ((q * (1 - q))[:, None] * A)
near(torch.linalg.inv(H).diagonal().sqrt(), [3.39, 0.91], 5e-3)
u, marks = torch.zeros(2), {}
for k in range(1, 10001):
    u -= 0.1 * A.T @ (torch.sigmoid(A @ u) - t) / 6
    if k in (100, 1000, 10000): marks[k] = u.clone()
near(marks[100], [-1.02, 0.40], 5e-3); near(marks[1000], [-3.65, 1.06], 5e-3); near(marks[10000], [-4.249, 1.214])

# Gaussian plug-in fit with a pooled variance and equal priors.
m1, m0 = f[t == 1].mean(), f[t == 0].mean()
v = (((f[t == 1] - m1) ** 2).sum() + ((f[t == 0] - m0) ** 2).sum()) / 6
near([m1, m0, v], [14 / 3, 7 / 3, 14 / 9], 1e-9)
near([(m0 ** 2 - m1 ** 2) / (2 * v), (m1 - m0) / v], [-5.25, 1.5], 1e-9)

# Swapped labels are separable.
clean = torch.tensor([0., 0., 0., 1., 1., 1.])
got = [F.binary_cross_entropy_with_logits(k * (f - 3.5), clean, reduction="sum").item() for k in (1, 2, 4, 8)]
near(got, [1.51, 0.737, 0.26, 0.036], 5e-3)

# Second derivative of the squared error after a sigmoid.
sq = lambda s: (1 - torch.sigmoid(s)) ** 2
for s in (-2.0, 0.0):
    z = torch.tensor(s); p_ = torch.sigmoid(z)
    near(torch.autograd.functional.hessian(sq, z), -2 * p_ * (1 - p_) ** 2 * (1 - 3 * p_), 1e-9)

# A calibrated and useless fit, made exact by the square.
xs, eta = torch.tensor([-1., 0., 1.]), torch.tensor([.9, .1, .9])
def fit(M, target):
    w_ = torch.zeros(M.shape[1])
    for _ in range(50):
        p_ = torch.sigmoid(M @ w_)
        w_ -= torch.linalg.solve(M.T @ ((p_ * (1 - p_))[:, None] * M), M.T @ (p_ - target))
    return w_
M = torch.stack([torch.ones(3), xs], 1)
near(torch.sigmoid(M @ fit(M, eta)), [19 / 30] * 3, 1e-9)
near(fit(torch.stack([torch.ones(3), xs ** 2], 1), eta), [-2.197, 4.394])

# Odds ratio, sampling offset, precision, omitted independent feature.
ratio = math.exp(1.214)
near([ratio * p_ / (1 - p_ + ratio * p_) for p_ in (.5, .01, .99)], [0.771, 0.033, 0.997])
near(-math.log(99), -4.60, 5e-3); near(1 / 1001, 0.001, 1e-5)
near(.001 * .9 / (.001 * .9 + .999 * .01), 0.083)
sig = lambda z: 1 / (1 + math.exp(-z))
odds = lambda p_: p_ / (1 - p_)
for gap, want in ((2, 2.46), (4, 1.18)):
    lo, hi = ((sig(a + gap) + sig(a - gap)) / 2 for a in (-1, 1))
    near(odds(hi) / odds(lo), want, 5e-3)
    if gap == 2:
        near([lo, hi, hi - lo], [0.389, 0.611, 0.222])
        near([sig(-3), sig(-1), sig(1), sig(3)], [0.047, 0.269, 0.731, 0.953])
        near([sig(-1) - sig(-3), sig(3) - sig(1)], [0.222, 0.222])
page = open("book/chapters/logistic.mdx").read()
assert all(p_ in page for p_ in fig_paths.values()) and page.count("<summary>") == 7
import re
here = open("checks/logistic.py").read()
assert all(block.strip() in here for block in re.findall(r"~~~python\n(.*?)~~~", page, re.S))
torch.set_default_dtype(torch.float)
