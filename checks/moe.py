import math
import torch

s = torch.tensor([2., 1., 0., -1.])
top, who = s.topk(2)
share = top.softmax(0)
y = (share * torch.tensor([3., 5.])).sum().item()
print(share, y)
assert who.tolist() == [0, 1] and [round(v, 3) for v in share.tolist()] == [0.731, 0.269] and round(y, 2) == 3.54

d, hidden, layers, vocab = 4096, 14336, 32, 32000
expert = 3 * d * hidden
attention = layers * (2 * d * d + 2 * d * 8 * 128)
tables = 2 * vocab * d
stored = [8 * layers * expert, attention, tables]
used = [2 * layers * expert, attention, tables]
bn = lambda v: round(v / 1e9, 1)
print([bn(v) for v in stored], bn(sum(stored)), [bn(v) for v in used], bn(sum(used)))
assert expert == 176_160_768
assert [bn(v) for v in stored] == [45.1, 1.3, 0.3] and bn(sum(stored)) == 46.7
assert [bn(v) for v in used] == [11.3, 1.3, 0.3] and bn(sum(used)) == 12.9
assert round(sum(stored) / 1e9) == 47 and round(sum(used) / 1e9) == 13

f, P = torch.tensor([.75, .25, 0, 0]), torch.tensor([.5, .3, .1, .1])
assert round(4 * (f * P).sum().item(), 6) == 1.8
even = torch.full((4,), 0.25)
assert 4 * (even * even).sum() == 1
assert max(6 - 3, 0) == 3 and 8 / 4 * 1.5 == 3

# The balancing gradient reaches the router through P, scaled by f.
torch.manual_seed(0)
scores = torch.randn(8, 4, requires_grad=True)
probs = scores.softmax(-1)
load = torch.nn.functional.one_hot(probs.argmax(-1), 4).float().mean(0)
grad, = torch.autograd.grad(4 * (load * probs.mean(0)).sum(), probs)
torch.testing.assert_close(grad, (4 * load / 8).expand(8, 4))

# Routing by groups of tokens equals the formula per token.
x, W = torch.randn(6, 4), torch.randn(4, 3)
experts = [torch.randn(4, 4) for _ in range(3)]
val, idx = (x @ W).topk(2, -1)
gate = torch.zeros(6, 3).scatter(1, idx, val.softmax(-1))
out = torch.zeros(6, 4)
for e, M in enumerate(experts):
    rows = gate[:, e] > 0
    out[rows] += gate[rows, e, None] * torch.tanh(x[rows] @ M)
want = torch.stack([sum(gate[t, e] * torch.tanh(x[t] @ experts[e]) for e in idx[t].tolist()) for t in range(6)])
torch.testing.assert_close(out, want)


# Tokens that overflow under uniform random routing at mean load 64.
def overflow(mean, capacity):
    n = torch.arange(1000, dtype=torch.double)
    p = (n * math.log(mean) - mean - torch.lgamma(n + 1)).exp()
    return (p * (n - capacity).clamp(min=0)).sum().item() / mean


assert round(100 * overflow(64, 64), 1) == 5.0 and round(100 * overflow(64, 80), 2) == 0.13
assert abs(overflow(64, 64) * math.sqrt(2 * math.pi * 64) - 1) < 0.01
assert 13 * 2 == 26 and 47 * 2 == 94
