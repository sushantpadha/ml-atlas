"""Numbers and the sample in book/chapters/warps.mdx. CPU only."""
from math import ceil

L = 375
util = lambda n, m, L=L: min(1, n * m / (m + L))


def simulate(n, m, rotate, L=L, cycles=200_000):
    """one scheduler; each warp issues m one-cycle instructions, then waits L"""
    ready, left = [0] * n, [m] * n
    last, busy, start = n - 1, 0, cycles // 2
    for now in range(cycles):
        first = last + 1 if rotate else last
        for k in range(n):
            w = (first + k) % n
            if ready[w] <= now:
                left[w] -= 1
                if left[w] == 0:
                    left[w], ready[w] = m, now + 1 + L
                last = w
                busy += now >= start
                break
    return busy / (cycles - start)


for n in (1, 4, 8, 16, 39, 45):
    for m in (10, 25, 75):
        assert abs(simulate(n, m, False) - util(n, m)) < 0.01, (n, m)
        assert simulate(n, m, True) <= util(n, m) + 0.01, (n, m)
assert ceil(1 + L / 25) == 16 and 4 * 16 == 64 and ceil(1 + L / 10) == 39
assert round(util(16, 10), 3) == 0.416
assert round(simulate(16, 25, True), 2) == 0.53
assert ceil(1 + L / 75) == 6 and util(6, 75) == 1 and round(util(5, 75), 2) == 0.83
assert ceil(1 + 2 * L / 25) == 31
assert 4 * 4 == 16 and 64 // 32 == 2 and 2 * 4 == 8
assert ceil(100 / 32) == 4
assert sum(1 for t in range(32) if 4 <= t < 18) == 14 == 32 - 18

program = [("A", lambda t: True), ("B", lambda t: t < 4),
           ("C", lambda t: t >= 4 and t % 2 == 1),
           ("D", lambda t: t >= 4 and t % 2 == 0), ("E", lambda t: True)]
active = 0
for name, on_path in program:
    mask = sum(1 << t for t in range(32) if on_path(t))
    active += bin(mask).count("1")
    print(name, f"0x{mask:08x}")
print(active / (32 * len(program)))

masks = [sum(1 << t for t in range(32) if f(t)) for _, f in program]
assert masks == [0xFFFFFFFF, 0xF, 0xAAAAAAA0, 0x55555550, 0xFFFFFFFF]
assert active == 96 and active / 160 == 0.6
print("ok")
