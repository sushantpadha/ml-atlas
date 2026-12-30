import torch

gate, content = torch.tensor([2., 0., -2.]), torch.tensor([1., 3., 2.])
silu = torch.nn.functional.silu(gate)
r = lambda t: [round(v, 3) for v in t.tolist()]
print(r(silu), r(silu * content))
assert r(silu) == [1.762, 0.0, -0.238] and r(silu * content) == [1.762, 0.0, -0.477]
torch.testing.assert_close(silu, gate / (1 + (-gate).exp()))

d = 768
assert 3 * d * (2 * 4 * d // 3) == 2 * d * 4 * d == 8 * d * d
assert 2 * 4 * d // 3 == 2048 and 4 * d == 3072
big = 3 * 4096 * 14336
print(big, big / (8 * 4096**2))
assert big == 176_160_768 and round(100 * (big / (8 * 4096**2) - 1)) == 31 and 14336 / 4096 == 3.5
assert 1.636 < 1.648 < 1.677

torch.manual_seed(0)
x, W, V = torch.randn(2, 4), torch.randn(4, 6), torch.randn(4, 6)
f = lambda t, a, b: torch.nn.functional.silu(t @ a) * (t @ b)
assert not torch.allclose(f(x, W, V), f(x, V, W))
bilinear = lambda t: (t @ W) * (t @ V)
torch.testing.assert_close(bilinear(2 * x), 4 * bilinear(x))

# Two units give an exact product, and the gate is bounded below.
silu_fn = torch.nn.functional.silu
p, q = torch.randn(2, 100, dtype=torch.double)
torch.testing.assert_close(silu_fn(p) * q - silu_fn(-p) * q, p * q)
assert round(silu_fn(torch.linspace(-5, 0, 100001)).min().item(), 2) == -0.28
