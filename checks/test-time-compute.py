import math

# Three invented kinds of question in equal numbers, by chance of a right sample.
kinds = {"easy": 0.6, "hard": 0.05, "hopeless": 0.0}
cover = lambda n: sum(1 - (1 - p) ** n for p in kinds.values()) / 3
print({n: round(cover(n), 2) for n in (1, 4, 16, 64, 256)})
assert [round(cover(n), 2) for n in (1, 4, 16, 64, 256)] == [0.22, 0.39, 0.52, 0.65, 0.67]

# 200 samples for one easy and one hard question.
even = (1 - 0.4**100) + (1 - 0.95**100)
best = max(range(1, 200), key=lambda k: (1 - 0.4**k) + (1 - 0.95 ** (200 - k)))
print("budget of 200", even / 2, "easy gets", best)
small = {(k, 20 - k): ((1 - 0.4**k) + (1 - 0.95 ** (20 - k))) / 2 for k in range(1, 20)}
print("budget of 20", round(small[10, 10], 2), max(small, key=small.get), round(max(small.values()), 2))
assert max(small, key=small.get) == (4, 16) and round(small[10, 10], 2) == 0.70 and round(max(small.values()), 2) == 0.77

# A model 14 times larger answers once. The small one may draw 14 samples for the same work.
one_big, many_small = 0.30, 1 - 0.95**14
print("same work", many_small)
assert round(many_small, 2) == 0.51

# Work over a lifetime: train 6PD, answer 2P per token.
def total(P, D, tokens, samples): return 6 * P * D + 2 * P * tokens * samples
P, D = 10e9, 5e12
cross = (total(14 * P, D, 0, 1) - total(P, D, 0, 1)) / (2 * P * 64 - 2 * 14 * P)
print("tokens where the large model becomes cheaper", cross, cross / D)
assert round(cross / 1e12, 1) == 3.9 and round(cross / D, 2) == 0.78
assert math.isclose(total(14 * P, D, cross, 1), total(P, D, cross, 64))

X = lambda n: 48 + 312 * math.log2(n) / 8
Y = lambda v: 164 - 140 * v
xs = [2 ** (i / 4) for i in range(33)]
curve = lambda f: "M" + "L".join(f"{X(n):.1f} {Y(f(n)):.1f}" for n in xs)
fig = {k: curve(lambda n, p=p: 1 - (1 - p) ** n) for k, p in kinds.items()} | {"mean": curve(cover)}
page = open("book/chapters/test-time-compute.mdx").read()
assert all(s in page for s in fig.values())

# Density b p^(b-1) of success rates: the uncovered share in closed form, against numeric integration.
def miss(n, b):
    return math.exp(math.lgamma(b + 1) + math.lgamma(n + 1) - math.lgamma(n + b + 1))
for n, b in ((10, 1.0), (50, 0.5), (200, 2.0)):
    # substitute u = p^b, which removes the singularity at zero
    numeric = sum((1 - ((i + 0.5) / 200000) ** (1 / b)) ** n for i in range(200000)) / 200000
    assert math.isclose(miss(n, b), numeric, rel_tol=1e-2), (n, b, miss(n, b), numeric)
assert math.isclose(miss(64, 1), 1 / 65)
assert math.isclose(miss(10**6, 0.5) * (10**6) ** 0.5 / math.gamma(1.5), 1, rel_tol=1e-4)

# Greedy allocation of 20 samples by marginal gain finds the best split.
counts = [0, 0]
for _ in range(20):
    gains = [p * (1 - p) ** c for p, c in zip((0.6, 0.05), counts)]
    counts[gains.index(max(gains))] += 1
assert counts == [4, 16]
assert 0.97**100 < 0.05
