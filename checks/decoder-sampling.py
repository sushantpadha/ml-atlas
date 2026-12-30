import torch

p = torch.tensor([0.5, 0.25, 0.125, 0.0625, 0.0625], dtype=torch.double)
s = p.log() + 3.0
r = lambda t: [round(v, 3) for v in t.tolist()]

def cut(q, share):
    order = q.argsort(descending=True, stable=True)
    before = q[order].cumsum(0) - q[order]
    keep = torch.zeros_like(q, dtype=torch.bool)
    keep[order[before < share - 1e-12]] = True
    return torch.where(keep, q, 0.0) / q[keep].sum()

cold, hot = (s / 0.5).softmax(0), (s / 2).softmax(0)
top2 = torch.where(p >= 0.25, p, 0.0) / 0.75
nucleus = cut(p, 0.8)
for name, row in [("cold", cold), ("hot", hot), ("top 2", top2), ("top p", nucleus)]:
    print(name, r(row))
assert r(cold) == [0.744, 0.186, 0.047, 0.012, 0.012]
assert r(hot) == [0.343, 0.243, 0.172, 0.121, 0.121]
assert r(top2) == [0.667, 0.333, 0, 0, 0] and r(nucleus) == [0.571, 0.286, 0.143, 0, 0]
torch.testing.assert_close(cold, p**2 / (p**2).sum())
torch.testing.assert_close(hot, p**0.5 / (p**0.5).sum())
assert round((hot[0] / hot[1]).item(), 2) == 1.41 and round((cold[0] / cold[1]).item(), 6) == 4
assert round(hot[:3].sum().item(), 3) == 0.757
assert (cut(hot, 0.8) > 0).sum() == 4 and (nucleus > 0).sum() == 3
assert (p >= 0.2 * p.max()).sum() == 3
assert (cut(torch.tensor([0.9, 0.05, 0.05]), 0.8) > 0).sum() == 1

assert abs(50_000 * 0.000002 - 0.1) < 1e-12 and round(1 - 0.9**50, 3) == 0.995
assert (s / 0.01).softmax(0)[0] > 0.999999
# Prediction prompt: the nucleus at p = 0.75.
assert (cut(p, 0.75) > 0).sum() == 2

# Tempering each token of the two-step tree is not tempering its four sequences.
assert round(0.6**2 / (0.6**2 + 0.4**2), 2) == 0.69
a, b = 2 * 0.30**2, 0.36**2 + 0.04**2
assert round(a / (a + b), 2) == 0.58
assert round(1 - (1 - 1e-4) ** 5000, 2) == 0.39
