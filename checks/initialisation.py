"""Checks the numbers and derivations in book/chapters/initialisation.mdx."""

import math

import numpy as np
import torch

torch.set_num_threads(2)
torch.manual_seed(0)


def close(value, target, tolerance):
    assert abs(value - target) <= tolerance, (value, target)


z, weight = np.polynomial.hermite_e.hermegauss(200)
weight = weight / weight.sum()


def expect(f, q=1.0):
    return float(np.dot(weight, f(np.sqrt(q) * z)))


def sigmoid(h):
    return 1 / (1 + np.exp(-h))


erf = np.vectorize(math.erf)


def normal_cdf(h):
    return 0.5 * (1 + erf(h / 2**0.5))


def normal_pdf(h):
    return np.exp(-h * h / 2) / (2 * math.pi) ** 0.5


# Activation table: V(1), G(1), critical weight variance, bias variance.
table = {
    "tanh": (np.tanh, lambda h: np.cosh(h) ** -2, 0.394, 0.464, 2.15, 0.151),
    "gelu": (lambda h: h * normal_cdf(h), lambda h: normal_cdf(h) + h * normal_pdf(h),
             0.425, 0.456, 2.19, 0.067),
    "silu": (lambda h: h * sigmoid(h), lambda h: sigmoid(h) + h * sigmoid(h) * (1 - sigmoid(h)),
             0.356, 0.380, 2.64, 0.063),
    "sigmoid": (sigmoid, lambda h: sigmoid(h) * (1 - sigmoid(h)), 0.293, 0.045, 22.3, -5.54),
}
for name, (phi, dphi, v, g, sw2, sb2) in table.items():
    V, G = expect(lambda h: phi(h) ** 2), expect(lambda h: dphi(h) ** 2)
    close(V, v, 6e-4)
    close(G, g, 6e-4)
    close(1 / G, sw2, 0.006)
    close(1 - V / G, sb2, 0.006)
close((2 * expect(lambda h: table["gelu"][1](h) ** 2)) ** 30, 0.063, 0.003)

# Sigmoid with unit weight variance, and its critical point at large q.
q = 1.0
for _ in range(1000):
    q = expect(lambda h: sigmoid(h) ** 2, q)
chi = expect(lambda h: (sigmoid(h) * (1 - sigmoid(h))) ** 2, q)
close(q, 0.265, 0.001)
close(chi, 0.0557, 0.0002)
close(chi**10 / 1e-13, 2.9, 0.1)


def sigmoid_bias(q):
    # Trapezoid rule: Gauss-Hermite is inaccurate for the narrow derivative at large q.
    t = np.linspace(-12, 12, 200001)
    h, density = q**0.5 * t, normal_pdf(t) * (t[1] - t[0])
    s = sigmoid(h)
    sw2 = 1 / np.dot(density, (s * (1 - s)) ** 2)
    return q - sw2 * np.dot(density, s**2), sw2


low, high = 10.0, 200.0
for _ in range(60):
    mid = (low + high) / 2
    low, high = (mid, high) if sigmoid_bias(mid)[0] < 0 else (low, mid)
assert 45 < low < 47 and sigmoid_bias(low)[1] > 100, (low, sigmoid_bias(low))

# Tanh table with bias variance 0.05.
rows = {0.5: (0.088, 0.432), 1.0: (0.194, 0.759), 1.5: (0.418, 0.939),
        1.76: (0.569, 1.000), 2.0: (0.722, 1.048), 3.0: (1.428, 1.209)}
powers = {0.5: 1.2e-11, 1.0: 2.6e-4, 1.5: 0.15, 1.76: 0.99, 2.0: 4.0, 3.0: 296}
for sw2, (q_star, chi_star) in rows.items():
    q = 1.0
    for _ in range(3000):
        q = sw2 * expect(lambda h: np.tanh(h) ** 2, q) + 0.05
    chi = sw2 * expect(lambda h: np.cosh(h) ** -4, q)
    close(q, q_star, 0.0006)
    close(chi, chi_star, 0.0006)
    close(chi**30 / powers[sw2], 1, 0.05)
assert 0.759**50 < 2e-6

# Introduction and linear layers.
close(2.0**-30 / 1e-10, 9.3, 0.05)
close(6**0.5 / 400**0.5, 0.1225, 1e-3)
default = torch.nn.Linear(2000, 2000).weight.var().item() * 2000
close(default, 1 / 3, 0.003)

# Born-dead bound.
close(1 - (1 - 2.0**-10) ** 49, 0.047, 0.0005)

