"""Numbers for the evaluation chapter."""

import math
import random

se = lambda p, n: math.sqrt(p * (1 - p) / n)
print("30 questions", se(0.8, 30), "1000", se(0.8, 1000), "95% half width", 1.96 * se(0.8, 30))
assert round(100 * se(0.8, 30), 1) == 7.3 and round(196 * se(0.8, 30)) == 14
assert round(100 * se(0.8, 1000), 1) == 1.3 and round(196 * se(0.8, 1000), 1) == 2.5

assert round(100 * se(0.8, 120), 1) == 3.7
# 24 against 22 of 30 with no question that only the weaker model solves.
d = [1] * 2 + [0] * 28
z = (2 / 30) / math.sqrt(sum((x - 2 / 30) ** 2 for x in d) / 30 / 30)
assert round(z, 1) == 1.5

# Two models on the same 1000 questions. They disagree on 60 of them, 40 to 20.
n, only_a, only_b, both = 1000, 40, 20, 770
a, b = (both + only_a) / n, (both + only_b) / n
diff = [1] * only_a + [-1] * only_b + [0] * (n - only_a - only_b)
mean = sum(diff) / n
paired = math.sqrt(sum((d - mean) ** 2 for d in diff) / n / n)
unpaired = math.hypot(se(a, n), se(b, n))
print("scores", a, b, "difference", mean, "paired", paired, "unpaired", unpaired, mean / paired, mean / unpaired)
assert (a, b, round(mean, 2)) == (0.81, 0.79, 0.02)
assert round(100 * paired, 2) == 0.77 and round(100 * unpaired, 2) == 1.79
assert round(mean / paired, 1) == 2.6 and round(mean / unpaired, 1) == 1.1

assert round(0.06 - 0.02**2, 4) == 0.0596
v = 45 / 500 - 0.03**2
assert round(v, 3) == 0.089 and round(math.sqrt(v / 500), 3) == 0.013 and round(0.03 / math.sqrt(v / 500), 1) == 2.2

# The same answers under three rules. Scores are log probabilities of the options.
items = [  # (correct letter, letter scores, best other token score, whole answer scores)
    ("B", {"A": -2.0, "B": -1.5, "C": -3.0, "D": -3.2}, -0.9, {"A": -9.0, "B": -7.0, "C": -8.0, "D": -11.0}),
    ("C", {"A": -1.9, "B": -2.2, "C": -1.2, "D": -2.9}, -1.4, {"A": -6.0, "B": -9.0, "C": -7.5, "D": -9.5}),
    ("A", {"A": -1.1, "B": -1.8, "C": -2.6, "D": -2.4}, -1.0, {"A": -5.0, "B": -8.0, "C": -8.5, "D": -7.0}),
]
top = lambda s: max(s, key=s.get)
letters = [top(l) == y for y, l, _, _ in items]
anything = [top(l) == y and max(l.values()) > o for y, l, o, _ in items]
whole = [top(w) == y for y, _, _, w in items]
print("among letters", letters, "any token", anything, "whole answer", whole)
assert (sum(letters), sum(anything), sum(whole)) == (3, 1, 2)

# Best of ten equal models on 30 questions looks better than it is.
rng = random.Random(0)
best = [max(sum(rng.random() < 0.6 for _ in range(30)) for _ in range(10)) / 30 for _ in range(4000)]
print("best of ten", sum(best) / len(best))
assert round(sum(best) / len(best), 2) == 0.74
