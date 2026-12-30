import torch
from torch.nn.functional import gelu

C, W = 989.5e12, 450e9
assert round(28672 / (C / W)) == 13 and int(28672 / (C / 370e9)) == 10 and round(28672 / (C / 370e9)) == 11

assert round(4 * 4096 * 8192 * 28672 / 8 / C * 1e3, 2) == .49
sent = 2 * 7 / 8 * 2 * 4096 * 8192
assert round(sent / 1e6) == 117 and round(sent / W * 1e3, 2) == .26

torch.manual_seed(0)
n, d, F, Y = 7, 12, 32, 4
X = torch.randn(n, d, dtype=torch.double, requires_grad=True)
W1 = torch.randn(d, F, dtype=torch.double, requires_grad=True)
W2 = torch.randn(F, d, dtype=torch.double, requires_grad=True)
whole = gelu(X @ W1) @ W2
A, B = W1.chunk(Y, dim=1), W2.chunk(Y, dim=0)
parts = [gelu(X @ a) @ b for a, b in zip(A, B)]
torch.testing.assert_close(sum(parts), whole)
g = torch.randn_like(whole)
want = torch.autograd.grad((whole * g).sum(), (X, W1, W2))
# every GPU backpropagates the same output gradient through its own slices
dX = 0
for y in range(Y):
    x = X.detach().requires_grad_()
    a, b = A[y].detach().requires_grad_(), B[y].detach().requires_grad_()
    gx, ga, gb = torch.autograd.grad((gelu(x @ a) @ b * g).sum(), (x, a, b))
    torch.testing.assert_close(ga, want[1].chunk(Y, 1)[y])
    torch.testing.assert_close(gb, want[2].chunk(Y, 0)[y])
    dX = dX + gx                       # the all-reduce of the backward pass
torch.testing.assert_close(dX, want[0])
# the wrong cut needs a sum before the nonlinearity
rows = [x @ w for x, w in zip(X.chunk(Y, 1), W1.chunk(Y, 0))]
torch.testing.assert_close(gelu(sum(rows)), gelu(X @ W1))
assert not torch.allclose(sum(map(gelu, rows)), gelu(X @ W1))
# heads
h, dh = 4, 3
Q, K, V, O = (torch.randn(d, h * dh, dtype=torch.double) for _ in range(4)); O = O.T
def heads(q, k, v, o, count):
    split = lambda m: (X @ m).view(n, count, dh).transpose(0, 1)
    y = (split(q) @ split(k).mT / dh**.5).softmax(-1) @ split(v)
    return y.transpose(0, 1).reshape(n, -1) @ o
full = heads(Q, K, V, O, h)
half = [heads(*m, h // 2) for m in zip(Q.chunk(2, 1), K.chunk(2, 1), V.chunk(2, 1), O.chunk(2, 0))]
torch.testing.assert_close(sum(half), full)
# cross-entropy over a split vocabulary with one maximum and one sum per token
s, t = torch.randn(n, 20).double() * 50, torch.randint(20, (n,))
m = torch.stack([p.amax(1) for p in s.chunk(Y, 1)]).amax(0)
z = sum((p - m[:, None]).exp().sum(1) for p in s.chunk(Y, 1))
# the target's score lives on one GPU; the others contribute zero to a third sum
target = sum(torch.where((t >= 5 * y) & (t < 5 * y + 5), p[torch.arange(n), (t - 5 * y).clamp(0, 4)], 0.)
             for y, p in enumerate(s.chunk(Y, 1)))
loss = (m + z.log() - target).mean()
torch.testing.assert_close(loss, torch.nn.functional.cross_entropy(s, t))
print("ok")
