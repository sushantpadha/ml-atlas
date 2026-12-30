"""Checks the numbers and claims of the adamw chapter. Needs numpy and torch."""
import numpy as np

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

print("== resting point: g/(|g|+eps) = -lambda w, full-batch quadratic")
lt, eps = 0.1, 1.0
resting_point = torch.tensor([1.0, 2.0], dtype=torch.float64)
a = resting_point + eps * lt * resting_point / (1 - lt * resting_point.abs())
w = resting_point.clone().requires_grad_()
opt = torch.optim.AdamW([w], lr=1e-2, eps=eps, weight_decay=lt)
for _ in range(100):
    w.grad = w.detach() - a
    opt.step()
x = w.detach()
torch.testing.assert_close(x, resting_point, atol=1e-12, rtol=0)
g = x - a
torch.testing.assert_close(g / (g.abs() + eps), -lt * x, atol=1e-6, rtol=0)
assert torch.all(x.abs() < 1 / lt)
ridge_coefficients = -g / x
torch.testing.assert_close(ridge_coefficients, eps * lt / (1 - lt * x.abs()))
assert abs(ridge_coefficients[0] - ridge_coefficients[1]) > 0.01
assert 1 / 0.01 == 100

print("== SGD with decoupled decay is gradient descent with a penalty")
w, g = rng.standard_normal(5), rng.standard_normal(5)
assert np.allclose((1 - 0.1 * 0.01) * w - 0.1 * g, w - 0.1 * (g + 0.01 * w))
print("all assertions passed")
