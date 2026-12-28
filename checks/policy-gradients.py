import torch

torch.manual_seed(0)
scores = torch.zeros(3, dtype=torch.double, requires_grad=True)
reward = torch.tensor([1., 0., 0.], dtype=torch.double)

exact, = torch.autograd.grad((scores.softmax(0) * reward).sum(), scores)

picks = torch.multinomial(scores.detach().softmax(0), 20000, replacement=True)
surrogate = (scores.log_softmax(0)[picks] * reward[picks]).mean()
sampled, = torch.autograd.grad(surrogate, scores)
print(exact, sampled)

def update(pick, baseline):
    p = scores.detach().softmax(0)
    return (reward[pick] - baseline) * (torch.eye(3, dtype=torch.double)[pick] - p)

for baseline in (0., 1 / 3):
    updates = torch.stack([update(i, baseline) for i in range(3)])
    print(baseline, updates.mean(0), updates.var(0, correction=0).sum())

assert [round(v, 3) for v in exact.tolist()] == [0.222, -0.111, -0.111]
assert torch.allclose(sampled, exact, atol=0.01)
p = scores.detach().softmax(0)
var = {}
for name, r in (("small", reward), ("shifted", reward + 10)):
    reward = r
    for b in (0., (p * r).sum().item()):
        u = torch.stack([update(i, b) for i in range(3)])
        torch.testing.assert_close((p[:, None] * u).sum(0), exact)
        var[name, round(b, 2)] = (p[:, None] * (u - exact).square()).sum().item()
        print(name, "baseline", round(b, 2), "updates", u.round(decimals=2).tolist(), "variance", round(var[name, round(b, 2)], 3))
assert [round(v, 2) for v in var.values()] == [0.15, 0.07, 71.26, 0.07]

# The three updates printed in the chapter, for rewards 11, 10 and 10.
assert [round(v, 2) for v in update(0, 0.).tolist()] == [7.33, -3.67, -3.67]
assert [round(v, 2) for v in update(1, 0.).tolist()] == [-3.33, 6.67, -3.33]
b = 31 / 3
assert [round(v, 2) for v in update(0, b).tolist()] == [0.44, -0.22, -0.22]
assert [round(v, 2) for v in update(1, b).tolist()] == [0.11, -0.22, 0.11]

# General check: random scores and rewards, exact sum against autograd.
for _ in range(20):
    s = torch.randn(6, dtype=torch.double, requires_grad=True); r = torch.randn(6, dtype=torch.double)
    q = s.softmax(0); g, = torch.autograd.grad((q * r).sum(), s); q = q.detach()
    torch.testing.assert_close(g, sum(q[i] * (r[i] - 0.7) * (torch.eye(6, dtype=torch.double)[i] - q) for i in range(6)))
    torch.testing.assert_close(g, q * (r - (q * r).sum()))

# A two token response. All 9 sequences, exact gradient against the summed token form.
first = torch.randn(3, dtype=torch.double, requires_grad=True)
second = torch.randn(3, 3, dtype=torch.double, requires_grad=True)
R = torch.randn(3, 3, dtype=torch.double)
logp = first.log_softmax(0)[:, None] + second.log_softmax(1)
want = torch.autograd.grad((logp.exp() * R).sum(), (first, second), retain_graph=True)
have = torch.autograd.grad((logp.exp().detach() * R * logp).sum(), (first, second))
for w, h in zip(want, have): torch.testing.assert_close(w, h)

# Five steps of ascent raise the average reward.
s = torch.zeros(3, dtype=torch.double); r = torch.tensor([1., 0., 0.], dtype=torch.double)
for _ in range(5): q = s.softmax(0); s = s + q * (r - (q * r).sum())
print("average reward after five exact steps", (s.softmax(0) * r).sum().item())
assert round((s.softmax(0) * r).sum().item(), 2) == 0.74
