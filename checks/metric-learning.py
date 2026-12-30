import math
import torch

q, ferry, crane = torch.zeros(2), torch.tensor([3., 1.]), torch.tensor([1., 2.])
sq = lambda p, s: ((p - q) * torch.tensor([s, 1.])).square().sum().item()
print("squared distances", [(s, sq(ferry, s), sq(crane, s)) for s in (1., 0.5)])
assert (sq(ferry, 1.), sq(crane, 1.)) == (10, 5) and (sq(ferry, 0.5), sq(crane, 0.5)) == (3.25, 4.25)
tie = math.sqrt(3 / 8)
assert round(tie, 2) == 0.61 and math.isclose(sq(ferry, tie), sq(crane, tie), rel_tol=1e-6)
assert sq(crane, 0.5) - sq(ferry, 0.5) == 1

# Hinge with margin one, its slope, and two steps of descent.
loss = lambda s: torch.relu(9 * s**2 + 1 - s**2 - 4 + 1)
s = torch.tensor(1., requires_grad=True)
trace = []
for _ in range(3):
    l = loss(s)
    g, = torch.autograd.grad(l, s)
    trace.append((round(s.item(), 2), round(l.item(), 2), round(g.item(), 2)))
    s = (s - 0.02 * g).detach().requires_grad_()
print("scale, loss, slope", trace)
assert trace[0] == (1.0, 6.0, 16.0) and trace[1][0] == 0.68 and trace[2] == (0.46, 0.0, 0.0)

# The matrix form, and distance against dot product on unit rows.
torch.manual_seed(0)
L, x, z = torch.randn(3, 5, dtype=torch.double), torch.randn(5, dtype=torch.double), torch.randn(5, dtype=torch.double)
M = L.T @ L
torch.testing.assert_close((L @ (x - z)).square().sum(), (x - z) @ M @ (x - z))
assert torch.linalg.eigvalsh(M).min() > -1e-12
u, v = (t / t.norm() for t in (x, z))
torch.testing.assert_close((u - v).square().sum(), 2 - 2 * u @ v)
assert 1000 * 9 * 990 == 8_910_000  # ordered triplets, 100 people with 10 photos each

# Pull alone collapses both axes.
a = torch.tensor([1., 1.], requires_grad=True)
for _ in range(400):
    pull = ((ferry - q) * a).square().sum()
    g, = torch.autograd.grad(pull, a)
    a = (a - 0.05 * g).detach().requires_grad_()
assert a.abs().max() < 1e-6

# Prediction prompt: the crane is at (1, 1.2).
crane2 = torch.tensor([1., 1.2])
need = math.sqrt((1.44 - 1) / 8)
print("tie at", need)
assert round(need, 2) == 0.23 and math.isclose(sq(ferry, need), sq(crane2, need), rel_tol=1e-5)

U = 42
P = lambda x0, x, y: (x0 + U * x, 146 - U * y)
f1, f2, c1, c2 = P(30, 3, 1), P(232, 1.5, 1), P(30, 1, 2), P(232, 0.5, 2)
pt = lambda p: f"{p[0]:.0f} {p[1]:.0f}"
fig = {"f1": pt(f1), "f2": pt(f2), "c1": pt(c1), "c2": pt(c2), "fx1": f"{f1[0]:.0f}", "fx2": f"{f2[0]:.0f}", "cx1": f"{c1[0] - 5:.0f}", "cx2": f"{c2[0] - 5:.0f}",
       "ft1": f"{f1[0]:.0f}", "ct1": f"{c1[0]:.0f}", "ft2": f"{f2[0] + 11:.0f}", "ct2": f"{c2[0]:.0f}"}
page = open("src/chapters/metric-learning.mdx").read()
assert all(p in page for p in fig.values())
