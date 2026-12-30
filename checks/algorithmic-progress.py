import math

months = 84 / math.log2(44)
print("doubling from 44 times in seven years", months, "Moore over seven years", 2 ** (84 / 24))
assert round(months) == 15 and round(2 ** (84 / 24)) == 11
# Hernandez and Brown table 1: 22 times fewer epochs, 2.0 times fewer operations per epoch.
assert 22 * 2 == 44
per_year = {m: 2 ** (12 / m) for m in (5, 8, 14)}
print("needs per year", per_year)
assert [round(v, 1) for v in per_year.values()] == [5.3, 2.8, 1.8]
print("effective compute per year", 5 * per_year[8], "share of log growth from hardware and money", math.log(5) / math.log(5 * per_year[8]))
assert round(5 * per_year[8]) == 14 and round(math.log(5) / math.log(5 * per_year[8]), 2) == 0.61
print("three years", per_year[8] ** 3, 1e25 / per_year[8] ** 3)
assert round(per_year[8] ** 3) == 23
# Ho et al. section 3.2: physical compute 1e6-fold and algorithms 22000-fold since 2014.
assert 0.55 < math.log(1e6) / math.log(1e6 * 22000) < 2 / 3

# Same power law, better recipe. A recipe r times better shifts the curve by log10(r).
loss = lambda C, r=1: 1.0 + (1e22 / (C * r)) ** 0.15
C = 1e23
same = C / 23
assert math.isclose(loss(same, 23), loss(C))
print("loss now and with the new recipe", loss(C), loss(C, 23))
assert round(loss(C), 2) == 1.71 and round(loss(C, 23), 2) == 1.44

X = lambda c: 48 + 312 * (math.log10(c) - 20) / 5
Y = lambda v: 164 - 140 * (v - 1.2) / 1.0
curve = lambda r: "M" + "L".join(f"{X(10 ** (20 + i / 10)):.1f} {Y(loss(10 ** (20 + i / 10), r)):.1f}" for i in range(51) if loss(10 ** (20 + i / 10), r) < 2.2)
fig = {"old": curve(1), "new": curve(23)}
print([round(v, 1) for v in (X(C), Y(loss(C)), X(same), Y(loss(C, 23)))])
page = open("book/chapters/algorithmic-progress.mdx").read()
assert all(p in page for p in fig.values())
