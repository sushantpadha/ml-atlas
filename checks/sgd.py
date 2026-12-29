from itertools import combinations

import numpy as np

# Ten gradients 0..9, batches of four: every subset against the formula.
a = np.arange(10.0)
means = [np.mean(c) for c in combinations(a, 4)]
assert np.isclose(a.var() / 4, 2.0625) and np.isclose(np.var(means), 1.375)
assert np.isclose(a.var() / 4 * (10 - 4) / 9, 1.375)


# Mean estimation with unit noise variance: E[f(w_k) - f*] = E[w_k^2] / 2.
def gap(k, eta, B=1, start=4.5):
    for _ in range(k):
        start = (1 - eta) ** 2 * start + eta**2 / (2 * B)
    return start


def floor(eta, B=1):
    return eta / (2 * B * (2 - eta))


def first(eta, target, B=1, start=4.5):
    assert target > floor(eta, B)
    k = 0
    while gap(k, eta, B, start) > target:
        k += 1
    return k


for eta in (0.01, 0.1, 0.5, 1.0):
    closed = floor(eta) + (1 - eta) ** 40 * (4.5 - floor(eta))
    assert np.isclose(gap(20, eta), closed)
    assert np.isclose(floor(eta) / (eta / 2), 1 / (2 - eta))
    for k in range(200):
        assert gap(k, eta) <= eta / 2 + (1 - eta) ** k * (4.5 - eta / 2) + 1e-12
assert round(gap(10, 0.1), 3) == 0.570 and round(gap(50, 0.1), 4) == 0.0264
assert round(floor(0.1), 4) == 0.0263 and np.isclose(0.1 / 2, 0.05)
assert round(np.sqrt(2 * floor(0.1)), 3) == 0.229

# A seeded simulation agrees with the exact second moment.
rng = np.random.default_rng(0)
w = np.full(100_000, 3.0)
for _ in range(20):
    w = 0.9 * w + 0.1 * rng.standard_normal(w.size)
assert abs(np.mean(w**2) / 2 / gap(20, 0.1) - 1) < 0.02

# Constant step against one switch.
target = 2 * floor(0.01)
assert round(target, 5) == 0.00503 and first(0.01, target) == 373
k1 = first(0.1, 2 * floor(0.1))
assert (k1, first(0.01, target, start=gap(k1, 0.1))) == (25, 146)

# Scaling step and batch together.
for B, value in ((1, 0.0263), (2, 0.0278), (4, 0.0313), (8, 0.0417), (10, 0.05), (16, 0.125), (19, 0.5)):
    assert abs(floor(0.1 * B, B) - value) < 5.1e-5
assert (1 - 2.0) ** 2 == 1  # factor 20: the second moment grows linearly
t = 2 * floor(0.1)
assert round(t, 4) == 0.0526
assert [first(0.1 * B, t, B) for B in (1, 2, 4)] == [25, 12, 6]
assert floor(1.6, 16) > t

# Step 1/(k+1) gives the sample mean, with gap 1/(2Bk).
v = 4.5
for k in range(100):
    eta = 1 / (k + 1)
    v = (1 - eta) ** 2 * v + eta**2 / 2
    assert np.isclose(v, 1 / (2 * (k + 1)))

# The inverse-time bound, at mu = L = 1.
a_, gamma, C = 2.0, 2.0, 0.5
nu = max(gamma * 4.5, a_**2 * C / (a_ - 1))
e = 4.5
for k in range(1000):
    assert e <= nu / (gamma + k) + 1e-12
    eta = a_ / (gamma + k)
    e = (1 - eta) * e + C * eta**2


# Gradient descent against heavy ball on diag(1, 100).
def steps(eta, beta):
    h = np.array([1.0, 100.0])
    w = previous = np.ones(2)
    k = 0
    while np.linalg.norm(w) > 1e-6 * np.sqrt(2):
        w, previous = w - eta * h * w + beta * (w - previous), w
        k += 1
    return k


eta_hb, beta_hb = 4 / 121, (9 / 11) ** 2
assert steps(2 / 101, 0) == 691 and steps(eta_hb, beta_hb) == 93


# Stationary loss under additive noise: solve the covariance equations.
def stationary(eta, beta, h=1.0):
    A = np.array([[1 + beta - eta * h, -beta], [1.0, 0.0]])
    Q = np.array([eta**2, 0, 0, 0])
    cov = np.linalg.solve(np.eye(4) - np.kron(A, A), Q)
    value = h * cov[0] / 2
    formula = eta * (1 + beta) / (2 * (1 - beta) * (2 * (1 + beta) - eta * h))
    assert np.isclose(value, formula)
    return value


assert round(stationary(0.01, 0.9), 5) == 0.02507
assert round(stationary(0.1, 0), 5) == 0.02632
np.testing.assert_allclose([stationary(eta_hb, beta_hb, h) for h in (1, 100)], [0.02525, 2.525])
assert [round(stationary(2 / 101, 0, h), 3) for h in (1, 100)] == [0.005, 0.5]

# The averaging identity, on one noisy run.
H = np.diag([1.0, 4.0])
eta, K = 0.2, 50
start = w = np.array([3.0, -2.0])
iterates, noise = [], rng.standard_normal((K, 2))
for xi in noise:
    iterates.append(w)
    w = w - eta * (H @ w + xi)
right = -np.linalg.solve(H, noise.mean(0) + (w - start) / (eta * K))
np.testing.assert_allclose(np.mean(iterates, axis=0), right)


# The cycle of Lessard, Recht and Packard.
def slope(x):
    return 25 * x if x < 1 else x + 24 if x < 2 else 25 * x - 24


x = previous = 3.3
for _ in range(3000):
    x, previous = x - slope(x) / 9 + 4 / 9 * (x - previous), x
cycle = []
for _ in range(3):
    x, previous = x - slope(x) / 9 + 4 / 9 * (x - previous), x
    cycle.append(round(float(x), 3))
assert sorted(cycle) == [-1.802, 0.647, 2.116]

# The check-yourself answers.
assert np.isclose(floor(0.4, 4), 0.03125)
for eta, value in ((0.1, 0.1 / 1.8), (0.05, 0.05 / 1.9)):
    assert np.isclose(eta * 4 / (2 * 2 * (2 - eta * 2)), value)

print("sgd checks passed")
