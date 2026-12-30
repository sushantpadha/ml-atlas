"""Numbers and derivations of book/chapters/backprop.mdx.

`python3 checks/backprop.py --measure` also prints the timing table of the
evidence section. The times are not asserted, since they depend on the machine.
"""

import math
import statistics
import sys
import time

import torch
import torch.nn.functional as F
from torch.utils.checkpoint import checkpoint

# --- sample 1: a tape in plain Python ----------------------------------------

tape = []

class Value:
    def __init__(self, value, parents=()):
        self.value, self.grad = value, 0.0
        self.parents = parents          # pairs (parent, local derivative)
        tape.append(self)               # creation order is topological
    def __add__(self, other):
        return Value(self.value + other.value, [(self, 1.0), (other, 1.0)])
    def __mul__(self, other):
        return Value(self.value * other.value,
                     [(self, other.value), (other, self.value)])

def backward(output):
    output.grad = 1.0
    for node in reversed(tape):
        for parent, local in node.parents:
            parent.grad += node.grad * local    # += collects every consumer

x, y = Value(2.0), Value(3.0)
p = x * y
out = p * (p + x)
backward(out)
print(out.value, x.grad, y.grad, p.grad)

assert (out.value, x.grad, y.grad, p.grad) == (48, 28 + 20, 28, 14)
assert [v.value for v in tape] == [2, 3, 6, 8, 48]
assert [v.grad for v in tape] == [48, 28, 14, 6, 1]


def tangent(dx, dy, x=2.0, y=3.0):
    p, dp = x * y, dx * y + x * dy
    s, ds = p + x, dp + dx
    return dx, dy, dp, ds, dp * s + p * ds


assert tangent(1, 0) == (1, 0, 3, 4, 48) and tangent(0, 1) == (0, 1, 2, 2, 28)
# closed form, paths, finite differences
f = lambda x, y: (x * y) * (x * y + x)
assert 2 * 2 * 9 + 2 * 2 * 3 == 48 and 2 * 4 * 3 + 4 == 28
assert (8 * 3, 6 * 1 * 3, 6 * 1) == (24, 18, 6) and 24 + 18 + 6 == 48
h = 1e-5
assert abs((f(2 + h, 3) - f(2 - h, 3)) / (2 * h) - 48) < 1e-5
assert abs((f(2, 3 + h) - f(2, 3 - h)) / (2 * h) - 28) < 1e-5
# overwrite instead of accumulate: only the contribution processed last survives
b = {1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 1.0}
b[3] = b[5] * 8; b[4] = b[5] * 6           # v5 = v3 * v4
b[3] = b[4];     b[1] = b[4]               # v4 = v3 + x
b[1] = b[3] * 3; b[2] = b[3] * 2           # v3 = x * y, processed last
assert (b[3], b[1], b[2]) == (6, 18, 12)

# doubling chain: 2^n paths, n operations
assert 2**30 == 1_073_741_824
n = 30
values = [1.5]
for _ in range(n):
    values.append(values[-1] + values[-1])
adj = [0.0] * n + [1.0]
accumulations = 0
for k in range(n, 0, -1):
    for _ in range(2):
        adj[k - 1] += adj[k]
        accumulations += 1
assert adj[0] == 2**n and accumulations == 2 * n == 60

# --- sample 2: the layer formulas against autograd ---------------------------

import torch
import torch.nn.functional as F

torch.manual_seed(0)
B, widths = 5, [784, 256, 256, 10]
W = [torch.randn(o, i, dtype=torch.double) / i**0.5
     for i, o in zip(widths, widths[1:])]
b = [torch.zeros(o, dtype=torch.double) for o in widths[1:]]
for t in W + b:
    t.requires_grad_()
X = torch.randn(B, widths[0], dtype=torch.double)
y = torch.randint(10, (B,))

H = [X]                                        # H[l] is B x widths[l]
for l in range(3):
    Z = H[-1] @ W[l].T + b[l]
    H.append(Z.tanh() if l < 2 else Z)
auto = torch.autograd.grad(F.cross_entropy(H[-1], y), W + b)

with torch.no_grad():
    Delta = (H[-1].softmax(1) - F.one_hot(y, 10)) / B
    dW, db = [None] * 3, [None] * 3
    for l in reversed(range(3)):
        dW[l] = Delta.T @ H[l]                 # widths[l+1] x widths[l]
        db[l] = Delta.sum(0)
        if l:                                  # tanh' = 1 - tanh^2
            Delta = (Delta @ W[l]) * (1 - H[l] ** 2)
print(all(torch.allclose(a, m) for a, m in zip(auto, dW + db)))

