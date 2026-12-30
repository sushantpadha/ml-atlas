def cache(attention, kv_heads, tokens=262144, width=128, size=2):
    return 2 * attention * kv_heads * width * tokens * size / 2**30

rows = [cache(32, 32), cache(32, 8), cache(4, 8)]
print(rows)
assert rows == [128, 32, 4]
assert 32 * 1 // (1 + 7) == 4 and 4 + 28 == 32
assert cache(6, 8) / cache(48, 8) == 1 / 8
assert 4 + 24 + 24 == 52

# An assumed Mamba state of 16 numbers per expanded feature, at width 4096 and expansion 2.
state = 28 * 16 * 2 * 4096 * 2 / 2**20
print("assumed Mamba states, MiB", state)
assert state == 7
# Prediction prompt.
assert cache(4, 8, 2 * 262144) == 8 and cache(4, 8, 262144) / cache(8, 8, 262144) == 0.5

# A window of 4096 on the four attention layers.
assert 2 * 4 * 8 * 128 * 4096 * 2 / 2**20 == 64
assert 4 + 24 + 24 == 52
