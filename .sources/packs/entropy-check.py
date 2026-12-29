"""Check the numbers marked ours in entropy.md. Run: python3 .sources/packs/entropy-check.py"""
from math import log, isclose
from itertools import product

def H(p): return -sum(v * log(v) for v in p if v > 0)

# Toy batch of expectation.md: concepts a (3/4), b (1/4), B = 2, anchor is image 1.
rows = {True: (0.5, 0.5), False: (0.9, 0.1)}      # teacher row (own, other), keyed by S = same
student = {True: (0.5, 0.5), False: (0.75, 0.25)}
pS = {True: 0, False: 0}
for c in product("ab", repeat=2):
    w = 1
    for k in c: w *= 0.75 if k == "a" else 0.25
    pS[c[0] == c[1]] += w
assert isclose(pS[True], 5 / 8)
joint = {(s, j): pS[s] * rows[s][j] for s in pS for j in (0, 1)}
pJ = [joint[True, j] + joint[False, j] for j in (0, 1)]
HS, HJ, HSJ = H(pS.values()), H(pJ), H(joint.values())
HJ_S = sum(pS[s] * H(rows[s]) for s in pS)
assert isclose(HSJ, HS + HJ_S)
HS_J = HSJ - HJ
assert isclose(HSJ, HJ + HS_J)
loss = sum(-pS[s] * sum(t * log(q) for t, q in zip(rows[s], student[s])) for s in pS)
for n, v in [("P(J=own)", pJ[0]), ("H(row same)", H(rows[True])), ("H(row diff)", H(rows[False])),
             ("H(S)", HS), ("H(J)", HJ), ("H(J|S)", HJ_S), ("H(S,J)", HSJ), ("H(S|J)", HS_J),
             ("H(J)-H(J|S)", HJ - HJ_S), ("expected CE", loss), ("CE - H(J|S)", loss - HJ_S)]:
    print(f"{n:14s} {v:.4f} nats  {v / log(2):.4f} bits")
print("hard-label floor", 0.0, " ln B for B=32768:", log(32768), "nats", log(32768) / log(2), "bits")
p = (0.5, 0.25, 0.25); print("grouping", H(p), H((0.5, 0.5)) + 0.5 * H((0.5, 0.5)))
p = (0.5, 1 / 3, 1 / 6); assert isclose(H(p), H((0.5, 0.5)) + 0.5 * H((2 / 3, 1 / 3)))
print("H(.5,1/3,1/6) bits", H(p) / log(2))
# X = U or V, fair independent bits (Polyanskiy-Wu p.46)
print("H(X)", H((0.25, 0.75)) / log(2), "H(X|V)", 0.5 * 1 + 0.5 * 0, "bits")
# plug-in bias: exact expectation for Bernoulli(1/2), n samples
from math import comb
for n in (1, 2, 4, 10):
    e = sum(comb(n, k) / 2**n * H((k / n, 1 - k / n)) for k in range(n + 1))
    print("n", n, "E plug-in bits", e / log(2), "Miller-Madow first order bias", -(1 / (2 * n)) / log(2))