# ReLU: 30 layers at width 512.
g = torch.Generator().manual_seed(0)
for factor, target in ((1.0, 1.0e-9), (2.0, 0.91)):
    x = torch.randn(64, 512, generator=g)
    x /= x.norm(dim=1, keepdim=True)
    for _ in range(30):
        x = torch.relu((torch.randn(64, 512, 512, generator=g) @ x[..., None])[..., 0] * (factor / 512) ** 0.5)
    ratio = x.square().sum(1).mean().item()
    close(ratio / target, 1, 0.05)


# Fluctuation: log variance of the tangent norm, n = 100 and L = 50.
def tangent_norms(kind, n=100, depth=50, networks=600):
    g = torch.Generator().manual_seed(1)
    x, u = torch.randn(networks, n, generator=g), torch.randn(networks, n, generator=g)
    u /= u.norm(dim=1, keepdim=True)
    for _ in range(depth):
        W = torch.randn(networks, n, n, generator=g)
        if kind == "orthogonal":
            Q, R = torch.linalg.qr(W)
            W = Q * torch.sign(torch.diagonal(R, dim1=1, dim2=2))[:, None, :]
        else:
            W = W / n**0.5
        gain = 1 if kind == "linear" else 2**0.5
        h = gain * torch.einsum("bij,bj->bi", W, x)
        t = gain * torch.einsum("bij,bj->bi", W, u)
        active = 1.0 if kind == "linear" else (h > 0).float()
        x, u = h * active, t * active
    return u.square().sum(1)


for kind, beta, tolerance in (("gaussian", 2.5, 0.4), ("linear", 1.0, 0.15), ("orthogonal", 1.47, 0.3)):
    norms = tangent_norms(kind)
    close(norms.log().var().item(), beta, tolerance)
    close(norms.mean().item(), 1.0, 0.3)
close(math.exp(-1.25 - 1.2816 * 2.5**0.5), 0.038, 0.001)
close(math.exp(-1.25 + 1.2816 * 2.5**0.5), 2.17, 0.03)
close(1.05**50, 11.47, 0.01)

# Spectrum of a product of ten Gaussian matrices.
g = torch.Generator().manual_seed(2)
J = torch.eye(400, dtype=torch.float64)
for _ in range(10):
    J = torch.randn(400, 400, generator=g, dtype=torch.float64) / 20 @ J
eigenvalues = torch.linalg.svdvals(J) ** 2
close(eigenvalues.mean().item(), 1, 0.1)
close(eigenvalues.var().item(), 10, 2.5)
close(eigenvalues.max().sqrt().item(), 5, 0.6)
close((eigenvalues < 1e-3).double().mean().item(), 0.5, 0.05)

# Correlation map and its asymptote.
c, seen = 0.0, {}
for layer in range(1, 1001):
    c = ((1 - c * c) ** 0.5 + c * (math.pi - math.acos(c))) / math.pi
    seen[layer] = c
for layer, value in ((1, 0.32), (5, 0.74), (20, 0.95), (50, 0.99)):
    close(seen[layer], value, 0.005)
close(1 - seen[100], 0.0036, 0.0001)
close(9 * math.pi**2 / 2 / 100**2, 0.0044, 0.0001)
close((1 - seen[1000]) / 1e-5, 4.3, 0.1)

# Residual scaling.
close(2.0**100 / 1e30, 1.27, 0.01)
close(1.01**100, 2.70, 0.01)
close((1 + 1e-4) ** 100, 1.01, 0.001)
g = torch.Generator().manual_seed(3)
n, trials, alpha = 200, 4000, 0.3
x = torch.ones(n)
branch = torch.relu(torch.randn(trials, n, n, generator=g) @ x * (2 / n) ** 0.5)
factor = ((x + alpha * branch).square().sum(1) / x.square().sum()).mean().item()
close(factor, 1 + 2 * alpha / math.pi**0.5 + alpha**2, 0.005)

# Batch normalisation factor and other arithmetic.
close(math.pi / (math.pi - 1), 1.467, 0.001)
close((0.5) / (0.5 - 1 / (2 * math.pi)), math.pi / (math.pi - 1), 1e-12)
close((math.pi / (math.pi - 1)) ** 50 / 1e8, 2.1, 0.1)
close(5.9 * 4.2**2 * 2.9**2 * 2.1**4 / 1e4, 1.7, 0.01)
close((2 / 576) ** 0.5, 0.0589, 1e-4)
close((2 / 1152) ** 0.5, 0.0417, 1e-4)
close(2.0 ** -11, 4.9e-4, 1e-5)
close(2.0 ** -15, 3.1e-5, 1e-6)
close(1.02**100, 7.2, 0.1)

