import math

points = {"GPT-4o": 1.8, "o1, one sample": 11.1, "o1, vote of 64": 12.5, "o1, best of 1000": 13.9}
print({k: round(100 * v / 15) for k, v in points.items()})
assert [round(100 * v / 15) for v in points.values()] == [12, 74, 83, 93]

tokens = 5.7e9 / 33.5e6
print("ARC runs: tokens", tokens, "samples", 1024 / 6, "points", 87.5 - 75.7)
assert round(tokens) == 170 and round(1024 / 6) == 171 and round(87.5 - 75.7, 1) == 11.8
print("tokens per sample", 33.5e6 / 100 / 6, 5.7e9 / 100 / 1024)
assert round(33.5e6 / 600, -3) == 56000 and round(5.7e9 / 102400, -3) == 56000
errors = 24.3 / 12.5
print("errors halved for each factor of", 2 ** (math.log2(tokens) / math.log2(errors)))
assert round(errors, 1) == 1.9
assert round(100 - 75.7, 1) == 24.3 and 100 - 87.5 == 12.5
