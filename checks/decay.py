import math

import numpy as np

c, start = 0.5, 4.5  # sigma^2 / (2 B) and the initial gap, with w_0 = 3


def run(schedule, horizon=100, e=start):
    for k in range(horizon):
        eta = schedule(k)
        e = (1 - eta) ** 2 * e + eta**2 * c
    return e


def best(k):
    return start / (c + (k + 1) * start)


closed = start * c / (c + 100 * start)
assert np.isclose(run(best), closed) and round(closed, 4) == 0.0050
assert np.isclose(best(0), 0.9) and np.isclose(best(7), 1 / (8 + 1 / 9))
assert round(best(1), 2) == 0.47

# Twice the limiting gap of a constant step defines each stage's target.
def floor(eta):
    return c * eta / (2 - eta)


def constant_gap(eta, steps, initial_gap):
    return floor(eta) + (1 - eta)**(2 * steps) * (initial_gap - floor(eta))


after_switch = constant_gap(0.1, 25, start)
target = 2 * floor(0.01)
assert after_switch <= 2 * floor(0.1) < constant_gap(0.1, 24, start)
assert constant_gap(0.01, 373, start) <= target < constant_gap(0.01, 372, start)
assert constant_gap(0.01, 146, after_switch) <= target < constant_gap(0.01, 145, after_switch)

table = {
    "constant 0.5": (lambda k: 0.5, 0.1667),
    "constant 0.01": (lambda k: 0.01, 0.6051),
    "step": (lambda k: 0.5 * 0.1 ** ((k >= 50) + (k >= 75)), 0.0195),
    "linear": (lambda k: 0.5 * (1 - k / 100), 0.0161),
    "cosine": (lambda k: 0.25 * (1 + math.cos(math.pi * k / 100)), 0.0146),
    "exponential": (lambda k: 0.5 * 0.97**k, 0.0100),
    "best": (best, 0.0050),
}
for name, (schedule, value) in table.items():
    assert round(run(schedule), 4) == value, (name, run(schedule))
    assert run(schedule) >= closed - 1e-15
for name in ("step", "linear", "cosine", "exponential"):
    assert run(table[name][0]) >= 2 * closed, name  # "at least twice the optimum"
assert np.isclose(c * table["linear"][0](99)**2, 1.25e-5)
assert table["linear"][0](100) == 0
assert round(sum(0.5 * 0.97**k for k in range(100))) == 16

# The greedy step is optimal: random schedules never beat it.
rng = np.random.default_rng(0)
for _ in range(2000):
    etas = rng.uniform(0, 1.5, 5)
    assert run(lambda k: etas[k], 5) >= start * c / (c + 5 * start) - 1e-12

# Too fast a decay: finite total travel leaves a bias.
left = np.prod(1 - 0.1 * 0.9 ** np.arange(2000))
assert np.isclose(sum(0.1 * 0.9 ** np.arange(2000)), 1.0)
assert round(float(left), 3) == 0.358 and round(float(start * left**2), 2) == 0.58

# Twice the noise variance, and check-yourself values.
assert np.isclose(start / (2 * c + start), 9 / 11)
assert round(start * c / (c + 1000 * start), 5) == 0.0005
assert np.isclose(c / 100, 0.005)

# PyTorch's cosine schedule reproduces the table row.
import torch

w = torch.zeros(1, requires_grad=True)
opt = torch.optim.SGD([w], lr=0.5)
schedule = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=100)
e = 4.5
for k in range(100):
    eta = opt.param_groups[0]["lr"]
    e = (1 - eta) ** 2 * e + eta**2 * 0.5
    w.grad = torch.zeros_like(w)
    opt.step()
    schedule.step()
assert round(e, 4) == 0.0146

print("decay checks passed")
