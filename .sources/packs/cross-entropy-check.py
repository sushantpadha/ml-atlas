"""Checks every number marked "ours" in cross-entropy.md. Standard library only."""

from math import ceil, exp, isclose, log, log2

H = lambda p: -sum(a * log(a) for a in p if a)
CE = lambda p, q: -sum(a * log(b) if b else float("-inf") for a, b in zip(p, q) if a)
KL = lambda p, q: CE(p, q) - H(p)

print("--- 1. one truth, two forecasts")
p, q = (0.5, 0.25, 0.25), (0.125, 0.125, 0.75)
for name, v in [("H(p)", H(p)), ("CE", CE(p, q)), ("KL(p||q)", KL(p, q)), ("KL(q||p)", KL(q, p))]:
    print(f"{name:10s} {v:.4f} nats  {v / log(2):.4f} bits")
assert isclose(H(p), 1.5 * log(2))
assert isclose(CE(p, q), 2.75 * log(2) - 0.25 * log(3))
print("perplexity of q on p", exp(CE(p, q)), "floor", exp(H(p)))

print("--- 2. linear, quadratic (Brier) and log score")
p = (0.5, 0.3, 0.2)
for q in [p, (1.0, 0.0, 0.0), (0.7, 0.2, 0.1)]:
    linear = sum(a * b for a, b in zip(p, q))  # reward
    brier = sum(a * sum(((i == k) - q[i]) ** 2 for i in range(3)) for k, a in enumerate(p))  # loss
    print(q, f"linear {linear:.4f}  brier {brier:.4f}  log {CE(p, q):.4f}")

print("--- 3. misspecified family (theta^2, 2 theta (1-theta), (1-theta)^2), counts 6,1,3")
n = (6, 1, 3)
ph = tuple(c / sum(n) for c in n)
fam = lambda t: (t * t, 2 * t * (1 - t), (1 - t) ** 2)
t = (2 * n[0] + n[1]) / (2 * sum(n))
grid = [i / 100000 for i in range(1, 100000)]
assert abs(min(grid, key=lambda s: CE(ph, fam(s))) - t) < 1e-4
q = fam(t)
print("theta_ml", t, "q", [round(v, 4) for v in q])
print(f"H {H(ph):.4f}  CE {CE(ph, q):.4f}  KL {KL(ph, q):.4f}  perplexity {exp(CE(ph, q)):.3f} vs {exp(H(ph)):.3f}")
rev = [KL(fam(s), ph) for s in grid]
mins = [(grid[i], rev[i]) for i in range(1, len(rev) - 1) if rev[i] < rev[i - 1] and rev[i] < rev[i + 1]]
print("local minima of reverse KL", [(round(a, 4), round(b, 4)) for a, b in mins])
r = min(mins, key=lambda m: m[1])[0]
print("reverse q", [round(v, 4) for v in fam(r)], "forward KL there", round(KL(ph, fam(r)), 4))

print("--- 4. add-one smoothing (Dirichlet(2,2,2) MAP), counts 3,1,0")
n = (3, 1, 0)
ml = tuple(c / 4 for c in n)
mp = tuple((c + 1) / 7 for c in n)
print("ML", ml, "MAP", [round(v, 4) for v in mp])
truth = (0.5, 0.3, 0.2)
print("expected loss ML", CE(truth, ml), " MAP", round(CE(truth, mp), 4), " floor", round(H(truth), 4))

print("--- 5. code lengths")
p = (0.5, 0.3, 0.2)
lengths = [ceil(-log2(a)) for a in p]
avg = sum(a * l for a, l in zip(p, lengths))
h = H(p) / log(2)
print("Shannon lengths", lengths, "Kraft sum", sum(2.0 ** -l for l in lengths), "avg", avg, "H bits", round(h, 4))
assert h <= avg < h + 1
print("Huffman lengths [1,2,2] avg", 0.5 + 0.6 + 0.4)

print("--- 6. locality: a proper local score must have p_x s_x'(p_x) constant; random check")
import random

random.seed(0)
rand = lambda: (lambda w: [x / sum(w) for x in w])([random.random() + 1e-3 for _ in range(3)])
worst = {"log": 0.0, "minus_q": 0.0, "square(1-q)": 0.0}
for _ in range(100000):
    p, q = rand(), rand()
    for name, s in [("log", lambda v: -log(v)), ("minus_q", lambda v: -v), ("square(1-q)", lambda v: (1 - v) ** 2)]:
        gain = sum(a * (s(a) - s(b)) for a, b in zip(p, q))  # >0 means lying paid
        worst[name] = max(worst[name], gain)
print("largest gain from lying", {k: round(v, 4) for k, v in worst.items()})
assert worst["log"] <= 1e-12 and worst["minus_q"] > 0.1 and worst["square(1-q)"] > 0.01

print("--- 7. Gaussian noise: NLL - SSE/(2 s^2) is constant")
from math import pi

y, s2 = [1.0, 2.0, 4.0], 0.5
for mu in [0.0, 2.0, 7 / 3]:
    nll = sum(0.5 * log(2 * pi * s2) + (v - mu) ** 2 / (2 * s2) for v in y)
    print(round(nll - sum((v - mu) ** 2 for v in y) / (2 * s2), 6))

print("--- 8. Deletang figure 1: ideal and arithmetic code length of AIXI")
pr = 0.45 * 0.6 * 0.35 * 0.2
print("P", round(pr, 4), "ideal bits", round(-log2(pr), 3), "ceil + 1 =", ceil(-log2(pr)) + 1)
assert ceil(-log2(pr)) + 1 == 7
