"""Recompute the numbers marked "ours" in variance.md. Standard library only."""
import itertools, math, random, struct
from fractions import Fraction as F
ln = math.log

def EV(dist):  # dist: list of (prob, value)
    m = sum(p * v for p, v in dist)
    return m, sum(p * (v - m) ** 2 for p, v in dist)

print("die", EV([(F(1, 6), F(k)) for k in range(1, 7)]))
print("two laws, mean 0", EV([(.5, -1), (.5, 1)]), EV([(.02, -5), (.96, 0), (.02, 5)]))

X = [(F(1, 3), F(v)) for v in (-1, 0, 1)]
print("X, X^2: cov", sum(p * v**3 for p, v in X) - sum(p * v for p, v in X) * sum(p * v * v for p, v in X))

pop = [1, 3, 5, 11]
for name, it in (("with", itertools.product(pop, repeat=2)), ("without", itertools.permutations(pop, 2))):
    s = [F(a + b, 2) for a, b in it]
    print(name, "replacement", EV([(F(1, len(s)), v) for v in s]))
print("population", EV([(F(1, 4), F(v)) for v in pop]))

print("equicorrelated, sigma2=1: rho, B, var")
for rho in (0, .1, .5, 1):
    print(rho, [round(rho + (1 - rho) / B, 4) for B in (1, 2, 4, 16, 256, 32768)])
for rho in (.001, .01):
    print(rho, 32768, rho + (1 - rho) / 32768, "effective n", 32768 / (1 + 32767 * rho))

# toy batch of the expectation pack: concepts a (3/4), b (1/4)
p = .75
def soft(r):
    s = sum(map(math.exp, r)); return [math.exp(v) / s for v in r]
for B in (2, 3, 4, 8):
    for kind in ("affinity", "hard"):
        out = []
        for b in itertools.product((0, 1), repeat=B):
            pr = math.prod(p if t == 0 else 1 - p for t in b)
            ls = []
            for i in range(B):
                s = soft([ln(3) if b[i] == c else 0 for c in b])
                t = soft([ln(9) if b[i] == c else 0 for c in b]) if kind == "affinity" else [float(j == i) for j in range(B)]
                ls.append(-sum(x * ln(y) for x, y in zip(t, s)))
            out.append((pr, ls, b))
        m = sum(pr * l[0] for pr, l, _ in out)
        v = sum(pr * (l[0] - m) ** 2 for pr, l, _ in out)
        c = sum(pr * (l[0] - m) * (l[1] - m) for pr, l, _ in out)
        vm = sum(pr * (sum(l) / B - m) ** 2 for pr, l, _ in out)
        assert abs(vm - (v / B + (B - 1) / B * c)) < 1e-12
        print(kind, B, f"mean={m:.6f} var_row={v:.6f} cov={c:.6f} rho={c/v:.4f} var_mean={vm:.6f} naive={v/B:.6f} ratio={vm/(v/B):.3f}")
        if B == 2:
            within = between = 0
            means = []
            for a, pa in ((0, p), (1, 1 - p)):
                sub = [(pr / pa, l[0]) for pr, l, b in out if b[0] == a]
                mm, vv = EV(sub); means.append(mm)
                within += pa * vv; between += pa * (mm - m) ** 2
                print("  anchor", a, f"mean={mm:.6f} var={vv:.6f}")
            print(f"  within={within:.6f} between={between:.6f} sum={within+between:.6f}")

# float32 cancellation
f = lambda x: struct.unpack("f", struct.pack("f", x))[0]
xs = [10000.0, 10001.0, 10002.0]
s = s2 = 0.0
for x in xs:
    s = f(s + x); s2 = f(s2 + f(x * x))
print("textbook float32", f(f(s2 / 3) - f(f(s / 3) * f(s / 3))))
mean = M2 = 0.0
for k, x in enumerate(xs, 1):
    d = f(x - mean); mean = f(mean + f(d / k)); M2 = f(M2 + f(d * f(x - mean)))
print("welford float32", f(M2 / 3), "exact", 2 / 3)