# Quoted simulations. Each block seeds its own generator, so the printed values are reproducible.
def squares(B, n, g):
    return torch.randn(B, n, n, generator=g)


def apply(W, v):
    return (W @ v[..., None])[..., 0]


# Fluctuation table (medians and means).
g = torch.Generator().manual_seed(0)
for n, networks, median, mean in ((100, 1500, 0.29, 1.02), (400, 400, 0.76, 0.97)):
    x = torch.randn(networks, n, generator=g)
    x /= x.norm(dim=1, keepdim=True)
    u = torch.randn(networks, n, generator=g)
    u /= u.norm(dim=1, keepdim=True)
    for _ in range(50):
        W = squares(networks, n, g) / n**0.5
        h, t = 2**0.5 * apply(W, x), 2**0.5 * apply(W, u)
        x, u = h * (h > 0), t * (h > 0)
    norms = u.square().sum(1)
    close(norms.median().item(), median, 0.03)
    close(norms.mean().item(), mean, 0.05)
    close(norms.log().var().item(), {100: 2.63, 400: 0.60}[n], 0.1)

# Largest singular values of ReLU Jacobians, ten layers of width 400.
def smax(orthogonal):
    g = torch.Generator().manual_seed(0)
    values = []
    for _ in range(6):
        x = torch.randn(400, generator=g).double()
        J = torch.eye(400).double()
        for _ in range(10):
            W = torch.randn(400, 400, generator=g)
            if orthogonal:
                Q, R = torch.linalg.qr(W)
                W = Q * torch.sign(torch.diagonal(R))
            else:
                W = W / 20
            W = W.double()
            h = 2**0.5 * W @ x
            active = (h > 0).double()
            x = h * active
            J = 2**0.5 * active[:, None] * (W @ J)
        values.append(torch.linalg.svdvals(J).max().item() ** 2)
    return (sum(values) / 6) ** 0.5


close(smax(False), 6.57, 0.3)
close(smax(True), 4.69, 0.3)
close((math.e * 10 * 2) ** 0.5, 7.37, 0.01)
close((math.e * 10) ** 0.5, 5.21, 0.01)

# Residual stacks at width 200 and depth 100, 300 networks.
g = torch.Generator().manual_seed(0)
for alpha, relu_output, value in ((1.0, False, 1.13e30), (0.1, False, 2.70), (0.01, False, 1.01),
                                  (0.1, True, 2.2e4), (0.01, True, 1.37)):
    x = torch.randn(300, 200, generator=g)
    x /= x.norm(dim=1, keepdim=True)
    for _ in range(100):
        branch = apply(squares(300, 200, g), x) * 0.01**0.5
        branch = torch.relu(branch)
        if not relu_output:
            branch = apply(squares(300, 200, g), branch) / 200**0.5
        x = x + alpha * branch
    close(x.square().sum(1).mean().item() / value, 1, 0.05)

# Average-pooling head against a random head, ten ReLU layers at chi = 1.
g = torch.Generator().manual_seed(0)
weights = [squares(100, 300, g) * (2 / 300) ** 0.5 for _ in range(10)]
x = torch.randn(100, 300, generator=g)
masks = []
for W in weights:
    h = apply(W, x)
    masks.append((h > 0).float())
    x = h * masks[-1]
for head, value, tolerance in ((torch.randn(100, 300, generator=g), 1.05, 0.15),
                               (torch.ones(100, 300), 6.9, 1.0)):
    d = head
    for W, m in zip(weights[::-1], masks[::-1]):
        d = apply(W.mT, d * m)
    close((d.square().sum(1) / head.square().sum(1)).mean().item(), value, tolerance)

# Yang's square example: true mean 2 with the average head, 0 with a random head.
g = torch.Generator().manual_seed(0)
means = [[], []]
for _ in range(20):
    W = torch.randn(1000, 1000, generator=g) / 1000**0.5
    h = W @ torch.ones(1000)
    for i, v in enumerate((torch.ones(1000), torch.randn(1000, generator=g))):
        means[i].append((W.T @ (2 * h * v)).mean().item())
close(float(np.mean(means[0])), 2, 0.1)
close(float(np.mean(means[1])), 0, 0.1)

