"""A network that carries a feature it never uses."""

import torch

torch.manual_seed(0)
n = 4000
shape, colour = torch.randint(0, 2, (2, n)).float()
x = torch.stack([2 * shape - 1, 2 * colour - 1], 1)

# Two hidden units. The output reads only the first.
h = x + 0.3 * torch.randn(n, 2)
out = lambda h: 3 * h[:, 0]
answer = (out(h) > 0).float()
assert (answer == shape).float().mean() > 0.99


def probe(h, y):
    X = torch.cat([h, torch.ones(len(h), 1)], 1)
    w = torch.linalg.lstsq(X[:2000], (2 * y[:2000] - 1)[:, None]).solution
    return ((X[2000:] @ w)[:, 0] > 0).float().eq(y[2000:]).float().mean().item()


print("probe shape", probe(h, shape), "colour", probe(h, colour))
assert probe(h, shape) > 0.99 and probe(h, colour) > 0.99

flip = torch.randperm(n)
changed = {}
for i, name in enumerate(["shape", "colour"]):
    g = h.clone()
    g[:, i] = h[flip, i]
    changed[name] = (((out(g) > 0).float()) != answer).float().mean().item()
print("answers changed by swapping", changed)
assert abs(changed["shape"] - 0.5) < 0.02 and changed["colour"] == 0

# Clean, broken and patched runs on one example.
clean, broken = torch.tensor([[1.1, -0.9]]), torch.tensor([[-0.2, 0.8]])
p = lambda h: torch.sigmoid(out(h)).item()
patched = {i: broken.clone() for i in (0, 1)}
for i in patched: patched[i][0, i] = clean[0, i]
print("clean", p(clean), "broken", p(broken), "patched", {i: p(v) for i, v in patched.items()})
assert round(p(clean), 2) == 0.96 and round(p(broken), 2) == 0.35
assert round(p(patched[0]), 2) == 0.96 and round(p(patched[1]), 2) == 0.35

# A third unit that is always zero and that the output reads. Exchanging only the
# part of h along (colour + third) / sqrt(2) switches it on (Makelov et al.).
h3 = torch.cat([h, torch.zeros(n, 1)], 1)
out3 = lambda h: 3 * h[:, 0] + 6 * h[:, 2]
assert torch.equal((out3(h3) > 0).float(), answer)
v = torch.tensor([0.0, 1.0, 1.0]) / 2**0.5
swaps = {
    "colour": torch.stack([h3[:, 0], h3[flip, 1], h3[:, 2]], 1),
    "third": torch.stack([h3[:, 0], h3[:, 1], h3[flip, 2]], 1),
    "direction": h3 + ((h3[flip] - h3) @ v)[:, None] * v,
}
moved = {k: ((out3(g) > 0).float() != answer).float().mean().item() for k, g in swaps.items()}
print("dormant pathway", moved)
assert moved["colour"] == 0 and moved["third"] == 0 and abs(moved["direction"] - 0.26) < 0.02

# Three features in two dimensions. Each can be read when only one is on.
angle = torch.tensor([90.0, 210.0, 330.0]).deg2rad()
W = torch.stack([angle.cos(), angle.sin()], 1)
G = W @ W.T
print("overlaps", G)
assert torch.allclose(G, 1.5 * torch.eye(3) - 0.5, atol=1e-6)
one, two = torch.tensor([1.0, 0, 0]) @ G, torch.tensor([1.0, 1, 0]) @ G
print("one on", one, "two on", two)
assert torch.allclose(one.relu(), torch.tensor([1.0, 0, 0]), atol=1e-6)
assert torch.allclose(two.relu(), torch.tensor([0.5, 0.5, 0]), atol=1e-6)
assert torch.allclose(one, torch.tensor([1, -0.5, -0.5]), atol=1e-6)
assert torch.allclose(two, torch.tensor([0.5, 0.5, -1.0]), atol=1e-6)

# Selectivity of the probes reported by Hewitt and Liang.
assert round(97.2 - 71.2, 1) == 26.0 and round(97.3 - 92.8, 1) == 4.5
