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

# FineWeb totals in trillions of tokens, and the share left by the last two filters.
left = 20 * (1 - 0.07) * (1 - 0.22)
print("estimate after filters", left)
assert round(left, 1) == 14.5 and round(15 / 36, 2) == 0.42
assert round(320 / 15) == 21 and round(1.3 / 15, 2) == 0.09

X = lambda s: 44 + 316 * s
Y = lambda p: 164 - 140 * p
curve = lambda f: "M" + "L".join(f"{X(i / 40):.1f} {Y(f(i / 40)):.1f}" for i in range(41))
fig = {"flag": curve(both), "one": curve(lambda s: s)}
page = open("src/chapters/pretraining-data.mdx").read()
assert all(p in page for p in fig.values())
