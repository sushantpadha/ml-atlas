"""Numbers and index claims in book/chapters/cuda-blocks.mdx. CPU only."""
import random

# residency on a V100: 32 blocks and 64 warps per SM, 80 SMs
per_sm = lambda threads: min(32, 64 // (threads // 32))
assert 256 // 32 == 8 and per_sm(256) == 8 and 80 * per_sm(256) == 640
assert 4096 - 640 == 3456 and per_sm(1024) == 2 and 1024 // 32 == 32

warp = lambda x, y, Dx: (x + y * Dx) // 32
assert all(warp(x, y, 32) == y for x in range(32) for y in range(32))
assert all(warp(x, y, 16) == y // 2 for x in range(16) for y in range(16))
assert {(x, y) for x in range(8) for y in range(64) if warp(x, y, 8) == 0} == {
    (x, y) for x in range(8) for y in range(4)}
assert 32 * 32 == 16 * 64 == 1024

n, b = 4096, 32
assert n // b == 128
assert (n // b) ** 2 * (n // b) * 2 * b * b == 2 * n**3 // b

# reverse_segments: every load, the barrier, then every store, in any thread order
data = [random.random() for _ in range(1024)]
out = [None] * len(data)
for base in range(0, len(data), 256):
    s = [None] * 256
    for t in random.sample(range(256), 256):
        s[t] = data[base + t]
    for t in random.sample(range(256), 256):
        out[base + t] = s[255 - t]
for base in range(0, len(data), 256):
    assert out[base:base + 256] == data[base:base + 256][::-1]
print("ok")
