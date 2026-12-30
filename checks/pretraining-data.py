import math
import random

both = lambda s, r=8, b=14: 1 - (1 - s**r) ** b

# Two short sentences as sets of word pairs.
pairs = lambda text: {tuple(text.split()[i:i + 2]) for i in range(len(text.split()) - 1)}
a, b = pairs("the red ferry left late"), pairs("the red ferry left early")
jaccard = len(a & b) / len(a | b)
print("shared", len(a & b), "of", len(a | b), jaccard)
assert (len(a & b), len(a | b), jaccard) == (3, 5, 0.6)
print({s: round(both(s), 3) for s in (0.6, 0.75, 0.8, 0.9)})
assert [round(both(s), 2) for s in (0.6, 0.75, 0.8, 0.9)] == [0.21, 0.77, 0.92, 1.0]
assert 14 * 8 == 112

# The smallest random hash agrees with probability equal to the overlap.
rng = random.Random(0)
union, hits, trials = sorted(a | b), 0, 20000
for _ in range(trials):
    h = {x: rng.random() for x in union}
    hits += min(h[x] for x in a) == min(h[x] for x in b)
print("simulated", hits / trials)
assert abs(hits / trials - jaccard) < 0.015

# Where the rule rises, and what the simpler rules do.
half = lambda r, b: (1 - 0.5 ** (1 / b)) ** (1 / r)
print("half points", half(8, 14), half(20, 450))
assert round(half(8, 14), 3) == 0.685 and round((1 / 14) ** (1 / 8), 3) == 0.719
assert round(half(20, 450), 2) == 0.72
assert round(both(0.3), 3) == 0.001
assert [round(both(s), 3) for s in (0.7, 0.85)] == [0.565, 0.988]
assert 0.9**112 < 1e-5 and both(0.1, r=1, b=112) > 0.9999
assert [round(both(s, r=20, b=450), 3) for s in (0.6, 0.8)] == [0.016, 0.995]
assert round(math.sqrt(0.6 * 0.4 / 112), 3) == 0.046 and round(9000 / 112) == 80
pages_ = 10**9
assert round(pages_ * (pages_ - 1) / 2 / 1e17) == 5

# FineWeb totals in trillions of tokens.
assert round(15 / 36, 2) == 0.42 and round(1.3 / 15, 3) == 0.087

# Villalobos et al.: indexed web, after quality filtering, after repeating epochs.
assert round(100 / 510, 1) == 0.2 and round(320 / 100, 1) == 3.2 and round(100 / 15) == 7

X = lambda s: 44 + 316 * s
Y = lambda p: 164 - 140 * p
curve = lambda f: "M" + "L".join(f"{X(i / 40):.1f} {Y(f(i / 40)):.1f}" for i in range(41))
fig = {"flag": curve(both), "one": curve(lambda s: s)}
page = open("book/chapters/pretraining-data.mdx").read()
assert all(p in page for p in fig.values())
