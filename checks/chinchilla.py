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

X = lambda p: 48 + 312 * (math.log10(p) - 9.5) / 3
Y = lambda v: 164 - 140 * (v - 1.95) / 0.15
pts = [10 ** (9.5 + 3 * i / 60) for i in range(61)]
pts = [p for p in pts if loss(p, C / 6 / p) < 2.1]
fig = {"iso": "M" + "L".join(f"{X(p):.1f} {Y(loss(p, C / 6 / p)):.1f}" for p in pts)}
print([(v, round(Y(v), 1)) for v in (2.0, 2.05)], [(p, round(X(p * 1e9), 1), round(Y(loss(p * 1e9, C / 6 / (p * 1e9))), 1)) for p in (10, 70, 100, 280, 1000)])
page = open("src/chapters/chinchilla.mdx").read()
assert all(p in page for p in fig.values())
