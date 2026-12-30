"""Checks the numbers and proof steps of the adam chapter. Needs numpy and torch."""
import numpy as np
import torch

rng = np.random.default_rng(0)


def ratios(g, b1=0.9, b2=0.999, correct=True):
    """|m_hat/sqrt(v_hat)| at every step for one coordinate, eps = 0."""
    m = v = 0.0
    out = []
    for t, x in enumerate(g, 1):
        m = b1 * m + (1 - b1) * x
        v = b2 * v + (1 - b2) * x * x
        cm = 1 - b1**t if correct else 1.0
        cv = 1 - b2**t if correct else 1.0
        out.append((m / cm) / np.sqrt(v / cv) if v > 0 else 0.0)
    return np.array(out)


def bound(b1, b2):
    return (1 - b1) / np.sqrt((1 - b2) * (1 - b1**2 / b2))


def finite_bound(t, b1, b2):
    rho = b1**2 / b2
    return (bound(b1, b2) * np.sqrt(1 - rho**t)
            * np.sqrt(1 - b2**t) / (1 - b1**t))


print("== 1. scale invariance")
g = rng.standard_normal(500) + 0.3
for c in (1e-6, 3.0, 1e6):
    assert np.allclose(ratios(g), ratios(c * g))
assert np.allclose(ratios(g), -ratios(-g))
print("   multiplying g by c>0 leaves ratios unchanged; c<0 flips the sign")

print("== 2. step bound")
for b1, b2 in [(0.9, 0.999), (0.9, 0.99), (0.9, 0.98), (0.9, 0.95), (0.0, 0.999)]:
    paper = max(1.0, (1 - b1) / np.sqrt(1 - b2))  # their two cases
    print(f"   b1={b1} b2={b2}: ours {bound(b1, b2):.3f}  paper's {paper:.3f}")
b1, b2 = 0.9, 0.999
t = np.arange(1, 100001)
fb = finite_bound(t, b1, b2)
print(f"   finite-t bound: max {fb.max():.4f}, limit {bound(b1, b2):.4f}")
assert fb.max() <= bound(b1, b2) + 1e-9 and fb[0] <= 1 + 1e-9
for _ in range(2000):
    n = int(rng.integers(1, 60))
    g = rng.standard_normal(n) * np.exp(rng.uniform(-4, 4, n))
    assert np.all(np.abs(ratios(g)) <= finite_bound(t[:n], b1, b2) + 1e-9)

quiet = 20000  # long silence, so that 1 - b2**t is close to 1
z = np.zeros(quiet)
one = ratios(np.r_[z, 1.0])[-1]
two = ratios(np.r_[z, 1.0, 1.0])[-1]
burst = ratios(np.r_[z, np.ones(60)])[quiet:]
r = b2 / b1
grow = ratios(np.r_[z, r ** np.arange(150)])[-1]
print(f"   one spike {one:.4f}, two equal {two:.4f}")
print(f"   burst of k equal gradients: max {burst.max():.3f} at k={burst.argmax()+1};"
      f" k=5 {burst[4]:.3f}, k=10 {burst[9]:.3f}, k=20 {burst[19]:.3f}, k=50 {burst[49]:.3f}")
print(f"   growth by b2/b1={r:.4f} per step: {grow:.4f}")
assert abs(one - np.sqrt(10)) < 1e-6
assert two > 4.2 and burst.max() > 6 and abs(grow - bound(b1, b2)) < 1e-3
c99 = ratios(np.r_[z, np.ones(30)], 0.9, 0.99)[quiet:]
print(f"   b2=0.99, where 1-b1 = sqrt(1-b2): burst max {c99.max():.3f} (paper says <1)")
assert c99.max() > 1
nobc = ratios(np.ones(60), correct=False)
print(f"   no bias correction, constant g: t=1 {nobc[0]:.3f}, max {nobc.max():.3f}"
      f" at t={nobc.argmax()+1}")
assert np.allclose(ratios(np.full(50, 7.0)), 1.0)
print("   constant gradient with bias correction: ratio 1 at every step")

print("== 3. signal and noise (simulation, 20000 coordinates, t=6000)")


def stationary(mu, T=6000, n=5000):
    m = np.zeros(n)
    v = np.zeros(n)
    for t in range(1, T + 1):
        x = mu + rng.standard_normal(n)
        m = 0.9 * m + 0.1 * x
        v = 0.999 * v + 0.001 * x * x
    d = (m / (1 - 0.9**t)) / np.sqrt(v / (1 - 0.999**t))
    return d.mean(), np.sqrt((d**2).mean())


