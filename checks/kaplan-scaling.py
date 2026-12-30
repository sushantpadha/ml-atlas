import math

aN, aD, aC, Nc = 0.076, 0.095, 0.050, 8.8e13
times = lambda a, f=10: f**-a
print("ten times more", [round(times(a), 3) for a in (aN, aD, aC)])
assert [round(times(a), 2) for a in (aN, aD, aC)] == [0.84, 0.80, 0.89]
print("parameters needed to halve the loss", 2 ** (1 / aN))
assert 9000 < 2 ** (1 / aN) < 9300

loss = lambda N: (Nc / N) ** aN
print("law at 1.5 and 175 billion", loss(1.5e9), loss(175e9))
assert round(loss(1.5e9), 1) == 2.3 and round(loss(175e9), 1) == 1.6

# Work per token for one weight, and the total for GPT-3.
total = 6 * 175e9 * 300e9
print("GPT-3 FLOPs", total)
assert round(total / 1e23, 2) == 3.15 and round(300 / 175, 1) == 1.7

# Spend ten times more compute under the published split.
grow = 10**0.73, 10**0.27
print("grow", grow, "even split", 10**0.5)
assert [round(g, 1) for g in grow] == [5.4, 1.9] and math.isclose(grow[0] * grow[1], 10)
assert round(0.73 * aN, 3) == 0.055

# Two exact points on a power law give back its exponent.
x, y = (1e6, 1e9), [loss(n) for n in (1e6, 1e9)]
slope = math.log(y[1] / y[0]) / math.log(x[1] / x[0])
assert math.isclose(slope, -aN)

# A floor bends the line. The local slope shrinks as the loss nears it.
floor = lambda N: 1.0 + (Nc / 1e4 / N) ** 0.2
local = lambda N: math.log(floor(2 * N) / floor(N)) / math.log(2)
assert abs(local(1e12)) < abs(local(1e8)) / 2

# Compute-efficient split of L = u + v, with u from size and v from early stopping.
aS, aB = 0.76, 0.21
L0 = 2.0
cost = lambda u: -math.log(u) / aN - math.log(L0 - u) / aS
u = min((L0 * i / 100000 for i in range(1, 100000)), key=cost)
assert abs(u / L0 - aS / (aN + aS)) < 1e-4
assert round(aN / aS, 2) == 0.1
alpha = 1 / (1 / aN + 1 / aS + 1 / aB)
print("compute exponent", alpha, "size exponent", alpha / aN)
assert round(alpha, 3) == 0.052 and round(alpha / aN, 1) == 0.7

# Extra compute for a model k times the best size, at equal loss.
extra = lambda k: k * (1 + aS / aN * (1 - k**-aN)) ** (-1 / aS)
print("suboptimal sizes", extra(0.6), extra(2.2))
assert 1.15 < extra(0.6) < 1.21 and 1.19 < extra(2.2) < 1.21 and math.isclose(extra(1), 1)

# Section 6.3: data needed against overfitting, and the data-limited slope.
assert round(0.73 * 0.74, 2) == 0.54 and round(0.095 * 0.27, 2) == 0.03
assert round(loss(1.5e10), 2) == 1.93 and round(loss(1.5e9), 2) == 2.30

# Condition v/u = 0.2/0.8 in the new setting.
assert math.isclose(0.2 / 0.8, 0.25) and math.isclose(0.25 / 1.25, 0.2)

X = lambda n: 44 + 316 * (math.log10(n) - 6) / 6
Yl = lambda v: 164 - 140 * (math.log10(v) - math.log10(1.2)) / (math.log10(5) - math.log10(1.2))
fig = {"law": f"M{X(1e6):.1f} {Yl(loss(1e6)):.1f}L{X(1.5e9):.1f} {Yl(loss(1.5e9)):.1f}",
       "beyond": f"M{X(1.5e9):.1f} {Yl(loss(1.5e9)):.1f}L{X(1e12):.1f} {Yl(loss(1e12)):.1f}"}
print(fig, [round(Yl(v), 1) for v in (2, 3, 4)], X(1e9), X(1.5e9), X(175e9), Yl(loss(175e9)))
page = open("book/chapters/kaplan-scaling.mdx").read()
assert all(p in page for p in fig.values())
