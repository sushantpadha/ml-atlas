import math
import torch

x = torch.tensor([1., 2., 3.])
y = torch.tensor([3., 5., 5.])
w = torch.zeros((), requires_grad=True)
optimizer = torch.optim.SGD([w], lr=0.05)
for step in range(20):
    loss = (w * x - y).square().mean()
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
print(round(w.item(), 3), round(loss.item(), 3))
assert round(w.item(), 3) == 2.0 and round(loss.item(), 3) == 1.0

# One number for three crossings.
t = [4, 5, 15]
square = lambda c: sum((c - v) ** 2 for v in t) / 3
size = lambda c: sum(abs(c - v) for v in t) / 3
grid = [i / 100 for i in range(1601)]
assert min(grid, key=square) == 8 and min(grid, key=size) == 5

# Loss, slope and steps for the one-weight model.
L = lambda v: ((v * x - y) ** 2).mean().item()
print("loss at 0 and 2", L(0), L(2))
assert math.isclose(L(0), 59 / 3, rel_tol=1e-6) and L(2) == 1 and min(grid, key=L) == 2
slope = lambda v: 28 / 3 * (v - 2)
for v in (0., 1.3):
    p = torch.tensor(v, requires_grad=True)
    ((p * x - y) ** 2).mean().backward()
    assert math.isclose(p.grad.item(), slope(v), rel_tol=1e-5)
assert round(slope(0), 2) == -18.67
rows = {}
for lr in (0.05, 0.2, 0.22):
    v, out = 0.0, []
    for _ in range(3):
        v -= lr * slope(v)
        out.append(round(v, 2))
    rows[lr] = out
print(rows)
assert rows == {0.05: [0.93, 1.43, 1.7], 0.2: [3.73, 0.5, 3.3], 0.22: [4.11, -0.22, 4.34]}
assert round(1 - 28 / 3 * 0.05, 2) == 0.53 and round(1 - 28 / 3 * 0.2, 2) == -0.87 and round(6 / 28, 3) == 0.214

# Gaussian noise gives squared error plus a constant.
def nll(v, s):
    return -torch.distributions.Normal(v * x, s).log_prob(y).sum().item()
gap = [nll(v, 1.7) - ((v * x - y) ** 2).sum().item() / (2 * 1.7**2) for v in (0., 1., 2.5)]
assert max(gap) - min(gap) < 1e-4 and math.isclose(gap[0], 3 * math.log(math.sqrt(2 * math.pi) * 1.7), rel_tol=1e-5)
assert round(math.log(50257), 2) == 10.82

# Prediction prompt: move the slow crossing to 60 minutes.
u = [4, 5, 60]
assert sum(u) / 3 == 23 and sorted(u)[1] == 5

X = lambda c: 34 + 340 * c / 16
Y = lambda v: 166 - 142 * v
pts = [i / 2 for i in range(33)]
path = lambda f: "M" + "L".join(f"{X(c):.1f} {Y(f(c) / f(0)):.1f}" for c in pts)
fig = {"square": path(square), "size": path(size), "c8": f"{X(8):.1f}", "s8": f"{Y(square(8) / square(0)):.1f}",
       "c5": f"{X(5):.1f}", "a5": f"{Y(size(5) / size(0)):.1f}"}
page = open("book/chapters/recipe.mdx").read()
assert all(p in page for p in fig.values())
