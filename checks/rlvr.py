import math
import random

teaches = lambda p, G: 1 - p**G - (1 - p) ** G
rows = {p: (round(teaches(p, 4), 2), round(teaches(p, 16), 2)) for p in (0.001, 0.01, 0.1, 0.5, 0.9, 0.99)}
print(rows)
assert rows == {0.001: (0.0, 0.02), 0.01: (0.04, 0.15), 0.1: (0.34, 0.81), 0.5: (0.88, 1.0), 0.9: (0.34, 0.81), 0.99: (0.04, 0.15)}

# A group with equal rewards has zero advantages.
adv = lambda r: [x - sum(r) / len(r) for x in r]
assert adv([1, 1, 1, 1]) == [0] * 4 == adv([0] * 4) and adv([1, 0, 0, 0]) == [0.75, -0.25, -0.25, -0.25]
rng = random.Random(0)
mixed = sum(len({rng.random() < 0.1 for _ in range(4)}) == 2 for _ in range(20000)) / 20000
print("simulated", mixed)
assert abs(mixed - teaches(0.1, 4)) < 0.01

# A checker with a hole. The special case passes the visible tests and fails the hidden one.
visible, hidden = [(2, 4), (3, 9)], [(5, 25)]
honest, cheat = (lambda x: x * x), (lambda x: {2: 4, 3: 9}.get(x, 0))
passes = lambda f, tests: all(f(x) == y for x, y in tests)
assert passes(honest, visible + hidden) and passes(cheat, visible) and not passes(cheat, hidden)

same = lambda a, b: a.strip().rstrip(".") == b
assert not same("0.50", "1/2")                          # a correct answer in another format fails
from fractions import Fraction
assert Fraction("0.50") == Fraction("1/2")

X = lambda p: 48 + 312 * p
Y = lambda v: 164 - 140 * v
curve = lambda G: "M" + "L".join(f"{X(i / 50):.1f} {Y(teaches(i / 50, G)):.1f}" for i in range(51))
fig = {"four": curve(4), "sixteen": curve(16)}
page = open("book/chapters/rlvr.mdx").read()
assert all(s in page for s in fig.values())

# Blind checker errors scale the gradient of the success probability and keep its sign.
reward = lambda p, up, down: p * (1 - down) + (1 - p) * up
assert math.isclose(reward(0.6, 0.1, 0.2) - reward(0.4, 0.1, 0.2), (1 - 0.1 - 0.2) * 0.2)
# For G >= 2 the chance of a mixed group peaks at one half.
assert all(max((teaches(i / 100, G), i) for i in range(101))[1] == 50 for G in (2, 3, 4, 16))
half = math.log(0.5) / math.log(0.999)
assert 690 < half < 700 and teaches(0.1, 16) > 0.8
assert 1 / 4 > 1 / 5  # exercise: a four-option guess against reasoning
