def efficiency(k, a, c, width=32):
    """k lanes run a instructions, the rest run c"""
    issued = (a if k > 0 else 0) + (c if k < width else 0)
    return (k * a + (width - k) * c) / (width * issued)

for k in (0, 1, 16, 31):
    print(k, efficiency(k, 100, 100), efficiency(k, 100, 10))

from math import ceil, isclose
assert ceil(100 / 32) == 4 and 100 / 128 == .78125
assert all(efficiency(k, 7, 7) == .5 for k in range(1, 32))
assert efficiency(0, 7, 7) == efficiency(32, 7, 7) == 1
assert round(efficiency(1, 100, 10) * 100, 1) == 11.6
assert round(efficiency(31, 100, 10) * 100, 1) == 88.4
for m in range(1, 6):                           # nested equal paths
    paths = 2**m
    active = sum(32 // paths for _ in range(paths))
    assert active / (32 * paths) == 2.0**-m
assert sum(range(32)) / (32 * 31) == .5 and sum(range(32)) / 32 == 15.5

def diverges(p):
    return 1 - p**32 - (1 - p)**32

assert [round(diverges(p) * 100, 1) for p in (.01, .001, .1)] == [27.5, 3.2, 96.6]
p = .01
assert round(100 * (1 - (1 - p)**32) + 10 * (1 - p**32), 1) == 37.5
assert isclose(p * 100 + (1 - p) * 10, 10.9)
# conditions on the thread number in a block of 1024
def split(cond):
    return sum(len({cond(t) for t in range(w, w + 32)}) == 2 for w in range(0, 1024, 32))

assert split(lambda t: t < 512) == 0 and split(lambda t: t % 2 == 0) == 32
assert split(lambda t: (t // 32) % 2 == 0) == 0
assert 31 * 10 + 200 == 510 and round(510 / (32 * 200) * 100) == 8
print("ok")
