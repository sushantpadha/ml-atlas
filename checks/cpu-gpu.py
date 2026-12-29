def saxpy_times(passes, link, cpu=16.8, gpu=88.8):
    """ns per element; rates in GB/s; nothing overlaps"""
    return 12 * passes / cpu, 12 * passes / gpu + 12 / link

print(saxpy_times(1, 16))
print(saxpy_times(2, 16))

from math import isclose
Pc, Pg, Bc, Bg = 102.4, 311.1, 32, 141          # Lee et al., Table 2
assert round(Bg / Bc, 1) == 4.4 and round(Pg / Pc, 1) == 3.0
assert round(933.1 / Pc, 1) == 9.1 and round(77.8 / 51.2, 1) == 1.5
lo, hi = sorted((Pg / Pc, Bg / Bc))
for k in range(-12, 13):                        # the ratio of bounds stays inside
    I = 2.0**k
    ratio = min(Pg, Bg * I) / min(Pc, Bc * I)
    assert lo - 1e-9 <= ratio <= hi + 1e-9
assert round(88.8 / 16.8, 1) == 5.3
assert round(1 / (1 / 16.8 - 1 / 88.8), 1) == 20.7
c, g = saxpy_times(1, 16)
assert (round(c, 3), round(g, 3)) == (0.714, 0.885)
assert 12 / 16 == 0.75 > c
assert saxpy_times(2, 16)[1] < saxpy_times(2, 16)[0]
# double precision exercise, Core i7 920 and GTX 280
a, b = min(42.66, 16.4 * .5), min(78, 127 * .5)
assert isclose(a, 8.2) and isclose(b, 63.5) and round(b / a, 1) == 7.7 == round(127 / 16.4, 1)
print("ok")
