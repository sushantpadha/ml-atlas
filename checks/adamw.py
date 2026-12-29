"""Checks the numbers and claims of the adamw chapter. Needs numpy and torch."""
import numpy as np
import torch

print("== sample: unused weight under Adam with a penalty and under AdamW")
import torch

for cls in (torch.optim.Adam, torch.optim.AdamW):
    w = torch.ones(1, dtype=torch.float64, requires_grad=True)
    opt = cls([w], lr=1e-3, weight_decay=1e-2)
    for _ in range(1000):
        w.grad = torch.zeros_like(w)   # no data gradient
        opt.step()
    print(cls.__name__, round(w.item(), 4))   # Adam 0.26, AdamW 0.99
assert round(w.item(), 4) == 0.99 and round((1 - 1e-5) ** 1000, 4) == 0.99

for cls, want in ((torch.optim.Adam, 0.26), (torch.optim.AdamW, 0.99)):
    w = torch.ones(1, dtype=torch.float64, requires_grad=True)
    opt = cls([w], lr=1e-3, weight_decay=1e-2)
    for _ in range(1000):
        w.grad = torch.zeros_like(w)
        opt.step()
    assert round(w.item(), 2) == want

print("== fixed diagonal metric: shrink fractions and Proposition 3")
eta, lp, s = 1e-3, 1e-2, np.array([100.0, 0.01])
assert np.allclose(eta * lp / s, [1e-7, 1e-3])
rng = np.random.default_rng(0)
for _ in range(100):
    w, g = rng.standard_normal(2), rng.standard_normal(2)
    lam = 1e-5
    assert np.allclose(w - eta * (g + lam / eta * s * w) / s, (1 - lam) * w - eta * g / s)

print("== total decay factors")
for lt, want in ((0.01, np.exp(-1)), (0.1, np.exp(-10))):
    exact = (1 - 1e-3 * lt) ** 100000
    print(f"   lambda_torch={lt}: exact {exact:.3g}, exp {want:.3g}")
    assert abs(exact / want - 1) < 1e-2
assert np.isclose(1e-5 / 2e-4, 0.05)

print("== resting point: g/(|g|+eps) = -lambda w, full batch quadratic h(w-a)^2/2")
h, a, lt, eps = 1.0, 2.0, 0.1, 1.0
w = torch.tensor([0.0], dtype=torch.float64, requires_grad=True)
opt = torch.optim.AdamW([w], lr=1e-2, eps=eps, weight_decay=lt)
for _ in range(100000):
    w.grad = h * (w.detach() - a)
    opt.step()
x = w.item()
g = h * (x - a)
print(f"   w={x:.6f}, g/(|g|+eps)={g / (abs(g) + eps):.6f}, -lambda w={-lt * x:.6f}")
assert abs(g / (abs(g) + eps) + lt * x) < 1e-6 and abs(x) < 1 / lt
# not the ridge minimiser with coefficient lambda
assert abs(x - h * a / (h + lt)) > 1e-2
assert 1 / 0.01 == 100

print("== SGD with decoupled decay is gradient descent with a penalty")
w, g = rng.standard_normal(5), rng.standard_normal(5)
assert np.allclose((1 - 0.1 * 0.01) * w - 0.1 * g, w - 0.1 * (g + 0.01 * w))
print("all assertions passed")
