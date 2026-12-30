import math
import torch

terns = torch.tensor([[-0.9, 0.4], [0.2, -1.1], [-1.0, -0.9], [1.3, -0.4]])
gulls = torch.tensor([[0.5, 0.3], [2.0, 1.1], [2.3, -0.8], [0.9, 1.7], [-0.4, 1.8], [-2.2, 1.0]])
album = torch.cat([terns, gulls])
label = torch.tensor([1] * 4 + [0] * 6)
order = album.norm(dim=1).argsort()
votes = {k: label[order[:k]].sum().item() for k in (1, 3, 10)}
print("terns among the closest", votes)
assert votes == {1: 0, 3: 2, 10: 4}

# One and three neighbours drawn from the mixture at the query.
one = lambda p: 2 * p * (1 - p)
rare = lambda p: 3 * p * p * (1 - p) + p**3
three = lambda p: rare(p) * (1 - p) + (1 - rare(p)) * p
print("errors at p = 0.1", one(0.1), rare(0.1), three(0.1))
assert round(one(0.1), 2) == 0.18 and round(rare(0.1), 3) == 0.028 and round(three(0.1), 3) == 0.122
assert all(one(p / 100) <= 2 * p / 100 and p / 100 <= three(p / 100) <= one(p / 100) + 1e-12 for p in range(51))
torch.manual_seed(0)
draw = torch.rand(400000, 4) < 0.1
assert abs((draw[:, 0] != draw[:, 1]).float().mean().item() - 0.18) < 3e-3
assert abs((draw[:, 0] != (draw[:, 1:].sum(1) > 1)).float().mean().item() - 0.122) < 3e-3

# Large-sample bound over random mixtures of inputs, two and several classes.
torch.manual_seed(1)
for M in (2, 3, 6):
    eta = torch.distributions.Dirichlet(torch.full((M,), 0.3)).sample((5000,)).double()
    for w in (torch.ones(5000), torch.rand(5000) ** 4):
        w = w.double() / w.sum()
        best = (w * (1 - eta.max(1).values)).sum()
        one_nn = (w * (1 - eta.square().sum(1))).sum()
        assert best <= one_nn <= best * (2 - M / (M - 1) * best) + 1e-12
assert math.isclose(one(0.05), 0.095)
five = lambda p: sum(math.comb(5, i) * p**i * (1 - p) ** (5 - i) for i in (3, 4, 5))
assert round(five(0.1) * 0.9 + (1 - five(0.1)) * 0.1, 3) == 0.107
assert round(0.1 ** (1 / 10), 2) == 0.79

# The expanded square, and the dot product for unit rows.
Q, X = torch.randn(5, 8, dtype=torch.double), torch.randn(40, 8, dtype=torch.double)
D = Q.square().sum(1, keepdim=True) - 2 * Q @ X.T + X.square().sum(1)
torch.testing.assert_close(D, torch.cdist(Q, X) ** 2)
Q, X = (torch.nn.functional.normalize(t, dim=1) for t in (Q, X))
assert (torch.cdist(Q, X).argsort(1)[:, :5] == (Q @ X.T).argsort(1, descending=True)[:, :5]).all()

# Units decide who is close. Columns are wingspan in centimetres and weight.
bird, a, b = torch.tensor([90., 0.50]), torch.tensor([95., 0.52]), torch.tensor([91., 0.90])
near_kg = (a - bird).norm() < (b - bird).norm()
g = torch.tensor([1., 1000.])
near_g = ((a - bird) * g).norm() < ((b - bird) * g).norm()
assert not near_kg and near_g
assert 1e8 * 1e3 == 1e11

# Prediction prompt: five voters.
print("terns among five", label[order[:5]].sum().item())
assert label[order[:5]].sum() == 4

S = 58
P = lambda pts: "[" + ",".join(f"[{180 + S * x:.0f},{124 - S * y:.0f}]" for x, y in pts.tolist()) + "]"
R = album.norm(dim=1).sort().values
fig = {"terns": P(terns), "gulls": P(gulls), "r1": f"{S * R[0]:.1f}", "r3": f"{S * R[2]:.1f}"}
page = open("book/chapters/nearest-neighbours.mdx").read()
assert all(p in page for p in fig.values())
