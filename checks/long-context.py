"""Numbers for the long-context chapter."""

import math
from pathlib import Path

# An 8 billion weight model with 32 layers, width 4096 and 8 key-value heads of width 128, as in kv-cache.
P, L, d = 8e9, 32, 4096
per_token = 2 * L * 8 * 128 * 2
print("cache for a million tokens", per_token * 1e6 / 2**30)
assert per_token == 128 * 1024 and round(per_token * 1e6 / 2**30) == 122

weights = lambda n: 2 * P * n
attention = lambda n: 4 * d * L * n * (n + 1) / 2
same = P / (2 * d * L)
print("last token pays equal at", same, "whole prompt pays equal at", 2 * same)
assert round(same, -2) == 30500 and round(2 * same, -3) == 61000
for n in (10_000, 100_000, 1_000_000):
    print(n, weights(n), attention(n), attention(n) / (weights(n) + attention(n)))
share = [round(attention(n) / (weights(n) + attention(n)), 2) for n in (10_000, 100_000, 1_000_000)]
assert share == [0.14, 0.62, 0.94]
assert round(attention(2_000_000) / attention(1_000_000), 2) == 4.0
assert 3.8 < (weights(2e6) + attention(2e6)) / (weights(1e6) + attention(1e6)) < 4
total = [weights(n) + attention(n) for n in (10_000, 100_000, 1_000_000)]
print("ratios", total[1] / total[0], total[2] / total[1])
assert round(total[1] / total[0]) == 23 and round(total[2] / total[1]) == 66

# Rotary angle of the slowest pair when positions are squeezed from 32768 to 2048.
angle = lambda m, i, dim=128: m / 10000 ** (2 * i / dim)
assert angle(32768 * 2048 / 32768, 5) == angle(2048, 5)
assert angle(17, 5) * 2048 / 32768 == angle(17 / 16, 5) and 32768 / 2048 == 16
print("one step apart becomes", 2048 / 32768)

seen = {1: 75.8, 5: 57.2, 10: 53.8, 15: 55.4, 20: 63.2}
x = lambda p: round(52 + (p - 1) * 300 / 19)
y = lambda v: round(150 - (v - 50) * 4)
fig = {"curve": "M" + " L".join(f"{x(p)} {y(v)}" for p, v in seen.items()), "closed": f"M52 {y(56.1)}H352"}
print(fig)
page = (Path(__file__).parents[1] / "book/chapters/long-context.mdx").read_text()
assert all(v in page for v in fig.values())

# A decoding step reads as many cache bytes as weight bytes, at two bytes a weight.
assert round(2 * P / per_token, -3) == 122_000
assert round(128_000 * per_token / 2**30) == 16 and round(100_000 * per_token / 2**30) == 12
assert 8192 * per_token == 2**30

# Rotary pairs that never finish a turn within 2047 offsets, head width 128.
slow = [j for j in range(64) if 2047 * 10000 ** (-j / 64) < 2 * math.pi]
assert slow[0] == 41 and len(slow) == 23
