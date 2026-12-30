import numpy as np
import torch

h = np.array([1.0, 100.0])


def path(eta, beta, count):
    w = previous = np.ones(2)
    out = [w]
    for _ in range(count):
        w, previous = w - eta * h * w + beta * (w - previous), w
        out.append(w)
    return np.array(out)


def steps(eta, beta):
    w = previous = np.ones(2)
    k = 0
    while np.linalg.norm(w) > 1e-6 * np.sqrt(2):
        w, previous = w - eta * h * w + beta * (w - previous), w
        k += 1
    return k


gd = 2 / 101
assert [steps(gd, b) for b in (0, 0.25, 0.5, 0.8, 0.9, 0.95)] == [691, 500, 320, 117, 244, 460]
edge = (1 - np.sqrt(gd)) ** 2
assert round(edge, 3) == 0.738
assert (1 + np.sqrt(edge)) ** 2 > 100 * gd  # the steep direction is complex too
assert [round(np.sqrt(b), 3) for b in (0.8, 0.9, 0.95)] == [0.894, 0.949, 0.975]
assert steps(4 / 121, (9 / 11) ** 2) == 93

# Signs under gradient descent at 2/101.
first = path(gd, 0, 2)
assert np.allclose(first[1], [99 / 101, -99 / 101])

# The buffer as a filter, and its memory.
for g, limit in (((lambda j: 1.0), 10.0), ((lambda j: (-1.0) ** j), 1 / 1.9)):
    m = 0.0
    for j in range(400):
        m = 0.9 * m + g(j)
    assert np.isclose(abs(m), limit)
assert np.isclose(1.9 / 0.1, 19)
assert round(np.log(0.5) / np.log(0.9), 1) == 6.6

# One gradient sample moves w by eta / (1 - beta) in total.
m, moved = 0.0, 0.0
for j in range(500):
    m = 0.9 * m + (j == 0)
    moved += 0.01 * m
assert np.isclose(moved, 0.1)


# Check-yourself: a gradient held for two steps and then reversed.
m = 0.0
seen = []
for j in range(4000):
    m = 0.9 * m + (1.0 if j % 4 < 2 else -1.0)
    seen.append(abs(m))
assert np.isclose(max(seen[-4:]), (1 + 0.9) / (1 + 0.9**2))
assert round(max(seen[-4:]), 2) == 1.05

# With zero dampening, the normalised buffer matches PyTorch starting at step one.
beta = 0.9
w = torch.ones(2, dtype=torch.float64, requires_grad=True)
opt = torch.optim.SGD([w], lr=0.01, momentum=beta)
average = torch.zeros_like(w)
expected = w.detach().clone()
for gradient in torch.tensor([[1., -2.], [-3., 1.], [2., 4.]], dtype=w.dtype):
    average = beta * average + (1 - beta) * gradient
    expected = expected - 0.1 * average
    w.grad = gradient
    opt.step()
    torch.testing.assert_close(w, expected)

# Stationary covariance of the scalar heavy-ball recurrence.
eta, beta, curvature, noise_variance = 0.001, 0.9, 2.0, 0.25
transition = np.array([[1 + beta - eta * curvature, -beta], [1., 0.]])
noise = np.diag([eta**2 * noise_variance, 0.])
covariance = np.linalg.solve(
    np.eye(4) - np.kron(transition, transition), noise.ravel()
).reshape(2, 2)
loss = curvature * covariance[0, 0] / 2
exact = eta * noise_variance * (1 + beta) / (
    2 * (1 - beta) * (2 * (1 + beta) - eta * curvature)
)
assert np.isclose(loss, exact, rtol=1e-10, atol=0)
assert abs(loss / (eta * noise_variance / (4 * (1 - beta))) - 1) < 0.001

# PyTorch's Nesterov update is the look-ahead recurrence in shifted variables.
eta, beta = 0.01, 0.9
theta, v = np.ones(2), np.zeros(2)
w = torch.ones(2, dtype=torch.float64, requires_grad=True)
opt = torch.optim.SGD([w], lr=eta, momentum=beta, nesterov=True)
ht = torch.tensor(h)
for _ in range(20):
    np.testing.assert_allclose(w.detach().numpy(), theta + beta * v, atol=1e-12)
    v = beta * v - eta * h * (theta + beta * v)
    theta = theta + v
    opt.zero_grad()
    (0.5 * ht * w * w).sum().backward()
    opt.step()


# Tuned heavy ball: the steep coordinate grows before it decays.
steep = path(4 / 121, (9 / 11) ** 2, 100)[:, 1]
assert round(float(np.abs(steep).max()), 1) == 3.7
# Lessard, Recht and Packard: quadratic tuning for mu=1, L=25 need not converge.
def gradient(x):
    return 25 * x if x < 1 else x + 24 if x < 2 else 25 * x - 24


x = previous = 3.3
orbit = []
for _ in range(3000):
    x, previous = x - gradient(x) / 9 + (4 / 9) * (x - previous), x
    orbit.append(x)
assert np.allclose(orbit[-3:], orbit[-6:-3])
assert np.allclose(sorted(orbit[-3:]), [-1.802, 0.647, 2.116], atol=1e-3)

print("momentum checks passed")