# Simulated tanh gradient ratios, width 500 and depth 30.
g = torch.Generator().manual_seed(0)
for sw2, value in ((1.0, 2.5e-4), (1.76, 1.05), (3.0, 287)):
    q = 1.0
    for _ in range(3000):
        q = sw2 * expect(lambda h: np.tanh(h) ** 2, q) + 0.05
    h = torch.randn(20, 500, generator=g) * q**0.5
    layers = []
    for _ in range(30):
        W = squares(20, 500, g) * (sw2 / 500) ** 0.5
        h = apply(W, torch.tanh(h)) + 0.05**0.5 * torch.randn(20, 500, generator=g)
        layers.append((W, 1 - torch.tanh(h) ** 2))
    d = torch.randn(20, 500, generator=g)
    start = d.square().sum(1)
    for W, m in layers[::-1]:
        d = apply(W.mT, d * m)
    close((d.square().sum(1) / start).mean().item() / value, 1, 0.05)

# Per-layer growth of squared gradients: plain, batch norm, layer norm.
g = torch.Generator().manual_seed(0)
for kind, low, high in (("none", 0.98, 1.02), ("bn", 1.45, 1.49), ("ln", 0.96, 1.03)):
    for _ in range(3):
        x = torch.randn(128, 500, generator=g)
        hidden = []
        for layer in range(50):
            h = x @ (torch.randn(500, 500, generator=g) * (2 / 500) ** 0.5).T
            if layer == 0:
                h.requires_grad_()
            h.retain_grad()
            hidden.append(h)
            if kind != "none":
                axis = 0 if kind == "bn" else 1
                h = (h - h.mean(axis, keepdim=True)) / h.std(axis, keepdim=True, unbiased=False)
            x = torch.relu(h)
        (x * torch.randn(128, 500, generator=g)).sum().backward()
        sizes = [h.grad.square().mean().item() for h in hidden]
        growth = (sizes[5] / sizes[-6]) ** (1 / 39)
        assert low < growth < high, (kind, growth)

# Samples shown in the chapter, verbatim.
import numpy as np

z, weight = np.polynomial.hermite_e.hermegauss(100)
weight = weight / weight.sum()

def fixed_point(sw2, sb2, steps=500):
    q = 1.0
    for _ in range(steps):
        q = sw2 * np.dot(weight, np.tanh(np.sqrt(q) * z) ** 2) + sb2
    chi = sw2 * np.dot(weight, np.cosh(np.sqrt(q) * z) ** -4)
    return q, chi

for sw2 in (1.0, 1.76, 3.0):
    q, chi = fixed_point(sw2, 0.05)
    print(sw2, round(q, 3), round(chi, 3), f"{chi ** 30:.2g}")

import torch
from torch import nn

class ScaledResidual(nn.Module):
    def __init__(self, width, blocks):
        super().__init__()
        self.inner = nn.Linear(width, width, bias=False)
        self.outer = nn.Linear(width, width, bias=False)
        nn.init.kaiming_normal_(self.inner.weight, nonlinearity="relu")
        nn.init.normal_(self.outer.weight, std=width ** -0.5)
        self.alpha = blocks ** -0.5

    def forward(self, x):
        return x + self.alpha * self.outer(torch.relu(self.inner(x)))

torch.manual_seed(0)
stack = nn.Sequential(*[ScaledResidual(256, 50) for _ in range(50)])
x = torch.randn(64, 256)
with torch.no_grad():
    print((stack(x).square().mean() / x.square().mean()).item())  # near e

import torch
from torch import nn

def layer_scales(sigma2, depth=30, width=512):
    torch.manual_seed(0)
    layers = [nn.Linear(width, width, bias=False) for _ in range(depth)]
    for layer in layers:
        nn.init.normal_(layer.weight, std=(sigma2 / width) ** 0.5)
    x, hidden = torch.randn(64, width), []
    for index, layer in enumerate(layers):
        h = layer(x)
        if index == 0:
            start = h
        h.retain_grad()
        hidden.append(h)
        x = torch.relu(h)
    (x * torch.randn_like(x)).sum().backward()   # random output head
    return [(h.square().mean().item(), h.grad.square().mean().item()) for h in hidden]

for sigma2 in (1.0, 2.0):
    scales = layer_scales(sigma2)
    print(sigma2, "forward", scales[-1][0] / scales[0][0],
          "backward", scales[0][1] / scales[-1][1])

# What the three samples should show.
assert [round(fixed_point(s, 0.05)[1], 3) for s in (1.0, 1.76, 3.0)] == [0.759, 1.0, 1.209]
with torch.no_grad():
    close((stack(x).square().mean() / x.square().mean()).item(), math.e, 0.4)
thin, he = layer_scales(1.0), layer_scales(2.0)
assert thin[-1][0] / thin[0][0] < 1e-8 and thin[0][1] / thin[-1][1] < 1e-8
assert 0.3 < he[-1][0] / he[0][0] < 3 and 0.3 < he[0][1] / he[-1][1] < 3
print("initialisation checks passed")
