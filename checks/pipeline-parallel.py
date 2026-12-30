import torch

def schedule(S, M):
    """earliest finish of each microbatch on each stage, unit work, one at a time"""
    done = [[0] * M for _ in range(S)]
    for s in range(S):
        for m in range(M):
            before = max(done[s - 1][m] if s else 0, done[s][m - 1] if m else 0)
            done[s][m] = before + 1
    return done[-1][-1]
for S in (1, 2, 4, 8):
    for M in (1, 4, 8, 32):
        assert schedule(S, M) == M + S - 1
busy = lambda S, M: M / (M + S - 1)
assert round(busy(4, 8) * 100) == 73 and round(busy(4, 32) * 100) == 91
assert 4 * 11 - 4 * 8 == 12 and 4 * 11 == 44
assert busy(4, 16) > .84
size = 2048 * 4096 * 2
assert round(size / 1e6) == 17 and round(size / 50e9 * 1e3, 2) == .34
assert round(2 * 7e9 / 4 * 2048 / 989.5e12 * 1e3) == 7
assert 8 * 16 * 128 == 16384 and 4 * 8 == 32
assert schedule(8, 8) / 2 == 7.5 and round(11 / 7.5, 2) == 1.47
assert 4 * 8 / 2 == 16
assert round(1 - 7 / 10, 1) == .3

# gradients added over microbatches equal the full-batch gradient, stage by stage
torch.manual_seed(0)
stages = [torch.nn.Sequential(torch.nn.Linear(6, 6), torch.nn.Tanh()).double() for _ in range(4)]
x, y = torch.randn(8, 6).double(), torch.randn(8, 6).double()
out = x
for s in stages: out = s(out)
full = torch.autograd.grad((out - y).square().mean(), [p for s in stages for p in s.parameters()])
for a, b in zip(x.chunk(4), y.chunk(4)):
    kept, h = [], a
    for s in stages:                               # forward, keep the input of each stage
        kept.append(h); h = s(h).detach()
    g = 2 * (h - b) / y.numel()
    for s, inp in zip(reversed(stages), reversed(kept)):
        inp = inp.clone().requires_grad_()         # recompute the stage, then go backward
        s(inp).backward(g)
        g = inp.grad
for p, q in zip([p for s in stages for p in s.parameters()], full):
    torch.testing.assert_close(p.grad, q)
print("ok")
