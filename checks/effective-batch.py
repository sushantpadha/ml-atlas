import torch
from torch.nn.functional import cross_entropy, normalize

def clip_loss(a, b, scale=10.):
    s = scale * normalize(a, dim=1) @ normalize(b, dim=1).T
    y = torch.arange(len(s))
    return (cross_entropy(s, y) + cross_entropy(s.T, y)) / 2

def cached_step(f, h, x, t, size):
    with torch.no_grad():
        a = torch.cat([f(m) for m in x.split(size)])
        b = torch.cat([h(m) for m in t.split(size)])
    a.requires_grad_(), b.requires_grad_()
    ga, gb = torch.autograd.grad(clip_loss(a, b), (a, b))
    for m, g in zip(x.split(size), ga.split(size)):
        (f(m) * g).sum().backward()
    for m, g in zip(t.split(size), gb.split(size)):
        (h(m) * g).sum().backward()

torch.manual_seed(0)
tower = lambda d: torch.nn.Sequential(
    torch.nn.Linear(d, 32), torch.nn.GELU(), torch.nn.Linear(32, 16)).double()
f, h = tower(12), tower(9)
x, t = torch.randn(32, 12).double(), torch.randn(32, 9).double()
clip_loss(f(x), h(t)).backward()
full = f[0].weight.grad.clone()
f.zero_grad(), h.zero_grad()
cached_step(f, h, x, t, 8)
print(torch.allclose(full, f[0].weight.grad))

import math
assert torch.allclose(full, f[0].weight.grad)
for size in (1, 5, 32):
    f.zero_grad(), h.zero_grad(); cached_step(f, h, x, t, size)
    assert torch.allclose(full, f[0].weight.grad)
# plain accumulation gives another gradient
f.zero_grad(), h.zero_grad()
for m, n in zip(x.split(8), t.split(8)):
    (clip_loss(f(m), h(n)) / 4).backward()
plain = f[0].weight.grad
print("relative difference of plain accumulation", ((plain - full).norm() / full.norm()).item())
assert not torch.allclose(full, plain, rtol=.1)
assert 4 * 8 * 8 == 256 and 32 * 32 == 1024 and 1024 / 256 == 4
assert round(math.log(8), 2) == 2.08 and round(math.log(32), 2) == 3.47
for n in (8, 32):
    s = torch.zeros(n, n)
    assert abs(cross_entropy(s, torch.arange(n)).item() - math.log(n)) < 1e-5
assert round(32 * 512 * 2 * 4 / 1e3) == 131
# captions from other microbatches as constants: image gradients exact, caption ones not
a, b = f(x).detach().requires_grad_(), h(t).detach().requires_grad_()
ga, gb = torch.autograd.grad(clip_loss(a, b), (a, b))
part = torch.zeros_like(gb)
for i in range(0, 32, 8):
    mask = torch.zeros(32, 1).double(); mask[i:i+8] = 1
    b2 = (b * mask + (b * (1 - mask)).detach())
    rows = 10. * normalize(a[i:i+8].detach(), dim=1) @ normalize(b2, dim=1).T
    part += torch.autograd.grad(cross_entropy(rows, torch.arange(i, i + 8), reduction="sum") / 64, b)[0]
rowloss = cross_entropy(10. * normalize(a.detach(), dim=1) @ normalize(b, dim=1).T, torch.arange(32)) / 2
assert not torch.allclose(part, torch.autograd.grad(rowloss, b)[0], rtol=.01)
print("ok")
