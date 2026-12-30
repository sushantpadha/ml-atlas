import torch
from math import isclose

assert 2 + 2 + 4 + 4 + 4 == 16
def state(P, N):
    return 16 * P, 4 * P + 12 * P / N, 2 * P + 14 * P / N, 16 * P / N
got = [round(x, 1) for x in state(7.5, 64)]
assert got == [120.0, 31.4, 16.6, 1.9]
per = state(1, 8)
assert per == (16, 5.5, 3.75, 2)
assert [round(80 / b, 1) for b in per] == [5.0, 14.5, 21.3, 40.0]
assert state(1, 10**9)[1] > 4 and state(1, 10**9)[2] > 2

# stage 1 on four simulated GPUs against one Adam on everything
torch.manual_seed(0)
N, P = 4, 20
target = torch.randn(N, 6, P).double()
def grads(w):
    return [2 * a.T @ (a @ w - 1) / len(a) for a in target]
class Adam:
    def __init__(self, w): self.w, self.m, self.v, self.t = w.clone(), torch.zeros_like(w), torch.zeros_like(w), 0
    def step(self, g, lr=.01):
        self.t += 1
        self.m = .9 * self.m + .1 * g
        self.v = .999 * self.v + .001 * g * g
        self.w = self.w - lr * (self.m / (1 - .9**self.t)) / ((self.v / (1 - .999**self.t)).sqrt() + 1e-8)
start = torch.randn(P).double()
whole, owners = Adam(start), [Adam(p) for p in start.chunk(N)]
weights = start.clone()
for _ in range(10):
    whole.step(sum(grads(whole.w)) / N)
    local = grads(weights)
    pieces = [sum(g.chunk(N)[r] for g in local) / N for r in range(N)]   # reduce-scatter
    clip = sum((p * p).sum() for p in pieces).sqrt()                     # one small all-reduce
    assert isclose(clip, (sum(local) / N).norm(), rel_tol=1e-12)
    for o, g in zip(owners, pieces):
        o.step(g)
    weights = torch.cat([o.w for o in owners])                           # all-gather
torch.testing.assert_close(weights, whole.w)
assert all(o.m.numel() == P // N for o in owners)
# the paper's sizes on 64 GPUs with 32 GB each, in billions of weights
assert [round(32 / b, 1) for b in state(1, 64)[1:]] == [7.6, 14.4, 128.0]
# momentum SGD in mixed precision on 8 GPUs, stage 1: fp32 master and momentum
assert 4 + 8 / 8 == 5
# two GPUs, four weights, one momentum step
w = torch.tensor([1., 2, 3, 4]); g0 = torch.tensor([2., 4, 6, 8]); g1 = torch.tensor([4., 0, 2, 0])
mean = (g0 + g1) / 2
torch.testing.assert_close(mean, torch.tensor([3., 2, 4, 4]))
torch.testing.assert_close(w - .1 * mean, torch.tensor([.7, 1.8, 2.6, 3.6]))

# token rule for stage 3: forward 2Pn against one gather, backward 4Pn against gather and scatter
C, W = 989.5e12, 450e9
assert isclose((2 / W) / (2 / C), (4 / W) / (4 / C)) and round(C / W, -2) == 2200
print("ok")

# 32 billion weights on 80 GB cards
room = 80 / 32
assert min(n for n in range(1, 99) if 2 + 14 / n <= room) == 28
assert min(n for n in range(1, 99) if 16 / n <= room) == 7
