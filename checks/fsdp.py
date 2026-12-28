import torch
from math import isclose

P, L, N, C, W = 7e9, 32, 8, 989.5e12, 450e9
layer = P / L
assert 16 * P / N == 14e9 and 16 * P == 112e9
assert round(2 * layer / 1e9, 2) == .44 and round(3 * 2 * layer / 1e9, 1) == 1.3
assert 2 * P == 14e9
gather = 2 * layer * (N - 1) / N / W
comp = lambda n: 2 * layer * n / C
assert round(gather * 1e3, 2) == .85 and round(comp(4096) * 1e3, 1) == 1.8 and round(comp(1024) * 1e3, 2) == .45

def forward(layers, n, early):
    link = gpu = 0
    for i in range(layers):
        ask = gpu if not early or i == 0 else started
        link = max(link, ask) + gather
        started = max(gpu, link)
        gpu = started + comp(n)
    return gpu
assert round(forward(4, 4096, False) * 1e3, 1) == 10.6 and round(forward(4, 4096, True) * 1e3, 1) == 8.1
wait = lambda n, early: (forward(L, n, early) - L * comp(n)) * 1e3
assert round(wait(4096, False)) == 27 and round(wait(4096, True), 2) == .85
assert wait(1024, True) > 10
assert round(C / W, -2) == 2200 and round(C / 400e9, -2) == 2500
assert round(173 / 312, 2) == .55 and round(186 / 312, 2) == .60
assert 16 * P / 2 == 56e9 and 22 < 80 - 56 - 1.3 < 23

# one sharded step on four simulated GPUs, one layer unsharded at a time
torch.manual_seed(0)
N, D = 4, 8
shapes = [(D, D)] * 3
full = [torch.randn(s).double() / 3 for s in shapes]
xs = [torch.randn(5, D).double() for _ in range(N)]
ref = [w.clone().requires_grad_() for w in full]
def net(ws, x):
    for w in ws:
        x = torch.tanh(x @ w)
    return (x**2).mean()
(sum(net(ref, x) for x in xs) / N).backward()

shards = [list(w.flatten().chunk(N)) for w in full]    # shards[layer][gpu]
live = peak = 0
def take(i):
    global live, peak
    live += 1; peak = max(peak, live)
    return torch.cat(shards[i]).view(shapes[i])
def drop():
    global live
    live -= 1
acts = [[x] for x in xs]
for i in range(3):
    w = take(i)
    for a in acts:
        a.append(torch.tanh(a[-1] @ w))
    drop()
back = [2 * a[-1] / a[-1].numel() for a in acts]
for i in reversed(range(3)):
    w, local = take(i), []
    for r in range(N):
        d = back[r] * (1 - acts[r][i + 1]**2)
        local.append((acts[r][i].T @ d).flatten())
        back[r] = d @ w.T
    drop()
    mine = [sum(g.chunk(N)[r] for g in local) / N for r in range(N)]    # reduce-scatter
    torch.testing.assert_close(torch.cat(mine).view(shapes[i]), ref[i].grad)
    shards[i] = [s - .1 * g for s, g in zip(shards[i], mine)]
assert peak == 1
for s, w, r in zip(shards, full, ref):
    torch.testing.assert_close(torch.cat(s).view(D, D), w - .1 * r.grad)
print("ok")
