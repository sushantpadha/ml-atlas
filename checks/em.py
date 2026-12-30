import math
import torch

torch.set_default_dtype(torch.double)
x = torch.tensor([1., 3., 4., 6.])

def likelihood(m):
    return (torch.logsumexp(-(x[:, None] - m) ** 2 / 2, 1) - 0.5 * math.log(2 * math.pi) - math.log(2)).sum().item()

def share(m, t=1.0):
    return (-(x[:, None] - m) ** 2 / (2 * t)).softmax(1)

m, rows = torch.tensor([3., 4.]), []
first = share(m)[:, 1]
for _ in range(60):
    rows.append((m.tolist(), likelihood(m)))
    q = share(m)
    m = (q * x[:, None]).sum(0) / q.sum(0)
last = share(m)[:, 1]
for r in rows[:3] + rows[-1:]:
    print([round(v, 2) for v in r[0]], round(r[1], 2))
print("gull shares", first, last)
assert [[round(v, 2) for v in r[0]] + [round(r[1], 2)] for r in rows[:3] + rows[-1:]] == [
    [3.0, 4.0, -9.34], [2.38, 4.62, -8.16], [2.13, 4.87, -8.03], [2.10, 4.90, -8.03]]
assert all(b[1] >= a[1] - 1e-12 for a, b in zip(rows, rows[1:]))
assert [round(100 * v) for v in first.tolist()] == [8, 38, 62, 92] and [round(100 * v) for v in last.tolist()] == [0, 20, 80, 100]

# Board plus gap equals the log likelihood for any shares, and the gap closes at the posterior.
def board(m, q):
    joint = -(x[:, None] - m) ** 2 / 2 - 0.5 * math.log(2 * math.pi) - math.log(2)
    return (q * (joint - q.log())).sum()
torch.manual_seed(0)
q, m = torch.rand(4, 2).softmax(1), torch.tensor([2.5, 4.2])
gap = (q * (q.log() - share(m).log())).sum()
assert gap > 0 and math.isclose(board(m, q).item() + gap.item(), likelihood(m), rel_tol=1e-12)
assert math.isclose(board(m, share(m)).item(), likelihood(m), rel_tol=1e-12)
# The weighted average maximises the board.
g = m.clone().requires_grad_()
best = (q * x[:, None]).sum(0) / q.sum(0)
g = best.clone().requires_grad_()
board(g, q).backward()
assert g.grad.abs().max() < 1e-12

# A vanishing spread gives k-means, which settles at 2 and 5. Equal starts never move.
m = torch.tensor([3., 4.])
for _ in range(20):
    q = share(m, 1e-3)
    m = (q * x[:, None]).sum(0) / q.sum(0)
torch.testing.assert_close(m, torch.tensor([2., 5.]))
same = torch.tensor([3.5, 3.5])
torch.testing.assert_close((share(same) * x[:, None]).sum(0) / share(same).sum(0), same)

# The equal start is a saddle: separating the two averages raises the likelihood.
assert likelihood(torch.tensor([3.4, 3.6])) > likelihood(same)

# Prediction prompt: a fifth bird of wingspan 3.5 joins.
x = torch.tensor([1., 3., 3.5, 4., 6.])
m = torch.tensor([3., 4.])
for _ in range(200):
    q = share(m)
    m = (q * x[:, None]).sum(0) / q.sum(0)
print("with a fifth bird", m, share(m)[2])
assert abs(share(m)[2, 1].item() - 0.5) < 1e-6 and [round(v, 2) for v in m.tolist()] == [2.41, 4.59]

# Two coins: records of 2 and 8 heads in 10 tosses, initial biases 0.4 and 0.6.
heads, bias = torch.tensor([2., 8.]), torch.tensor([.4, .6])
q = (heads[:, None] * bias.log() + (10 - heads[:, None]) * (1 - bias).log()).softmax(1)
new = (q * heads[:, None]).sum(0) / (10 * q.sum(0))
assert math.isclose((q[1, 1] / q[1, 0]).item(), 1.5 ** 6) and round(q[1, 1].item(), 2) == .92
assert [round(v, 2) for v in new.tolist()] == [.25, .75]

fig = {f"{k}{i}": f"{90 * v:.1f}" for k, r in (("s", first.tolist()), ("e", last.tolist())) for i, v in enumerate(r)}
page = open("book/chapters/em.mdx").read()
assert all(p in page for p in fig.values())
torch.set_default_dtype(torch.float)
