import math
import torch

ref = torch.tensor([0.6, 0.3, 0.1], dtype=torch.double)
r = torch.tensor([0., 1., 2.], dtype=torch.double)
best = lambda beta: (ref.log() + r / beta).softmax(0)
kl = lambda p: (p * (p / ref).log()).sum().item()
table = {b: ([round(v, 2) for v in best(b).tolist()], round((best(b) * r).sum().item(), 2), round(kl(best(b)), 2)) for b in (100., 1., 0.5, 0.1)}
print(table)
assert table[1.0] == ([0.28, 0.38, 0.34], 1.06, 0.3)
assert table[0.5] == ([0.07, 0.27, 0.66], 1.59, 1.06)
assert table[0.1] == ([0.0, 0.0, 1.0], 2.0, 2.3)
assert round(math.log(10), 2) == 2.3 and round((ref * r).sum().item(), 2) == 0.5

# Gradient ascent on reward minus beta KL finds the same distribution.
s = ref.log().clone().requires_grad_(True)
opt = torch.optim.SGD([s], 0.5)
for _ in range(4000):
    opt.zero_grad(); p = s.softmax(0)
    (-(p * r).sum() + 0.5 * (p * (p / ref).log()).sum()).backward(); opt.step()
torch.testing.assert_close(s.softmax(0).detach(), best(0.5), atol=1e-5, rtol=0)
# The optimum equals beta log Z.
Z = (ref * (r / 0.5).exp()).sum().log().item() * 0.5
assert math.isclose((best(0.5) * r).sum().item() - 0.5 * kl(best(0.5)), Z)

# For any policy the objective is beta log Z - beta KL(pi || pi*), and a shift of r leaves pi* unchanged.
rand = torch.tensor([0.2, 0.5, 0.3], dtype=torch.double)
assert math.isclose((rand * r).sum().item() - 0.5 * kl(rand), Z - 0.5 * (rand * (rand / best(0.5)).log()).sum().item())
torch.testing.assert_close((ref.log() + (r + 5)).softmax(0), best(1.0))

# Overoptimisation: the published best-of-n form with invented constants.
proxy, gold = (lambda d: 1.0 * d), (lambda d: d * (1.0 - 0.1 * d))
top = 1 / (2 * 0.1)
print("true reward peaks at", top, gold(top), gold(9))
assert top == 5 and gold(5) == 2.5 and round(gold(9), 1) == 0.9 and round(60 / 3640 * 100, 1) == 1.6

X = lambda d: 48 + 312 * d / 9
Y = lambda v: 164 - 140 * v / 4
curve = lambda f: "M" + "L".join(f"{X(i / 4):.1f} {Y(f(i / 4)):.1f}" for i in range(37) if f(i / 4) <= 4)
fig = {"proxy": curve(proxy), "gold": curve(gold)}
print(X(5), Y(2.5))
page = open("book/chapters/rlhf.mdx").read()
assert all(p in page for p in fig.values())
