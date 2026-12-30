import math
import torch

words = ["late", "refund", "when", "ticket"]
complaint = torch.tensor([8., 5., 2., 5.], dtype=torch.double)
question = torch.tensor([2., 0., 8., 5.], dtype=torch.double)
a, b = (complaint + 1) / 12, (question + 1) / 12
x = torch.tensor([1., 1., 1., 0.], dtype=torch.double)
parts = x * (a / b).log() + (1 - x) * ((1 - a) / (1 - b)).log()
total = parts.sum()
print(dict(zip(words, parts.tolist())), total.item(), torch.sigmoid(total).item())
assert [round(v, 2) for v in parts.tolist()] == [1.10, 1.79, -1.10, 0.0]
assert math.isclose(total.exp().item(), 6) and round(torch.sigmoid(total).item(), 2) == 0.86

# The same score as a linear function of presence.
w = (a * (1 - b) / (b * (1 - a))).log()
offset = ((1 - a) / (1 - b)).log().sum()
for m in range(16):
    v = torch.tensor([float(m >> j & 1) for j in range(4)], dtype=torch.double)
    p1, p0 = (torch.where(v > 0, t, 1 - t).prod() for t in (a, b))
    assert math.isclose((p1 / p0).log().item(), (offset + v @ w).item(), abs_tol=1e-12)

# Without smoothing one zero decides.
assert (question / 10)[1] == 0

# Repeated evidence.
table = {c: (2 * 3**c, round(2 * 3**c / (1 + 2 * 3**c), 3)) for c in (1, 2, 3, 5)}
print(table)
assert table == {1: (6, 0.857), 2: (18, 0.947), 3: (54, 0.982), 5: (486, 0.998)}

# A copy can move a message across one half: "late" and "when" present, "refund" absent.
z = torch.tensor([1., 0., 1., 0.], dtype=torch.double)
s = (offset + z @ w).item()
assert s < 0 < s + math.log(3)

# Nine questions for each complaint.
odds = 6 / 9
assert round(1 / (1 + odds), 2) == 0.6

# Prediction prompt: the message does not mention being late.
y = torch.tensor([0., 1., 1., 0.], dtype=torch.double)
s = (offset + y @ w).item()
print("without late", math.exp(s), torch.sigmoid(torch.tensor(s)).item())
assert math.isclose(math.exp(s), 2 / 3) and round(1 / (1 + math.exp(-s)), 2) == 0.4

# Add-one smoothing is the posterior mean under a uniform prior (here 0 of 10 messages).
t = torch.linspace(0, 1, 100001, dtype=torch.double)
post = (1 - t) ** 10
assert math.isclose((torch.trapezoid(t * post, t) / torch.trapezoid(post, t)).item(), 1 / 12, rel_tol=1e-6)
assert all(round(6 * 3 ** (k - 1)) == 2 * 3**k for k in (1, 2, 3, 5))

U = 62
f = lambda v: f"{v:.1f}"
fig = {"late": f(U * math.log(3)), "refund": f(U * math.log(6)), "total": f(U * math.log(6)), "when": f(U * math.log(3)),
       "wx": f(196 - U * math.log(3)), "lx": f(202 + U * math.log(3)), "rx": f(202 + U * math.log(6)), "tx": f(202 + U * math.log(6)), "wt": f(190 - U * math.log(3))}
page = open("book/chapters/naive-bayes.mdx").read()
assert all(p in page for p in fig.values())