assert all(torch.allclose(a, m) for a, m in zip(auto, dW + db))
forward = sum(i * o for i, o in zip(widths, widths[1:]))
deltas = sum(i * o for i, o in zip(widths[1:], widths[2:]))
total = forward + deltas + forward
assert (forward, deltas, total) == (268_800, 68_096, 605_696)
assert round(total / forward, 2) == 2.25
assert total + widths[0] * widths[1] == 806_400 == 3 * forward
assert forward + 1 == 268_801  # finite differences: one extra run per weight

# --- operation counts of the arithmetic backward rules -----------------------
# (extra multiplications/divisions, extra operations) on top of 1 forward op
rules = {"add": (0, 2), "scale": (1, 2), "mul": (2, 4), "div": (2, 4)}
assert max(1 + ops for _, ops in rules.values()) == 5
assert max(1 + md for md, _ in rules.values()) == 3
# check the division rule
a, c, vbar = 1.7, 0.6, 2.5
v = a / c
t = vbar / c
assert math.isclose(t, vbar / c) and math.isclose(-t * v, -vbar * a / c**2)

# --- one function, two programs, two derivatives at a kink --------------------
for program, slope in ((torch.relu, 0.0), (lambda t: t + torch.relu(-t), 1.0)):
    at_zero = torch.tensor(0.0, requires_grad=True)
    assert program(at_zero).item() == 0
    assert torch.autograd.grad(program(at_zero), at_zero)[0].item() == slope

# --- a stable derivative needs its own rule ----------------------------------
z = torch.tensor(100.0, requires_grad=True)
naive, = torch.autograd.grad(torch.log(1 + torch.exp(z)), z)
assert torch.isnan(naive)
assert abs((1 - 1 / (1 + math.exp(100))) - 1) < 1e-12

# --- Hessian-vector product by differentiating the gradient ------------------
A = torch.randn(4, 4, dtype=torch.double)
A = A + A.T
w = torch.randn(4, dtype=torch.double, requires_grad=True)
u = torch.randn(4, dtype=torch.double)
g, = torch.autograd.grad(0.5 * w @ A @ w, w, create_graph=True)
hv, = torch.autograd.grad(g @ u, w)
assert torch.allclose(hv, A @ u)

# --- checkpointing a chain ----------------------------------------------------


def segments(n, k):
    """peak stored layer inputs and layer replays for k equal segments"""
    size = n // k
    held = set(range(0, n, size))
    peak, replays = len(held), 0
    for start in reversed(range(0, n, size)):
        for i in range(start + 1, start + size):
            held.add(i)
        replays += size
        peak = max(peak, len(held))
        for i in range(start, start + size):
            held.discard(i)
    return peak, replays


