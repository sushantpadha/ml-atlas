# Budgeted reward in the style reported for Kimi K3: over budget costs as much as being wrong.
def reward(right, tokens, budget): return -1 if tokens > budget else (1 if right else -1)
assert [reward(True, 900, 1000), reward(True, 1100, 1000), reward(False, 900, 1000)] == [1, -1, -1]

# Two invented systems. Same score per token spent is a different claim from the same score.
a, b = (0.80, 8000), (0.84, 64000)
per = [t / s for s, t in (a, b)]
print("tokens per solved question", per, per[1] / per[0])
assert per[0] == 10000 and round(per[1]) == 76190 and round(per[1] / per[0], 1) == 7.6
assert 131072 == 2**17 and 3 * 3 == 9
assert round((64000 - 8000) / (0.84 - 0.80)) == 1400000
assert round(150000 / 0.03) == 5000000 and round(100000 / 0.6, -4) == 170000
