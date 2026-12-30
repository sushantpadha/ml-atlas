import torch

eps = 0.2
clip = lambda r, A: min(r * A, max(min(r, 1 + eps), 1 - eps) * A)
print([(r, A, clip(r, A)) for A in (1, -1) for r in (0.5, 1.0, 1.5)])
assert [round(clip(r, 1), 2) for r in (0.5, 1.0, 1.5)] == [0.5, 1.0, 1.2]
assert [round(clip(r, -1), 2) for r in (0.5, 1.0, 1.5)] == [-0.8, -1.0, -1.5]
assert round(0.3 / 0.2, 2) == 1.5

def slope(r, A):
    x = torch.tensor(r, dtype=torch.double, requires_grad=True)
    torch.minimum(x * A, x.clamp(1 - eps, 1 + eps) * A).backward()
    return x.grad.item()
assert [slope(r, 1.) for r in (0.5, 0.9, 1.5)] == [1, 1, 0]
assert [slope(r, -1.) for r in (0.5, 0.9, 1.5)] == [0, -1, -1]

# At the old policy the ratio objective has the policy gradient.
torch.manual_seed(0)
s = torch.randn(5, dtype=torch.double, requires_grad=True)
old = s.detach().log_softmax(0); A = torch.randn(5, dtype=torch.double); y = torch.tensor([0, 3, 3, 1])
ratio = (s.log_softmax(0)[y] - old[y]).exp()
g1, = torch.autograd.grad((ratio * A[y]).mean(), s)
g2, = torch.autograd.grad((s.log_softmax(0)[y] * A[y]).mean(), s)
torch.testing.assert_close(g1, g2)

# Repeated steps on one stale batch: the raw objective runs away, the clipped one stops.
def reuse(clipped, steps=400):
    s = torch.zeros(3, dtype=torch.double, requires_grad=True)
    opt = torch.optim.SGD([s], 0.1)
    for _ in range(steps):
        opt.zero_grad()
        r = s.softmax(0)[0] * 3                       # one sample, answer A, advantage 1
        (-(torch.minimum(r, r.clamp(max=1 + eps)) if clipped else r)).backward()
        opt.step()
    return s.softmax(0)[0].item()
raw, held = reuse(False), reuse(True)
print("probability of A after 400 steps on one sample", raw, held)
assert round(raw, 2) == 0.99 and round(held, 2) == 0.41

# Advantage estimates from a critic, lambda 1 and 0.
r, V, gamma = [0., 0., 1.], [0.5, 0.6, 0.9, 0.], 1.0
delta = [r[t] + gamma * V[t + 1] - V[t] for t in range(3)]
gae = lambda lam: [sum((gamma * lam) ** (k - t) * delta[k] for k in range(t, 3)) for t in range(3)]
print([round(d, 2) for d in delta], gae(1.0))
assert [round(d, 2) for d in delta] == [0.1, 0.3, 0.1] and [round(v, 2) for v in gae(1.0)] == [0.5, 0.4, 0.1]

X = lambda r, off: off + 130 * (r - 0.4) / 1.2
Y = lambda v: 94 - 40 * v
line = lambda A, off: "M" + "L".join(f"{X(r, off):.1f} {Y(clip(r, A)):.1f}" for r in ((0.4, 1.2, 1.6) if A > 0 else (0.4, 0.8, 1.6)))
fig = {"good": line(1, 36), "bad": line(-1, 226)}
print(fig, [round(X(r, o), 1) for o in (36, 226) for r in (0.8, 1, 1.2)], Y(1), Y(-1))
page = open("book/chapters/ppo.mdx").read()
assert all(p in page for p in fig.values())
