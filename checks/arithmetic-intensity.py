def tiled_intensity(n, b, word=4):
    words = flops = 0
    for i in range(0, n, b):
        for j in range(0, n, b):
            for k in range(0, n, b):
                words += 2 * b * b      # one tile of A, one of B
                flops += 2 * b**3
            words += b * b              # write the tile of C
    return flops / (word * words)

for b in (8, 32, 128):
    print(b, round(tiled_intensity(512, b), 2))

import math
assert 1 / 8 == .125 and round(2 / 12, 2) == .17 and 32 / 8 == 4
n = 1200
assert math.isclose(2 * n**3 / (3 * n * n * 4), n / 6)
assert 2 / 8 == .25
for n, b in [(64, 1), (64, 8), (128, 32)]:
    assert math.isclose(tiled_intensity(n, b), 2 * n**3 / (4 * (2 * n**3 / b + n * n)))
big = lambda b, n=2**17: 2 * n**3 / (4 * (2 * n**3 / b + n * n))
assert round(big(32), 1) == 8 and round(big(128), 1) == 32
assert math.isclose(tiled_intensity(64, 8, 2), 2 * tiled_intensity(64, 8))
hbm = 1.555e12
assert round(19.5e12 / hbm, 1) == 12.5
assert round(312e12 / hbm) == 201
assert round(1979e12 / 2 / 3.35e12) == 295
assert 8 < 12.5 < 32
assert round(989.5 / 312, 1) == 3.2 and round(3.35 / 1.555, 1) == 2.2
assert 1 / 4 == 2 * .125
# three float32 tiles at b=128 exceed A100 shared memory
assert 3 * 128**2 * 4 == 192 * 1024 > 164 * 1024
# the 16 multiply-add polynomial is below the A100 balance point too
assert 4 < 19.5e12 / hbm
print("ok")
