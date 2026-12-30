"""Checks the numbers and claims of the warmup chapter. Needs numpy and torch."""
import numpy as np

print("== sample")
import torch

w = torch.zeros(3, requires_grad=True)
opt = torch.optim.AdamW([w], lr=1e-3)
eta, T_w = 1e-3, 2000
for k in range(1, 4001):
    opt.param_groups[0]["lr"] = eta * min(1.0, k / T_w)   # set before step
    w.grad = torch.ones_like(w)
    opt.step()
assert opt.param_groups[0]["lr"] == eta

print("== Transformer schedule peak and branch crossing")
d, T = 512, 4000
assert np.isclose(T**-0.5, T * T**-1.5)
peak = d**-0.5 * T**-0.5
print(f"   peak {peak:.3g}")
assert round(peak * 1e4, 1) == 7.0

print("== cost of the ramp")
T_w = 2000
ramp = sum(k / T_w for k in range(1, T_w + 1))
assert np.isclose(ramp, (T_w + 1) / 2) and np.isclose(T_w - ramp, 999.5)
assert round((T_w - ramp) / 1e5, 2) == 0.01 and round(999.5 / 1e4, 1) == 0.1
assert np.isclose(2 / (1 - 0.999), 2000) and np.isclose(2 / (1 - 0.95), 40)

print("== rms of the normalised step on noise, times the ramp")
rng = np.random.default_rng(0)
m = v = np.zeros(100000)
rms = {}
for k in range(1, T_w + 1):
    g = rng.standard_normal(100000)
    m = 0.9 * m + 0.1 * g
    v = 0.999 * v + 0.001 * g * g
    if k in (1, 10, 100, 2000):
        step = (m / (1 - 0.9**k)) / np.sqrt(v / (1 - 0.999**k))
        rms[k] = np.sqrt(np.mean(step**2))
        print(f"   k={k}: rms {rms[k]:.3f}, move {rms[k] * k / T_w:.4f}")
for k, r, move, places in (
    (1, 1.00, 0.0005, 4),
    (10, 0.33, 0.0016, 4),
    (100, 0.23, 0.012, 3),
    (2000, 0.23, 0.23, 2),
):
    assert round(rms[k], 2) == r
    assert round(rms[k] * k / T_w, places) == move

beta1, beta2 = 0.9, 0.999
step_bound = (1 - beta1) / np.sqrt((1 - beta2) * (1 - beta1**2 / beta2))
assert round(step_bound, 2) == 7.27

print("== quadratic stability at eta = 0.1")
assert abs(1 - 0.1 * 100) == 9 and 1 - 0.1 * 10 == 0

print("== uncorrected burst after a silent start with a large step counter")
m = v = 0.0
ratios = []
for _ in range(60):
    m = 0.9 * m + 0.1
    v = 0.999 * v + 0.001
    ratios.append(m / np.sqrt(v))
assert round(float(max(ratios)), 2) == 6.57
assert int(np.argmax(ratios)) + 1 == 12  # "the first dozen steps"
print("all assertions passed")
