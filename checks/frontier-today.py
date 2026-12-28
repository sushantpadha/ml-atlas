"""Counts for the open-weight models in frontier-today, from their own reports."""

models = {  # total weights, active weights, pretraining tokens
    "DeepSeek-V4 Pro": (1.6e12, 49e9, 33e12),
    "GLM-5": (744e9, 40e9, 28.5e12),
}
for name, (total, active, tokens) in models.items():
    print(name, "active share", active / total, "operations", 6 * active * tokens)
work = {k: 6 * a * n for k, (_, a, n) in models.items()}
assert round(work["DeepSeek-V4 Pro"] / 1e24, 1) == 9.7 and round(work["GLM-5"] / 1e24, 1) == 6.8
share = [round(100 * a / t, 1) for t, a, _ in models.values()] + [round(100 * 104 / 2800, 1)]
print("active shares", share)
assert share == [3.1, 5.4, 3.7]
assert 2 < 2e25 / work["DeepSeek-V4 Pro"] < 2.1
