import math
import torch

d = torch.double
v = torch.tensor([2., 0., -2.], dtype=d)
z = torch.tensor([1., -1., 0.], dtype=d)


def soft_grad(z, v, T):
    return (torch.softmax(z / T, 0) - torch.softmax(v / T, 0)) / T


for T in (1, 2, 8, 32):
    w = z.clone().requires_grad_()
    loss = -(torch.softmax(v / T, 0) * torch.log_softmax(w / T, 0)).sum()
    loss.backward()
    torch.testing.assert_close(w.grad, soft_grad(z, v, T))
    raw = soft_grad(z, v, T).norm().item()
    print(T, f"{raw:.4f} {T * T * raw:.3f}")

table = {1: (0.306, 0.306), 2: (0.138, 0.551), 8: (0.0119, 0.760), 32: (0.00078, 0.803)}
for T, (raw, scaled) in table.items():
    got = soft_grad(z, v, T).norm().item()
    places = len(str(raw).split(".")[1])
    assert round(got, places) == raw and round(T * T * got, 3) == scaled, (T, got, T * T * got)

limit = (z - v).norm().item() / 3
assert abs(limit - math.sqrt(6) / 3) < 1e-12 and abs(limit - 0.8165) < 1e-4

# Orders: q - 1/C - z/(CT) is O(T^-2); the gradient error is O(T^-3)
q_err = lambda T: (torch.softmax(z / T, 0) - 1 / 3 - z / (3 * T)).norm().item()
g_err = lambda T: (soft_grad(z, v, T) - (z - v) / (3 * T * T)).norm().item()
assert 3.8 < q_err(100) / q_err(200) < 4.2
assert 7.6 < g_err(100) / g_err(200) < 8.4

# T^2 (CE - H(p)) tends to ||z - v||^2 / (2C) for centred logits
T = 1000
p = torch.softmax(v / T, 0)
kl = (p * (p.log() - torch.log_softmax(z / T, 0))).sum().item()
assert abs(T * T * kl - (z - v).pow(2).sum().item() / 6) < 1e-2

# Softmax ignores a constant shift, so centring is free
torch.testing.assert_close(torch.softmax((z + 7) / 4, 0), torch.softmax(z / 4, 0))
print("t-squared ok", limit)

# Changing the temperature without the squared factor.
import numpy as _np
def _g(T, v=_np.array([2., 0, -2]), z=_np.array([1., -1, 0])):
    s = lambda a: _np.exp(a) / _np.exp(a).sum()
    return _np.linalg.norm((s(z / T) - s(v / T)) / T)
assert abs(_g(2) / _g(8) - 11.6) < .1
assert abs(64 * _g(8) / (4 * _g(2)) - 1.4) < .05