for mu in (0.0, 0.1, 0.5, 1.0, 3.0):
    mean, rms = stationary(mu)
    pm = mu / np.sqrt(mu**2 + 1)
    pr = np.sqrt((mu**2 + 0.1 / 1.9) / (mu**2 + 1))
    print(f"   mu/sigma={mu}: mean {mean:.3f} (formula {pm:.3f}), rms {rms:.3f} (formula {pr:.3f})")
    assert abs(mean - pm) < 0.01 and abs(rms - pr) < 0.01

print("== 4. early steps on pure noise: rms of m_hat/sqrt(v_hat)")
n = 200000
m = np.zeros(n)
v = np.zeros(n)
for t in range(1, 1001):
    x = rng.standard_normal(n)
    m = 0.9 * m + 0.1 * x
    v = 0.999 * v + 0.001 * x * x
    if t in (1, 2, 5, 10, 20, 50, 100, 1000):
        d = (m / (1 - 0.9**t)) / np.sqrt(v / (1 - 0.999**t))
        print(f"   t={t}: {np.sqrt((d**2).mean()):.3f}")

print("== 5. counterexample with beta1 = beta2 = 0")
for C in (3.0, 10.0):
    mean_g = C / 3 - 2 / 3
    mean_step = -(1 / 3 * np.sign(C) + 2 / 3 * np.sign(-1.0))  # in units of alpha
    print(f"   C={C}: E g = {mean_g:.3f}, E step = {mean_step:+.3f} alpha")
    assert mean_g > 0 and mean_step > 0

print("== 6. periodic counterexample (C,-1,-1), beta1=0, beta2=1/(1+C^2)")


def periodic(C, b2, alpha, decay, periods=3000, amsgrad=False, b1=0.0):
    x, m, v, vmax, t = 0.0, 0.0, 0.0, 0.0, 0
    losses, ends = [], []
    for _ in range(periods):
        loss = 0.0
        for slope in (C, -1.0, -1.0):
            t += 1
            loss += slope * x
            m = b1 * m + (1 - b1) * slope
            v = b2 * v + (1 - b2) * slope * slope
            vmax = max(vmax, v)
            a = alpha / np.sqrt(t) if decay else alpha
            x = np.clip(x - a * m / np.sqrt(vmax if amsgrad else v), -1, 1)
        losses.append(loss)
        ends.append(x)
    return ends, losses


for C in (2.01, 3.0, 4.0, 10.0, 100.0):
    b2 = 1 / (1 + C * C)
    v = 0.0
    for k in range(200):
        v1 = b2 * v + (1 - b2) * C * C
        v2 = b2 * v1 + (1 - b2)
        v3 = b2 * v2 + (1 - b2)
        assert v1 <= C * C + 1e-12 and v1 >= (1 - b2) * C * C - 1e-12
        assert v2 <= 2 * (1 - b2) + 1e-12 and v3 <= 1.4 * (1 - b2)
        net = -C / np.sqrt(v1) + 1 / np.sqrt(v2) + 1 / np.sqrt(v3)
        assert net >= 0.55 / np.sqrt(1 - b2)
        v = v3
    for decay in (False, True):
        ends, losses = periodic(C, b2, 0.1, decay, periods=5000)
        regret = losses[-1] - (-C + 2)
        assert ends[-1] == 1.0 and regret >= 2 * C - 4 - 1e-9
    print(f"   C={C}: iterate reaches 1 (constant and alpha/sqrt(t) steps), "
          f"regret per period {regret:.3f} >= {2*C-4:.3f}")
# the decaying-step claim in the proof: bracket is positive from step 4 on
for s in range(4, 100000):
    assert np.sqrt(0.5) * np.sqrt(s / (s + 1)) + np.sqrt(1 / 1.4) * np.sqrt(s / (s + 2)) > 1.3
ends, _ = periodic(3.0, 0.999, 0.1, True, periods=20000, b1=0.9)
print(f"   defaults (0.9, 0.999), C=3, alpha/sqrt(t): x ends at {ends[-1]:.3f}")
assert ends[-1] < -0.99
ends, _ = periodic(3.0, 0.1, 0.1, True, periods=20000, amsgrad=True)
print(f"   AMSGrad, b1=0, b2=0.1, C=3: x ends at {ends[-1]:.3f}")
assert ends[-1] < -0.9

print("== 7. AMSGrad regret bound with beta1 = 0, random linear losses")
for trial in range(200):
    T, b2, a = 500, rng.uniform(0, 0.999), rng.uniform(0.01, 1)
    g = rng.standard_normal(T) * 3 + rng.uniform(-1, 1)
    x = v = vh = reg = 0.0
    for t in range(1, T + 1):
        s = g[t - 1]
        reg += s * x
        v = b2 * v + (1 - b2) * s * s
        vh = max(vh, v)
        x = np.clip(x - a / np.sqrt(t) * s / np.sqrt(vh), -1, 1)
    reg -= -abs(g.sum())
    rhs = 4 * np.sqrt(T * vh) / (2 * a) + a * np.sqrt(1 + np.log(T)) * np.linalg.norm(g) / (2 * np.sqrt(1 - b2))
    assert reg <= rhs
