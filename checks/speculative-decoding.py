from fractions import Fraction as F
import random

p, q = [F(5, 10), F(3, 10), F(2, 10)], [F(7, 10), F(2, 10), F(1, 10)]
accept = sum(map(min, p, q))
left = [max(0, a - b) for a, b in zip(p, q)]
fix = [v / sum(left) for v in left]
out = [q[i] * min(1, p[i] / q[i]) + (1 - accept) * fix[i] for i in range(3)]
print("accepted", float(accept), "replacement", list(map(float, fix)), "output", list(map(float, out)))
assert accept == F(8, 10) and fix == [0, F(1, 2), F(1, 2)] and out == p
assert accept == 1 - sum(abs(a - b) for a, b in zip(p, q)) / 2 and round(float(p[0] / q[0]), 2) == 0.71

# The identity holds for random distributions.
rng = random.Random(0)
for _ in range(200):
    a, b = [rng.randint(1, 9) for _ in range(5)], [rng.randint(1, 9) for _ in range(5)]
    a, b = [F(v, sum(a)) for v in a], [F(v, sum(b)) for v in b]
    ok = sum(map(min, a, b)); rest = [max(0, x - y) for x, y in zip(a, b)]
    assert [min(x, y) + r for x, y, r in zip(a, b, rest)] == a and sum(rest) == 1 - ok

tokens = lambda r, k: (1 - r ** (k + 1)) / (1 - r)
speed = lambda r, k, c=0.1: tokens(r, k) / (1 + k * c)
print("tokens per check", round(tokens(0.8, 4), 2), "speed", round(speed(0.8, 4), 2), round(speed(0.5, 4), 2), round(speed(0.2, 4), 2))
assert round(tokens(0.8, 4), 2) == 3.36 and round(speed(0.8, 4), 2) == 2.40 and round(speed(0.5, 4), 2) == 1.38 and round(speed(0.2, 4), 2) == 0.89
best = {r: max(range(1, 30), key=lambda k: speed(r, k)) for r in (0.5, 0.8, 0.9)}
print("best draft length", best, [round(speed(r, k), 2) for r, k in best.items()])
assert best == {0.5: 2, 0.8: 6, 0.9: 10}

# Simulate runs of four guesses.
total = 0
for _ in range(20000):
    n = 0
    while n < 4 and rng.random() < 0.8: n += 1
    total += n + 1
assert abs(total / 20000 - tokens(0.8, 4)) < 0.03

# Testing against a distribution other than the one sampled breaks the identity.
used = [F(1, 3)] * 3
kept = [q[i] * min(1, p[i] / used[i]) for i in range(3)]
rest = [max(0, a - b) for a, b in zip(p, used)]
wrong = [kept[i] + (1 - sum(kept)) * rest[i] / sum(rest) for i in range(3)]
print("output with a mismatched q", list(map(float, wrong)))
assert sum(wrong) == 1 and wrong != p

# Keeping the draft only when an independent target sample equals it.
assert sum(a * b for a, b in zip(p, q)) == F(43, 100)

# Measured drafts of Leviathan et al., seven guesses: (acceptance, cost) to prediction.
predicted = [round(speed(a, 7, c), 1) for a, c in ((0.75, 0.02), (0.80, 0.04), (0.82, 0.11))]
print("predicted", predicted)
assert predicted == [3.2, 3.3, 2.5]
assert round(tokens(0.2, 3), 2) == 1.25
assert round((1 - 0.8) * 6 / (1 - 0.8**6), 2) == 1.63
assert speed(0.3, 1, 0.2) > 1 > speed(0.1, 1, 0.2)
