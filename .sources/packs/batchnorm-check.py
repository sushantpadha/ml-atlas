"""Checks every "ours" number and identity in batchnorm.md. CPU, float64."""

import math

import numpy as np
import torch

torch.set_default_dtype(torch.float64)
torch.manual_seed(0)


def show(name, value):
    if torch.is_tensor(value):
        value = [round(v, 4) for v in value.flatten().tolist()]
    print(f"{name}: {value}")


def norm(x, dim, eps=0.0):
    mu = x.mean(dim, keepdim=True)
    var = ((x - mu) ** 2).mean(dim, keepdim=True)
    return (x - mu) / torch.sqrt(var + eps)


print("(a) backward pass, x = (2,4,6,8), gamma=2, beta=1")
for eps in (0.0, 1.0):
    x = torch.tensor([2.0, 4, 6, 8], requires_grad=True)
    g = torch.tensor([1.0, 0, 0, 0])
    xh = norm(x, 0, eps)
    y = 2 * xh + 1
    (y * g).sum().backward()
    s = math.sqrt(5 + eps)
    m = 4
    ours = 2 / s * (g - g.mean() - xh.detach() * (g * xh.detach()).mean())
    show(f" eps={eps} xhat", xh.detach())
    show(f" eps={eps} dL/dx", x.grad)
    assert torch.allclose(ours, x.grad)
    J = (torch.eye(m) - torch.ones(m, m) / m - torch.outer(xh, xh).detach() / m) / s
    show(f" eps={eps} eigenvalues of J", torch.linalg.eigvalsh(J))
    show(f" eps={eps} 1/s and eps/s^3", torch.tensor([1 / s, eps / s**3]))
    show(f" eps={eps} sum dL/dx", x.grad.sum().item())

print("(b) scale identity with eps: <x, dL/dx> = eps/s^2 * <xhat, dL/dxhat>")
x = torch.randn(8, requires_grad=True)
g = torch.randn(8)
eps = 0.3
(norm(x, 0, eps) * g).sum().backward()
xh = norm(x.detach(), 0, eps)
s2 = x.detach().var(unbiased=False) + eps
show(" lhs, rhs", torch.stack([x.detach() @ x.grad, eps / s2 * (xh @ g)]))

print("(c) weight identities through a batch-normalised neuron")
H = torch.randn(16, 5) + 0.5
t = torch.randn(16)


def loss(w, eps=0.0):
    return (torch.tanh(1.3 * norm(H @ w, 0, eps) + 0.2) - t).pow(2).mean()


def grad(w, eps=0.0):
    w = w.clone().requires_grad_(True)
    loss(w, eps).backward()
    return w.grad


w = torch.randn(5)
g = grad(w)
u = w / w.norm()
eta, lam = 0.5, 0.01
show(" w.g", (w @ g).item())
show(" |g(3w) - g(w)/3|", (grad(3 * w) - g / 3).norm().item())
w1 = w - eta * g
show(" norm^2 step, lhs rhs", torch.stack([w1 @ w1, w @ w + eta**2 * g @ g]))
u1 = u - eta / (w @ w) * grad(u)
show(" direction update error", (w1 / w1.norm() - u1 / u1.norm()).norm().item())
w2 = (1 - eta * lam) * w - eta * g
show(" decayed norm^2, lhs rhs", torch.stack([w2 @ w2, (1 - eta * lam) ** 2 * (w @ w) + eta**2 * g @ g]))
eta, lam = 0.5, 0.01
show(" w.g with eps=1e-5, and with eps=1", torch.tensor([w @ grad(w, 1e-5), w @ grad(w, 1.0)]))

print("(d) equilibrium: eta=0.1, lambda=0.001, E|unit gradient|^2 = 1, d=50")


def simulate(alpha, steps=400_000, d=50, eta=0.1, lam=0.001):
    rng = np.random.default_rng(1)
    w = rng.standard_normal(d)
    w /= np.linalg.norm(w)
    v = np.zeros(d)
    r2s, angles = [], []
    for step in range(steps):
        r = np.linalg.norm(w)
        uu = w / r
        z = rng.standard_normal(d)
        z -= (z @ uu) * uu
        z /= math.sqrt(d - 1)
        g = z / r
        v = alpha * v + g + lam * w
        new = w - eta * v
        if step > steps // 2:
            r2s.append(r * r)
            c = (new @ w) / (np.linalg.norm(new) * r)
            angles.append(math.acos(min(1.0, c)))
        w = new
    return float(np.mean(r2s)), float(np.mean(angles))


for alpha in (0.0, 0.9):
    r2, angle = simulate(alpha)
    theory_r2 = math.sqrt(0.1 / (0.001 * (1 - alpha) * (2 - 0.001 * 0.1 / (1 + alpha))))
    theory_angle = math.sqrt(2 * 0.001 * 0.1 / (1 + alpha))
    show(f" alpha={alpha} |w|^2 simulated, theory", torch.tensor([r2, theory_r2]))
    show(f" alpha={alpha} angle simulated, theory", torch.tensor([angle * 1000, theory_angle * 1000]))