print("   holds in 200 trials")

print("== 8. diagonal and rotated quadratics, steps until ||w|| < 1e-3 ||w0||")


def run(H, w0, method, lr, T=200000):
    w = w0.copy()
    m = np.zeros(2)
    v = np.zeros(2)
    for t in range(1, T + 1):
        g = H @ w
        if method == "gd":
            w = w - lr * g
        elif method == "adagrad":
            v += g * g
            w = w - lr * g / np.sqrt(v + 1e-300)
        else:
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            a = lr / np.sqrt(t) if method == "adam-decay" else lr
            w = w - a * (m / (1 - 0.9**t)) / (np.sqrt(v / (1 - 0.999**t)) + 1e-8)
        if np.linalg.norm(w) < 1e-3 * np.linalg.norm(w0):
            return t
    return None


D = np.diag([100.0, 1.0])
c = np.sqrt(0.5)
R = np.array([[c, -c], [c, c]])
rot = R @ D @ R.T
w0 = np.array([1.0, 1.0])
for name, H, start in [("diagonal", D, w0), ("rotated 45 deg", rot, R @ w0)]:
    for method, lr in [("gd", 0.01), ("adagrad", 0.5), ("adam", 0.01)]:
        print(f"   {name}: {method} lr={lr}: {run(H, start, method, lr)}")
assert [run(D, w0, m, lr) for m, lr in [("gd", 0.01), ("adagrad", 0.5), ("adam", 0.01)]] == [653, 13, 269]
assert [run(rot, R @ w0, m, lr) for m, lr in [("gd", 0.01), ("adagrad", 0.5), ("adam", 0.01)]] == [653, 973, 3306]
a = [run(np.diag([h, 1.0]), w0, "adam", 0.01) for h in (1.0, 100.0, 1e4)]
print(f"   adam on diag(h,1) for h=1,100,1e4: {a}")
assert a[0] == a[1] == a[2]

print("== 9. L2 penalty inside Adam against decoupled decay, zero data gradient")


def nodata(kind, lam, T=1000, alpha=1e-3, theta=1.0):
    m = v = 0.0
    for t in range(1, T + 1):
        if kind == "adamw":
            theta *= 1 - alpha * lam
        else:
            g = lam * theta
            m = 0.9 * m + 0.1 * g
            v = 0.999 * v + 0.001 * g * g
            theta -= alpha * (m / (1 - 0.9**t)) / (np.sqrt(v / (1 - 0.999**t)) + 1e-8)
    return theta


for lam in (1e-2, 1e-4):
    for T in (100, 500, 1000):
        print(f"   lambda={lam} T={T}: L2-in-Adam {nodata('l2', lam, T):.4f}, AdamW {nodata('adamw', lam, T):.6f}")
for T, want in [(100, 0.90), (500, 0.56), (1000, 0.26)]:
    assert all(round(float(nodata("l2", lam, T)), 2) == want for lam in (1e-2, 1e-4))
assert [round(nodata("adamw", 1e-2, T), 4) for T in (100, 500, 1000)] == [0.999, 0.995, 0.99]
m = v = 0.0
for t in range(1, 101):
    m = 0.9 * m + 0.1e-8
    v = 0.999 * v + 0.001e-16
print(f"   eps=1e-8, constant g=1e-8: step {(m/(1-0.9**t))/(np.sqrt(v/(1-0.999**t))+1e-8):.3f} alpha")

print("== 10. RAdam rectifier and linear warmup over 2/(1-b2) = 2000 steps")
b2 = 0.999
rinf = 2 / (1 - b2) - 1
first = None
for t in range(1, 100001):
    rho = rinf - 2 * t * b2**t / (1 - b2**t)
    r = np.sqrt((rho - 4) * (rho - 2) * rinf / ((rinf - 4) * (rinf - 2) * rho)) if rho > 4 else None
    if r is not None and first is None:
        first = t
    if t in (1, 5, 6, 10, 100, 1000, 2000, 4000, 10000):
        print(f"   t={t}: rho={rho:.2f} r={'momentum only' if r is None else f'{r:.4f}'} linear={min(1, t/2000):.4f}")
print(f"   first t with rho>4: {first}")
for rho in (6, 10, 50, 500):
    s = 1 / np.sqrt(rng.chisquare(rho, 1_000_000) / rho)
    print(f"   Var psi at rho={rho}: sampled {s.var():.5f}, first order {rho/(2*(rho-2)*(rho-4)):.5f}")

