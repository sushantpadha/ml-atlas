"""Numbers and derivations of book/chapters/chain.mdx."""

from pathlib import Path

import torch

# --- sample from the page -----------------------------------------------------

import torch
from torch.func import jvp

x = torch.tensor([2., 1.], dtype=torch.double)
W = torch.tensor([[1., -1.], [2., 1.], [-1., 1.]], dtype=torch.double)
E = torch.tensor([[1., 0.], [0., 0.], [0., 1.]], dtype=torch.double)

def loss(W):                                   # W: [3, 2]
    return 0.5 * (torch.relu(W @ x).sum() - 4) ** 2

value, change = jvp(loss, (W,), (E,))          # change = DL(W)[E]
print(value.item(), change.item())
for t in (0.1, 2.0):                           # step, true loss, prediction
    print(t, loss(W + t * E).item(), (value + t * change).item())

# --- checks -------------------------------------------------------------------

assert (value.item(), change.item()) == (2, 4)
z = W @ x
assert z.tolist() == [1, 5, -1] and torch.relu(z).sum().item() == 6
assert (E @ x).tolist() == [2, 0, 1] and ((z > 0) * (E @ x)).tolist() == [2, 0, 0]

L = lambda t: loss(W + t * E).item()
for t in (0.0, 0.1, 0.5, 1.0):
    assert abs(L(t) - (2 + 4 * t + 2 * t * t)) < 1e-12
for t in (1.0, 1.5, 2.0):
    assert abs(L(t) - (1 + 3 * t) ** 2 / 2) < 1e-12
assert abs(L(0.1) - 2.42) < 1e-12 and L(2) == 24.5
assert (2 + 4 * 2, 2 + 4 * 2 + 2 * 4) == (10, 18)
h = 1e-6
assert abs((L(1) - L(1 - h)) / h - 8) < 1e-4 and abs((L(1 + h) - L(1)) / h - 12) < 1e-4

# input direction (0, 1)
_, dL = jvp(lambda u: 0.5 * (torch.relu(W @ u).sum() - 4) ** 2,
            (x,), (torch.tensor([0., 1.], dtype=torch.double),))
assert dL.item() == 0 and W[:, 1].tolist() == [-1, 1, 1]
for t in (-0.9, 0.5, 0.9):
    assert torch.relu(W @ torch.tensor([2., 1. + t], dtype=torch.double)).sum().item() == 6

# tangent rules of the table and the chain rule against autograd Jacobians
torch.manual_seed(0)
d = torch.double
A, B = torch.randn(4, 3, dtype=d), torch.randn(2, 4, dtype=d)
u, v = torch.randn(3, dtype=d), torch.randn(3, dtype=d)
f = lambda u: torch.tanh(A @ u)
g = lambda y: torch.sin(B @ y)
J = torch.autograd.functional.jacobian
assert torch.allclose(J(lambda u: g(f(u)), u), J(g, f(u)) @ J(f, u))
assert torch.allclose(jvp(f, (u,), (v,))[1], (1 - f(u) ** 2) * (A @ v))
dA = torch.randn(4, 3, dtype=d)
assert torch.allclose(jvp(lambda A, u: A @ u, (A, u), (dA, v))[1], dA @ u + A @ v)

# softmax JVP
p = torch.tensor([0.5, 0.25, 0.25], dtype=d)
dz = torch.tensor([4., 0., 0.], dtype=d)
dp = p * (dz - p @ dz)
assert dp.tolist() == [1, -0.5, -0.5]
assert torch.allclose(jvp(lambda z: z.softmax(0), (p.log(),), (dz,))[1], dp)

# partial derivatives without differentiability
G = lambda a, b: a * a * b / (a * a + b * b) if a or b else 0.0
assert G(1e-3, 0) == 0 and G(0, 1e-3) == 0
assert abs(G(1e-3, 1e-3) / 1e-3 - 0.5) < 1e-12

# costs
m = n = 1024
assert m * m * n == 1_073_741_824 and m * m * n * 4 == 4 * 2**30
K, w = 16, 1024
assert (K - 1) * w**3 / (K * w**2) == 960

# the figure's polylines
px = lambda t: 40 + 165 * t
py = lambda y: 196 - y / 26 * 184
page = (Path(__file__).parent.parent / "book/chapters/chain.mdx").read_text()
for fn, a, b, k in [
    (L, 0, 1, 10),
    (L, 1, 2, 10),
    (lambda t: 2 + 4 * t, 0, 2, 1),
    (lambda t: 2 + 4 * t + 2 * t * t, 1, 2, 10),
]:
    ts = [a + (b - a) * i / k for i in range(k + 1)]
    path = "M" + " L".join(f"{px(t):.1f} {py(fn(t)):.1f}" for t in ts)
    assert f'd="{path}"' in page, path
print("chain ok")
