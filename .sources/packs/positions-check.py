"""Numbers quoted in positions.md. Run: python3 .sources/packs/positions-check.py"""
import math
import numpy as np

rng = np.random.default_rng(0)
np.set_printoptions(precision=4, suppress=True)


def softmax(z):
    z = z - z.max(axis=-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)


def R(a):
    return np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])


def attend(X, mask=False):
    S = X @ X.T  # q = k = v = x, unscaled
    if mask:
        S = np.where(np.tri(len(X)) > 0, S, -np.inf)
    return softmax(S) @ X


print("== 1 dog bites man (dog, bites, man)")
dog, bites, man = np.array([1., 0]), np.array([1., 1]), np.array([0., 1])
a, b = np.stack([dog, bites, man]), np.stack([man, bites, dog])
print("no positions: dog row", attend(a)[0], attend(b)[2])
P = np.array([[0, 0], [.5, 0], [1, 0]])
print("with rows   : dog row", attend(a + P)[0], attend(b + P)[2])
print("causal      : dog row", attend(a, True)[0], attend(b, True)[2])
print("causal, last row      ", attend(a, True)[2], attend(np.stack([bites, dog, man]), True)[2])

print("== 2 causal softmax and prefix size")
w = np.array([0.3, -0.7])
for n in (2, 5, 9):
    print("copies of one token, n=%d" % n, attend(np.tile(w, (n, 1)), True)[-1])
# uniform attention, value = 1 on BOS only
for n in (1, 2, 4, 10):
    print("BOS head n=%d output" % n, (np.ones(n) / n) @ np.eye(n)[0])

print("== 3 worked RoPE example, theta = 90 degrees")
q, k = np.array([2., 1]), np.array([1., 3])
t = math.pi / 2
for m, n in [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (7, 8), (8, 7)]:
    print(f"m={m} n={n} s={n-m:+d} score", round(float((R(m*t) @ q) @ (R(n*t) @ k)), 6))
keys = np.array([[1., 3], [2, 1], [0, 1]])
for shift in (0, 100):
    s = np.array([(R((2+shift)*t) @ q) @ (R((i+shift)*t) @ keys[i]) for i in range(3)])
    print("shift", shift, "scores", s.round(6), "weights", softmax(s / math.sqrt(2)))

print("== 4 queries and keys differ when A is not orthogonal")
A = np.array([[1., 1], [0, 1]])
mp = np.linalg.matrix_power
for m, n in [(0, 1), (3, 4), (5, 2)]:
    Pm, Sn = mp(np.linalg.inv(A).T, m), mp(A, n)
    print(m, n, "P^T S == A^(n-m):", np.allclose(Pm.T @ Sn, mp(A, n - m)))
# ALiBi as affine maps: q~ = (q,1,0), k~ = (k,0,1), shear beta on the two extra coordinates
beta = 0.25
def Ab(j):
    return np.array([[1, beta * j], [0, 1]])
for m, n in [(5, 2), (9, 6)]:
    qt, kt = np.array([1., 0]), np.array([0., 1])
    print("ALiBi term", m, n, float(qt @ Ab(n - m) @ kt), "expected", -beta * (m - n))

print("== 5 cross terms: sinusoid table, d=4, omega=(1, 0.01)")
om = np.array([1.0, 0.01])
def pe(p):
    return np.ravel([[math.sin(w * p), math.cos(w * p)] for w in om])
x = np.array([1., 0, 1, 0]); y = np.array([0., 1, 0, 1])
for m, n in [(3, 1), (13, 11), (103, 101)]:
    print(f"m={m} n={n}: p.p={pe(m)@pe(n):.4f}  (x+p).(y+p)={(x+pe(m))@(y+pe(n)):.4f}")
M = np.diag([2., 1, 1, 1])
for m, n in [(3, 1), (13, 11), (103, 101)]:
    print(f"m={m} n={n}: p^T diag(2,1,1,1) p = {pe(m)@M@pe(n):.4f}")

print("== 6 additive biases")
for h in (8,):
    print("ALiBi slopes", [2 ** (-8 * (i + 1) / h) for i in range(h)])
def bucket(rel, bidirectional, nb=32, maxd=128):
    ret = 0
    if bidirectional:
        nb //= 2
        ret += nb if rel > 0 else 0
        rel = abs(rel)
    else:
        rel = -min(rel, 0)
    exact = nb // 2
    if rel < exact:
        return ret + rel
    big = exact + int(math.log(rel / exact) / math.log(maxd / exact) * (nb - exact))
    return ret + min(big, nb - 1)
starts = {}
for d in range(0, 400):
    starts.setdefault(bucket(-d, False), []).append(d)
print("T5 causal buckets (distance ranges):", {b: (v[0], v[-1]) for b, v in starts.items()})

print("== 7 wavelengths 2*pi/theta_i")
for dh, base in [(64, 10000), (128, 10000), (128, 500000)]:
    th = base ** (-np.arange(0, dh, 2) / dh)
    wl = 2 * math.pi / th
    print(f"d_h={dh} base={base}: shortest {wl[0]:.2f}, median {np.median(wl):.0f}, longest {wl[-1]:.0f}; "
          f"pairs longer than 4096 tokens: {(wl > 4096).sum()}/{dh//2}; adjacent ratio {wl[1]/wl[0]:.4f}")

