import math
import torch

u = [4., 0., 0., 2.]
def levels(a):
    x, out = 0.0, []
    for value in u:
        x = a * x + value
        out.append(round(x, 3))
    return out
print(levels(0.5), levels(0.9))
assert levels(0.5) == [4, 2, 1, 2.5] and levels(0.9) == [4, 3.6, 3.24, 4.916]
assert sum(0.5**j * u[3 - j] for j in range(4)) == 2.5

# Matrix form: recurrence against convolution.
torch.manual_seed(0)
A = torch.randn(3, 3, dtype=torch.double)
A = 0.9 * A / torch.linalg.matrix_norm(A, 2)
B, C, x = torch.randn(3, dtype=torch.double), torch.randn(3, dtype=torch.double), torch.zeros(3, dtype=torch.double)
s = torch.randn(20, dtype=torch.double)
kernel = torch.stack([C @ torch.linalg.matrix_power(A, j) @ B for j in range(20)])
for n in range(20):
    x = A @ x + B * s[n]
    torch.testing.assert_close(C @ x, sum(kernel[j] * s[n - j] for j in range(n + 1)))

# Holding the input constant for a step of length delta, with A = -1 and B = 1.
delta, start, push = 0.7, 1.3, 2.0
steps, level = 200_000, start
for _ in range(steps):
    level += (push - level) * delta / steps
assert abs(level - (math.exp(-delta) * start + (1 - math.exp(-delta)) * push)) < 1e-5

# Gated steps merge as a tree.
g = torch.rand(1024, dtype=torch.double)
v = torch.randn(1024, dtype=torch.double)
a, b = 1 - g, g * v
state = torch.zeros((), dtype=torch.double)
for n in range(1024):
    state = a[n] * state + b[n]
rounds = 0
while len(a) > 1:
    a, b = a[1::2] * a[0::2], a[1::2] * b[0::2] + b[1::2]
    rounds += 1
print("rounds", rounds)
torch.testing.assert_close(b[0], state)
assert rounds == 10
assert round(math.log(0.5) / math.log(0.99)) == 69
# Prediction prompt.
x = 0.0
for gate, value in [(1.0, 4.0), (0.0, 9.0), (0.5, 2.0)]:
    x = (1 - gate) * x + gate * value
assert x == 3.0

# Copying bound: 256 bits of state, 8 bits per symbol.
assert 256 // 8 == 32 and 2.0**256 / 256.0**33 == 2.0**-8
# Two steps compose into one, with multiplier a1 a2 and offset a2 b1 + b2.
a1, b1, a2, b2, x0 = .5, 3., .25, -1., 7.
assert a2 * (a1 * x0 + b1) + b2 == a1 * a2 * x0 + a2 * b1 + b2
