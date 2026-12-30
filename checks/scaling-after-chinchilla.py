import math

A, a, B, b, E = 406.4, 0.336, 410.7, 0.283, 1.69
loss = lambda P, D: E + A / P**a + B / D**b
# Under this fit a 30B model is the best size for its compute at this many tokens.
D = (b * B / (a * A)) ** (1 / b) * 30e9 ** (a / b)
big, small = (30e9, D), (13.6e9, 2.84 * D)
print("tokens", big[1], small[1], "losses", loss(*big), loss(*small))
assert round(D / 1e12, 2) == 1.56 and round(small[1] / 1e12, 2) == 4.42
assert abs(loss(*big) - loss(*small)) < 0.0002
train = lambda m: 6 * m[0] * m[1]
total = lambda m, served: train(m) + 2 * m[0] * served
print("training", train(big), train(small), train(small) / train(big))
assert round(train(big) / 1e23, 1) == 2.8 and round(train(small) / 1e23, 1) == 3.6
even = (train(small) - train(big)) / (2 * (big[0] - small[0]))
print("break even at tokens served", even)
assert round(even / 1e12, 1) == 2.5
saving = 1 - total(small, 10e12) / total(big, 10e12)
print("saving at 1e13", saving, [total(m, 10e12) / 1e23 for m in (big, small)], 1 - 13.6 / 30)
assert round(saving, 2) == 0.28 and round(1 - 13.6 / 30, 2) == 0.55

# Repeated data. R counts repeats after the first pass.
worth = lambda epochs, star=15.39: 1 + star * (1 - math.exp(-(epochs - 1) / star))
print({e: round(worth(e), 2) for e in (1, 4, 16, 64)}, 1 + 15.39)
assert [round(worth(e), 1) for e in (1, 4, 16, 64)] == [1.0, 3.7, 10.6, 16.1]
assert round(worth(4) / 4, 2) == 0.93 and round(worth(16) / 16, 2) == 0.66
# Each new pass is worth e^(-1/R*) of the one before it.
gains = [worth(e + 1) - worth(e) for e in range(1, 6)]
assert all(math.isclose(y / x, math.exp(-1 / 15.39)) for x, y in zip(gains, gains[1:]))
assert round(15e12 / 8e9, -2) == 1900

# Tokens per parameter at 30B, and the same comparison under the refit of Besiroglu et al.
assert round(D / 30e9) == 52
rE, rA, ra, rB, rb = 1.8172, 482.01, 0.3478, 2085.43, 0.3658
rD = (rb * rB / (ra * rA)) ** (1 / rb) * 30e9 ** (ra / rb)
rD2 = (rB / (rB / rD**rb - rA / 13.6e9**ra + rA / 30e9**ra)) ** (1 / rb)
cross = 3 * (13.6e9 * rD2 - 30e9 * rD) / (30e9 - 13.6e9)
print("refit", rD / 30e9, rD, rD2 / rD, cross)
assert round(rD / 30e9) == 19 and round(rD / 1e12, 2) == 0.58
assert round(rD2 / rD, 1) == 3.0 and round(cross / 1e12, 1) == 1.2

assert math.isclose(3 * (20e9 * 2.6e12 - 30e9 * 1.56e12) / 10e9, 1.56e12)

X = lambda t: 48 + 312 * t / 10
Y = lambda c: 164 - 140 * c / 10
fig = {n: f"M{X(0):.1f} {Y(train(m) / 1e23):.1f}L{X(10):.1f} {Y(total(m, 10e12) / 1e23):.1f}" for n, m in (("large", big), ("small", small))}
print(fig, X(even / 1e12), Y(total(big, even) / 1e23))
page = open("book/chapters/scaling-after-chinchilla.mdx").read()
assert all(p in page for p in fig.values())