for n, best in ((16, 7), (36, 11), (100, 19)):
    ks = [k for k in range(1, n + 1) if n % k == 0]
    assert all(segments(n, k) == (k + n // k - 1, n) for k in ks)
    assert min(segments(n, k)[0] for k in ks) == best == 2 * math.isqrt(n) - 1
assert sum(range(16)) == 120
assert round((4 / 3 - 1) * 100) == 33


def bisect(n):
    """recursive halving: (peak stored layer inputs, layer evaluations)"""
    peak, evals, held = 1, 0, 1

    def reverse(length):
        nonlocal peak, evals, held
        if length == 1:
            evals += 1
            return
        half = length // 2
        evals += half          # advance to the midpoint
        held += 1              # and keep it
        peak = max(peak, held)
        reverse(length - half)
        held -= 1
        reverse(half)

    reverse(n)
    return peak, evals


assert bisect(1024) == (11, 6144)
assert 1024 // 2 * 10 + 1024 == 6144

# --- appendix: convolution VJP and implicit differentiation -------------------
x = torch.randn(9, dtype=torch.double, requires_grad=True)
k = torch.randn(3, dtype=torch.double, requires_grad=True)
ybar = torch.randn(7, dtype=torch.double)
out = F.conv1d(x[None, None], k[None, None])[0, 0]
gx, gk = torch.autograd.grad(out @ ybar, (x, k))
xbar = torch.stack([sum(k[m] * ybar[j - m] for m in range(3) if 0 <= j - m < 7)
                    for j in range(9)])
kbar = torch.stack([sum(ybar[i] * x[i + m] for i in range(7))
                    for m in range(3)])
assert torch.allclose(gx, xbar) and torch.allclose(gk, kbar)

# fixed point x = tanh(M x + theta), F(x, theta) = x - tanh(M x + theta)
M = 0.3 * torch.randn(4, 4, dtype=torch.double) / 2
theta = torch.randn(4, dtype=torch.double, requires_grad=True)


def solve(th, steps=200):
    s = torch.zeros(4, dtype=torch.double)
    for _ in range(steps):
        s = torch.tanh(M @ s + th)
    return s


xbar = torch.randn(4, dtype=torch.double)
unrolled, = torch.autograd.grad(solve(theta) @ xbar, theta)
with torch.no_grad():
    s = solve(theta)
    D = torch.diag(1 - torch.tanh(M @ s + theta) ** 2)
    dF_dx = torch.eye(4, dtype=torch.double) - D @ M
    adjoint = torch.linalg.solve(dF_dx.T, xbar)
    implicit = D.T @ adjoint           # -(dF/dtheta)^T u with dF/dtheta = -D
assert torch.allclose(unrolled, implicit)

# --- gradient check against central and forward differences -------------------
torch.manual_seed(1)
net = torch.nn.Sequential(
    torch.nn.Linear(8, 8), torch.nn.Tanh(), torch.nn.Linear(8, 8),
    torch.nn.Tanh(), torch.nn.Linear(8, 1)).double()
data = torch.randn(16, 8, dtype=torch.double)
first = net[0].weight


def value():
    return net(data).square().mean()


grad, = torch.autograd.grad(value(), first)
direction = torch.randn_like(first)
direction /= direction.norm()
exact = (grad * direction).sum().item()


def at(step):
    with torch.no_grad():
        saved = first.clone()
        first.add_(step * direction)
        result = value().item()
        first.copy_(saved)
    return result


errors = {}
for e in (1, 2, 3, 5, 8, 10, 12):
    s = 10.0**-e
    central = (at(s) - at(-s)) / (2 * s)
    one_sided = (at(s) - at(0.0)) / s
    errors[e] = (abs(central / exact - 1), abs(one_sided / exact - 1))
# the orders of magnitude quoted in the chapter
assert 50 < errors[1][0] / errors[2][0] < 200
assert 5 < errors[2][1] / errors[3][1] < 20
assert errors[5][0] < 1e-8 and errors[5][1] > 1e-7
assert errors[12][0] > 1e-6

# --- time and saved memory, 16 layers of width 1024, batch 256 ----------------
torch.manual_seed(0)
torch.set_num_threads(8)
layers = torch.nn.ModuleList(
    torch.nn.Sequential(torch.nn.Linear(1024, 1024), torch.nn.Tanh())
    for _ in range(16))
inputs = torch.randn(256, 1024)


def run(k=None):
    h = inputs
    if k is None:
        for layer in layers:
            h = layer(h)
    else:
        for i in range(0, 16, k):
            def segment(z, part=layers[i:i + k]):
                for layer in part:
                    z = layer(z)
                return z
            h = checkpoint(segment, h, use_reentrant=False)
    return h.square().mean()


def saved_tables(k=None):
    """non-parameter tensors still held for backward after the forward pass"""
    kept = {}
    params = {p.data_ptr() for p in layers.parameters()}

    def pack(t):
        if t.data_ptr() not in params and t.dim() == 2 and t.shape[0] == 256:
            kept[t.data_ptr()] = t.numel() * t.element_size()
        return t

    with torch.autograd.graph.saved_tensors_hooks(pack, lambda t: t):
        loss = run(k)
    if k is not None:
        kept[inputs.data_ptr()] = inputs.numel() * 4
    loss.backward()
    return sum(kept.values()) // (256 * 1024 * 4)


assert 256 * 1024 * 4 == 2**20
assert saved_tables() == 17


def gradients(k=None):
    layers.zero_grad()
    run(k).backward()
    return [p.grad.clone() for p in layers.parameters()]


assert all(torch.allclose(a, b) for a, b in zip(gradients(), gradients(4)))


def median_ms(fn):
    times = []
    for _ in range(15):
        layers.zero_grad()
        start = time.perf_counter()
        fn()
        times.append(time.perf_counter() - start)
    return 1000 * statistics.median(times)


if "--measure" in sys.argv:
    def plain_forward():
        with torch.no_grad():
            run()

    median_ms(plain_forward)  # warm up
    base = None
    for name, fn in (("forward", plain_forward),
                     ("forward+backward", lambda: run().backward()),
                     ("checkpointed", lambda: run(4).backward())):
        ms = median_ms(fn)
        base = base or ms
        print(f"{name:18s} {ms:7.0f} ms  {ms / base:.2f}")
    print({e: tuple(f"{v:.1e}" for v in pair) for e, pair in errors.items()})

print("ok")