r2 = 1.0
for _ in range(100_000):
    r2 = (1 - 1e-4) ** 2 * r2 + 0.01 / r2
show(" deterministic fixed point, G=1", r2)
show(" cos(step angle) there", (1 - 1e-4) * math.sqrt(r2) / math.sqrt((1 - 1e-4) ** 2 * r2 + 0.01 / r2))

print("(e) batch dependence")
for batch in ([2.0, 4, 6, 8], [2.0, 0, -2, -4]):
    show(f" batch {batch}", norm(torch.tensor(batch), 0))
X = torch.tensor([[1.0, 2, 6], [5, 4, 0], [3, 9, 3]])
show(" BN of X (columns)", norm(X, 0))
show(" LN of X (rows)", norm(X, 1))
show(" r, d for batch (2,4,6,8) vs population mean 3 var 4", torch.tensor([math.sqrt(5) / 2, (5 - 3) / 2]))

print("(f) layer norm on a linear layer")
W = torch.randn(3, 4, requires_grad=True)
x = torch.randn(3)
c = torch.randn(4)
(norm(x @ W, 0) @ c).backward()
show(" Frobenius <W, grad>", (W * W.grad).sum().item())
show(" per-output-neuron <w_k, grad_k>", (W * W.grad).sum(0))
show(" row sums of grad (shift invariance)", W.grad.sum(1))
for d in (2, 3):
    a = torch.randn(d, requires_grad=True)
    J = torch.autograd.functional.jacobian(lambda z: norm(z, 0), a)
    show(f" d={d} Jacobian norm, 1/sigma", torch.tensor([torch.linalg.matrix_norm(J, 2), 1 / a.detach().std(unbiased=False)]))

print("(g) pre-LN transformer: joint scale of all writers to the stream")
V, N, d = 7, 5, 6
p = {"E": torch.randn(V, d), "P": torch.randn(N, d), "U": torch.randn(d, V)}
for layer in range(2):
    for k in ("Q", "K", "Vv", "O"):
        p[f"{k}{layer}"] = torch.randn(d, d) * 0.5
    p[f"A{layer}"] = torch.randn(d, 4 * d) * 0.3
    p[f"a{layer}"] = torch.randn(4 * d)
    p[f"B{layer}"] = torch.randn(4 * d, d) * 0.3
    p[f"b{layer}"] = torch.randn(d) * 0.3
    for n in ("g1", "g2"):
        p[f"{n}{layer}"] = torch.randn(d)
        p[f"{n}b{layer}"] = torch.randn(d) * 0.2
writers = ["E", "P", "O0", "O1", "B0", "B1", "b0", "b1"]
ids = torch.tensor([1, 4, 2, 6, 0])


def forward(p, eps=0.0, tied=False):
    h = p["E"][ids] + p["P"]
    for i in range(2):
        z = norm(h, 1, eps) * p[f"g1{i}"] + p[f"g1b{i}"]
        scores = (z @ p[f"Q{i}"]) @ (z @ p[f"K{i}"]).T / math.sqrt(d)
        scores = scores.masked_fill(torch.ones(N, N).triu(1).bool(), -1e30)
        h = h + torch.softmax(scores, -1) @ (z @ p[f"Vv{i}"]) @ p[f"O{i}"]
        z = norm(h, 1, eps) * p[f"g2{i}"] + p[f"g2b{i}"]
        h = h + torch.relu(z @ p[f"A{i}"] + p[f"a{i}"]) @ p[f"B{i}"] + p[f"b{i}"]
    head = p["E"].T if tied else p["U"]
    return norm(h, 1, eps) @ head


def scaled(a, names=writers):
    return {k: (a * v if k in names else v) for k, v in p.items()}


def diff(a, **kw):
    return (forward(scaled(a), **kw) - forward(p, **kw)).abs().max().item()


show(" max |logit change|, a=10, eps=0", diff(10.0))
print(f" eps=1e-5: a=10 {diff(10.0, eps=1e-5):.2e}, a=1e-3 {diff(1e-3, eps=1e-5):.2e}")
show(" tied head, a=10", diff(10.0, tied=True))
show(" only O0 scaled", (forward(scaled(10.0, ["O0"])) - forward(p)).abs().max().item())
q = {k: v.clone().requires_grad_(True) for k, v in p.items()}
torch.log_softmax(forward(q), -1)[:, 3].sum().backward()
show(" sum over writers of <theta, grad>", sum((q[k] * q[k].grad).sum() for k in writers).item())
show(" <O0,grad>, <B1,grad>, <E,grad>", torch.tensor([(q[k] * q[k].grad).sum() for k in ("O0", "B1", "E")]))
show(" shift: max |row sum of grad O0|", q["O0"].grad.sum(1).abs().max().item())

w = torch.randn(5)
eta, lam = 0.5, 0.01
print("(h) weight decay equals an exponentially growing step size")
vv = w.clone()
for step in range(50):
    w = (1 - eta * lam) * w - eta * grad(w)
    vv = vv - eta * (1 - eta * lam) ** (-2 * step - 1) * grad(vv)
show(" direction difference after 50 steps", (w / w.norm() - vv / vv.norm()).norm().item())
