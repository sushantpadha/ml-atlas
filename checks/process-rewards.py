import math

steps = [0.95, 0.90, 0.98, 0.40, 0.95]
product = math.prod(steps)
print("product", product, "smallest", min(steps))
assert round(product, 2) == 0.32 and min(steps) == 0.40
other = [0.95] * 10
print("ten good steps", math.prod(other), "five good steps", math.prod(other[:5]))
assert round(math.prod(other), 2) == 0.60 and round(math.prod(other[:5]), 2) == 0.77
assert math.isclose(math.log(product), sum(map(math.log, steps)))

# (x + 1)^2 = 16 solved badly and answered correctly.
assert (3 + 1) ** 2 == 16 and (-5 + 1) ** 2 == 16

# Labels from rollouts: finish the solution eight times from each step.
ends = [6, 6, 5, 1, 1]
soft = [k / 8 for k in ends]
hard = [int(k > 0) for k in ends]
print(soft, hard)
assert soft == [0.75, 0.75, 0.625, 0.125, 0.125] and hard == [1, 1, 1, 1, 1]
drop = [a - b for a, b in zip(soft, soft[1:])]
assert drop.index(max(drop)) + 2 == 4
assert round(78.2 - 72.4, 1) == 5.8 and round(800 / 75) == 11

# Lightman et al. table 4: product against minimum, neutral counted as positive.
assert 78.2 - 77.6 < 1
assert round(product / steps[-1], 2) == 0.34
