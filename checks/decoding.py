import math

first = {"A": 0.6, "B": 0.4}
after = {"A": {"C": 0.5, "D": 0.5}, "B": {"C": 0.9, "D": 0.1}}

def beam(width):
    beams = sorted(((math.log(p), t) for t, p in first.items()), reverse=True)[:width]
    grown = [(s + math.log(p), t + u) for s, t in beams for u, p in after[t].items()]
    return max(grown)

for width in (1, 2):
    s, text = beam(width)
    print(width, text, round(math.exp(s), 2))
assert math.isclose(math.exp(beam(1)[0]), 0.30) and beam(1)[1][0] == "A"
assert math.isclose(math.exp(beam(2)[0]), 0.36) and beam(2)[1] == "BC"
assert math.isclose(0.4 * 0.1, 0.04)
total = sum(first[a] * p for a in first for p in after[a].values())
assert math.isclose(total, 1)

assert -1.2 > -1.5 and math.isclose(-1.2 / 2, -0.6) and math.isclose(-1.5 / 4, -0.375)
lp = lambda n, a: ((5 + n) / 6) ** a
assert -1.2 / lp(2, 0) > -1.5 / lp(4, 0) and -1.2 / lp(2, 1) < -1.5 / lp(4, 1)
assert sum(range(1, 1001)) == 500_500
assert math.isclose(0.6 * 0.7, 0.42) and 0.42 > 0.36

# Widening the beam can eliminate the best continuation of its narrower run.
from_a = [0.6 / 4] * 4
from_b = [0.4 / 2] * 2
assert sorted(from_a + from_b, reverse=True)[:2] == from_b
assert math.isclose(from_a[0] * 1.0, 0.15)
assert math.isclose(from_b[0] * 0.5, 0.10)

# Expected utility: an empty output at 0.10 against ten paraphrases at 0.09 each.
assert abs(0.10 + 10 * 0.09 - 1) < 1e-12 and round(0.09 + 0.8 * 9 * 0.09, 3) == 0.738
