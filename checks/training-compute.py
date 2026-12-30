import math

day = 86400
count = lambda P, D: 6 * P * D
gpt3 = count(175e9, 300e9), 10000 * 14.8 * day * 24.6e12
print("GPT-3 by counting and by hardware", gpt3)
assert [round(v / 1e23, 2) for v in gpt3] == [3.15, 3.15]

llama = count(405e9, 15.6e12)
peak = 30.84e6 * 3600 * 989.5e12
print("Llama 3.1 405B", llama, "peak of its GPU hours", peak, "used", llama / peak)
assert round(llama / 1e25, 1) == 3.8 and round(peak / 1e26, 1) == 1.1 and round(llama / peak, 2) == 0.35

# Patterson's GPT-3 speed is the total divided by chips and time, so it is not independent.
assert round(3.14e23 / (10000 * 14.8 * day) / 1e12, 1) == 24.6
exercise = 20000 * 90 * day * 989.5e12
print("20000 H100 for 90 days", exercise, 0.2 * exercise, 0.4 * exercise)
assert round(exercise / 1e26, 1) == 1.5 and [round(u * exercise / 1e25) for u in (0.2, 0.4)] == [3, 6]

# AlexNet from its layer sizes. Half of some input maps are visible because of the two GPUs.
conv = lambda side, kernels, size, depth: side * side * kernels * size * size * depth
macs = (conv(55, 96, 11, 3) + conv(27, 256, 5, 48) + conv(13, 384, 3, 256) + conv(13, 384, 3, 192)
        + conv(13, 256, 3, 192) + 6 * 6 * 256 * 4096 + 4096 * 4096 + 4096 * 1000)
alexnet = macs * 2 * 3 * 1.2e6 * 90
print("AlexNet multiply-adds per image", macs, "training", alexnet)
assert round(macs / 1e6) == 724 and round(alexnet / 1e17, 1) == 4.7

months = lambda g: 12 * math.log(2) / math.log(g)
print("doubling in months at 5x and 4x a year", months(5), months(4), 4.1**14)
assert round(months(5), 1) == 5.2 and months(4) == 6

models = {"AlexNet": (2012.75, alexnet), "T5": (2019.8, 4.05e22), "GPT-3": (2020.4, 3.14e23), "GPT-4": (2023.2, 2e25), "Llama": (2024.55, 3.8e25)}
g = (models["GPT-4"][1] / models["GPT-3"][1]) ** (1 / (2023.2 - 2020.4))
print("GPT-3 to GPT-4 growth per year", g)
assert 4 < g < 5
X = lambda y: 48 + 312 * (y - 2012) / 13
Y = lambda c: 164 - 140 * (math.log10(c) - 17) / 9
print({n: (round(X(y), 1), round(Y(c), 1)) for n, (y, c) in models.items()}, [round(Y(10**e), 1) for e in (17, 20, 23, 26)], [round(X(y), 1) for y in (2012, 2016, 2020, 2024)])
page = open("book/chapters/training-compute.mdx").read()
assert all(f'cx="{X(y):.1f}" cy="{Y(c):.1f}"' in page for y, c in models.values())
