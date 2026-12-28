import math
import torch
import torch.nn.functional as F

sig = lambda x: 1 / (1 + math.exp(-x))
print([(g, round(sig(g), 3), round(-math.log(sig(g)), 3)) for g in (-2, 0, 1, 2, 4)])
assert [round(sig(g), 2) for g in (-2, 0, 1, 2, 4)] == [0.12, 0.5, 0.73, 0.88, 0.98]
assert [round(-math.log(sig(g)), 2) for g in (-2, 0, 1, 2, 4)] == [2.13, 0.69, 0.31, 0.13, 0.02]

r = torch.tensor([1.5, 0.5], dtype=torch.double, requires_grad=True)
F.softplus(-(r[0] - r[1])).backward()
print("gradient", r.grad)
assert [round(v, 2) for v in r.grad.tolist()] == [-0.27, 0.27]
shift = torch.tensor([101.5, 100.5], dtype=torch.double)
assert math.isclose(sig((shift[0] - shift[1]).item()), sig(1))

# Fit scores to a ranking of four answers. Six pairs come from one ranking.
pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
assert len(pairs) == 6 and math.comb(9, 2) == 36
# With judges who agree 73 percent of the time the best gap is one unit.
print("best gap for 72.6 percent agreement", math.log(0.726 / 0.274))
assert round(math.log(0.726 / 0.274), 2) == 0.97

# A cycle a > b > c > a cannot be fitted. The best scores are equal and the loss stays at log 2.
s = torch.zeros(3, requires_grad=True)
with torch.no_grad(): s += torch.tensor([1., 0., -1.])
opt = torch.optim.SGD([s], 0.5)
for _ in range(500):
    opt.zero_grad()
    loss = sum(F.softplus(-(s[i] - s[j])) for i, j in ((0, 1), (1, 2), (2, 0))) / 3
    loss.backward(); opt.step()
print("cycle loss", loss.item(), s.tolist())
assert abs(loss.item() - math.log(2)) < 1e-4
