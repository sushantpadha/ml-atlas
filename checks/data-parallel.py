import copy
import torch

C, W = 989.5e12, 450e9
assert round(C / W, -2) == 2200 and round(C / 400e9, -2) == 2500
P = 7e9
assert 2 * 2 * P == 28e9 and round(28e9 / W * 1e3) == 62
for size in (1e9, 7e9, 70e9):                    # the model size cancels
    n = C / W
    assert abs(4 * size * n / C - 4 * size / W) < 1e-9 * size / W
assert 8 * 16 * 128 == 16384 and 2 * 7 / 8 * 14 == 24.5
assert 2 * 7 / 8 == 1.75 and round(2 * 8 / 9, 2) == 1.78 and round(24.5e9 / W * 1e3) == 54
assert round(7 / 8 * C / W, -2) == 1900
assert 8 * 16 == 128 and round(C / 400e9 / 16, -1) == 150
assert 16 * 7 == 112 and 16e6 / 16000 == 1000 and 2200 * 1000 == 2.2e6

torch.manual_seed(0)
model = torch.nn.Sequential(torch.nn.Linear(6, 16), torch.nn.GELU(), torch.nn.Linear(16, 1)).double()
x, y = torch.randn(24, 6).double(), torch.randn(24, 1).double()
def gradient(net, a, b):
    net.zero_grad()
    (net(a) - b).square().mean().backward()
    return [p.grad.clone() for p in net.parameters()]
def update(net, grads):
    with torch.no_grad():
        for p, g in zip(net.parameters(), grads):
            p -= .1 * g

single, copies = copy.deepcopy(model), [copy.deepcopy(model) for _ in range(3)]
for _ in range(5):
    update(single, gradient(single, x, y))
    local = [gradient(c, a, b) for c, a, b in zip(copies, x.chunk(3), y.chunk(3))]
    average = [sum(g) / 3 for g in zip(*local)]              # the all-reduce
    for c in copies:
        update(c, average)
for c in copies:
    for p, q in zip(c.parameters(), single.parameters()):
        torch.testing.assert_close(p, q)
# unequal shares need weights
sizes = [12, 8, 4]
local = [gradient(single, a, b) for a, b in zip(x.split(sizes), y.split(sizes))]
want = gradient(single, x, y)
for g, w in zip(zip(*local), want):
    torch.testing.assert_close(sum(s * v for s, v in zip(sizes, g)) / 24, w)
assert not torch.allclose(sum(v[0] for v in local) / 3, want[0])
print("ok")