print("== 11. stationary spread on f=w^2/2 with unit gradient noise")
for alpha in (0.1, 0.01, 0.001):
    n = 1000
    w = np.zeros(n)
    m = np.zeros(n)
    v = np.zeros(n)
    T = int(max(20000, 40 / alpha))
    acc = cnt = 0
    for t in range(1, T + 1):
        g = w + rng.standard_normal(n)
        m = 0.9 * m + 0.1 * g
        v = 0.999 * v + 0.001 * g * g
        w -= alpha * (m / (1 - 0.9**t)) / (np.sqrt(v / (1 - 0.999**t)) + 1e-8)
        if t > T // 2 and t % 20 == 0:
            acc += np.mean(w**2)
            cnt += 1
    print(f"   alpha={alpha}: rms w {np.sqrt(acc/cnt):.4f}, sqrt(alpha/2) {np.sqrt(alpha/2):.4f}")
    assert abs(np.sqrt(acc / cnt) / np.sqrt(alpha / 2) - 1) < 0.03

print("== 12. optimiser state for one 4096 x 4096 weight, FP32")
n = 4096
for name, k in [("SGD momentum", n * n), ("Adam", 2 * n * n), ("AMSGrad", 3 * n * n),
                ("Adafactor, no momentum", 2 * n), ("Shampoo statistics only", 2 * n * n)]:
    print(f"   {name}: {k*4/1e6:.3f} MB")
print(f"   first Adam step norm for d=124e6, alpha=1e-3: {1e-3*np.sqrt(124e6):.2f}")
print("== 13. numbers quoted in the chapter")
z = np.zeros(20000)
for k, want in [(2, 4.25), (5, 5.80), (12, 6.57)]:
    assert round(float(ratios(np.r_[z, np.ones(k)])[-1]), 2) == want
assert [round(float(bound(0.9, b)), 2) for b in (0.999, 0.99, 0.95)] == [7.27, 2.35, 1.16]
assert round(float(bound(0.0, 0.999)), 1) == 31.6
assert round(float(0.999 / 0.9), 2) == 1.11
assert int(np.sum(np.sign(np.r_[np.full(9, 0.1), -0.9]))) == 8
assert int(np.ceil(np.log(1e-3 * np.sqrt(2)) / np.log(0.99))) == 653
assert np.isclose(100 / 3 - 2 / 3, 98 / 3)
assert round(float(0.5 / np.sqrt(1.25)), 2) == 0.45
assert round(float(np.sqrt((0.25 + 1 / 19) / 1.25)), 2) == 0.49
assert 2 / (1 - 0.999) - 1 > 1998.9

print("== 14. proposition 3 and the AdaGrad bound identity")
for _ in range(100):
    w, g, sc = rng.standard_normal(5), rng.standard_normal(5), rng.uniform(0.1, 10, 5)
    eta, lam = 0.01, 0.1
    assert np.allclose(w - eta * (g + lam / eta * sc * w) / sc, (1 - lam) * w - eta * g / sc)
    G = rng.uniform(0.1, 10, 5)  # per-coordinate sums of squared gradients
    best = 5 * np.sqrt(G) / np.sqrt(G).sum()
    assert np.isclose(np.sqrt(2 * 5) * np.sqrt((G / best).sum()), np.sqrt(2) * np.sqrt(G).sum())

print("== 15. the chapter's AdamW step against torch.optim.AdamW")


import torch


def adamw_step(w, g, m, v, k, lr=1e-3, betas=(0.9, 0.999), eps=1e-8, wd=0.01):
    b1, b2 = betas
    w.mul_(1 - lr * wd)                        # decay, outside the ratio
    m.mul_(b1).add_(g, alpha=1 - b1)           # loss gradient only
    v.mul_(b2).addcmul_(g, g, value=1 - b2)
    denom = (v / (1 - b2**k)).sqrt().add_(eps)
    w.addcdiv_(m, denom, value=-lr / (1 - b1**k))

torch.manual_seed(0)
w = torch.randn(7, dtype=torch.float64)
ref = w.clone().requires_grad_()
opt = torch.optim.AdamW([ref], lr=1e-2, weight_decay=0.1)
m, v = torch.zeros_like(w), torch.zeros_like(w)
for k in range(1, 51):
    g = torch.randn(7, dtype=torch.float64)
    ref.grad = g.clone()
    opt.step()
    adamw_step(w, g, m, v, k, lr=1e-2, wd=0.1)
    assert torch.allclose(w, ref.detach(), rtol=0, atol=1e-12)
print("all assertions passed")
