import torch
from torch.utils.checkpoint import checkpoint

calls = 0
class Block(torch.nn.Module):
    def __init__(self, d):
        super().__init__()
        self.up, self.down = torch.nn.Linear(d, 4 * d), torch.nn.Linear(4 * d, d)
    def forward(self, x):
        global calls
        calls += 1
        return x + self.down(self.up(x).tanh())

torch.manual_seed(0)
blocks = torch.nn.ModuleList(Block(16).double() for _ in range(6))
data = torch.randn(8, 16, dtype=torch.double)

def grads(replay):
    global calls
    calls, x = 0, data
    for b in blocks:
        x = checkpoint(b, x, use_reentrant=False) if replay else b(x)
    return torch.autograd.grad(x.square().sum(), list(blocks.parameters())), calls

plain, n = grads(False)
again, m = grads(True)
print(n, m, all(torch.allclose(a, b) for a, b in zip(plain, again)))

assert (n, m) == (6, 12) and all(torch.allclose(a, b) for a, b in zip(plain, again))

def simulate(n, k):
    """hold layer inputs, replay groups in reverse, return peak and extra runs"""
    g = n // k
    held = set(range(0, n, g))
    peak, extra = len(held), 0
    for s in reversed(range(0, n, g)):
        for i in range(s + 1, s + g):
            held.add(i)
        extra += g
        peak = max(peak, len(held))
        for i in range(s, s + g):
            held.discard(i)
    return peak, extra
assert simulate(16, 4) == (7, 16) and simulate(16, 16)[0] == 16
for k in (1, 2, 4, 8, 16):
    assert simulate(16, k)[0] == k + 16 // k - 1
    assert simulate(16, k)[0] >= 7
assert min(simulate(100, k)[0] for k in (1, 2, 4, 5, 10, 20, 25, 50, 100)) == 19
assert simulate(12, 1)[0] == 12
assert sum(range(16)) == 120 and 120 / 16 > 7
# ViT estimate
table = 64 * 197 * 768 * 2
assert round(table / 1e6) == 19
assert round(table * 20 * 12 / 1e9, 1) == 4.6
assert round(table * 12 / 1e9, 2) == .23 and round(table * 20 / 1e9, 2) == .39
assert round(table * 32 / 1e9, 1) == .6
assert round((4 / 3 - 1) * 100) == 33
# Scaling Book: 2 * 20 * B * T * D * L
assert round(2 * 20 * 4e6 * 8192 * 64 / 1e12) == 84 and round(2 * 4e6 * 8192 * 64 / 1e12, 1) == 4.2
# attention weights of one block, if stored: 12 heads, float16
assert round(64 * 12 * 197 * 197 * 2 / 1e6) == 60
assert min((k + 400 // k - 1, k) for k in range(1, 401) if 400 % k == 0) == (39, 20)
print("ok")
