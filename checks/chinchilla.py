import math

# Refit of Hoffmann et al. approach 3 by Besiroglu et al. (2024).
E, A, a, B, b = 1.8172, 482.01, 0.3478, 2085.43, 0.3658
loss = lambda P, D: E + A / P**a + B / D**b

def best(C):
    return (a * A / (b * B) * (C / 6) ** b) ** (1 / (a + b))

C = 6 * 70e9 * 1.4e12
print("Chinchilla and Gopher FLOPs", C, 6 * 280e9 * 300e9)
assert round(C / 1e23, 2) == 5.88 and round(6 * 280e9 * 300e9 / 1e23, 2) == 5.04
assert 1.4e12 / 70e9 == 20 and round(300 / 280, 1) == 1.1

P = best(C); D = C / 6 / P
print("best size", P / 1e9, "tokens", D / 1e12, "ratio", D / P)
assert 65e9 < P < 75e9 and 18 < D / P < 23

# A fine grid search agrees with the formula.
grid = [10 ** (9 + i / 2000) for i in range(6001)]
found = min(grid, key=lambda p: loss(p, C / 6 / p))
assert abs(math.log(found / P)) < 0.01

at = {p: loss(p * 1e9, C / 6 / (p * 1e9)) for p in (7, 20, 70, 280, 1000)}
print({k: round(v, 3) for k, v in at.items()})
assert [round(v, 3) for v in at.values()] == [2.031, 1.991, 1.974, 1.992, 2.048]
print("shares of the avoidable loss at the best point", A / P**a, B / D**b, b / a)
assert math.isclose(a * A / P**a, b * B / D**b)
split = b / (a + b)
assert round(split, 2) == 0.51 and math.isclose(best(4 * C) / P, 4**split)

# The rule of thumb D = 20 P.
rule = lambda C: math.sqrt(C / 120)
print("rule for 5.88e23 and 3.8e25", rule(C) / 1e9, rule(3.8e25) / 1e9, 16.55e12 / 402e9)
assert round(rule(C) / 1e9) == 70 and round(rule(3.8e25) / 1e9) == 563 and round(16.55e12 / 402e9) == 41

# Flatness: change of loss when the size is off by a factor, at fixed compute.
gap = {k: loss(k * P, C / 6 / (k * P)) - loss(P, D) for k in (0.25, 0.5, 2, 4)}
print("loss above the minimum", gap)
assert all(round(gap[k], 3) == 0.005 for k in (0.5, 2))
assert all(round(gap[k], 2) == 0.02 for k in (0.25, 4))

# The constants as published, rounded and unrounded, imply many more tokens per parameter.
def ratio(A0, a0, B0, b0):
    p = (a0 * A0 / (b0 * B0) * (C / 6) ** b0) ** (1 / (a0 + b0))
    return C / 6 / p / p
published = ratio(406.4, 0.34, 410.7, 0.28), ratio(406.4, 0.3392, 410.7, 0.2849)
print("tokens per parameter from published constants", published)
assert [round(r) for r in published] == [93, 59]
assert 0.25 < 124.58 / A < 0.27 and 1293.23 / B > 0.5

# Llama 3 fit for the token count at 3.8e25, with the figure's slope and intercept.
assert round(0.299 * 3.8e25**0.537 / 1e13, 1) == 1.6

# The new setting with a = 0.6 and b = 0.3.
assert math.isclose(0.3 / 0.9, 1 / 3) and math.isclose(0.6 / 0.3, 2)

X = lambda p: 48 + 312 * (math.log10(p) - 9.5) / 3
Y = lambda v: 164 - 140 * (v - 1.95) / 0.15
pts = [10 ** (9.5 + 3 * i / 60) for i in range(61)]
pts = [p for p in pts if loss(p, C / 6 / p) < 2.1]
fig = {"iso": "M" + "L".join(f"{X(p):.1f} {Y(loss(p, C / 6 / p)):.1f}" for p in pts)}
print([(v, round(Y(v), 1)) for v in (2.0, 2.05)], [(p, round(X(p * 1e9), 1), round(Y(loss(p * 1e9, C / 6 / (p * 1e9))), 1)) for p in (10, 70, 100, 280, 1000)])
page = open("book/chapters/chinchilla.mdx").read()
assert all(p in page for p in fig.values())
