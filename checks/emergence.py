import math

steps = [0.5, 0.7, 0.8, 0.9, 0.95, 0.99]
print([(p, round(p**5, 3)) for p in steps])
assert [round(p**5, 2) for p in steps] == [0.03, 0.17, 0.33, 0.59, 0.77, 0.95]

# Chosen smooth model: token loss falls as a power law in training compute.
token = lambda x: math.exp(-0.7 * 10 ** (-0.3 * (x - 20)))
rows = [(x, round(token(x), 2), round(token(x) ** 20, 2)) for x in (20, 21, 22, 23, 24)]
print(rows)
assert rows == [(20, 0.5, 0.0), (21, 0.7, 0.0), (22, 0.84, 0.03), (23, 0.92, 0.17), (24, 0.96, 0.41)]
half = lambda L: 0.5 ** (1 / L)
print("token accuracy where half the answers are right", half(5), half(20))
assert round(half(5), 2) == 0.87 and round(half(20), 3) == 0.966

# Relative growth is multiplied by the length.
p, eps = 0.8, 1e-6
assert math.isclose(math.log((p + eps) ** 20 / p**20) / math.log((p + eps) / p), 20)
# Compute at which the answer score reaches one half: C0 (L k / ln 2) ** (1 / alpha).
x_half = lambda L: 20 + math.log10(L * 0.7 / math.log(2)) / 0.3
assert all(math.isclose(token(x_half(L)) ** L, 0.5) for L in (5, 20))
ratio = 10 ** (x_half(20) - x_half(5))
assert math.isclose(ratio, 4 ** (1 / 0.3)) and 100 < ratio < 103
assert round(0.99**200, 2) == 0.13 and round(0.999**200, 2) == 0.82
print("chance that 100 questions show nothing", 0.99**100, 0.99**1000)
assert round(0.99**100, 2) == 0.37 and 0.99**1000 < 1e-4

X = lambda x: 48 + 312 * (x - 19) / 7
Y = lambda v: 164 - 140 * v
curve = lambda f: "M" + "L".join(f"{X(19 + i * 7 / 56):.1f} {Y(f(19 + i * 7 / 56)):.1f}" for i in range(57))
fig = {"token": curve(token), "answer": curve(lambda x: token(x) ** 20)}
print([(k, round(X(k), 1)) for k in (20, 22, 24, 26)], Y(token(21)), Y(token(24) ** 20))
page = open("book/chapters/emergence.mdx").read()
assert all(p in page for p in fig.values())