print("== 8 no decay: offsets where a two-frequency score returns to its value at 0")
th = np.array([1.0, 0.01])
score = lambda s: np.cos(np.outer(s, th)).sum(1)
s = np.arange(1, 1_000_001)
v = score(s)
for lo in (10, 1000, 100000):
    hit = s[(s >= lo) & (v > 1.99)][0]
    print(f"first s>={lo} with score>1.99: {hit}, score {score([hit])[0]:.5f}")
dh = 64
th = 10000.0 ** (-np.arange(0, dh, 2) / dh)
u = lambda s: np.cos(np.outer(s, th)).sum(1)
print("all-ones-pair score at s = 0,1,10,100,1000,10000:", u([0, 1, 10, 100, 1000, 10000]))

print("== 9 any values at 2p consecutive offsets")
th = np.array([0.5, 1.3, 2.4])
S = np.arange(6)
F = np.hstack([np.cos(np.outer(S, th)), np.sin(np.outer(S, th))])
target = np.array([0., 0, 0, 1, 0, 0])
c = np.linalg.solve(F, target)
print("rank", np.linalg.matrix_rank(F), "coeffs", c, "reconstructed", (F @ c).round(10))

print("== 10 fit inside a window, then leave it (64 frequencies, base 10000)")
dh = 128
th = 10000.0 ** (-np.arange(0, dh, 2) / dh)
feat = lambda s: np.hstack([np.cos(np.outer(s, th)), np.sin(np.outer(s, th))])
s_in = np.arange(0, 2048)
for seed in range(3):
    y = np.random.default_rng(seed).uniform(-1, 1, 2048)
    c = np.linalg.lstsq(feat(s_in), y, rcond=1e-12)[0]
    half = feat(s_in + 0.5) @ c
    out = feat(np.arange(2048, 4096)) @ c
    print(f"seed {seed}: max|fit| in window {np.abs(feat(s_in)@c).max():.2f}, at half offsets {np.abs(half[:-1]).max():.2f}, "
          f"beyond window {np.abs(out).max():.3g}, sum|h| {np.hypot(c[:64], c[64:]).sum():.3g}")

for rc in (1e-4,):
    y = np.random.default_rng(0).uniform(-1, 1, 2048)
    c = np.linalg.lstsq(feat(s_in), y, rcond=rc)[0]
    print(f"seed 0, small singular values cut (rcond={rc}): beyond window {np.abs(feat(np.arange(2048, 4096)) @ c).max():.3g}, rank kept", int((np.linalg.svd(feat(s_in), compute_uv=False) > rc * np.linalg.svd(feat(s_in), compute_uv=False)[0]).sum()))

print("== 11 block form of a random orthogonal A, both directions of the theorem")
d = 6
O = np.linalg.qr(rng.standard_normal((d, d)))[0]
D = np.zeros((d, d)); D[:2, :2] = R(0.7); D[2:4, 2:4] = R(2.1); D[4, 4] = 1; D[5, 5] = -1
A = O @ D @ O.T
q, k = rng.standard_normal(d), rng.standard_normal(d)
for m, n in [(0, 4), (9, 13)]:
    lhs = (mp(A, m) @ q) @ (mp(A, n) @ k)
    rhs = (O.T @ q) @ mp(D, n - m) @ (O.T @ k)
    print(m, n, round(float(lhs), 8), round(float(rhs), 8))

print("== 12 xPos-style scaling: keys xi^-n, queries xi^m")
xi, th1 = 0.9, math.pi / 2
q, k = np.array([2., 1]), np.array([1., 3])
for m, n in [(3, 1), (13, 11)]:
    val = (xi ** m * R(m * th1) @ q) @ (xi ** -n * R(n * th1) @ k)
    print(m, n, round(float(val), 6), "expected", round(float(xi ** (m - n) * q @ R((n - m) * th1) @ k), 6))

print("== 13 pairing conventions")
x = np.arange(1., 9)
th = np.array([0.3, 0.2, 0.1, 0.05]); m = 5
c_, s_ = np.cos(m * th), np.sin(m * th)
def adjacent(x):
    a, b = x[0::2], x[1::2]
    out = np.empty_like(x); out[0::2] = a * c_ - b * s_; out[1::2] = a * s_ + b * c_
    return out
def halves(x):
    a, b = x[:4], x[4:]
    return np.concatenate([a * c_ - b * s_, a * s_ + b * c_])
perm = np.r_[0:8:2, 1:8:2]  # adjacent order -> halves order
print("halves(x[perm]) == adjacent(x)[perm]:", np.allclose(halves(x[perm]), adjacent(x)[perm]))

print("== 14 cost")
B, h, dh, N = 1, 32, 128, 4096
print("rotation flops per layer, q and k:", 2 * h * N * 3 * dh, "; score flops, full causal about:", h * N * N * dh)
